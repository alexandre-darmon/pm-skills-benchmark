"""Blind grading of kept answers against each task's strict rubric (0 to 10).

Each answer is judged alone, blinded, against its task's criteria: a criterion counts only if
the judge quotes the passage of the answer that proves it, and the quote is found in the answer
(PRD §5.4). Failed runs score 0 without a call. The judge is any model: a Claude id
(``claude-opus-5-5``) runs on the user's Claude account through ``claude -p``; ``vendor/model``
runs through OpenRouter; ``typesafe/jev-*`` is TypeSafe's decision model. Each judge writes to
its own folder, results/<edition>/judges/<model>/, so several judges can grade the same answers.

A pairwise comparison against the baseline (both orders) is still available, off by default
(config ``judge.pairwise``): the rubric is the benchmark's quality measure.

Every usable reply is cached under a key that covers the model, the judge's settings and the
exact request, so a rerun never pays twice and a changed setting is never served a stale
verdict. Every paid call is appended to judge_ledger.jsonl. Rows about held-out tasks go to the
git-ignored private/ subfolder.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import artifacts, blind, claude_judge, jev, openrouter, run, stats, suites
from .data import (
    BASELINE,
    ROOT,
    Task,
    arm_executors,
    baseline_arms,
    machine_met,
    outputs_root,
    read_yaml,
    runs_root,
)  # fmt: skip
from .tables import write_csv

JUDGE_DIR = ROOT / "judge"
CLIENT_VERSION = "judge-3"  # bump when the way replies are read changes: old cache entries become misses


def provider(model: str) -> str:
    return "openrouter" if "/" in model else "claude"


def judge_folder(
    edition: str, model: str, root: Path = ROOT, retest: int | None = None, rubric_set: str = "main",
    *, reply_only: bool = False,
) -> Path:  # fmt: skip
    """results/<edition>/judges/<model with / as -->/: one folder per judge. A test-retest pass
    (the same judge asked again, to measure its consistency) goes to <model>--retest<k>/, the
    PM-quality sub-score to <model>--quality/."""
    name = model.replace("/", "--") + (f"--retest{retest}" if retest else "")
    name += "" if rubric_set == "main" else f"--{rubric_set}"
    name += "--reply" if reply_only else ""  # tools-enabled arms judged on their reply alone
    return root / "results" / edition / "judges" / name


def default_call(model: str, system: str, max_tokens: int, pinned: dict | None = None, disabled_plugins=()):
    if provider(model) == "claude":
        claude_judge.check_model(model)
        return lambda prompt: claude_judge.chat(system, prompt, model, pinned=pinned, disabled_plugins=disabled_plugins)
    openrouter.check_model(model)
    if jev.is_decision(model):

        def decide(job):
            return jev.call(job, model)

        decide.takes_job = True  # structured state, not a rendered prompt
        return decide
    return lambda prompt: openrouter.chat(system, prompt, model, max_tokens)


def template(name: str, judge_dir: Path = JUDGE_DIR) -> str:
    return (judge_dir / name).read_text(encoding="utf-8")


DATA_TAGS = re.compile(r"<(/?)(answer|answer_a|answer_b|request|criteria)\b", re.I)


def defang(text: str) -> str:
    """Untrusted text (a contestant's answer, a brief) cannot close the prompt's data tags."""
    return DATA_TAGS.sub(lambda m: f"&lt;{m.group(1)}{m.group(2)}", text)


def judge_hash(model: str, jcfg: dict, judge_dir: Path = JUDGE_DIR, retest: int | None = None) -> str:
    """What decides a verdict besides the answer, the brief and the criteria: the judge model, its
    prompts and settings. Stored on every rubric row; a verdict given under another is stale."""
    texts = [template(n, judge_dir) for n in ("system.md", "rubric_prompt.md")]
    judge_settings = settings(model, jcfg)
    if retest:
        judge_settings["retest"] = retest
    return digest(json.dumps([model, texts, judge_settings], sort_keys=True))


def numbered(criteria: list[str]) -> str:
    return "\n".join(f"{i}. {c}" for i, c in enumerate(criteria, start=1))


def parse_json(text: str) -> dict:
    """The JSON object in a judge reply, tolerating a code fence or text around it."""
    text = text.strip()
    text = re.sub(r"^```[a-zA-Z]*\s*|\s*```$", "", text)
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        raise ValueError("no JSON object in the reply")
    data = json.loads(text[start : end + 1])
    if not isinstance(data, dict):
        raise ValueError("reply is not a JSON object")
    return data


def winner(data: dict) -> str:
    value = str(data.get("winner", "")).strip().strip("\"'").strip()
    if value.lower() == "tie":
        return "tie"
    if value.upper() in ("A", "B"):
        return value.upper()
    raise ValueError(f"unusable winner {data.get('winner')!r}")


def _squash(text: str) -> str:
    """Lower case, curly quotes straightened, markdown marks and every space removed: a quote
    written without the answer's **bold** or line breaks still matches it character for character."""
    text = text.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[\s*_`#>|]+", "", text)


MIN_FRAGMENT = 6  # characters, spaces and markdown removed: "the" or "26%" alone proves nothing
MIN_QUOTE = 10


def quoted(quote: str, answer: str) -> bool:
    """The judge's quote is really in the answer (case, spaces and markdown ignored). An ellipsis
    may join fragments: each must say something, and they must appear in the answer in order."""
    target = _squash(answer)
    parts = [_squash(p).strip("\"'.,;:") for p in re.split(r"\.\.\.|…", quote)]
    parts = [p for p in parts if p]
    if not parts or sum(len(p) for p in parts) < MIN_QUOTE or any(len(p) < MIN_FRAGMENT for p in parts):
        return False
    at = 0
    for p in parts:
        found = target.find(p, at)
        if found < 0:
            return False
        at = found + len(p)
    return True


def met(
    data: dict, n: int, answer: str | None = None, *, strict: bool = False, absence: frozenset | set = frozenset()
) -> list[bool]:
    """The criteria met.

    With an ``evidence`` list (the strict rubric prompt), a criterion marked met counts only if
    its quote is non-empty and, when ``answer`` is given, found in the answer. An evidence list of
    the wrong length makes the reply unusable (it is retried, not graded leniently). ``strict``
    (every text judge) also makes a reply without evidence unusable; only the decision model,
    which returns no text, is read without quotes.
    """
    values = data.get("met")
    if not isinstance(values, list) or len(values) != n or not all(isinstance(v, bool) for v in values):
        raise ValueError(f"'met' must be a list of {n} true/false values")
    evidence = data.get("evidence")
    if evidence is None:
        if strict:
            raise ValueError("'evidence' is missing: a met criterion needs its quote")
        return values
    if not isinstance(evidence, list) or len(evidence) != n:
        raise ValueError(f"'evidence' must be a list of {n} quotes")
    out = []
    for i, (v, e) in enumerate(zip(values, evidence, strict=True)):
        proof = isinstance(e, str) and bool(e.strip()) and (answer is None or quoted(e, answer))
        # An absence criterion ("invents no fact") is met unless the violating passage is quoted.
        out.append((v or not proof) if i in absence else (v and proof))
    return out


# ── collecting kept runs ──────────────────────────────────────────────────────


def _arm_fingerprint(root: Path, edition: str, arm: str) -> str | None:
    path = root / "runs" / edition / arm / "arm.json"
    if not path.is_file():
        return None
    return json.loads(path.read_text()).get("fingerprint")


def kept(
    edition: str,
    root: Path = ROOT,
    tasks: dict[str, Task] | None = None,
    model: str | None = None,
    executor: dict | None = None,
    *,
    with_files: bool = True,
) -> dict:
    """``{arm: {task: [(run, meta, answer_text), ...]}}`` from runs/ and outputs/, runs in order.
    A tools-enabled run's answer is its reply followed by the documents it wrote, unless
    ``with_files`` is False (the reply alone, a pre-registered secondary scoring).

    Failed runs (the agent's own timeout or turn cap) are included with an empty answer: they
    score 0. A run is left out, with a warning, when its brief, executor model or settings, or
    the arm's files (its fingerprint against the arm's current arm.json) are not the current
    ones: ``harness run`` moves such runs aside and reruns them. A run of a held-out task whose
    brief is not loaded (no private folder configured) stops the command instead of vanishing.
    The judge, the summary and calibration all read runs through this function.
    """
    exec_fp = run.executor_fingerprint(executor) if executor else None
    # Control arms with an executor profile (tools enabled) carry their own executor fingerprint.
    config_file = root / "config.yaml"
    profiled = (
        arm_executors({**read_yaml(config_file), "executor": executor}, root)
        if executor and config_file.is_file()
        else {}
    )
    exec_fps = {arm: run.executor_fingerprint(ex) for arm, ex in profiled.items()}
    out: dict = {}
    skipped = 0
    hashes = {t.id: suites.task_hash(t) for t in (tasks or {}).values()}
    fps: dict = {}
    files = sorted(
        [f for held in (False, True) for f in (root / runs_root(held) / edition).glob("*/T*/*.json")],
        key=lambda p: (p.parent.parent.name, p.parent.name, int(p.stem)),
    )
    for meta_file in files:
        meta = json.loads(meta_file.read_text())
        arm, task, n = meta_file.parent.parent.name, meta_file.parent.name, int(meta_file.stem)
        held = meta_file.parents[3].name == runs_root(True)
        if held and hashes and task not in hashes:
            raise SystemExit(
                f"held-out runs found for {task} but its brief is not loaded: set PMSB_PRIVATE_TASKS"
                " (or tasks.private_dir) before judging or summarizing"
            )
        if arm not in fps:
            fps[arm] = _arm_fingerprint(root, edition, arm)
        stale = (
            (hashes and meta.get("task_hash") != hashes.get(task))
            or (model and meta.get("model") != model)
            or (exec_fp and meta.get("executor_fingerprint") != exec_fps.get(arm, exec_fp))
            or (exec_fp and fps[arm] and meta.get("arm_fingerprint") != fps[arm])
        )
        if stale:
            skipped += 1
            continue
        if meta.get("status", "ok") not in ("ok", "failed"):
            continue
        answer_file = root / outputs_root(held) / edition / arm / task / f"{n}.md"
        answer = answer_file.read_text(encoding="utf-8") if answer_file.is_file() else ""
        files = answer_file.with_suffix(".files")
        if with_files and files.is_dir():  # a tools-enabled run: the reply and the files it wrote are one answer
            answer = artifacts.deliverable(answer, files, artifacts.tells(root))
        out.setdefault(arm, {}).setdefault(task, []).append((n, meta, answer))
    if skipped:
        print(
            f"⚠ {skipped} run(s) left out: made with another brief, executor setting or arm content"
            " (rerun `harness run`)",
            file=sys.stderr,
        )
    return out


def failed(meta: dict) -> bool:
    return meta.get("status") == "failed"


def blind_names(runs: dict) -> list[str]:
    """Skill, agent and plugin names of every repo arm, minus Claude Code's own (the baseline's)."""
    # Claude alone's arms (the ranking's, and any control arm of kind baseline: a second set, the
    # same with tools) show what Claude Code itself loads; none of it names a repo.
    alone = {BASELINE} | baseline_arms(ROOT / "controls.yaml")
    builtin = set()
    for arm in alone & set(runs):
        for _task, items in runs[arm].items():
            for _n, meta, _a in items:
                builtin |= set(meta.get("init_skills") or []) | set(meta.get("init_agents") or [])
                builtin |= set(meta.get("init_plugins") or [])
    names = set()
    for arm, tasks in runs.items():
        if arm in alone:
            continue
        names.add(arm)
        for items in tasks.values():
            for _n, meta, _a in items:
                for key in ("init_skills", "init_agents", "init_plugins"):
                    names |= {x.split(":")[-1] for x in meta.get(key) or []} - builtin
    return sorted(names)


# ── jobs ──────────────────────────────────────────────────────────────────────


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def rubric_hash(task: Task) -> str:
    """The criteria a verdict was given against: a revised rubric makes old verdicts stale."""
    return digest(json.dumps([task.rubric, sorted(task.checks.items())]))


def fingerprint(task: Task, answer: str) -> dict:
    """What a rubric verdict depends on, stored on its row so the summary and calibration can drop
    a verdict given on another brief, rubric or answer (a run replaced under the same number)."""
    return {"task_hash": digest(task.prompt), "rubric_hash": rubric_hash(task), "answer_hash": digest(answer)}


def jobs(
    runs: dict, tasks: dict[str, Task], names: list[str], judge_dir: Path = JUDGE_DIR, *, pairwise: bool = False
) -> list[dict]:
    """Every judge call to make: one rubric call per answer (and two pairwise orders per pair
    when ``pairwise``). A failed run gets a decided job (score 0, no call)."""
    rubric_t = template("rubric_prompt.md", judge_dir)
    pair_t = template("pairwise_prompt.md", judge_dir) if pairwise else ""
    out = []
    base = runs.get(BASELINE, {})
    for arm in sorted(runs):
        for task_id, items in sorted(runs[arm].items()):
            task = tasks.get(task_id)
            if task is None:
                continue
            rubric = numbered(task.rubric)
            n_crit = len(task.rubric)
            for n, meta, answer in items:
                if failed(meta):
                    out.append({"kind": "rubric", "arm": arm, "task": task_id, "run": n, "n_criteria": n_crit,
                                "decided": [False] * n_crit, "fingerprint": fingerprint(task, answer)})  # fmt: skip
                    continue
                text = defang(blind.blind(answer, names))
                out.append(
                    {
                        "kind": "rubric",
                        "arm": arm,
                        "task": task_id,
                        "run": n,
                        "prompt": rubric_t.format(
                            brief=defang(task.prompt.strip()), rubric=rubric, answer=text, n=n_crit
                        ),
                        "item": {"brief": task.prompt.strip(), "criteria": task.rubric, "answer": text},
                        "answer": text,
                        "n_criteria": n_crit,
                        "fingerprint": fingerprint(task, answer),
                        # on what the judge reads; overrides it (a tools run: reply and files apart)
                        "machine": machine_met(task.checks, text, artifacts.pieces(text)),
                        "absence": sorted(i for i, (kind, _n) in task.checks.items() if kind == "absence"),
                    }
                )
            if arm == BASELINE or not pairwise:
                continue
            out += _pair_jobs(
                arm, task_id, task, items, base.get(task_id, []), names=names, pair_t=pair_t, rubric=rubric
            )
    for j in out:
        j["held_out"] = tasks[j["task"]].held_out
    return out


def _pair_jobs(arm, task_id, task, items, base_items, *, names, pair_t, rubric) -> list[dict]:
    out = []
    # Run n of the repo meets run n of the baseline; extra runs on either side stay unpaired.
    for (n, m, mine), (bn, bm, theirs) in zip(items, base_items, strict=False):
        common = {"kind": "pairwise", "arm": arm, "task": task_id, "run": n, "baseline_run": bn}
        if m.get("claude_version") != bm.get("claude_version"):
            reason = f"Claude Code {m.get('claude_version')} vs baseline {bm.get('claude_version')}"
            out.append({**common, "kind": "skip", "reason": reason})
            continue
        if failed(m) or failed(bm):
            pick = {(True, False): ("B", "A"), (False, True): ("A", "B"), (True, True): ("tie", "tie")}
            for order, value in zip(("first", "second"), pick[(failed(m), failed(bm))], strict=True):
                out.append({**common, "order": order, "decided": value})
            continue
        a, b = defang(blind.blind(mine, names)), defang(blind.blind(theirs, names))
        for order, (x, y) in (("first", (a, b)), ("second", (b, a))):
            out.append({
                **common, "order": order,
                "prompt": pair_t.format(brief=task.prompt.strip(), rubric=rubric, answer_a=x, answer_b=y),
                "item": {"brief": task.prompt.strip(), "rubric": rubric, "answer_a": x, "answer_b": y},
            })  # fmt: skip
    return out


def settings(model: str, jcfg: dict) -> dict:
    """What, besides the request, decides a verdict: part of every cache key and of judge.json."""
    out = {"client": CLIENT_VERSION, "env": dict(sorted((jcfg.get("env") or {}).items()))}
    if provider(model) == "claude":
        out["sampling"] = "claude -p default (no temperature option)"
    elif jev.is_decision(model):
        out["sampling"] = f"decision model, cut-offs {jev.CUTOFFS}"
    else:
        out["sampling"] = "temperature 0"
        out["max_tokens"] = jcfg.get("max_tokens", 4000)
    return out


def cache_key(model: str, system: str, job: dict, judge_settings: dict | None = None) -> str:
    if jev.is_decision(model):  # Jev never sees the prompt: key on its own request body
        body = (
            jev.pairwise_request(model, job["item"])
            if job["kind"] == "pairwise"
            else jev.rubric_request(model, job["item"])
        )
        payload = json.dumps(body, sort_keys=True)
    else:
        payload = job["prompt"]
    blob = json.dumps([model, system, payload, judge_settings or {}], sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()


def usable(job: dict, text: str):
    """The verdict in a reply for this job (a winner or the criteria met); raises if unusable."""
    data = parse_json(text)
    if job["kind"] == "pairwise":
        return winner(data)
    return met(data, job["n_criteria"], job.get("answer"), strict=job.get("strict", False),
               absence=frozenset(job.get("absence") or ()))  # fmt: skip


def ledgers(ledger: Path) -> tuple[Path, Path]:
    """The public ledger and the git-ignored one for held-out tasks (private/judge_ledger.jsonl)."""
    return ledger, ledger.parent / "private" / ledger.name


def read_ledger(ledger: Path) -> list[dict]:
    """Every row of both ledgers."""
    return [json.loads(line) for path in ledgers(ledger) if path.is_file()
            for line in path.read_text().splitlines() if line.strip()]  # fmt: skip


def _ledger_keys(ledger: Path | None) -> set:
    return set() if ledger is None else {row.get("key") for row in read_ledger(ledger)}


def run_jobs(
    todo: list[dict],
    model: str,
    system: str,
    cache_dir: Path,
    *,
    workers: int = 4,
    call,
    ledger: Path | None = None,
    judge_settings: dict | None = None,
) -> list[dict]:
    """Call the judge for every job; returns jobs with their reply.

    Only a reply with a usable verdict is cached, so a rerun retries the others. Every call that
    was made, usable or not, is appended to ``ledger`` (judge_ledger.jsonl) with its cache key; a
    cached verdict with no ledger row (paid before the ledger existed) is added once, flagged.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    lock = threading.Lock()
    in_ledger = _ledger_keys(ledger)

    def record(job, reply, key, backfilled=False):
        if ledger is None:
            return
        row = {k: job.get(k) for k in ("kind", "order", "arm", "task", "run", "held_out")}
        row.update({k: reply.get(k) for k in ("cost_usd", "input_tokens", "output_tokens", "error", "long_context",
                                              "unconfirmed_attempts")})  # fmt: skip
        row.update({"key": key, "backfilled": backfilled})
        path = ledgers(ledger)[1] if job.get("held_out") else ledger  # held-out ids never in a public file
        path.parent.mkdir(parents=True, exist_ok=True)
        with lock, open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
            in_ledger.add(key)

    key_locks: dict = {}
    locks_guard = threading.Lock()

    def call_or_cache(job, key):
        # A held-out task's replies quote its brief: they go to a git-ignored folder.
        folder = cache_dir.with_name("cache-private") if job.get("held_out") else cache_dir
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{key}.json"
        if path.is_file():
            try:  # an unreadable or unusable cache entry is a miss, never a crash
                reply = json.loads(path.read_text())
                usable(job, reply["text"])
                if key not in in_ledger:
                    record(job, reply, key, backfilled=True)
                return {**job, **reply, "cached": True}
            except (OSError, ValueError, KeyError, TypeError):
                path.unlink(missing_ok=True)
        try:
            got = call(job) if getattr(call, "takes_job", False) else call(job["prompt"])
            reply = {
                "text": got["text"],
                "cost_usd": got.get("cost_usd"),
                "input_tokens": got.get("input_tokens"),
                "output_tokens": got.get("output_tokens"),
                "served_model": got.get("served_model"),
                "long_context": got.get("long_context"),
                "unconfirmed_attempts": got.get("unconfirmed_attempts"),
                "error": None,
            }
            try:
                usable(job, reply["text"])
            except (ValueError, json.JSONDecodeError) as e:
                reply["error"] = f"unusable reply: {e}"
        except openrouter.BilledError as e:
            reply = {"text": "", "cost_usd": e.cost_usd, "error": str(e)}
        except Exception as e:
            reply = {"text": "", "cost_usd": None, "error": f"{type(e).__name__}: {e}"[:300]}
        record(job, reply, key)  # before the cache write: a crash never leaves an unledgered entry
        if not reply["error"]:
            try:  # a unique temporary file, then an atomic rename: never a truncated or shared entry
                fd, tmp = tempfile.mkstemp(dir=folder, suffix=".tmp")
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    f.write(json.dumps(reply) + "\n")
                os.replace(tmp, path)
            except OSError as e:  # the verdict stands; only the cache entry is missing
                print(f"⚠ judge cache not written ({e}); the next pass will call again", file=sys.stderr)
        return {**job, **reply, "cached": False}

    def one(job):
        if "decided" in job:  # a failed run: no judge call
            return {**job, "text": "", "cost_usd": 0.0, "error": None, "cached": False}
        key = cache_key(model, system, job, judge_settings)
        with locks_guard:
            key_lock = key_locks.setdefault(key, threading.Lock())
        with key_lock:  # identical requests in one pass: one call, the others read its cache entry
            return call_or_cache(job, key)

    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        return list(pool.map(one, todo))


# ── results ───────────────────────────────────────────────────────────────────


def read_replies(done: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    """(pairs rows, rubric rows, call rows) from finished jobs."""
    calls, rubric_rows, picks = [], [], {}
    for j in done:
        error = j.get("error")
        value = None
        if "decided" in j:
            value = j["decided"]
        elif not error:
            try:
                value = usable(j, j["text"])
                for i, ok in (j.get("machine") or {}).items():  # length limits: counted, not judged
                    value[int(i)] = ok
            except (ValueError, json.JSONDecodeError) as e:
                error = f"unusable reply: {e}"
        calls.append(
            {
                "task": j["task"],
                "arm": j["arm"],
                "run": j["run"],
                "kind": j["kind"] if j["kind"] == "rubric" else f"pairwise-{j['order']}",
                "input_tokens": j.get("input_tokens"),
                "output_tokens": j.get("output_tokens"),
                "cost_usd": j.get("cost_usd"),
                "cached": j.get("cached"),
                "no_call": "decided" in j,
                "long_context": j.get("long_context"),
                "held_out": j.get("held_out", False),
                "error": None if error is None else str(error)[:200],
            }
        )
        if j["kind"] == "rubric":
            rubric_rows.append(
                {
                    "arm": j["arm"],
                    "task": j["task"],
                    "run": j["run"],
                    "score": None if value is None else sum(value),
                    "max": j["n_criteria"],
                    "criteria": "" if value is None else "".join("1" if v else "0" for v in value),
                    "judged": "decided" not in j,
                    "held_out": j.get("held_out", False),
                    "error": None if error is None else str(error)[:200],
                    **j.get("fingerprint", {}),
                }
            )
        else:
            entry = picks.setdefault(
                (j["arm"], j["task"], j["run"], j["baseline_run"]),
                {"judged": "decided" not in j, "held_out": j.get("held_out", False)},
            )
            entry[j["order"]] = value
    pairs = []
    for (arm, task, n, brun), p in sorted(picks.items()):
        pairs.append(
            {
                "arm": arm,
                "task": task,
                "run": n,
                "baseline_run": brun,
                "first": p.get("first"),
                "second": p.get("second"),
                "verdict": stats.pair_verdict(p.get("first"), p.get("second")),
                "judged": p["judged"],
                "held_out": p["held_out"],
            }
        )
    return pairs, rubric_rows, calls


def write_split(folder: Path, name: str, rows: list[dict]) -> None:
    """Public rows to <folder>/<name>; held-out rows to <folder>/private/<name> (git-ignored)."""
    write_csv(folder / name, [r for r in rows if not r.get("held_out")])
    private = [r for r in rows if r.get("held_out")]
    if private or (folder / "private" / name).exists():
        write_csv(folder / "private" / name, private)


def judge_edition(
    edition: str,
    tasks: list[Task],
    config: dict,
    *,
    model: str | None = None,
    root: Path = ROOT,
    dry_run: bool = False,
    call=None,
    judge_dir: Path = JUDGE_DIR,
    retest: int | None = None,
    first_runs: int | None = None,
    rubric_set: str = "main",
    arms: list[str] | None = None,
    reply_only: bool = False,
) -> dict:
    """Grade every kept answer of an edition with one judge model (default: config judge.model).

    ``retest`` asks the same judge again in its own folder, with a cache key of its own, to
    measure how consistent it is (``harness retest`` compares the two); ``first_runs`` limits a
    pass to runs 1..k of each arm and task (a sample)."""
    jcfg = config["judge"]
    model = model or jcfg["model"]
    pairwise = bool(jcfg.get("pairwise", False))
    task_map = {t.id: t for t in tasks}
    runs = kept(edition, root, task_map, config["executor"].get("model"), config["executor"], with_files=not reply_only)
    if BASELINE not in runs:
        raise SystemExit(f"no baseline runs in runs/{edition}: run the baseline arm first")
    names = blind_names(runs)
    todo = jobs(runs, task_map, names, judge_dir, pairwise=pairwise)
    for j in [j for j in todo if j["kind"] == "skip"]:
        print(f"⚠ {j['arm']}/{j['task']} run {j['run']} not paired: {j['reason']}", file=sys.stderr)
    todo = [j for j in todo if j["kind"] != "skip" and (first_runs is None or int(j["run"]) <= first_runs)
            and (not arms or j["arm"] in arms)]  # fmt: skip
    for j in todo:  # a text judge must quote; the decision model returns levels, not text
        j["strict"] = not jev.is_decision(model)
    if jev.is_decision(model) and not jcfg.get("allow_held_out_on_jev", False):
        held = [j for j in todo if j.get("held_out")]
        if held:  # the Decisions API takes no no-retention routing: private briefs are not sent
            print(f"⚠ {len(held)} held-out job(s) not sent to {model} (set judge.allow_held_out_on_jev)",
                  file=sys.stderr)  # fmt: skip
            todo = [j for j in todo if not j.get("held_out")]
    system = template("system.md", judge_dir)
    judge_settings = settings(model, jcfg)
    if retest:
        judge_settings["retest"] = retest  # a key of its own: the judge is really asked again
    jh = judge_hash(model, jcfg, judge_dir, retest)
    for j in todo:
        if "fingerprint" in j:
            j["fingerprint"] = {**j["fingerprint"], "judge_hash": jh}
    out = judge_folder(edition, model, root, retest, rubric_set, reply_only=reply_only)
    todo_calls = [j for j in todo if "decided" not in j]
    cached = sum(
        1
        for j in todo_calls
        if (
            out
            / ("cache-private" if j.get("held_out") else "cache")
            / f"{cache_key(model, system, j, judge_settings)}.json"
        ).is_file()
    )
    print(
        f"{len(todo_calls)} judge calls ({cached} cached) with {model}; "
        f"{sum(len(j.get('prompt', '')) for j in todo_calls) // 4:,} prompt tokens (rough)",
        file=sys.stderr,
    )
    if dry_run:
        return {"calls": len(todo_calls), "cached": cached}
    call = call or default_call(
        model, system, jcfg.get("max_tokens", 4000), jcfg.get("env"), run.builtin_ids(config["executor"])
    )
    out.mkdir(parents=True, exist_ok=True)
    done = run_jobs(
        todo,
        model,
        system,
        out / "cache",
        workers=jcfg.get("concurrency", 4),
        call=call,
        ledger=out / "judge_ledger.jsonl",
        judge_settings=judge_settings,
    )
    pairs, rubric_rows, calls = read_replies(done)
    write_split(out, "rubric.csv", rubric_rows)
    write_split(out, "judge_calls.csv", calls)
    if pairwise:
        write_split(out, "pairs.csv", pairs)
    removed = {
        arm: round(
            sum(blind.removed_share(a, names) for items in tasks_.values() for _n, _m, a in items)
            / max(1, sum(len(items) for items in tasks_.values())),
            4,
        )
        for arm, tasks_ in runs.items()
    }
    if removed.get(BASELINE, 0) > 0.01:
        print(
            f"⚠ blinding removed {removed[BASELINE]:.1%} of baseline text, which holds no real tell: check blind.py",
            file=sys.stderr,
        )
    meta = {
        "model": model,
        "provider": provider(model),
        "settings": judge_settings,
        "pairwise": pairwise,
        "retest": retest,
        "first_runs": first_runs,
        "blinded_names": names,
        "share_removed_by_blinding": removed,
    }
    (out / "judge.json").write_text(json.dumps(meta, indent=2) + "\n")
    errors = sum(1 for c in calls if c["error"])
    if errors:
        print(f"⚠ {errors} judge call(s) failed or gave an unusable reply: excluded, rerun to retry", file=sys.stderr)
    return {"calls": len(calls), "errors": errors, "answers": len(rubric_rows), "pairs": len(pairs)}

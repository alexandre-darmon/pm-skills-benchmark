"""Blind grading of kept answers: pairwise against the baseline, plus a rubric score.

The judge is any model: a Claude id (``claude-opus-5-5``) runs on the user's Claude account
through ``claude -p``; an id with a slash (``vendor/model``) runs through OpenRouter. Each
judge writes to its own folder, results/<edition>/judges/<model>/, so several judges can grade
the same answers and be compared.

Pairwise: run n of a repo on a task is paired with run n of the baseline on the same task.
The judge sees the brief, the rubric and both answers (blinded, labelled A and B) twice, the
order swapped; ``stats.pair_verdict`` turns the two picks into win / tie / loss.
Rubric: each answer alone, one point per criterion met (0 to 8).

Every reply is cached by the hash of (model, system, prompt), so a rerun never pays twice.
Writes pairs.csv, rubric.csv, judge_calls.csv and judge.json in the judge's folder.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import blind, claude_judge, jev, openrouter, run, stats, suites
from .data import BASELINE, ROOT, Task, outputs_root, runs_root
from .tables import write_csv

JUDGE_DIR = ROOT / "judge"


def provider(model: str) -> str:
    return "openrouter" if "/" in model else "claude"


def judge_folder(edition: str, model: str, root: Path = ROOT) -> Path:
    """results/<edition>/judges/<model with / as -->/: one folder per judge."""
    return root / "results" / edition / "judges" / model.replace("/", "--")


def default_call(model: str, system: str, max_tokens: int, pinned: dict | None = None):
    if provider(model) == "claude":
        claude_judge.check_model(model)
        return lambda prompt: claude_judge.chat(system, prompt, model, pinned=pinned)
    openrouter.check_model(model)
    if jev.is_decision(model):

        def decide(job):
            return jev.call(job, model)

        decide.takes_job = True  # structured state, not a rendered prompt
        return decide
    return lambda prompt: openrouter.chat(system, prompt, model, max_tokens)


def template(name: str, judge_dir: Path = JUDGE_DIR) -> str:
    return (judge_dir / name).read_text(encoding="utf-8")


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


def met(data: dict, n: int) -> list[bool]:
    """The criteria met. With an ``evidence`` list (the strict rubric prompt), a criterion marked
    met without a quote counts as not met: no evidence, no point."""
    values = data.get("met")
    if not isinstance(values, list) or len(values) != n or not all(isinstance(v, bool) for v in values):
        raise ValueError(f"'met' must be a list of {n} true/false values")
    evidence = data.get("evidence")
    if isinstance(evidence, list) and len(evidence) == n:
        values = [v and isinstance(e, str) and bool(e.strip()) for v, e in zip(values, evidence, strict=True)]
    return values


# ── collecting kept runs ──────────────────────────────────────────────────────


def kept(
    edition: str,
    root: Path = ROOT,
    tasks: dict[str, Task] | None = None,
    model: str | None = None,
    executor: dict | None = None,
) -> dict:
    """``{arm: {task: [(run, meta, answer_text), ...]}}`` from runs/ and outputs/, runs in order.

    Failed runs (the agent's own timeout or turn cap) are included with an empty answer: they
    are scored as losses. Runs made with another brief, executor model or executor settings than
    the current ones are left out, with a warning: ``harness run`` moves them aside and reruns
    them. The judge, the summary and calibration all read runs through this function, so they
    always describe the same set.
    """
    exec_fp = run.executor_fingerprint(executor) if executor else None
    out: dict = {}
    skipped = 0
    hashes = {t.id: suites.task_hash(t) for t in (tasks or {}).values()}
    files = sorted(
        [f for held in (False, True) for f in (root / runs_root(held) / edition).glob("*/T*/*.json")],
        key=lambda p: (p.parent.parent.name, p.parent.name, int(p.stem)),
    )
    for meta_file in files:
        meta = json.loads(meta_file.read_text())
        arm, task, n = meta_file.parent.parent.name, meta_file.parent.name, int(meta_file.stem)
        stale = (
            (hashes and meta.get("task_hash") != hashes.get(task))
            or (model and meta.get("model") != model)
            or (exec_fp and meta.get("executor_fingerprint") not in (None, exec_fp))
        )
        if stale:
            skipped += 1
            continue
        if meta.get("status", "ok") not in ("ok", "failed"):
            continue
        held = meta_file.parents[3].name == runs_root(True)
        answer_file = root / outputs_root(held) / edition / arm / task / f"{n}.md"
        answer = answer_file.read_text(encoding="utf-8") if answer_file.is_file() else ""
        out.setdefault(arm, {}).setdefault(task, []).append((n, meta, answer))
    if skipped:
        print(
            f"⚠ {skipped} run(s) left out: made with another brief or executor model (rerun `harness run`)",
            file=sys.stderr,
        )
    return out


def failed(meta: dict) -> bool:
    return meta.get("status") == "failed"


def blind_names(runs: dict) -> list[str]:
    """Skill, agent and plugin names of every repo arm, minus Claude Code's own (the baseline's)."""
    builtin = set()
    for _task, items in runs.get(BASELINE, {}).items():
        for _n, meta, _a in items:
            builtin |= set(meta.get("init_skills") or []) | set(meta.get("init_agents") or [])
            builtin |= set(meta.get("init_plugins") or [])
    names = set()
    for arm, tasks in runs.items():
        if arm == BASELINE:
            continue
        names.add(arm)
        for items in tasks.values():
            for _n, meta, _a in items:
                for key in ("init_skills", "init_agents", "init_plugins"):
                    names |= {x.split(":")[-1] for x in meta.get(key) or []} - builtin
    return sorted(names)


# ── jobs ──────────────────────────────────────────────────────────────────────


def jobs(runs: dict, tasks: dict[str, Task], names: list[str], judge_dir: Path = JUDGE_DIR) -> list[dict]:
    """Every judge call to make: two pairwise orders per pair, one rubric call per answer."""
    pair_t, rubric_t = template("pairwise_prompt.md", judge_dir), template("rubric_prompt.md", judge_dir)
    out = []
    base = runs.get(BASELINE, {})
    for arm in sorted(runs):
        for task_id, items in sorted(runs[arm].items()):
            task = tasks.get(task_id)
            if task is None:
                continue
            rubric = numbered(task.rubric)
            for n, meta, answer in items:
                if failed(meta):
                    out.append(
                        {
                            "kind": "rubric",
                            "arm": arm,
                            "task": task_id,
                            "run": n,
                            "decided": [False] * len(task.rubric),
                            "n_criteria": len(task.rubric),
                        }
                    )
                    continue
                text = blind.blind(answer, names)
                out.append(
                    {
                        "kind": "rubric",
                        "arm": arm,
                        "task": task_id,
                        "run": n,
                        "prompt": rubric_t.format(
                            brief=task.prompt.strip(), rubric=rubric, answer=text, n=len(task.rubric)
                        ),
                        "item": {"brief": task.prompt.strip(), "criteria": task.rubric, "answer": text},
                        "n_criteria": len(task.rubric),
                    }
                )
            if arm == BASELINE:
                continue
            # Run n of the repo meets run n of the baseline; extra runs on either side stay unpaired.
            for (n, m, mine), (bn, bm, theirs) in zip(items, base.get(task_id, []), strict=False):
                if m.get("claude_version") != bm.get("claude_version"):
                    out.append(
                        {
                            "kind": "skip",
                            "arm": arm,
                            "task": task_id,
                            "run": n,
                            "reason": f"Claude Code {m.get('claude_version')} vs baseline {bm.get('claude_version')}",
                        }
                    )
                    continue
                if failed(m) or failed(bm):
                    # A failed run loses to an answer; two failed runs tie. No judge call.
                    pick = {(True, False): ("B", "A"), (False, True): ("A", "B"), (True, True): ("tie", "tie")}
                    first, second = pick[(failed(m), failed(bm))]
                    for order, value in (("first", first), ("second", second)):
                        out.append(
                            {
                                "kind": "pairwise",
                                "order": order,
                                "arm": arm,
                                "task": task_id,
                                "run": n,
                                "baseline_run": bn,
                                "decided": value,
                            }
                        )
                    continue
                a, b = blind.blind(mine, names), blind.blind(theirs, names)
                for order, (x, y) in (("first", (a, b)), ("second", (b, a))):
                    out.append(
                        {
                            "kind": "pairwise",
                            "order": order,
                            "arm": arm,
                            "task": task_id,
                            "run": n,
                            "baseline_run": bn,
                            "prompt": pair_t.format(brief=task.prompt.strip(), rubric=rubric, answer_a=x, answer_b=y),
                            "item": {"brief": task.prompt.strip(), "rubric": rubric, "answer_a": x, "answer_b": y},
                        }
                    )
    for j in out:
        j["held_out"] = tasks[j["task"]].held_out
    return out


def cache_key(model: str, system: str, prompt: str) -> str:
    return hashlib.sha256(json.dumps([model, system, prompt]).encode()).hexdigest()


def usable(job: dict, text: str):
    """The verdict in a reply for this job (a winner or the criteria met); raises if unusable."""
    data = parse_json(text)
    return winner(data) if job["kind"] == "pairwise" else met(data, job["n_criteria"])


def run_jobs(
    todo: list[dict], model: str, system: str, cache_dir: Path, *, workers: int = 4, call, ledger: Path | None = None
) -> list[dict]:
    """Call the judge for every job; returns jobs with their reply.

    Only a reply with a usable verdict is cached, so a rerun retries the others. Every call that
    was made, usable or not, is appended to ``ledger`` (judge_ledger.jsonl): the evaluation's
    real spend, which reruns never overwrite.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    lock = threading.Lock()

    def record(job, reply):
        if ledger is None:
            return
        row = {k: job.get(k) for k in ("kind", "order", "arm", "task", "run")}
        row.update({k: reply.get(k) for k in ("cost_usd", "input_tokens", "output_tokens", "error")})
        with lock, open(ledger, "a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")

    def one(job):
        if "decided" in job:  # a failed run: no judge call
            return {**job, "text": "", "cost_usd": 0.0, "error": None, "cached": False}
        key = cache_key(model, system, job["prompt"])
        # A held-out task's replies quote its brief: they go to a git-ignored folder.
        folder = cache_dir.with_name("cache-private") if job.get("held_out") else cache_dir
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{key}.json"
        if path.is_file():
            try:  # an unreadable or unusable cache entry is a miss, never a crash
                reply = json.loads(path.read_text())
                usable(job, reply["text"])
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
                "error": None,
            }
            try:
                usable(job, reply["text"])
                tmp = path.with_suffix(".tmp")
                tmp.write_text(json.dumps(reply) + "\n")
                os.replace(tmp, path)  # atomic: a crash never leaves a truncated entry
            except (ValueError, json.JSONDecodeError) as e:
                reply["error"] = f"unusable reply: {e}"
        except openrouter.BilledError as e:
            reply = {"text": "", "cost_usd": e.cost_usd, "error": str(e)}
        except Exception as e:
            reply = {"text": "", "cost_usd": None, "error": f"{type(e).__name__}: {e}"[:300]}
        record(job, reply)
        return {**job, **reply, "cached": False}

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
                "error": error,
            }
        )
        if j["kind"] == "rubric":
            rubric_rows.append(
                {
                    "arm": j["arm"],
                    "task": j["task"],
                    "run": j["run"],
                    "score": None if value is None else sum(value),
                    "criteria": "" if value is None else "".join("1" if v else "0" for v in value),
                    "error": error,
                }
            )
        else:
            entry = picks.setdefault((j["arm"], j["task"], j["run"], j["baseline_run"]), {"judged": "decided" not in j})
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
                # False when a failed run decided the pair: no judge saw it (calibration skips it).
                "judged": p["judged"],
            }
        )
    return pairs, rubric_rows, calls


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
) -> dict:
    """Grade every kept answer of an edition with one judge model (default: config judge.model)."""
    runs = kept(edition, root, {t.id: t for t in tasks}, config["executor"].get("model"), config["executor"])
    if BASELINE not in runs:
        raise SystemExit(f"no baseline runs in runs/{edition}: run the baseline arm first")
    names = blind_names(runs)
    todo = jobs(runs, {t.id: t for t in tasks}, names, judge_dir)
    skipped = [j for j in todo if j["kind"] == "skip"]
    todo = [j for j in todo if j["kind"] != "skip"]
    for j in skipped:
        print(f"⚠ {j['arm']}/{j['task']} run {j['run']} not paired: {j['reason']}", file=sys.stderr)
    jcfg = config["judge"]
    model = model or jcfg["model"]
    system = template("system.md", judge_dir)
    out = judge_folder(edition, model, root)
    todo_calls = [j for j in todo if "decided" not in j]
    cached = sum(
        1
        for j in todo_calls
        if (
            out / ("cache-private" if j.get("held_out") else "cache") / f"{cache_key(model, system, j['prompt'])}.json"
        ).is_file()
    )
    print(
        f"{len(todo_calls)} judge calls ({cached} cached) with {model}; "
        f"{sum(len(j['prompt']) for j in todo_calls) // 4:,} prompt tokens (rough)",
        file=sys.stderr,
    )
    if dry_run:
        return {"calls": len(todo_calls), "cached": cached}
    call = call or default_call(model, system, jcfg.get("max_tokens", 4000), jcfg.get("env"))
    out.mkdir(parents=True, exist_ok=True)
    done = run_jobs(
        todo,
        model,
        system,
        out / "cache",
        workers=jcfg.get("concurrency", 4),
        call=call,
        ledger=out / "judge_ledger.jsonl",
    )
    pairs, rubric_rows, calls = read_replies(done)
    write_csv(out / "pairs.csv", pairs)
    write_csv(out / "rubric.csv", rubric_rows)
    write_csv(out / "judge_calls.csv", calls)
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
            f"⚠ blinding removed {removed[BASELINE]:.1%} of baseline text, which holds no real tell: check blind.TELLS",
            file=sys.stderr,
        )
    meta = {
        "model": model,
        "provider": provider(model),
        "blinded_names": names,
        "share_removed_by_blinding": removed,
    }
    (out / "judge.json").write_text(json.dumps(meta, indent=2) + "\n")
    errors = sum(1 for c in calls if c["error"])
    if errors:
        print(f"⚠ {errors} judge call(s) failed or gave an unusable reply: excluded, rerun to retry", file=sys.stderr)
    return {"calls": len(calls), "errors": errors, "pairs": len(pairs)}

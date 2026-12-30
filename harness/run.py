"""Run arms × tasks × runs through `claude plugin eval`, one arm at a time, and keep everything.

For each (arm, task) still short of runs, one call:
``claude plugin eval <host> --ablation none --case <task> --runs <missing> --keep-temp ...``.
Each run's trace is copied to ``runs/<edition>/<arm>/<task>/<n>.jsonl`` with a ``<n>.json``
summary, and its final answer to ``outputs/<edition>/<arm>/<task>/<n>.md``.

What counts (PRD §5.2, §5.3):
- A run ending normally is kept (``status: ok``).
- A run ending on the agent's own failure (timeout, turn cap) is kept as ``status: failed`` and
  scored as a loss, never retried.
- A run ending on the infrastructure (usage or rate limit, API error, missing trace, the arm's
  plugins absent from system/init) is not kept as a result: it is logged in ``attempts.jsonl``
  with its cost, its trace goes to ``attempts/``, and it is rerun. A usage limit stops the
  command so it can be resumed later. Only an unexplained error that comes back on
  ``MAX_INFRA_ATTEMPTS`` separate calls is finally scored as a failed run.
- The Claude Code version is pinned per edition (runs/<edition>/edition.json): a run with
  another version is refused, since baseline and repo runs must come from the same client.
- A kept run is valid only for the brief, the arm's files and the executor settings it ran with
  (a fingerprint in its summary). Runs that no longer match are moved to ``stale/`` and rerun.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from . import arms, artifacts, suites, traces
from .data import BASELINE, ROOT, Contestant, Task, outputs_root, runs_root
from .env import child_env, isolated_config

MAX_INFRA_ATTEMPTS = 3
EXECUTOR_KEYS = ("model", "max_turns", "timeout_seconds", "allowed_tools", "env", "environment_plugins")
CONFIG_DIR = ROOT / ".cache" / "claude-config"  # the executor's own Claude configuration (git-ignored)


# Settings added after edition 2026-12's main runs: part of the fingerprint only when set, so the
# runs made without them keep their fingerprint.
EXECUTOR_KEYS_IF_SET = ("allow_tools",)


def executor_fingerprint(executor: dict) -> str:
    """The executor settings a run depends on (not concurrency or cost ceilings)."""
    fields = {k: executor.get(k) for k in EXECUTOR_KEYS}
    fields.update({k: executor[k] for k in EXECUTOR_KEYS_IF_SET if executor.get(k)})
    blob = json.dumps(fields, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()


def run_key(task: Task, arm_fp: str, exec_fp: str) -> dict:
    return {"task_hash": suites.task_hash(task), "arm_fingerprint": arm_fp, "executor_fingerprint": exec_fp}


def run_dir(edition: str, arm: str, task: Task, root: Path = ROOT) -> Path:
    return root / runs_root(task.held_out) / edition / arm / task.id


def out_dir(edition: str, arm: str, task: Task, root: Path = ROOT) -> Path:
    return root / outputs_root(task.held_out) / edition / arm / task.id


def _metas(d: Path) -> list[tuple[Path, dict]]:
    return [(f, json.loads(f.read_text())) for f in sorted(d.glob("*.json"), key=lambda p: int(p.stem))]


def done_runs(edition: str, arm: str, task: Task, *, key: dict | None = None, root: Path = ROOT) -> list[Path]:
    """Kept runs (ok or failed) of this arm and task that match ``key`` (or the brief alone)."""
    d = run_dir(edition, arm, task, root)
    if not d.is_dir():
        return []
    key = key or {"task_hash": suites.task_hash(task)}
    return [f for f, m in _metas(d) if all(m.get(k) == v for k, v in key.items())]


def set_aside_stale(edition: str, arm: str, task: Task, key: dict, root: Path = ROOT) -> int:
    """Move kept runs that no longer match ``key`` to stale/<time>/, with their answers."""
    d = run_dir(edition, arm, task, root)
    if not d.is_dir():
        return 0
    stale = [(f, m) for f, m in _metas(d) if any(m.get(k) != v for k, v in key.items())]
    if not stale:
        return 0
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = d / "stale" / stamp
    dest.mkdir(parents=True)
    out_d = out_dir(edition, arm, task, root)
    for f, _m in stale:
        for p in (f, f.with_suffix(".jsonl"), out_d / f"{f.stem}.md", out_d / f"{f.stem}.files"):
            if p.exists():
                name = p.name if p.parent == d else f"{f.stem}.answer{''.join(p.suffixes) or '.md'}"
                shutil.move(str(p), str(dest / name))
    print(
        f"  {arm}/{task.id}: {len(stale)} run(s) no longer match the brief, arm or settings: moved to {dest}",
        file=sys.stderr,
    )
    return len(stale)


def unknown_failure_calls(edition: str, arm: str, task: Task, key: dict, root: Path = ROOT) -> int:
    """Separate calls on which this arm and task hit an unexplained error (one call counts once)."""
    path = run_dir(edition, arm, task, root) / "attempts.jsonl"
    if not path.is_file():
        return 0
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    return len(
        {r.get("call") for r in rows if r.get("kind") == "unknown" and all(r.get(k) == v for k, v in key.items())}
    )


def pin_version(edition: str, version: str | None, root: Path = ROOT) -> None:
    """Record the edition's Claude Code version on its first run; refuse any other one later."""
    if not version:
        return
    path = root / "runs" / edition / "edition.json"
    if path.is_file():
        pinned = json.loads(path.read_text()).get("claude_version")
        if pinned and pinned != version:
            raise SystemExit(
                f"Claude Code is {version} but edition {edition} ran on {pinned}. Baseline and repo runs must use"
                " the same client: `make claude-pinned` installs it into .cache/ (the harness then uses it), or start a"
                " new edition."
            )
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"claude_version": version}, indent=2) + "\n")


def reuse_runs(
    source: str, edition: str, task: Task, key: dict, runs: int, *, claude_version: str | None, root: Path = ROOT
) -> int:
    """Copy up to the missing number of baseline runs from ``source`` that match ``key`` and the
    Claude Code version; returns how many were copied. A source run is never copied twice, so a
    topped-up edition never counts the same answer twice."""
    if source == edition:
        raise SystemExit(f"--baseline-from {source}: an edition cannot reuse its own runs")
    have = len(done_runs(edition, BASELINE, task, key=key, root=root))
    src = run_dir(source, BASELINE, task, root)
    if have >= runs or not src.is_dir():
        return 0
    dst, out_src = run_dir(edition, BASELINE, task, root), out_dir(source, BASELINE, task, root)
    out_dst = out_dir(edition, BASELINE, task, root)
    already = {m.get("reused_from") for _f, m in _metas(dst)} if dst.is_dir() else set()
    copied = 0
    for f, meta in _metas(src):
        if have + copied >= runs:
            break
        if f"{source}/{f.stem}" in already:
            continue
        if any(meta.get(k) != v for k, v in key.items()):
            continue
        if claude_version and meta.get("claude_version") != claude_version:
            continue
        dst.mkdir(parents=True, exist_ok=True)
        out_dst.mkdir(parents=True, exist_ok=True)
        n = 1 + max([int(p.stem) for p in dst.glob("*.json")] + [0])
        copy = {**meta, "run": n, "reused_from": f"{source}/{f.stem}"}
        (dst / f"{n}.json").write_text(json.dumps(copy, indent=2) + "\n")
        if f.with_suffix(".jsonl").is_file():
            shutil.copy(f.with_suffix(".jsonl"), dst / f"{n}.jsonl")
        answer = out_src / f"{f.stem}.md"
        (out_dst / f"{n}.md").write_text(
            answer.read_text(encoding="utf-8") if answer.is_file() else "", encoding="utf-8"
        )
        copied += 1
    return copied


def log_attempt(d: Path, row: dict) -> None:
    with open(d / "attempts.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")


def command(host: Path, case: str, runs: int, raw: Path, executor: dict) -> list[str]:
    cmd = [
        "claude",
        "plugin",
        "eval",
        str(host),
        "--ablation",
        "none",
        "--case",
        case,
        "--runs",
        str(runs),
        "--keep-temp",
        "--trust-plugin",
        "--no-publish",
        "--threshold",
        "0",
        "--json",
        str(raw),
        "-j",
        str(executor.get("concurrency", 1)),
        "--max-cost-usd",
        str(executor.get("max_cost_usd_per_call", 25)),
    ]
    if executor.get("model"):
        cmd += ["--model", executor["model"]]
    if executor.get("allow_tools"):  # Bash, Write, Edit: granted per call, never in a case's frontmatter
        cmd += ["--allow-tools", *executor["allow_tools"]]
    return cmd


def _remove_temp(trace_path: str | None) -> None:
    """Delete a kept run folder (/tmp/claude-eval-*), after its trace was copied."""
    if not trace_path:
        return
    tmp = Path(trace_path).parent.parent
    if tmp.name.startswith("claude-eval-") and tmp.parent == Path("/tmp"):
        subprocess.run(["chmod", "-R", "u+rwX", str(tmp)], capture_output=True, check=False)
        shutil.rmtree(tmp, ignore_errors=True)


def keep_runs(
    raw: dict,
    edition: str,
    arm: str,
    task: Task,
    *,
    key: dict,
    model: str | None,
    expected_plugins: list[str],
    root: Path = ROOT,
    asked: int | None = None,
    timeout_seconds: float | None = None,
    environment_plugins: list[str] | tuple[str, ...] = (),
) -> dict:
    """Keep each run of a `claude plugin eval` result as ok or failed; log the others for a rerun.

    A run is never kept when its session did not load exactly the arm's plugins (a plugin the
    arm did not install, from the machine or the Claude Code build, would make "Claude alone"
    not alone), or when it ran on another Claude Code version than the edition's. When the
    eval returns fewer runs than ``asked`` (a partial result), the shortfall counts as
    infrastructure failures, logged, and is rerun.
    """
    d = run_dir(edition, arm, task, root)
    out_d = out_dir(edition, arm, task, root)
    d.mkdir(parents=True, exist_ok=True)
    out_d.mkdir(parents=True, exist_ok=True)
    counts = {"kept": 0, "failed": 0, "infra": 0, "limit": 0}
    call_id = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    (d / "raw").mkdir(exist_ok=True)  # the eval's own result, kept next to the traces (PRD §5.3)
    (d / "raw" / f"{call_id}.json").write_text(json.dumps(raw, indent=2) + "\n")
    prior_unknown = unknown_failure_calls(edition, arm, task, key, root)
    pinned = _pinned_version(edition, root)
    cases = [c for c in raw.get("cases", []) if c.get("name") == task.slug]
    seen = 0
    for case in cases:
        for rs in (case.get("arms") or {}).values():
            for r in rs:
                seen += 1
                parsed = traces.parse(r.get("tracePath") or "")
                error = r.get("error") or parsed["error"]
                missing = [p for p in expected_plugins if p not in parsed["init_plugins"]]
                allowed = {*expected_plugins, arms.HOST_NAME, *environment_plugins}
                extra = [p for p in parsed["init_plugins"] if p not in allowed]
                if not error and missing:
                    error = f"plugins not loaded: {', '.join(missing)}"
                if not error and extra:
                    error = f"unexpected plugins loaded: {', '.join(extra)} (not installed by this arm)"
                if not error and pinned and raw.get("claudeVersion") and raw["claudeVersion"] != pinned:
                    error = f"Claude Code version changed: {raw['claudeVersion']} vs edition {pinned}"
                kind = traces.classify(error, parsed, timeout_seconds=timeout_seconds)
                if kind == "unknown" and prior_unknown + 1 >= MAX_INFRA_ATTEMPTS:
                    kind = "task"  # the same unexplained failure on several calls: the arm's own result
                if kind in ("infra", "limit", "unknown"):
                    counts["limit" if kind == "limit" else "infra"] += 1
                    kept_trace = None
                    if r.get("tracePath") and Path(r["tracePath"]).is_file():
                        (d / "attempts").mkdir(exist_ok=True)
                        kept_trace = f"attempts/{call_id}-{counts['infra'] + counts['limit']}.jsonl"
                        shutil.copy(r["tracePath"], d / kept_trace)
                    log_attempt(d, {
                        **key, "call": call_id, "kind": kind, "error": str(error)[:500],
                        "started_at": r.get("startedAt"), "cost_usd": r.get("costUsd") or parsed.get("cost_usd"),
                        "duration_s": r.get("durationSeconds"), "output_tokens": parsed.get("output_tokens"),
                        "trace": kept_trace,
                    })  # fmt: skip
                    print(f"  ✗ {arm}/{task.id} ({kind}, rerun later): {str(error)[:200]}", file=sys.stderr)
                    _remove_temp(r.get("tracePath"))
                    continue
                n = 1 + max([int(p.stem) for p in d.glob("*.json")] + [0])
                if r.get("tracePath") and Path(r["tracePath"]).is_file():
                    shutil.copy(r["tracePath"], d / f"{n}.jsonl")
                failed = kind == "task"
                (out_d / f"{n}.md").write_text("" if failed else parsed["answer"], encoding="utf-8")
                if (out_d / f"{n}.files").exists():  # never let a run inherit another's files
                    shutil.rmtree(out_d / f"{n}.files")
                workdir = artifacts.run_folder(parsed.get("cwd"), r.get("tracePath"))
                if not failed and workdir and {"Write", "Edit", "Bash"} & set(parsed.get("tools_offered") or []):
                    # a tools-enabled run: the files it left in its working folder are part of its answer
                    artifacts.collect(workdir, out_d / f"{n}.files")
                meta = {
                    "arm": arm,
                    "task": task.id,
                    "run": n,
                    **key,
                    "status": "failed" if failed else "ok",
                    "model": model,
                    "claude_version": raw.get("claudeVersion"),
                    "started_at": r.get("startedAt"),
                    "eval_cost_usd": r.get("costUsd"),
                    "eval_duration_s": r.get("durationSeconds"),
                    **{k: v for k, v in parsed.items() if k not in ("answer", "error")},
                    "error": str(error)[:500] if failed else None,
                }
                (d / f"{n}.json").write_text(json.dumps(meta, indent=2) + "\n")
                counts["failed" if failed else "kept"] += 1
                if failed:
                    print(f"  ✗ {arm}/{task.id} run {n}: {str(error)[:200]} (scored as a loss)", file=sys.stderr)
                _remove_temp(r.get("tracePath"))
    shortfall = (asked or 0) - seen
    if shortfall > 0:  # a partial result (cost ceiling, auth failure, interruption): rerun the rest
        reason = raw.get("partialReason") or "fewer runs than asked"
        counts["limit" if reason == "auth_failed" else "infra"] += shortfall
        log_attempt(d, {**key, "call": call_id, "kind": "infra", "error": f"partial result: {reason}"[:500],
                        "missing_runs": shortfall, "cost_usd": None})  # fmt: skip
        print(f"  ✗ {arm}/{task.id}: {shortfall} run(s) missing ({reason}), rerun later", file=sys.stderr)
    return counts


def sandbox_ready() -> bool:
    """Whether Claude Code's sandbox can confine a granted Bash on this machine. On Linux it needs
    bubblewrap and socat, and unprivileged user namespaces (blocked on some hosts and containers):
    a trial bubblewrap call must succeed. Without it `claude plugin eval` refuses every run that
    grants Bash, so the harness refuses first, with a clear message."""
    if sys.platform != "linux":
        return sys.platform == "darwin"  # macOS has its own sandbox; Windows has none
    if not (shutil.which("bwrap") and shutil.which("socat")):
        return False
    try:
        trial = subprocess.run(
            ["bwrap", "--ro-bind", "/", "/", "--dev", "/dev", "--unshare-all", "true"],
            capture_output=True,
            timeout=20,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return trial.returncode == 0


def builtin_ids(executor: dict) -> list[str]:
    """The settings ids of the environment's builtin plugins, switched off wherever a `claude`
    process reads our configuration folder (the Claude judge, proxy-check)."""
    return [f"{p}@builtin" for p in executor.get("environment_plugins") or []]


def _pinned_version(edition: str, root: Path) -> str | None:
    path = root / "runs" / edition / "edition.json"
    return json.loads(path.read_text()).get("claude_version") if path.is_file() else None


def pinned_client(edition: str, root: Path = ROOT) -> Path | None:
    """The edition's own Claude Code client, installed by `make claude-pinned` into
    .cache/claude-<version>/, if it is there: an edition keeps its client when the machine's updates."""
    version = _pinned_version(edition, root)
    folder = root / ".cache" / f"claude-{version}" / "node_modules" / ".bin" if version else None
    return folder if folder is not None and (folder / "claude").exists() else None


def use_pinned_client(edition: str, root: Path = ROOT, environ: dict | None = None) -> Path | None:
    """Put the edition's own client first on PATH (this process and every child) when installed."""
    environ = os.environ if environ is None else environ
    folder = pinned_client(edition, root)
    if folder is not None and str(folder) not in environ.get("PATH", "").split(os.pathsep):
        environ["PATH"] = str(folder) + os.pathsep + environ.get("PATH", "")
    return folder


def run_arm(
    contestant: Contestant | None,
    tasks: list[Task],
    edition: str,
    executor: dict,
    runs: int,
    *,
    cache: Path,
    build: Path,
    root: Path = ROOT,
    call=subprocess.run,
    claude_version: str | None = None,
    reuse_from: str | None = None,
    skills_only: bool = False,
    forced: bool = False,
) -> dict:
    """All tasks for one arm. Returns per-task counts; stops early on a usage limit.

    ``reuse_from``: for the baseline, copy the runs of another edition that match this one's
    brief, settings and Claude Code version instead of running them again (PRD §5.2).
    ``skills_only``: run the repo's skills-only variant (diagnostic arm).
    ``forced``: run the repo with its mapped skills forced, on the tasks it maps a skill to
    (diagnostic arm); each run records the forced skills, which are part of its key.
    """
    pin_version(edition, claude_version, root)
    repo_dir = arms.fetch(contestant, cache) if contestant else None
    if contestant and skills_only:
        contestant = arms.skills_only_variant(contestant, repo_dir)
    if contestant and forced:
        contestant = arms.forced_variant(contestant)
    arm = contestant.id if contestant else BASELINE
    # A control arm is built under a neutral folder name: a loaded skill's path shows its folder,
    # and "placebo" or "repeat" there would tell the agent what it is part of.
    folder = arms.neutral_folder(arm) if contestant is not None and contestant.raw.get("kind") else arm
    info = arms.build_arm(contestant, repo_dir, build / edition / folder)
    host = Path(info["host"])
    arm_fp, exec_fp = arms.fingerprint(info), executor_fingerprint(executor)
    info["fingerprint"] = arm_fp
    (root / "runs" / edition / arm).mkdir(parents=True, exist_ok=True)
    (root / "runs" / edition / arm / "arm.json").write_text(json.dumps(info, indent=2) + "\n")
    # The init event of a repo arm lists the repo's plugins (the host is not listed there);
    # the baseline lists the host alone.
    expected = info["plugin_names"] if contestant and contestant.mode != "baseline" else [arms.HOST_NAME]
    report = {}
    for task in tasks:
        key = run_key(task, arm_fp, exec_fp)
        sent = task  # what the executor reads
        if forced:
            names = (contestant.coverage or {}).get(task.id) or []
            if not names:  # runs forced under an earlier map are set aside: none matches an empty list
                set_aside_stale(edition, arm, task, {**key, "forced_skills": []}, root)
                report[task.id] = {"kept": 0, "skipped": "no mapped skill"}
                continue
            skills = arms.resolve_skills(info, names)
            sent = suites.forced_task(task, skills)
            key = {**key, "forced_skills": skills}
        set_aside_stale(edition, arm, task, key, root)
        if reuse_from and contestant is None:
            reused = reuse_runs(reuse_from, edition, task, key, runs, claude_version=claude_version, root=root)
            if reused:
                print(f"  baseline/{task.id}: reused {reused} run(s) from edition {reuse_from}", file=sys.stderr)
        missing = runs - len(done_runs(edition, arm, task, key=key, root=root))
        if missing <= 0:
            report[task.id] = {"kept": 0, "skipped": True}
            continue
        suites.write_case(host, sent, info["plugins"], executor, missing)
        raw_path = build / edition / f"{arm}.{task.id}.raw.json"
        cmd = command(host, task.slug, missing, raw_path, executor)
        raw_path.unlink(missing_ok=True)  # never re-read a previous call's result
        print(f"$ {' '.join(cmd)}", file=sys.stderr, flush=True)
        config_dir = isolated_config(root / CONFIG_DIR.relative_to(ROOT), builtin_ids(executor))
        call(cmd, cwd=root, env=child_env(executor.get("env"), config_dir=config_dir))
        if not raw_path.is_file():
            report[task.id] = {"kept": 0, "infra": missing, "error": "claude plugin eval wrote no result"}
            d = run_dir(edition, arm, task, root)
            d.mkdir(parents=True, exist_ok=True)
            log_attempt(d, {**key, "call": datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"),
                            "kind": "infra", "error": "claude plugin eval wrote no result", "missing_runs": missing,
                            "cost_usd": None})  # fmt: skip
            continue
        counts = keep_runs(
            json.loads(raw_path.read_text()),
            edition,
            arm,
            task,
            key=key,
            model=executor.get("model"),
            expected_plugins=expected,
            root=root,
            asked=missing,
            timeout_seconds=executor.get("timeout_seconds"),
            environment_plugins=executor.get("environment_plugins") or (),
        )
        report[task.id] = counts
        if counts.get("limit"):
            print(
                f"Usage limit reached during {arm}/{task.id}. Run the same command again later:"
                " finished runs are kept and it resumes.",
                file=sys.stderr,
            )
            report["stopped"] = "usage limit"
            break
    return report

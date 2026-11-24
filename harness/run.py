"""Run arms × tasks × runs through `claude plugin eval`, one arm at a time, and keep everything.

For each (arm, task) still short of runs, one call:
``claude plugin eval <host> --ablation none --case <task> --runs <missing> --keep-temp ...``.
Each run's trace is copied to ``runs/<edition>/<arm>/<task>/<n>.jsonl`` with a ``<n>.json``
summary, and its final answer to ``outputs/<edition>/<arm>/<task>/<n>.md``. A run that failed
or hit a usage limit is not kept: the next call reruns it. The baseline is one more arm,
run once and compared with every repo. Re-running the command resumes where it stopped.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

from . import arms, suites, traces
from .data import BASELINE, ROOT, Contestant, Task


def run_dir(edition: str, arm: str, task: Task, root: Path = ROOT) -> Path:
    return root / "runs" / edition / arm / task.id


def done_runs(edition: str, arm: str, task: Task, root: Path = ROOT) -> list[Path]:
    """Kept runs of this arm and task whose brief is still the current one."""
    d = run_dir(edition, arm, task, root)
    if not d.is_dir():
        return []
    th = suites.task_hash(task)
    out = []
    for f in sorted(d.glob("*.json")):
        meta = json.loads(f.read_text())
        if meta.get("task_hash") == th and not meta.get("error"):
            out.append(f)
    return out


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
    return cmd


def _remove_temp(trace_path: str | None) -> None:
    """Delete a kept run folder (/tmp/claude-eval-*), after its trace was copied."""
    if not trace_path:
        return
    tmp = Path(trace_path).parent.parent
    if tmp.name.startswith("claude-eval-") and tmp.parent == Path("/tmp"):
        subprocess.run(["chmod", "-R", "u+rwX", str(tmp)], capture_output=True, check=False)
        shutil.rmtree(tmp, ignore_errors=True)


def keep_runs(raw: dict, edition: str, arm: str, task: Task, *, model: str | None, root: Path = ROOT) -> dict:
    """Copy each run of a `claude plugin eval` result; returns counts of kept, failed and limit-hit runs."""
    d = run_dir(edition, arm, task, root)
    out_d = root / "outputs" / edition / arm / task.id
    d.mkdir(parents=True, exist_ok=True)
    out_d.mkdir(parents=True, exist_ok=True)
    counts = {"kept": 0, "failed": 0, "limit": 0}
    cases = [c for c in raw.get("cases", []) if c.get("name") == task.slug]
    for case in cases:
        for rs in (case.get("arms") or {}).values():
            for r in rs:
                parsed = traces.parse(r.get("tracePath") or "")
                error = r.get("error") or parsed["error"]
                if error:
                    text = str(error).lower()
                    counts[
                        "limit" if parsed["limit_hit"] or any(m in text for m in traces.LIMIT_MARKERS) else "failed"
                    ] += 1
                    print(f"  ✗ {arm}/{task.id}: {str(error)[:200]}", file=sys.stderr)
                    _remove_temp(r.get("tracePath"))
                    continue
                n = 1 + max([int(p.stem) for p in d.glob("*.json")] + [0])
                shutil.copy(r["tracePath"], d / f"{n}.jsonl")
                (out_d / f"{n}.md").write_text(parsed["answer"], encoding="utf-8")
                meta = {
                    "arm": arm,
                    "task": task.id,
                    "run": n,
                    "task_hash": suites.task_hash(task),
                    "model": model,
                    "claude_version": raw.get("claudeVersion"),
                    "started_at": r.get("startedAt"),
                    "eval_cost_usd": r.get("costUsd"),
                    "eval_duration_s": r.get("durationSeconds"),
                    "error": None,
                    **{k: v for k, v in parsed.items() if k != "answer"},
                }
                (d / f"{n}.json").write_text(json.dumps(meta, indent=2) + "\n")
                counts["kept"] += 1
                _remove_temp(r.get("tracePath"))
    return counts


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
) -> dict:
    """All tasks for one arm. Returns per-task counts; stops early on a usage limit."""
    arm = contestant.id if contestant else BASELINE
    repo_dir = arms.fetch(contestant, cache) if contestant else None
    info = arms.build_arm(contestant, repo_dir, build / edition / arm)
    host = Path(info["host"])
    (root / "runs" / edition / arm).mkdir(parents=True, exist_ok=True)
    (root / "runs" / edition / arm / "arm.json").write_text(json.dumps(info, indent=2) + "\n")
    report = {}
    for task in tasks:
        missing = runs - len(done_runs(edition, arm, task, root))
        if missing <= 0:
            report[task.id] = {"kept": 0, "skipped": True}
            continue
        suites.write_case(host, task, info["plugins"], executor, missing)
        raw_path = build / edition / f"{arm}.{task.id}.raw.json"
        cmd = command(host, task.slug, missing, raw_path, executor)
        print(f"$ {' '.join(cmd)}", file=sys.stderr, flush=True)
        call(cmd, cwd=root)
        if not raw_path.is_file():
            report[task.id] = {"kept": 0, "failed": missing, "error": "no result file"}
            continue
        counts = keep_runs(json.loads(raw_path.read_text()), edition, arm, task, model=executor.get("model"), root=root)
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

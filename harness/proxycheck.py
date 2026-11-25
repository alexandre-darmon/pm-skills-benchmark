"""Does the proxy plugin change triggering? (PRD §4: validated at the pilot.)

A repo that ships bare skills is benchmarked through a generated proxy plugin. This check runs
the same brief the way a user would install those skills, copied into a project's
``.claude/skills/``, with plain ``claude -p``, and reads the same trace fields as the benchmark.
Comparing its trigger rate with the proxy arm's (from an edition's runs) tells whether the
packaging, and the ``plugin:skill`` name prefix it adds, changes what fires.

Isolation is weaker than ``claude plugin eval``'s: the run uses project settings only, but
user-level skills could still load. Every skill the init event lists beyond Claude Code's own
and the repo's is reported, so a leak shows instead of skewing the comparison.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from . import arms, traces
from .data import Contestant, Task
from .env import child_env, isolated_config
from .run import CONFIG_DIR


def bare_command(executor: dict) -> list[str]:
    cmd = [
        "claude", "-p", "--output-format", "stream-json", "--verbose",
        "--setting-sources", "project", "--strict-mcp-config",
        "--max-turns", str(executor.get("max_turns", 15)),
        "--allowedTools", ",".join(executor.get("allowed_tools") or ["Read", "Glob", "Grep", "Skill"]),
    ]  # fmt: skip
    if executor.get("model"):
        cmd += ["--model", executor["model"]]
    return cmd


def run_bare(c: Contestant, repo_dir: Path, task: Task, executor: dict, *, runs: int, out: Path, call=subprocess.run):
    """``runs`` plain runs with the repo's skills in .claude/skills/; returns parsed traces."""
    if c.mode != "skills":
        raise SystemExit(f"{c.id} ships plugins, not bare skills: there is no proxy to check")
    out.mkdir(parents=True, exist_ok=True)
    parsed = []
    env = child_env(executor.get("env"), config_dir=isolated_config(CONFIG_DIR, executor.get("disabled_plugins") or []))
    for i in range(1, runs + 1):
        with tempfile.TemporaryDirectory() as cwd:
            skills = Path(cwd) / ".claude" / "skills"
            names = [Path(rel).name or c.id for rel in c.skills]
            for rel, name in zip(c.skills, names, strict=True):
                shutil.copytree(repo_dir / rel, skills / name, ignore=arms.IGNORE)
            try:
                done = call(
                    bare_command(executor),
                    input=task.prompt,
                    capture_output=True,
                    text=True,
                    cwd=cwd,
                    env=env,
                    timeout=executor.get("timeout_seconds", 600),
                    check=False,
                )
                stdout, timed_out = done.stdout or "", False
            except subprocess.TimeoutExpired as e:  # keep the runs already paid for; this one is a failure
                partial = e.stdout or ""
                stdout, timed_out = (partial.decode(errors="replace") if isinstance(partial, bytes) else partial), True
        trace = out / f"bare-{i}.jsonl"
        trace.write_text(stdout, encoding="utf-8")
        p = traces.parse(trace)
        if timed_out:
            p["error"] = "timed out"
        parsed.append(p)
    return parsed


def compare(bare: list[dict], proxy_metas: list[dict], skill_names: list[str], builtin: set[str]) -> dict:
    """Trigger rates of both installs, and any skill that should not have been there."""

    def fired(p):
        own = [s for s in p["skills"] if s.split(":")[-1] in skill_names]
        return bool(own or p["skill_reads"])

    extra = sorted(
        {s for p in bare for s in p["init_skills"] if s not in builtin and s.split(":")[-1] not in skill_names}
    )
    b = [fired(p) for p in bare if not p["error"]]
    x = [fired(m) for m in proxy_metas]
    return {
        "bare_runs": len(b),
        "bare_trigger_rate": sum(b) / len(b) if b else None,
        "proxy_runs": len(x),
        "proxy_trigger_rate": sum(x) / len(x) if x else None,
        "bare_errors": [p["error"] for p in bare if p["error"]],
        "unexpected_skills_in_bare_run": extra,
    }


def report_path(root: Path, edition: str, arm: str, task: Task) -> Path:
    return root / "results" / edition / "proxy-check" / f"{arm}-{task.id}.json"


def write_report(path: Path, result: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n")

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FIXTURE_TASKS = (
    Path(__file__).resolve().parent / "fixtures" / "tasks"
)  # stable tasks: tests never depend on the protocol's
sys.path.insert(0, str(ROOT))


def trace_lines(
    *,
    answer="Here is the PRD.",
    skills=(),
    reads=(),
    agents=(),
    init_skills=(),
    init_agents=(),
    init_plugins=("bench-host",),
    is_error=False,
    subtype="success",
    usage=None,
    cost=0.05,
    duration_ms=12000,
    turns=2,
    api_error_status=None,
):
    """A minimal stream-json trace as claude -p writes it."""
    events = [
        {
            "type": "system",
            "subtype": "init",
            "skills": list(init_skills),
            "agents": list(init_agents),
            "plugins": [{"name": p, "path": "/x"} for p in init_plugins],
        }
    ]
    content = [{"type": "tool_use", "name": "Skill", "input": {"skill": s}} for s in skills]
    content += [{"type": "tool_use", "name": "Read", "input": {"file_path": p}} for p in reads]
    content += [{"type": "tool_use", "name": "Task", "input": {"subagent_type": a}} for a in agents]
    if content:
        events.append({"type": "assistant", "message": {"content": content}})
    events.append(
        {
            "type": "result",
            "subtype": subtype,
            "is_error": is_error,
            "result": answer,
            "usage": usage
            or {
                "input_tokens": 10,
                "output_tokens": 500,
                "cache_read_input_tokens": 1000,
                "cache_creation_input_tokens": 200,
            },
            "total_cost_usd": cost,
            "duration_ms": duration_ms,
            "num_turns": turns,
            "api_error_status": api_error_status,
        }
    )
    return "\n".join(json.dumps(e) for e in events) + "\n"


@pytest.fixture
def write_trace(tmp_path):
    counter = {"n": 0}

    def _write(**kw):
        counter["n"] += 1
        d = tmp_path / f"claude-eval-{counter['n']}" / "out"
        d.mkdir(parents=True)
        p = d / "trace.jsonl"
        p.write_text(trace_lines(**kw))
        return p

    return _write


@pytest.fixture
def git_repo(tmp_path):
    """A local git repo with one plugin and two bare skills; returns (path, commit)."""
    repo = tmp_path / "upstream"
    (repo / "plug" / ".claude-plugin").mkdir(parents=True)
    (repo / "plug" / ".claude-plugin" / "plugin.json").write_text('{"name": "plug"}\n')
    (repo / "plug" / "skills" / "write-prd").mkdir(parents=True)
    (repo / "plug" / "skills" / "write-prd" / "SKILL.md").write_text(
        "---\nname: write-prd\ndescription: d\n---\nbody\n"
    )
    (repo / "plug" / "evals" / "c1").mkdir(parents=True)
    (repo / "plug" / "evals" / "c1" / "prompt.md").write_text("x\n")
    for name in ("roadmap", "okrs"):
        (repo / "skills" / name).mkdir(parents=True)
        (repo / "skills" / name / "SKILL.md").write_text(f"---\nname: {name}\ndescription: d\n---\nbody\n")
    run = lambda *a: subprocess.run(["git", *a], cwd=repo, check=True, capture_output=True, text=True)  # noqa: E731
    run("init", "-q")
    run("-c", "user.email=t@t", "-c", "user.name=t", "add", ".")
    run("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "init")
    run("config", "uploadpack.allowReachableSHA1InWant", "true")
    commit = run("rev-parse", "HEAD").stdout.strip()
    return repo, commit

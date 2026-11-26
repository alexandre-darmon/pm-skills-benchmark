"""Write a `claude plugin eval` suite for one arm: one case per task.

Each task's brief becomes the case's ``prompt.md`` unchanged, with a generated frontmatter
(runs, limits, tools, the arm's plugins). The only grader is a free ``tool_used`` check that
records whether a skill fired; quality is judged later, blind, outside the harness.
"""

from __future__ import annotations

import dataclasses
import hashlib
from pathlib import Path

import yaml

from .data import Task

INVOKED_GRADER = """---
type: tool_used
tool: Skill
---

A skill was invoked (any skill: the harness keeps only the arm's own when it reads the trace).
"""


def forcing_line(skills: list[str]) -> str:
    """The one sentence put before the brief in a skills-forced arm."""
    names = " and ".join(f"`{s}`" for s in skills)
    noun, them = ("skill", "it") if len(skills) == 1 else ("skills", "them")
    return f"Before you answer, use the Skill tool to load the {names} {noun}, and follow {them} for this request."


def forced_task(task: Task, skills: list[str]) -> Task:
    """The task as the executor of a skills-forced arm sees it; the judge still reads ``task``."""
    return dataclasses.replace(task, prompt=forcing_line(skills) + "\n\n" + task.prompt)


def task_hash(task: Task) -> str:
    """What the executor sees of a task: a changed brief invalidates cached runs."""
    return hashlib.sha256(task.prompt.encode()).hexdigest()


def write_case(host: Path, task: Task, plugins: list[str], executor: dict, runs: int) -> Path:
    case = host / "evals" / task.slug
    (case / "graders").mkdir(parents=True, exist_ok=True)
    meta = {
        "runs": runs,
        "max_turns": executor.get("max_turns", 15),
        "timeout_seconds": executor.get("timeout_seconds", 600),
        "allowed_tools": list(executor.get("allowed_tools") or ["Read", "Glob", "Grep", "Skill"]),
    }
    if plugins:
        meta["plugins"] = plugins
    front = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True).strip()
    (case / "prompt.md").write_text(f"---\n{front}\n---\n\n{task.prompt}", encoding="utf-8")
    (case / "graders" / "invoked.md").write_text(INVOKED_GRADER, encoding="utf-8")
    return case

"""Read one run's stream-json trace: the final answer, what was loaded and invoked, usage.

A trace is the event stream of one `claude -p` session, as `claude plugin eval --keep-temp`
leaves it. Pure parsing, no model call.
"""

from __future__ import annotations

import json
from pathlib import Path

# Rate/usage limits end a run early. Such a run is rerun, never scored (PRD §5.2).
LIMIT_MARKERS = ("usage limit", "rate limit", "rate_limit", "429", "overloaded", "quota")


def _events(path: Path):
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line.startswith("{"):
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(event, dict):
            yield event


def _tool_uses(event):
    message = event.get("message") if event.get("type") == "assistant" else None
    content = (message or {}).get("content")
    for block in content if isinstance(content, list) else []:
        if isinstance(block, dict) and block.get("type") == "tool_use":
            yield block.get("name"), block.get("input") or {}


def parse(path: Path | str) -> dict:
    """Everything the benchmark reads from one trace.

    ``skills`` lists Skill tool calls in order, as called (``plugin:skill`` or ``skill``); ``skill_reads`` lists
    SKILL.md files read directly; ``agents`` the sub-agents started. ``invoked`` is true when any
    of the three happened. Usage and duration come from the final ``result`` event.
    """
    path = Path(path)
    out = {
        "answer": "",
        "init_plugins": [],
        "init_skills": [],
        "init_agents": [],
        "skills": [],
        "skill_reads": [],
        "agents": [],
        "input_tokens": None,
        "output_tokens": None,
        "cache_read_tokens": None,
        "cache_creation_tokens": None,
        "cost_usd": None,
        "duration_ms": None,
        "num_turns": None,
        "is_error": None,
        "error": None,
        "limit_hit": False,
    }
    if not path.is_file():
        out["error"] = "trace missing"
        return out
    result = None
    for event in _events(path):
        kind = event.get("type")
        if kind == "system" and event.get("subtype") == "init":
            out["init_plugins"] = [p.get("name") if isinstance(p, dict) else str(p) for p in event.get("plugins") or []]
            out["init_skills"] = [str(s) for s in event.get("skills") or []]
            out["init_agents"] = [str(a) for a in event.get("agents") or []]
        for name, args in _tool_uses(event):
            if name == "Skill":
                out["skills"].append(str(args.get("skill", "")))  # as called: "plugin:skill" or "skill"
            elif name == "Read" and str(args.get("file_path", "")).endswith("SKILL.md"):
                out["skill_reads"].append(str(args["file_path"]))
            elif name in ("Task", "Agent"):
                out["agents"].append(str(args.get("subagent_type") or args.get("description") or ""))
        if kind == "result":
            result = event
    if result is not None:
        usage = result.get("usage") or {}
        out.update(
            answer=result.get("result") or "",
            input_tokens=usage.get("input_tokens"),
            output_tokens=usage.get("output_tokens"),
            cache_read_tokens=usage.get("cache_read_input_tokens"),
            cache_creation_tokens=usage.get("cache_creation_input_tokens"),
            cost_usd=result.get("total_cost_usd"),
            duration_ms=result.get("duration_ms"),
            num_turns=result.get("num_turns"),
            is_error=bool(result.get("is_error")),
        )
        if out["is_error"]:
            out["error"] = str(result.get("subtype") or "error")
    else:
        out["error"] = "no result event"
    text = " ".join(str(x) for x in (out["error"], out["answer"][:300] if out["is_error"] else "")).lower()
    out["limit_hit"] = bool(out["error"]) and any(m in text for m in LIMIT_MARKERS)
    return out


def own(parsed: dict, builtin_skills: set[str], builtin_agents: set[str]) -> dict:
    """The skills and sub-agents that belong to the arm, not to Claude Code itself.

    Claude Code ships skills and agents of its own (``general-purpose``, ``Explore``, ...) in
    every arm, baseline included: ``builtin_*`` are the names the baseline's init event lists.
    """
    # A prefixed call ("pm-ai-shipping:code-review") names a plugin's skill even when Claude Code
    # has a built-in skill of the same short name ("code-review"); built-ins are never prefixed.
    skills = [s for s in parsed["skills"] if ":" in s or s not in builtin_skills]
    agents = [a for a in parsed["agents"] if a not in builtin_agents]
    return {"skills": skills, "skill_reads": parsed["skill_reads"], "agents": agents}


def invoked(parsed: dict, builtin_skills: set[str] = frozenset(), builtin_agents: set[str] = frozenset()) -> bool:
    mine = own(parsed, builtin_skills, builtin_agents)
    return bool(mine["skills"] or mine["skill_reads"] or mine["agents"])


def total_input_tokens(parsed: dict) -> int | None:
    """Input tokens including cache reads and writes: what the context actually held."""
    parts = [parsed[k] for k in ("input_tokens", "cache_read_tokens", "cache_creation_tokens")]
    if all(p is None for p in parts):
        return None
    return sum(p or 0 for p in parts)

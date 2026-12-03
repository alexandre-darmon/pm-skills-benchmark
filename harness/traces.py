"""Read one run's stream-json trace: the final answer, what was loaded and invoked, usage.

A trace is the event stream of one `claude -p` session, as `claude plugin eval --keep-temp`
leaves it. Pure parsing, no model call.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

# Rate/usage limits end a run early. Such a run is rerun, never scored (PRD §5.2).
LIMIT_MARKERS = (
    "usage limit", "rate limit", "rate_limit", "overloaded", "quota", "limit reached", "hit your limit",
    "hit your 5-hour limit", "hit your weekly limit", "reached your limit", "out of usage", "out of extra usage",
    "usage credits",
)  # fmt: skip
# A timeout counts against the infrastructure only when Claude Code spent a real share of it
# backing off on API errors; one short retry early in a slow run does not excuse the run.
MATERIAL_BACKOFF_SHARE = 0.2
LIMIT_STATUS = {429, 529}
# HTTP codes only as whole numbers: "timed out after 1500s" holds 500 but is not an API error.
LIMIT_CODE = re.compile(r"(?<![\w.])(?:429|529)(?![\w.])")
INFRA_CODE = re.compile(r"(?<![\w.])5\d\d(?![\w.])")
# Claude Code's default sub-agent when a Task call names none.
DEFAULT_AGENT = "general-purpose"
# Claude Code's own agents. Which ones a session lists varies between sessions of the same build,
# so the baseline's init lists are completed with these names.
BUILTIN_AGENTS = frozenset({"general-purpose", "Explore", "Plan", "statusline-setup", "claude-code-guide", "claude"})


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


# What a command stopped by Claude Code's sandbox prints: the sandbox named, or the system errors it
# causes (a write outside the folder, a network call). An upper bound is every failed Bash call.
SANDBOX_DENIAL = re.compile(
    r"sandbox|bwrap|operation not permitted|read-only file system|permission denied|"
    r"network is unreachable|could not resolve host|name or service not known|temporary failure in name",
    re.IGNORECASE,
)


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
        "api_error_status": None,
        "limit_hit": False,
        "api_retries": 0,  # Claude Code backing off on API errors (system/api_retry events)
        "retry_statuses": [],
        "retry_delay_ms": 0,
        "permission_denials": [],  # tools the agent asked for and was refused
        "cwd": None,  # the run's working folder (a tools-enabled run's files are collected from it)
        "tools_offered": [],
        "tool_calls": {},  # {tool name: calls}, every tool
        "files_written": [],  # paths given to Write or Edit, in order (without duplicates)
        "bash_errors": 0,  # Bash calls whose result was an error
        "sandbox_errors": 0,  # ...of which the error mentions the sandbox
    }
    bash_ids: set = set()
    if not path.is_file():
        out["error"] = "trace missing"
        return out
    result = None
    for event in _events(path):
        kind = event.get("type")
        if kind == "system" and event.get("subtype") == "api_retry":
            out["api_retries"] += 1
            out["retry_statuses"].append(event.get("error_status"))
            out["retry_delay_ms"] += event.get("retry_delay_ms") or 0
        if kind == "rate_limit_event" and (event.get("rate_limit_info") or {}).get("status") == "rejected":
            out["limit_hit"] = True
        if kind == "system" and event.get("subtype") == "init":
            out["init_plugins"] = [p.get("name") if isinstance(p, dict) else str(p) for p in event.get("plugins") or []]
            out["init_skills"] = [str(s) for s in event.get("skills") or []]
            out["init_agents"] = [str(a) for a in event.get("agents") or []]
            out["cwd"] = event.get("cwd")
            out["tools_offered"] = [str(t) for t in event.get("tools") or []]
        if kind == "assistant":
            for block in (event.get("message") or {}).get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Bash":
                    bash_ids.add(block.get("id"))
        if kind == "user":
            content = (event.get("message") or {}).get("content")
            for block in content if isinstance(content, list) else []:
                is_result = isinstance(block, dict) and block.get("type") == "tool_result"
                if is_result and block.get("is_error") and block.get("tool_use_id") in bash_ids:
                    out["bash_errors"] += 1
                    if SANDBOX_DENIAL.search(json.dumps(block.get("content"), ensure_ascii=False)):
                        out["sandbox_errors"] += 1
        for name, args in _tool_uses(event):
            out["tool_calls"][name] = out["tool_calls"].get(name, 0) + 1
            if name in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
                fp = str(args.get("file_path") or args.get("notebook_path") or "")
                if fp and fp not in out["files_written"]:
                    out["files_written"].append(fp)
            if name == "Skill":
                out["skills"].append(str(args.get("skill", "")))  # as called: "plugin:skill" or "skill"
            elif name == "Read" and str(args.get("file_path", "")).endswith("SKILL.md"):
                out["skill_reads"].append(str(args["file_path"]))
            elif name in ("Task", "Agent"):
                # No subagent_type means Claude Code's default agent, never the description text.
                out["agents"].append(str(args.get("subagent_type") or DEFAULT_AGENT))
        if kind == "result":
            result = event
    if result is not None:
        usage = result.get("usage") or {}
        tokens = {
            "input_tokens": usage.get("input_tokens"),
            "output_tokens": usage.get("output_tokens"),
            "cache_read_tokens": usage.get("cache_read_input_tokens"),
            "cache_creation_tokens": usage.get("cache_creation_input_tokens"),
        }
        # modelUsage covers every model the run used, sub-agents included; usage only the main loop.
        per_model = [m for m in (result.get("modelUsage") or {}).values() if isinstance(m, dict)]
        if per_model:
            tokens = {
                "input_tokens": sum(m.get("inputTokens") or 0 for m in per_model),
                "output_tokens": sum(m.get("outputTokens") or 0 for m in per_model),
                "cache_read_tokens": sum(m.get("cacheReadInputTokens") or 0 for m in per_model),
                "cache_creation_tokens": sum(m.get("cacheCreationInputTokens") or 0 for m in per_model),
            }
        out.update(
            answer=result.get("result") or "",
            **tokens,
            cost_usd=result.get("total_cost_usd"),
            duration_ms=result.get("duration_ms"),
            num_turns=result.get("num_turns"),
            is_error=bool(result.get("is_error")),
        )
        out["api_error_status"] = result.get("api_error_status")
        out["permission_denials"] = [str((d or {}).get("tool_name", d)) for d in result.get("permission_denials") or []]
        if out["is_error"]:
            out["error"] = str(result.get("subtype") or "error")
    else:
        out["error"] = "no result event"
    text = " ".join(str(x) for x in (out["error"], out["answer"][:300] if out["is_error"] else "")).lower()
    out["limit_hit"] = (
        out["limit_hit"]
        or out.get("api_error_status") in LIMIT_STATUS
        or (bool(out["error"]) and (any(m in text for m in LIMIT_MARKERS) or bool(LIMIT_CODE.search(text))))
    )
    return out


# Ways a run can end without a usable answer, and what each means for the benchmark (PRD §5.2):
# the agent's own failure (timeout, turn cap) is the repo's result, scored as a loss; anything
# from the infrastructure (limits, API errors, a missing trace, plugins that did not load) is
# rerun and never scored.
TASK_FAILURE_MARKERS = ("timed out", "max_turns", "max turns", "error_max_turns", "maximum number of turns")
INFRA_MARKERS = (
    "plugins not loaded", "trace missing", "no result event", "wrote no result", "credential", "unauthorized",
    "authentication", "auth error", "api error", "could not start", "econnreset", "network", "5xx",
    "internal server error", "unexpected plugins", "claude code version changed",
)  # fmt: skip


def classify(error: str | None, parsed: dict, *, timeout_seconds: float | None = None) -> str:  # noqa: PLR0911
    """How a run ended:

    - ``ok``: an answer;
    - ``limit``: a usage or rate limit, rerun later;
    - ``infra``: a known infrastructure failure (API, auth, network, missing trace, plugins not
      loaded), always rerun, never scored;
    - ``task``: the agent's own failure (timeout, turn cap), scored as a loss;
    - ``unknown``: anything else, rerun, and scored as a failed run only once it has come back
      on several separate calls (see run.MAX_INFRA_ATTEMPTS).
    """
    if not error:
        return "ok"
    if parsed.get("error") == "error_max_turns":  # the trace's own outcome: the agent used its turns
        return "task"
    text = str(error).lower()
    if parsed.get("is_error"):  # the session's own last words often name the limit
        text += " " + str(parsed.get("answer") or "")[:300].lower()
    if parsed.get("limit_hit") or any(m in text for m in LIMIT_MARKERS) or LIMIT_CODE.search(text):
        return "limit"
    if parsed.get("api_error_status") or any(m in text for m in INFRA_MARKERS) or INFRA_CODE.search(text):
        return "infra"
    backoff = (parsed.get("retry_delay_ms") or 0) / 1000
    if (
        "timed out" in text
        and parsed.get("api_retries")
        and backoff >= MATERIAL_BACKOFF_SHARE * (timeout_seconds or 600)
    ):
        # The clock ran out while Claude Code was backing off on API errors: not the agent's failure.
        statuses = set(parsed.get("retry_statuses") or [])
        return "limit" if statuses & LIMIT_STATUS else "infra"
    if any(m in text for m in TASK_FAILURE_MARKERS):
        return "task"
    return "unknown"


def own(parsed: dict, builtin_skills: set[str], builtin_agents: set[str], own_plugins: set[str] | None = None) -> dict:
    """The skills and sub-agents that belong to the arm, not to Claude Code itself.

    Claude Code ships skills and agents of its own (``general-purpose``, ``Explore``, ...) in
    every arm, baseline included: ``builtin_*`` are the names the baseline's init event lists.
    With ``own_plugins`` (the plugins the arm installed), a call counts only when it is namespaced
    with one of them ("pm-execution:create-prd"): every repo arm loads its skills as plugins, so
    an unprefixed call, or one prefixed with another plugin, is never the repo's.
    """
    if own_plugins is not None:

        def mine(name):
            return ":" in name and name.split(":", 1)[0] in own_plugins

        agents = [a for a in parsed["agents"] if mine(a) or (":" not in a and a not in builtin_agents)]
        return {
            "skills": [s for s in parsed["skills"] if mine(s)],
            "skill_reads": parsed["skill_reads"],
            "agents": agents,
        }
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

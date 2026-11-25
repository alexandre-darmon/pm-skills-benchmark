"""A Claude judge on the user's own Claude account, through `claude -p` (no API key).

Same isolation as ai-pm-skills' judge_answers.call_judge: no tools, no slash commands, no MCP,
no settings, no session kept, an empty working folder, and ANTHROPIC_API_KEY removed from the
environment so the call runs on the signed-in subscription. The cost Claude Code reports is
its API-equivalent estimate, not money billed.
"""

from __future__ import annotations

import json
import re
import subprocess
import tempfile

from .env import child_env
from .openrouter import BilledError

# A pinned id such as claude-opus-5-5 or claude-haiku-4-5-20251001; aliases like "opus" move.
PINNED = re.compile(r"^claude-[a-z]+-\d+(?:-\d+)*$")


def check_model(model: str) -> None:
    if not PINNED.match(model):
        raise SystemExit(f"{model}: give a pinned Claude model id (e.g. claude-opus-5-5), not an alias")


def command(model: str, system: str) -> list[str]:
    return [
        "claude", "-p", "--model", model,
        "--tools", "", "--disable-slash-commands", "--strict-mcp-config",
        "--setting-sources", "", "--no-session-persistence",
        "--output-format", "json", "--system-prompt", system,
    ]  # fmt: skip


def chat(
    system: str,
    prompt: str,
    model: str,
    *,
    timeout: int = 600,
    runner=subprocess.run,
    pinned: dict | None = None,
    disabled_plugins: list[str] | tuple[str, ...] = (),
) -> dict:
    """One judge call: ``{"text", "cost_usd", "input_tokens", "output_tokens", "served_model"}``.

    ``pinned`` holds the judge's environment settings from config.yaml (``judge.env``)."""
    from .env import isolated_config  # noqa: PLC0415
    from .run import CONFIG_DIR  # noqa: PLC0415

    env = child_env(pinned, drop_api_key=True, config_dir=isolated_config(CONFIG_DIR, disabled_plugins))
    with tempfile.TemporaryDirectory() as cwd:  # empty folder: no CLAUDE.md, no skill, no repo context
        done = runner(
            command(model, system),
            input=prompt,
            capture_output=True,
            text=True,
            cwd=cwd,
            env=env,
            timeout=timeout,
            check=False,
        )
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude -p gave no JSON (exit {done.returncode}): {done.stderr[:200]}") from None
    if reply.get("is_error"):  # tokens may have been spent: the cost stays in the ledger
        raise BilledError(str(reply.get("result") or reply.get("subtype"))[:200], reply.get("total_cost_usd"))
    usage = reply.get("usage") or {}
    served = list((reply.get("modelUsage") or {}).keys())
    inputs = [usage.get(k) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")]
    return {
        "text": reply.get("result") or "",
        "cost_usd": reply.get("total_cost_usd"),
        "input_tokens": None if all(i is None for i in inputs) else sum(i or 0 for i in inputs),
        "output_tokens": usage.get("output_tokens"),
        "served_model": served[0] if served else model,
    }

"""The environment given to every `claude` child process (executor runs and the Claude judge).

A run launched from inside another Claude Code session inherits that session's variables, and
some of them change how the model works: effort, thinking budget, model overrides, compaction.
They are removed, so a run behaves the same from a terminal, a CI job or a Claude session, and
the settings that do matter are pinned in config.yaml and recorded with each run. Auth and proxy
variables are kept: they decide where a call goes, not how the model answers.
"""

from __future__ import annotations

import os
import re

STRIP = re.compile(
    r"^(?:CLAUDE_EFFORT|MAX_THINKING_TOKENS|CLAUDE_CODE_EFFORT_LEVEL|CLAUDE_CODE_MAX_OUTPUT_TOKENS"
    r"|CLAUDE_AUTOCOMPACT_PCT_OVERRIDE|CLAUDE_CODE_SUBAGENT_MODEL|ANTHROPIC_MODEL|ANTHROPIC_SMALL_FAST_MODEL"
    r"|ANTHROPIC_DEFAULT_\w+_MODEL|CLAUDECODE|CLAUDE_CODE_ENTRYPOINT|CLAUDE_CODE_CHILD_SESSION)$"
)


def child_env(pinned: dict | None = None, base: dict | None = None, *, drop_api_key: bool = False) -> dict:
    """``base`` (default: this process's environment) without behaviour-changing variables,
    plus ``pinned`` (from config.yaml) and DISABLE_AUTOUPDATER=1, so the Claude Code version
    cannot change in the middle of an edition."""
    env = {k: v for k, v in (os.environ if base is None else base).items() if not STRIP.match(k)}
    if drop_api_key:  # the Claude judge must run on the subscription, never on an API key
        env.pop("ANTHROPIC_API_KEY", None)
    env["DISABLE_AUTOUPDATER"] = "1"
    env.update({k: str(v) for k, v in (pinned or {}).items()})
    return env

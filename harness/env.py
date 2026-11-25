"""The environment given to every `claude` child process (executor runs and the Claude judge).

Built from an allowlist, not a denylist. A run launched from inside another Claude Code session
(or a CI job, or a developer's shell) inherits dozens of variables: some change how the model
works (effort, thinking budget, sub-agent depth, background tasks), and some are secrets (GitHub
tokens, other API keys) that the contestants' hooks, third-party code running as the same user,
must never see. Only what `claude` needs to reach the model passes: the system basics, the proxy
and certificate settings, and Anthropic's own auth variables. The settings that matter are then
pinned from config.yaml (``executor.env``) and recorded in each run's executor fingerprint.

Each child also gets its own Claude configuration folder (``isolated_config``): no user settings,
skills or plugins of the machine running the benchmark, and the builtin plugins of the local
Claude Code build switched off where `claude` reads that folder (the Claude judge). `claude plugin
eval` gives each executor run a configuration folder of its own, so there the builtin plugins
listed in ``executor.environment_plugins`` are tolerated, identical in every arm; the runner
refuses any run whose session lists another plugin the arm did not install.
"""

from __future__ import annotations

import json
import os
import re
import shutil
from pathlib import Path

ALLOW = re.compile(
    r"^(?:PATH|HOME|USER|LOGNAME|SHELL|LANG|LANGUAGE|LC_\w+|TERM|TZ|TMPDIR|TMP|TEMP"
    r"|HTTPS?_PROXY|https?_proxy|NO_PROXY|no_proxy|ALL_PROXY|all_proxy"
    r"|SSL_CERT_FILE|SSL_CERT_DIR|NODE_EXTRA_CA_CERTS|REQUESTS_CA_BUNDLE|CURL_CA_BUNDLE"
    r"|ANTHROPIC_BASE_URL|ANTHROPIC_API_KEY|ANTHROPIC_AUTH_TOKEN|CLAUDE_CODE_OAUTH_TOKEN"
    r"|SYSTEMROOT|COMSPEC|PATHEXT|USERPROFILE|APPDATA|LOCALAPPDATA)$"
)


def child_env(
    pinned: dict | None = None,
    base: dict | None = None,
    *,
    drop_api_key: bool = False,
    config_dir: Path | str | None = None,
) -> dict:
    """The allowlisted part of ``base`` (default: this process's environment), the isolated
    configuration folder, DISABLE_AUTOUPDATER=1 (the Claude Code version cannot change in the
    middle of an edition) and ``pinned`` (from config.yaml) last."""
    env = {k: v for k, v in (os.environ if base is None else base).items() if ALLOW.match(k)}
    if drop_api_key:  # the Claude judge must run on the subscription, never on an API key
        env.pop("ANTHROPIC_API_KEY", None)
    if config_dir is not None:
        env["CLAUDE_CONFIG_DIR"] = str(config_dir)
    env["DISABLE_AUTOUPDATER"] = "1"
    env.update({k: str(v) for k, v in (pinned or {}).items()})
    return env


def isolated_config(
    folder: Path, disabled_plugins: list[str] | tuple[str, ...] = (), source: Path | None = None
) -> Path:
    """A clean Claude configuration folder: settings that switch off ``disabled_plugins``, and
    the login (``.credentials.json``) copied from the user's own folder when there is one."""
    folder.mkdir(parents=True, exist_ok=True)
    os.chmod(folder, 0o700)
    settings = {"enabledPlugins": dict.fromkeys(disabled_plugins, False)}
    (folder / "settings.json").write_text(json.dumps(settings, indent=2) + "\n")
    source = source or Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    creds = source / ".credentials.json"
    if creds.is_file() and creds.resolve() != (folder / ".credentials.json").resolve():
        shutil.copy(creds, folder / ".credentials.json")
        os.chmod(folder / ".credentials.json", 0o600)
    return folder

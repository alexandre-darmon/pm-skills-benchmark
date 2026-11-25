"""OpenRouter client for the judge: a model from another vendor than the Claude executor.

Ported from ai-pm-skills' scripts/openrouter.py. The key comes from OPENROUTER_API_KEY in the
environment, or the repo's git-ignored .env; it is never printed or written. Requests ask for
providers that keep no prompts, and the billed cost (usage.cost) is returned with each reply.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

API = "https://openrouter.ai/api"
CHAT = "/v1/chat/completions"
DECISIONS = "/alpha/decisions"  # TypeSafe's Jev decision model
KEY_ENV = "OPENROUTER_API_KEY"
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"
RETRY_STATUS = {408, 409, 425, 429, 500, 502, 503, 504, 524, 529}


class BilledError(RuntimeError):
    """A reply that was billed but unusable: carries its cost so totals stay what was billed."""

    def __init__(self, message: str, cost_usd: float | None):
        super().__init__(message)
        self.cost_usd = cost_usd


def check_model(model: str) -> None:
    """A moving alias would make two runs of the 'same' judge different models: refuse it."""
    if "/" not in model:
        raise SystemExit(f"{model}: the judge must be an OpenRouter id (vendor/model), not a Claude model")
    if model.startswith("~") or model.endswith("latest") or model.endswith(":free"):
        raise SystemExit(f"{model}: give a pinned model id, not an alias or a free variant")


def api_key(path: Path | None = None) -> str:
    key = os.environ.get(KEY_ENV, "").strip()
    if not key:
        path = path or ENV_FILE
        if path.is_file():
            for line in path.read_text(encoding="utf-8").splitlines():
                name, sep, value = line.strip().removeprefix("export ").partition("=")
                if sep and name.strip() == KEY_ENV:
                    key = value.strip().strip("'\"")
    if not key:
        raise SystemExit(f"set {KEY_ENV} (environment or .env) to call the judge; no call was made")
    return key


def post(body: dict, tries: int = 4, opener=urllib.request.urlopen, sleep=time.sleep, path: str = CHAT) -> dict:
    """POST with retries. A reply carries ``_attempts`` and ``_unconfirmed``: an attempt that timed
    out or got a gateway error may still have been billed upstream, so the ledger can say the cost
    it records may be understated."""
    data = json.dumps(body).encode()
    unconfirmed = 0
    for attempt in range(tries):
        req = urllib.request.Request(
            API + path,
            data=data,
            method="POST",
            headers={
                "Authorization": f"Bearer {api_key()}",
                "Content-Type": "application/json",
                "X-Title": "pm-skills-benchmark judge",
            },
        )
        try:
            with opener(req, timeout=300) as resp:
                reply = json.loads(resp.read().decode())
                if isinstance(reply, dict):
                    reply.update({"_attempts": attempt + 1, "_unconfirmed": unconfirmed})
                return reply
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            if e.code not in RETRY_STATUS or attempt == tries - 1:
                raise RuntimeError(f"OpenRouter HTTP {e.code}: {detail}") from None
            unconfirmed += e.code in (408, 524, 504)
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == tries - 1:
                raise RuntimeError(f"OpenRouter unreachable: {e}") from None
            unconfirmed += isinstance(e, TimeoutError)
        sleep(2**attempt * 2)
    raise RuntimeError("unreachable")


def chat(system: str, prompt: str, model: str, max_tokens: int = 4000, send=post) -> dict:
    """One judge call at temperature 0: ``{"text", "cost_usd", "input_tokens", "output_tokens", "served_model"}``."""
    reply = send(
        {
            "model": model,
            "temperature": 0,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}],
            "provider": {"data_collection": "deny"},
            "usage": {"include": True},
            "max_tokens": max_tokens,
        }
    )
    usage = reply.get("usage") or {}
    billed = usage.get("cost")
    billed = float(billed) if billed is not None else None
    try:
        if reply.get("error"):
            raise RuntimeError(str(reply["error"])[:200])
        text = reply["choices"][0]["message"].get("content") or ""
    except Exception as e:
        raise BilledError(str(e)[:200], billed) from None
    out = {
        "text": text,
        "cost_usd": billed,
        "input_tokens": usage.get("prompt_tokens"),
        "output_tokens": usage.get("completion_tokens"),
        "served_model": reply.get("model"),
    }
    if reply.get("_unconfirmed"):  # earlier attempts may have been billed too: say so in the ledger
        out["unconfirmed_attempts"] = reply["_unconfirmed"]
    return out

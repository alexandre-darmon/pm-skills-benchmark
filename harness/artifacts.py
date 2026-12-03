"""Files a tools-enabled run wrote: collected from its working folder, judged with its reply.

In the main runs the agent has no Write or Bash, so its reply is the whole deliverable. In a
tools-enabled control arm (docs/tools-2026-12.md) it may write files instead of, or besides,
answering in the reply. Those files are part of the answer: they are copied from the run's
working folder into ``outputs/<edition>/<arm>/<task>/<n>.files/`` with a manifest, and the judge
reads the reply followed by each file under a neutral label, never its name or path (a file
named after a skill would give the repo away).
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

MANIFEST = "manifest.json"
MAX_FILES = 40
MAX_FILE_BYTES = 200_000  # a larger file is listed, not judged
MAX_TOTAL_CHARS = 60_000  # what the judge reads from the files, all together
SKIP_DIRS = {".git", ".claude", "node_modules", "__pycache__", ".venv", "venv"}


def run_folder(cwd: str | None, trace_path: str | None) -> Path | None:
    """The run's working folder, only when it is the eval's own temporary one: the folder named in
    the trace's init event, inside the same eval folder as the trace (``<tmp>/home/cwd`` next to
    ``<tmp>/out/trace.jsonl``). Anything else (no cwd, a relative path, the machine's own
    folders) gives None: nothing is ever copied from outside a run's sandbox."""
    if not cwd or not trace_path:
        return None
    folder, eval_root = Path(cwd), Path(trace_path).parent.parent
    if not folder.is_absolute() or not eval_root.name.startswith("claude-eval-"):
        return None
    try:
        folder.resolve().relative_to(eval_root.resolve())
    except ValueError:
        return None
    return folder if folder.is_dir() else None


def collect(cwd: Path, dest: Path) -> list[dict]:
    """Copy the text files under ``cwd`` (no symbolic links, no hidden tool folders) into
    ``dest`` and write the manifest. Returns the manifest entries, in path order."""
    entries: list[dict] = []
    if not cwd.is_dir():
        return entries
    files = sorted(
        p
        for p in cwd.rglob("*")
        if p.is_file() and not p.is_symlink() and not any(part in SKIP_DIRS for part in p.relative_to(cwd).parts)
    )
    for p in files[:MAX_FILES]:
        rel = p.relative_to(cwd)
        data = p.read_bytes()
        entry = {"path": str(rel), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
        try:
            data.decode("utf-8")
            entry["text"] = True
        except UnicodeDecodeError:
            entry["text"] = False
        if entry["text"] and len(data) <= MAX_FILE_BYTES:
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, target)
            entry["kept"] = True
        else:
            entry["kept"] = False
        entries.append(entry)
    if len(files) > MAX_FILES:
        entries.append({"path": None, "omitted": len(files) - MAX_FILES})
    dest.mkdir(parents=True, exist_ok=True)
    (dest / MANIFEST).write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
    return entries


def deliverable(answer: str, files_dir: Path) -> str:
    """The reply followed by the files the run wrote, each under a neutral label."""
    manifest = files_dir / MANIFEST
    if not manifest.is_file():
        return answer
    entries = [e for e in json.loads(manifest.read_text(encoding="utf-8")) if e.get("kept")]
    if not entries:
        return answer
    parts, budget = [], MAX_TOTAL_CHARS
    for i, e in enumerate(entries, 1):
        text = (files_dir / e["path"]).read_text(encoding="utf-8", errors="replace")
        kind = Path(e["path"]).suffix.lstrip(".") or "text"
        if len(text) > budget:
            text = text[:budget] + "\n[... the rest of this file is not shown]"
        budget -= len(text)
        parts.append(f"### Attached file {i} ({kind})\n\n{text.strip()}")
        if budget <= 0:
            parts.append("[further files not shown]")
            break
    return (
        answer.rstrip()
        + "\n\n---\n\nFiles written as part of this answer (names withheld):\n\n"
        + "\n\n".join(parts)
        + "\n"
    )

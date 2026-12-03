"""Files a tools-enabled run wrote: collected from its working folder, judged with its reply.

In the main runs the agent has no Write or Bash, so its reply is the whole deliverable. In a
tools-enabled control arm (docs/tools-2026-12.md) it may write files instead of, or besides,
answering in the reply. Those files are part of the answer. They are copied from the run's
working folder into ``outputs/<edition>/<arm>/<task>/<n>.files/files/``, listed in
``<n>.files/manifest.json`` (kept apart, so a file the agent names ``manifest.json`` is only a
file), and the judge reads the reply followed by each *document* (Markdown, text, tables, data)
under a neutral label, never its name or path: a file named after a skill would give the repo
away. Code and other files are listed in the manifest but not judged.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import stat
from pathlib import Path

MANIFEST = "manifest.json"
FILES = "files"
MAX_FILES = 40
MAX_FILE_BYTES = 200_000  # a larger file is listed, not judged
MAX_TOTAL_CHARS = 60_000  # what the judge reads from the files, all together
MAX_WALK = 5_000  # entries looked at in a run folder, at most
SKIP_DIRS = {".git", ".claude", "node_modules", "__pycache__", ".venv", "venv"}
# Deliverables a PM would hand over; scripts and other files are listed, not judged.
DOCUMENT_SUFFIXES = {".md", ".markdown", ".txt", ".csv", ".tsv", ".json", ".yaml", ".yml", ".html", ".htm", ""}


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
    return folder if folder.is_dir() and not folder.is_symlink() else None


def _walk(cwd: Path) -> list[Path]:
    """Regular files under ``cwd``, in path order: no symbolic link followed, tool folders skipped."""
    found, seen = [], 0
    for top, dirs, files in os.walk(cwd, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            seen += 1
            if seen > MAX_WALK:
                return sorted(found)
            found.append(Path(top) / name)
    return sorted(found)


def _read(path: Path) -> tuple[int, bytes | None, str | None]:
    """(size, content or None when too large, error): opened without following a link, checked
    to be a regular file on the same descriptor, at most MAX_FILE_BYTES + 1 bytes read."""
    try:
        # O_NONBLOCK: a named pipe left in the folder must not block the read (it is not a regular
        # file and is refused just below).
        fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    except OSError as e:
        return 0, None, type(e).__name__
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            return 0, None, "not a regular file"
        if st.st_size > MAX_FILE_BYTES:
            return st.st_size, None, None
        chunks, left = [], MAX_FILE_BYTES + 1
        while left > 0:
            chunk = os.read(fd, min(65536, left))
            if not chunk:
                break
            chunks.append(chunk)
            left -= len(chunk)
        data = b"".join(chunks)
        return len(data), (data if len(data) <= MAX_FILE_BYTES else None), None
    finally:
        os.close(fd)


def collect(cwd: Path, dest: Path) -> list[dict]:
    """Copy the run's files into ``dest/files/`` and write ``dest/manifest.json``. Each entry says
    whether the file is judged (a text document within the limits). Never raises on one odd file:
    its error is recorded in the manifest."""
    entries: list[dict] = []
    files = _walk(cwd) if cwd.is_dir() else []
    out = dest / FILES
    for p in files[:MAX_FILES]:
        rel = p.relative_to(cwd)
        size, data, error = _read(p)
        entry = {"path": str(rel), "bytes": size, "judged": False}
        if error:
            entry["error"] = error
        elif data is None:
            entry["reason"] = "too large"
        else:
            entry["sha256"] = hashlib.sha256(data).hexdigest()
            try:
                data.decode("utf-8")
                text = True
            except UnicodeDecodeError:
                text = False
            document = rel.suffix.lower() in DOCUMENT_SUFFIXES
            entry["judged"] = text and document
            if not entry["judged"]:
                entry["reason"] = "not text" if not text else "code or other file, listed only"
            target = out / rel
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
            except OSError as e:
                entry.update(judged=False, error=f"copy failed: {type(e).__name__}")
        entries.append(entry)
    if len(files) > MAX_FILES:
        entries.append({"path": None, "omitted": len(files) - MAX_FILES})
    dest.mkdir(parents=True, exist_ok=True)
    (dest / MANIFEST).write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
    return entries


def judged_files(files_dir: Path) -> list[Path]:
    """The files of a run that the judge reads, in manifest order (only inside ``files/``)."""
    manifest = files_dir / MANIFEST
    if not manifest.is_file():
        return []
    base = (files_dir / FILES).resolve()
    out = []
    for e in json.loads(manifest.read_text(encoding="utf-8")):
        if not e.get("judged") or not e.get("path"):
            continue
        p = (base / e["path"]).resolve()
        if base in p.parents and p.is_file():
            out.append(p)
    return out


def tells(root: Path) -> list[str]:
    """What would name a tested repo inside a file the agent wrote (a template's footer, a link):
    each repo's owner, name and owner/name, from contestants.yaml. Masked in the judged files."""
    path = root / "contestants.yaml"
    if not path.is_file():
        return []
    import yaml  # noqa: PLC0415 (only tools-enabled answers need it)

    out = set()
    for c in (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("contestants") or []:
        owner, _, name = str(c.get("repo") or "").partition("/")
        out |= {x for x in (owner, name, f"{owner}/{name}") if len(x) >= 5}
    return sorted(out, key=len, reverse=True)


def mask(text: str, terms: list[str]) -> tuple[str, int]:
    """``text`` with every term (case-insensitive, as a whole token) replaced by [removed]."""
    if not terms:
        return text, 0
    pattern = re.compile(r"(?<![\w-])(" + "|".join(re.escape(t) for t in terms) + r")(?![\w-])", re.IGNORECASE)
    return pattern.subn("[removed]", text)


FILES_HEADER = "\n\n---\n\nFiles written as part of this answer (names withheld):\n\n"
FILE_LABEL = re.compile(r"^### Attached file \d+ \([^)\n]*\)\n\n", re.M)


def pieces(text: str) -> list[str]:
    """The reply and each attached document of a deliverable, apart (just the reply when there is
    no file). Used to count a word limit on each piece rather than on the whole."""
    reply, sep, rest = text.partition(FILES_HEADER.strip("\n"))
    if not sep:
        return [text]
    docs = [d.strip() for d in FILE_LABEL.split(rest) if d.strip() and not d.strip().startswith("[")]
    return [reply.rstrip().removesuffix("---").rstrip(), *docs]


def deliverable(answer: str, files_dir: Path, terms: list[str] | None = None) -> str:
    """The reply followed by the documents the run wrote, each under a neutral label, with the
    tested repos' names masked in the files (``terms``, from :func:`tells`)."""
    files = judged_files(files_dir)
    if not files:
        return answer
    parts, budget = [], MAX_TOTAL_CHARS
    for i, p in enumerate(files, 1):
        text, _n = mask(p.read_text(encoding="utf-8", errors="replace"), terms or [])
        kind = p.suffix.lstrip(".") or "text"
        if len(text) > budget:
            text = text[:budget] + "\n[... the rest of this file is not shown]"
        budget -= len(text)
        parts.append(f"### Attached file {i} ({kind})\n\n{text.strip()}")
        if budget <= 0:
            parts.append(f"[{len(files) - i} further file(s) not shown]")
            break
    return answer.rstrip() + FILES_HEADER + "\n\n".join(parts) + "\n"

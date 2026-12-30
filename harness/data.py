"""Loading the benchmark's data: config, contestants and tasks. No model call."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BASELINE = "baseline"
TASK_DIR_RE = re.compile(r"^(T\d{2})-[a-z0-9-]+$")
INSTALL_MODES = ("marketplace", "plugin", "skills")
RUBRIC_SIZE = 10  # criteria per task: the score is out of 10
# Rubric sets: the main rubric (the ranking) and the PM-quality sub-score added on 2026-11-26,
# three criteria per task written from the brief alone, judged and reported apart.
RUBRIC_SETS = {"main": ("rubric.md", RUBRIC_SIZE), "quality": ("quality.md", 3)}


class DataError(ValueError):
    """A config, contestant or task file that cannot be used, with where and why."""


def read_yaml(path: Path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise DataError(f"{path}: not found") from None
    except yaml.YAMLError as exc:
        raise DataError(f"{path}: invalid YAML ({exc})") from None


def split_frontmatter(text: str) -> tuple[dict, str]:
    """``(frontmatter, body)`` of a Markdown file with an optional ``---`` YAML header."""
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            meta = yaml.safe_load(text[4:end]) or {}
            if not isinstance(meta, dict):
                raise DataError("frontmatter must be a mapping")
            return meta, text[end + 4 :].lstrip("\n")
    return {}, text


def load_config(path: Path | None = None) -> dict:
    config = read_yaml(path or ROOT / "config.yaml")
    if not isinstance(config, dict):
        raise DataError("config.yaml must be a mapping")
    for key in ("edition", "executor", "judge"):
        if key not in config:
            raise DataError(f"config.yaml: missing '{key}'")
    return config


@dataclass
class Contestant:
    id: str
    repo: str
    url: str
    commit: str
    mode: str
    plugins: list[str] = field(default_factory=list)
    skills: list[str] = field(default_factory=list)
    stars: int | None = None
    mcp: str = "off"
    coverage: dict = field(default_factory=dict)
    raw: dict = field(default_factory=dict)


def load_contestants(path: Path | None = None) -> list[Contestant]:
    """The repos under test, in file order. The baseline is implicit: it is not listed."""
    path = path or ROOT / "contestants.yaml"
    data = read_yaml(path)
    entries = data.get("contestants") if isinstance(data, dict) else data
    if not isinstance(entries, list) or not entries:
        raise DataError(f"{path}: expected a non-empty list of contestants")
    seen, out = set(), []
    for i, e in enumerate(entries):
        where = f"{path.name}[{i}]"
        if not isinstance(e, dict):
            raise DataError(f"{where}: must be a mapping")
        for key in ("id", "repo", "url", "commit", "install"):
            if not e.get(key):
                raise DataError(f"{where}: missing '{key}'")
        cid = e["id"]
        if cid == BASELINE or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", cid):
            raise DataError(f"{where}: id {cid!r} must be lowercase letters, digits and dashes, not 'baseline'")
        if cid in seen:
            raise DataError(f"{where}: duplicate id {cid!r}")
        seen.add(cid)
        if not re.fullmatch(r"[0-9a-f]{40}", str(e["commit"])):
            raise DataError(f"{where}: commit must be a full 40-character SHA (got {e['commit']!r})")
        install = e["install"]
        if not isinstance(install, dict):
            raise DataError(f"{where}: install must be a mapping with mode and plugins or skills")
        mode = install.get("mode")
        if mode not in INSTALL_MODES:
            raise DataError(f"{where}: install.mode must be one of {', '.join(INSTALL_MODES)}")
        plugins = install.get("plugins") or []
        skills = install.get("skills") or []
        for key, value in (("plugins", plugins), ("skills", skills)):
            if not isinstance(value, list) or not all(isinstance(p, str) and p.strip() for p in value):
                raise DataError(f"{where}: install.{key} must be a list of non-empty paths")
        # Two paths that would land in the same folder of the arm overwrite each other.
        slugs = ["--".join(q for q in Path(p).parts if q not in (".", "/")) or "root" for p in plugins]
        names = [Path(p).name or cid for p in skills]
        for kind, seen_names in (("plugin", slugs), ("skill", names)):
            dupes = sorted({n for n in seen_names if seen_names.count(n) > 1})
            if dupes:
                raise DataError(f"{where}: two {kind} paths map to the same folder: {', '.join(dupes)}")
        if mode == "skills" and not skills:
            raise DataError(f"{where}: install.mode 'skills' needs install.skills")
        if mode != "skills" and not plugins:
            raise DataError(f"{where}: install.mode '{mode}' needs install.plugins")
        for p in plugins + skills:
            if Path(p).is_absolute() or ".." in Path(p).parts:
                raise DataError(f"{where}: install path {p!r} must be relative, inside the repo")
        out.append(
            Contestant(
                id=cid,
                repo=e["repo"],
                url=e["url"],
                commit=e["commit"],
                mode=mode,
                plugins=plugins,
                skills=skills,
                stars=e.get("stars_at_snapshot"),
                mcp=str(e.get("mcp", "off")),
                coverage=e.get("coverage") or {},
                raw=e,
            )
        )
    return out


@dataclass
class Task:
    id: str
    slug: str
    path: Path
    prompt: str
    rubric: list[str]
    meta: dict
    held_out: bool = False
    # Criteria the harness checks itself instead of the judge, by index: {8: ("max_words", 330)}.
    # A length limit cannot be proven by a quote, and models count words badly.
    checks: dict = field(default_factory=dict)


# Where a task's runs and answers are stored. A held-out task's traces and answers contain its
# brief, so they go to git-ignored folders (PRD §5.1: only aggregate results are published).
def runs_root(task_held_out: bool) -> str:
    return "runs-private" if task_held_out else "runs"


def outputs_root(task_held_out: bool) -> str:
    return "outputs-private" if task_held_out else "outputs"


PRIVATE_ENV = "PMSB_PRIVATE_TASKS"


def private_tasks_dir(config: dict | None = None) -> Path | None:
    """The held-out tasks' folder: $PMSB_PRIVATE_TASKS, else config tasks.private_dir, else none."""
    value = os.environ.get(PRIVATE_ENV) or ((config or {}).get("tasks") or {}).get("private_dir")
    if not value:
        return None
    path = Path(value).expanduser()
    path = path if path.is_absolute() else ROOT / path
    if path.resolve().is_relative_to(ROOT.resolve()) and not _git_ignored(path):
        raise DataError(
            f"held-out tasks folder {path} is inside the public repo and not git-ignored:"
            " move it outside the repo or ignore it, or `git add -A` would publish the private briefs"
        )
    return path


def _git_ignored(path: Path) -> bool:
    import subprocess  # noqa: PLC0415

    try:
        done = subprocess.run(["git", "check-ignore", "-q", str(path)], cwd=ROOT, capture_output=True, check=False)
    except OSError:
        return False
    return done.returncode == 0


CHECK_RE = re.compile(r"\s*\[check:\s*words\s*<=\s*(\d+)\]\s*$")
ABSENCE_RE = re.compile(r"\s*\[check:\s*absence\]\s*$")
ABSENCE_MARK = " (absence: met unless violated)"  # how the judge sees an absence criterion


def rubric_checks(criteria: list[str]) -> tuple[list[str], dict]:
    """Criteria without their tags, and the checks they carry.

    ``[check: words <= N]``: a length limit the harness counts itself (no quote proves a length).
    ``[check: absence]``: a criterion about something the answer must not do (invent a fact):
    met unless the judge quotes the passage that violates it; the judge sees it marked so.
    """
    out, checks = [], {}
    for i, raw in enumerate(criteria):
        text = raw
        m = CHECK_RE.search(text)
        if m:
            checks[i] = ("max_words", int(m.group(1)))
            text = CHECK_RE.sub("", text)
        if ABSENCE_RE.search(text):
            checks[i] = ("absence", None)
            text = ABSENCE_RE.sub("", text) + ABSENCE_MARK
        out.append(text)
    return out, checks


def word_count(text: str) -> int:
    """Words as a reader counts them: markdown marks, table pipes, list numbers and <br> are not
    words; $228,000, 4-6, 4–6 and R&D are one."""
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"(?m)^\s*(?:#+\s*)?(?:\d+[.)]|[-*+])\s+", " ", text)  # list and heading numbers
    return len(re.findall(r"[\w$€£%][\w$€£%'’.,:/&–-]*", text))


def machine_met(checks: dict, answer: str, parts: list[str] | None = None) -> dict[int, bool]:
    """{criterion index: met} for the length limits the harness counts itself. A reply under a
    third of the limit (a question back, an empty answer) is not an answer that kept to it.

    ``parts`` (a tools-enabled run: its reply and each document it wrote) are counted apart: the
    limit is met when no part exceeds it and the longest part (the deliverable itself, in the
    reply or in a file) is at least a third of it."""
    sizes = [word_count(p) for p in parts] if parts and len(parts) > 1 else [word_count(answer)]
    return {
        i: n // 3 <= max(sizes) and all(s <= n for s in sizes) for i, (kind, n) in checks.items() if kind == "max_words"
    }


def parse_rubric(text: str) -> list[str]:
    """The numbered criteria (``1. ...``) of a rubric file, in order.

    A non-blank line after a criterion that is neither a new number nor a heading continues it,
    whatever its indentation, so a wrapped criterion is never silently cut.
    """
    _, body = split_frontmatter(text)
    criteria = []
    open_item = False
    for line in body.splitlines():
        m = re.match(r"^\s*(\d+)\.\s+(.*\S)", line)
        if m:
            criteria.append(m.group(2))
            open_item = True
        elif not line.strip() or line.lstrip().startswith("#"):
            open_item = False
        elif criteria and open_item:
            criteria[-1] += " " + line.strip()
    return criteria


def load_tasks(
    root: Path | None = None, ids: list[str] | None = None, private: Path | None = None, rubric_set: str = "main"
) -> list[Task]:
    """Tasks from ``tasks/Txx-slug/`` (prompt.md + rubric.md), plus held-out tasks from ``private``,
    sorted by id. A task id may appear only once across both folders. ``rubric_set`` "quality"
    reads each task's quality.md instead of rubric.md (RUBRIC_SETS)."""
    rubric_file, size = RUBRIC_SETS[rubric_set]
    root = root or ROOT / "tasks"
    tasks = []
    seen: dict[str, str] = {}
    folders = [
        (d, False) for d in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
    ]
    if private is not None:
        if not private.is_dir():
            raise DataError(f"held-out tasks folder {private} does not exist")
        folders += [
            (d, True) for d in sorted(p for p in private.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
        ]
    for d, held_out in folders:
        m = TASK_DIR_RE.match(d.name)
        if not m:
            raise DataError(f"tasks/{d.name}: folder names must look like T01-short-name")
        tid = m.group(1)
        if tid in seen:
            raise DataError(f"tasks/{d.name}: task id {tid} is already used by tasks/{seen[tid]}")
        seen[tid] = d.name
        if ids and tid not in ids:
            continue
        try:
            meta, prompt = split_frontmatter((d / "prompt.md").read_text(encoding="utf-8"))
            rubric, checks = rubric_checks(parse_rubric((d / rubric_file).read_text(encoding="utf-8")))
        except FileNotFoundError as exc:
            raise DataError(f"{d.name}: {Path(exc.filename).name} is missing") from None
        if not prompt.strip():
            raise DataError(f"{d.name}/prompt.md: empty brief")
        if len(rubric) != size:
            raise DataError(f"{d.name}/{rubric_file}: needs {size} numbered criteria, found {len(rubric)}")
        tasks.append(Task(tid, d.name, d, prompt.strip() + "\n", rubric, meta, held_out, checks))
    if ids:
        missing = sorted(set(ids) - {t.id for t in tasks})
        if missing:
            raise DataError(f"no task folder for {', '.join(missing)}")
    return sorted(tasks, key=lambda t: t.id)


CONTROL_KINDS = ("baseline", "repeat", "placebo")


def load_controls(path: Path | None = None, contestants: list[Contestant] | None = None) -> list[Contestant]:
    """The control arms of controls.yaml (pre-registered checks, never ranked with the repos).

    ``baseline``: Claude alone again, under an id of its own (the host plugin only). ``repeat``: a
    contestant installed exactly as in its own arm, a second set of runs. ``placebo``: plugins from
    a folder of this repo (``path``), listed in ``plugins``, built like a contestant's.
    """
    path = path or ROOT / "controls.yaml"
    if not path.is_file():
        return []
    data = read_yaml(path)
    entries = (data or {}).get("controls") or []
    known = {c.id: c for c in (contestants if contestants is not None else load_contestants())}
    seen, out = set(known) | {BASELINE}, []
    for i, e in enumerate(entries):
        where = f"{path.name}[{i}]"
        if not isinstance(e, dict) or e.get("kind") not in CONTROL_KINDS:
            raise DataError(f"{where}: kind must be one of {', '.join(CONTROL_KINDS)}")
        cid = e.get("id") or ""
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", cid) or cid in seen:
            raise DataError(f"{where}: id {cid!r} must be new, lowercase letters, digits and dashes")
        seen.add(cid)
        kind = e["kind"]
        if kind == "baseline":
            out.append(Contestant(id=cid, repo="Claude alone (repeat)", url="", commit="", mode="baseline", raw=e))
        elif kind == "repeat":
            base = known.get(e.get("of"))
            if base is None:
                raise DataError(f"{where}: 'of' must name a contestant")
            raw = {**base.raw, **e, "variant_of": base.id, "proxy_name": base.raw.get("proxy_name") or base.id}
            out.append(Contestant(id=cid, repo=base.repo, url=base.url, commit=base.commit, mode=base.mode,
                                  plugins=list(base.plugins), skills=list(base.skills), stars=base.stars,
                                  mcp=base.mcp, coverage=base.coverage, raw=raw))  # fmt: skip
        else:
            folder, plugins = e.get("path"), e.get("plugins") or []
            if not folder or Path(folder).is_absolute() or ".." in Path(folder).parts:
                raise DataError(f"{where}: path must be a folder of this repo")
            if not plugins or not all(isinstance(p, str) and ".." not in Path(p).parts for p in plugins):
                raise DataError(f"{where}: plugins must list plugin folders inside {folder}")
            out.append(Contestant(id=cid, repo=e.get("label") or cid, url="", commit="local", mode="plugin",
                                  plugins=list(plugins), raw=e))  # fmt: skip
    return out


def control_ids(path: Path | None = None) -> set[str]:
    """Ids of the control arms, without validating them (for filtering them out of the ranking)."""
    path = path or ROOT / "controls.yaml"
    if not path.is_file():
        return set()
    return {e.get("id") for e in ((read_yaml(path) or {}).get("controls") or []) if isinstance(e, dict)}


def executor_for(c: Contestant | None, config: dict) -> dict:
    """The executor settings of an arm: the edition's, or, for a control arm that names an
    ``executor`` profile (controls.yaml), those settings overridden by config.yaml's
    ``executor_profiles.<name>``. A profile gets its own run fingerprint."""
    name = (c.raw or {}).get("executor") if c is not None else None
    if not name:
        return config["executor"]
    profiles = config.get("executor_profiles") or {}
    if name not in profiles:
        raise DataError(f"{c.id}: executor profile {name!r} is not in config.yaml executor_profiles")
    return {**config["executor"], **profiles[name]}


def arm_executors(config: dict, root: Path | None = None) -> dict[str, dict]:
    """{arm: executor settings} for the control arms that use a profile (read without validating
    the rest of controls.yaml, so a reader of runs never fails on it)."""
    path = (root or ROOT) / "controls.yaml"
    if not path.is_file():
        return {}
    out = {}
    profiles = config.get("executor_profiles") or {}
    for e in (read_yaml(path) or {}).get("controls") or []:
        if isinstance(e, dict) and e.get("executor") in profiles:
            out[e["id"]] = {**config["executor"], **profiles[e["executor"]]}
    return out


def baseline_arms(path: Path | None = None) -> set[str]:
    """Ids of the control arms of kind baseline (Claude alone under another id)."""
    path = path or ROOT / "controls.yaml"
    if not path.is_file():
        return set()
    entries = (read_yaml(path) or {}).get("controls") or []
    return {e.get("id") for e in entries if isinstance(e, dict) and e.get("kind") == "baseline"}

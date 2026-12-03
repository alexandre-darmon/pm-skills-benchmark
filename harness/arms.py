"""Build one arm: the repo at its pinned commit, as distributed, under a host plugin.

`claude plugin eval` runs a target plugin's eval suite and may load more plugins listed by
each case, but only from inside the target's directory. So every arm is a host plugin
(``bench-host``, empty, identical in every arm) whose ``plugins/`` folder holds a byte-identical
copy of the repo's plugins. A repo that ships bare skills gets a proxy plugin: its skill
folders copied unchanged, plus a generated ``plugin.json`` and nothing else. The baseline
is the host alone.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from .data import BASELINE, ROOT, Contestant

HOST_NAME = "bench-host"
# Left out of every copy: git metadata, and a repo's own eval cases, whose fixtures can hold model
# answers that a skill could read. Everything else is copied byte for byte.
IGNORE = shutil.ignore_patterns(".git", "evals")


def git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def fetch(c: Contestant, cache: Path) -> Path | None:
    """The repo checked out at its pinned commit in ``cache/<id>`` (fetched once). A placebo
    control is a folder of this repo (controls.yaml): it is used where it is, never fetched."""
    if c.mode == "baseline":  # Claude alone under another id: nothing to fetch
        return None
    if c.raw.get("kind") == "placebo":
        folder = (ROOT / c.raw["path"]).resolve()
        if not folder.is_dir() or ROOT.resolve() not in folder.parents:
            raise FileNotFoundError(f"{c.id}: {c.raw['path']} is not a folder of this repo")
        return folder
    dest = cache / (c.raw.get("variant_of") or c.id)  # a variant arm shares its repo's checkout
    if (dest / ".git").is_dir():
        try:
            if git("rev-parse", "HEAD", cwd=dest) == c.commit:
                return dest
        except subprocess.CalledProcessError:
            pass
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    git("init", "-q", cwd=dest)
    git("remote", "add", "origin", c.url, cwd=dest)
    env_skip_lfs = {"GIT_LFS_SKIP_SMUDGE": "1"}
    subprocess.run(
        ["git", "fetch", "-q", "--depth", "1", "origin", c.commit],
        cwd=dest,
        check=True,
        capture_output=True,
        text=True,
        env={**_env(), **env_skip_lfs},
    )
    git("checkout", "-q", "FETCH_HEAD", cwd=dest)
    return dest


def _env():
    return dict(os.environ)


def _write_manifest(plugin_dir: Path, name: str, description: str) -> None:
    (plugin_dir / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (plugin_dir / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": name, "version": "0.0.0", "description": description}, indent=2) + "\n"
    )


def _slug(path: str) -> str:
    """A folder name for a plugin path: ``a/b`` -> ``a--b``, the repo root (``.``) -> ``root``."""
    parts = [p for p in Path(path).parts if p not in (".", "/")]
    return "--".join(parts) or "root"


def file_hashes(root: Path) -> dict[str, str]:
    """sha256 of every file under ``root``, by relative path: the provenance of what was loaded."""
    out = {}
    for f in sorted(p for p in root.rglob("*") if p.is_file()):
        out[str(f.relative_to(root))] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out


def build_host(dest: Path) -> Path:
    """An empty host plugin at ``dest`` (recreated)."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    _write_manifest(dest, HOST_NAME, "Benchmark host: holds the eval cases and the plugins under test.")
    return dest


def check_links(src: Path, repo_dir: Path) -> None:
    """Refuse a symbolic link that leads outside the repo checkout: copying it would bring a file
    of the machine running the benchmark (a credential, a config) into the plugin the agent reads."""
    root = repo_dir.resolve()
    for path in [src, *src.rglob("*")]:
        if path.is_symlink():
            target = path.resolve()
            if target != root and root not in target.parents:
                raise ValueError(f"{path.relative_to(repo_dir)} links outside the repo ({target}): refused")
    if src.resolve() != root and root not in src.resolve().parents:
        raise ValueError(f"{src} is outside the repo: refused")


def build_arm(c: Contestant | None, repo_dir: Path | None, dest: Path) -> dict:
    """Build the arm in ``dest``; return its description (plugins to load, provenance).

    ``c`` None is the baseline. Plugin paths in the result are absolute, inside ``dest``.
    """
    host = build_host(dest)
    info = {"arm": c.id if c else BASELINE, "host": str(host), "plugins": [], "plugin_names": [], "proxy": False}
    if c is None or c.mode == "baseline":  # a baseline control is Claude alone under its own id
        return info
    base = host / "plugins"
    if c.mode == "skills":
        # A variant that installs the repo as it is (skills forced) keeps the repo's own proxy name,
        # so its skills carry the same names as in the repo's arm.
        pname = c.raw.get("proxy_name") or c.id
        proxy = base / pname
        # A skill at the repo root (".") is named after the contestant; two skills with the same
        # folder name (from different plugins, in a skills-only variant) keep their full path.
        names = [Path(rel).name or pname for rel in c.skills]
        for rel, name in zip(c.skills, names, strict=True):
            src = repo_dir / rel
            if not (src / "SKILL.md").is_file():
                raise FileNotFoundError(f"{c.id}: {rel}/SKILL.md not found at {c.commit[:12]}")
            folder = _slug(rel) if names.count(name) > 1 else name
            check_links(src, repo_dir)
            shutil.copytree(src, proxy / "skills" / folder, ignore=IGNORE, symlinks=False)
        _write_manifest(proxy, pname, f"Proxy for {c.repo}@{c.commit[:12]}: skills copied unchanged.")
        info["plugins"].append(str(proxy))
        info["proxy"] = True
    else:
        for rel in c.plugins:
            src = repo_dir / rel
            if not (src / ".claude-plugin" / "plugin.json").is_file():
                raise FileNotFoundError(f"{c.id}: {rel}/.claude-plugin/plugin.json not found at {c.commit[:12]}")
            check_links(src, repo_dir)
            shutil.copytree(src, base / _slug(rel), ignore=IGNORE, symlinks=False)
            info["plugins"].append(str(base / _slug(rel)))
    info["commit"] = c.commit
    info["plugin_names"] = [
        json.loads((Path(p) / ".claude-plugin" / "plugin.json").read_text()).get("name") for p in info["plugins"]
    ]
    info["files"] = file_hashes(base)
    return info


SKILLS_ONLY = "--skills-only"


def skills_only_variant(c: Contestant, repo_dir: Path) -> Contestant:
    """The same repo with only its skills: every skills/*/SKILL.md of its plugins, in a proxy
    plugin, without hooks, sub-agents, commands or MCP servers (PRD §4, diagnostic arm)."""
    if c.mode == "skills":
        skills = list(c.skills)
    else:
        skills = sorted(
            str(p.parent.relative_to(repo_dir)) for rel in c.plugins for p in (repo_dir / rel).glob("skills/*/SKILL.md")
        )
    if not skills:
        raise FileNotFoundError(f"{c.id}: no skills/*/SKILL.md in its plugins")
    return Contestant(
        id=c.id + SKILLS_ONLY,
        repo=c.repo + " (skills only)",
        url=c.url,
        commit=c.commit,
        mode="skills",
        skills=skills,
        stars=c.stars,
        coverage=c.coverage,
        raw={**c.raw, "variant_of": c.id},
    )


FORCED = "--forced"


def forced_variant(c: Contestant) -> Contestant:
    """The repo installed exactly as in its own arm (same files, same fingerprint), run with its
    mapped skills forced: each brief is preceded by one sentence asking for those skills
    (diagnostic arm). It measures what the skills are worth when they run, apart from whether
    they fire on their own."""
    if not any(c.coverage.values()):
        raise ValueError(f"{c.id}: no task has a mapped skill in contestants.yaml (coverage)")
    return Contestant(
        id=c.id + FORCED,
        repo=c.repo,  # also names the proxy manifest: byte-identical to the repo's own arm
        url=c.url,
        commit=c.commit,
        mode=c.mode,
        plugins=list(c.plugins),
        skills=list(c.skills),
        stars=c.stars,
        mcp=c.mcp,
        coverage=c.coverage,
        raw={**c.raw, "variant_of": c.id, "proxy_name": c.raw.get("proxy_name") or c.id},
    )


def skill_index(info: dict) -> dict[str, str]:
    """How the agent names each skill of a built arm: ``{folder or frontmatter name: "plugin:folder"}``."""
    out: dict[str, str] = {}
    folders = []
    for plugin in info["plugins"]:
        name = json.loads((Path(plugin) / ".claude-plugin" / "plugin.json").read_text()).get("name")
        for skill_md in sorted(Path(plugin).glob("skills/*/SKILL.md")):
            qualified = f"{name}:{skill_md.parent.name}"
            folders.append(qualified)
            out.setdefault(skill_md.parent.name, qualified)
            front = re.match(r"^---\n(.*?)\n---", skill_md.read_text(encoding="utf-8", errors="replace"), re.S)
            declared = re.search(r"^name:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", front.group(1), re.M) if front else None
            if declared:
                out.setdefault(declared.group(1).strip(), qualified)
    out["*"] = folders[0] if len(folders) == 1 else ""  # a repo with a single skill
    return out


def resolve_skills(info: dict, names: list[str]) -> list[str]:
    """The agent's names for the skills ``contestants.yaml`` maps to a task, in their order."""
    index = skill_index(info)
    out = []
    for n in names:
        qualified = index.get(n) or index["*"]
        if not qualified:
            raise ValueError(f"{info.get('arm')}: no skill named {n!r} in the built arm")
        if qualified not in out:
            out.append(qualified)
    return out


def neutral_folder(arm: str) -> str:
    """A build folder name that says nothing about the arm (for control arms)."""
    return "arm-" + hashlib.sha256(arm.encode()).hexdigest()[:10]


def fingerprint(info: dict) -> str:
    """What the agent of this arm loads: commit, plugin folders and every file's hash."""
    host = Path(info["host"])
    plugins = [str(Path(p).relative_to(host)) for p in info["plugins"]]
    blob = json.dumps(
        {"commit": info.get("commit"), "plugins": plugins, "files": info.get("files", {})}, sort_keys=True
    )
    return hashlib.sha256(blob.encode()).hexdigest()

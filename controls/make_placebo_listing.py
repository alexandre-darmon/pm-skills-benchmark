"""Build controls/placebo-pm-listing from the tested repo at its pinned commit (deterministic).

The placebo keeps what Claude sees before any skill runs, byte for byte: the 7 bundles'
plugin.json and each skill's frontmatter (name and description). Each SKILL.md body is replaced
by one inert sentence, and the skills' other files (references, templates, scripts) are left out.
Run from the repo root after `python -m harness fetch --arms mohitagw15856-pm-claude-skills`.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / ".cache" / "repos" / "mohitagw15856-pm-claude-skills"
DEST = ROOT / "controls" / "placebo-pm-listing" / "plugins"
BUNDLES = ["pm-essentials", "pm-discovery", "pm-planning", "pm-delivery", "pm-data", "pm-strategy", "pm-gtm"]
BODY = "\n# {title}\n\nThis skill holds no instructions. Answer the request directly, as you would without it.\n"


def main() -> int:
    if not (SOURCE / "plugins").is_dir():
        print(f"{SOURCE} not found: fetch the repo first", file=sys.stderr)
        return 1
    if DEST.exists():
        shutil.rmtree(DEST)
    for bundle in BUNDLES:
        src, out = SOURCE / "plugins" / bundle, DEST / bundle
        (out / ".claude-plugin").mkdir(parents=True)
        shutil.copyfile(src / ".claude-plugin" / "plugin.json", out / ".claude-plugin" / "plugin.json")
        for skill in sorted((src / "skills").glob("*/SKILL.md")):
            text = skill.read_text(encoding="utf-8")
            front = re.match(r"^---\n.*?\n---\n", text, re.S)
            if not front:
                raise SystemExit(f"{skill}: no frontmatter")
            title = skill.parent.name.replace("-", " ").title()
            target = out / "skills" / skill.parent.name / "SKILL.md"
            target.parent.mkdir(parents=True)
            target.write_text(front.group(0) + BODY.format(title=title), encoding="utf-8")
    print(f"wrote {sum(1 for _ in DEST.glob('*/skills/*/SKILL.md'))} skills in {len(BUNDLES)} plugins to {DEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

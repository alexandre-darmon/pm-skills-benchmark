"""Remove what gives the arm away before an answer reaches a judge or a human rater.

Adapted from ai-pm-skills' judge_answers.redact/blind: any sentence that mentions a skill,
a plugin, a skill file, a tool restriction or a skill name is dropped, since such sentences
appear almost only in answers written with a skill loaded.
"""

from __future__ import annotations

import re

TELLS = [
    # A skill or plugin named as such: "the create-prd skill", "this skill", "skill file".
    # (the middle word, when there is one, must look like an identifier: "create-prd", `x`, a:b)
    r"\b(?:the|this|that|a|my|your|loaded|using|via|per)\s+(?:`?[\w]+[-:][\w:-]*`?\s+|`[^`]+`\s+)?(?:skill|plugin)s?\b",
    r"\b(?:skill|plugin)s?\s+(?:file|tool|loaded|instructions?|template|guidance|says|recommends|suggests)\b",
    r"\bSKILL\.md\b",
    r"\bplugin\.json\b",
    r"\b(?:Skill|Write|Bash|Edit|Task) tool\b",
    r"\b(?:references|templates|skills|agents|commands)/[\w./-]+",
    r"\bsub-?agents?\b",
    r"(?<![\w/])/[a-z][a-z0-9-]{2,}\b(?=\s|$|[.,;:)])",  # a slash command such as /create-prd
    # The sandbox showing through: the agent could not save a file and says so.
    r"\b(?:can(?:no|')t|could(?:n't| not)|unable to|not able to)\s+(?:save|write|create|attach)\b",
    r"\b(?:file|write) (?:access|permission)s?\b",
    r"\bdisabled in this (?:session|environment)\b",
    r"\bpaste (?:it|this) into (?:a|your) file\b",
]


def name_tells(names) -> list[str]:
    """Patterns for skill, plugin and agent names, only where they read as identifiers.

    Many names are ordinary PM words (``pre-mortem``, ``user-stories``, ``ansoff-matrix``), so a
    bare match would delete legitimate content from both arms. A name gives the arm away when it
    is written as an identifier: in backticks, after a slash (``/create-prd``), after a plugin
    prefix (``pm-execution:create-prd``) or as a file (``create-prd.md``).
    """
    out = []
    for n in sorted({n for n in names if len(n) >= 4}, key=len, reverse=True):
        e = re.escape(n)
        out += [rf"`{e}`", rf"(?<![\w-])/{e}\b", rf"[\w-]:{e}\b", rf"\b{e}\.md\b"]
    return out


def blind(text: str, names: list[str] | tuple[str, ...] = ()) -> str:
    """``text`` with every sentence or line that carries a tell removed.

    ``names`` are skill, plugin and agent names from every arm, so a name from any repo is
    caught wherever it appears as an identifier (see :func:`name_tells`).
    """
    tells = list(TELLS) + name_tells(names)
    pattern = re.compile(rf"[^.\n]*(?:{'|'.join(tells)})[^.\n]*[.\n]?", re.IGNORECASE)
    out = pattern.sub("", text)
    return re.sub(r"\n{3,}", "\n\n", out).strip() + "\n"


def removed_share(text: str, names=()) -> float:
    """Share of characters blinding removed: on baseline answers, which cannot hold a real tell,
    this is the false-positive rate of the blinding."""
    if not text.strip():
        return 0.0
    return max(0.0, 1 - len(blind(text, names).strip()) / len(text.strip()))

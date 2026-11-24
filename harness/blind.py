"""Remove what gives the arm away before an answer reaches a judge or a human rater.

Adapted from ai-pm-skills' judge_answers.redact/blind: any sentence that mentions a skill,
a plugin, a skill file, a tool restriction or a skill name is dropped, since such sentences
appear almost only in answers written with a skill loaded.
"""

from __future__ import annotations

import re

TELLS = [
    r"\bskills?\b",
    r"\bplugins?\b",
    r"\bSKILL\.md\b",
    r"\b(?:Write|Bash|Edit) tool\b",
    r"\b(?:references|templates|skills|agents|commands)/[\w./-]+",
    r"\bsub-?agents?\b",
    r"(?<![\w/])/[a-z][a-z0-9-]{2,}\b(?=\s|$|[.,;:)])",  # a slash command such as /create-prd
]


def blind(text: str, names: list[str] | tuple[str, ...] = ()) -> str:
    """``text`` with every sentence or line that carries a tell removed.

    ``names`` are skill, plugin and agent names from every arm, so a name from any repo is
    dropped wherever it appears. Short or generic names (under 4 characters) are ignored.
    """
    tells = list(TELLS) + [
        rf"\b{re.escape(n)}\b" for n in sorted({n for n in names if len(n) >= 4}, key=len, reverse=True)
    ]
    pattern = re.compile(rf"[^.\n]*(?:{'|'.join(tells)})[^.\n]*[.\n]?", re.IGNORECASE)
    out = pattern.sub("", text)
    return re.sub(r"\n{3,}", "\n\n", out).strip() + "\n"

"""Remove what gives the arm away before an answer reaches a judge or a human rater.

Adapted from ai-pm-skills' judge_answers.redact/blind. An answer written with a skill loaded can
say so ("following the create-prd skill"), name a skill file, or show the sandbox ("I didn't save
this to a file"). Each such sentence is dropped; when the tell sits inside parentheses, only the
parenthetical goes. Sentences end at . ! or ? followed by a space or the end of a line, so
decimals (€0.06) never split a sentence.

Over-blinding is a bias too: a rule that deletes ordinary PM content removes substance from both
arms. The rules therefore match tool-like phrasing, and ``removed_share`` measures how much of
the baseline (which holds no real tell) each run of the rules removes.
"""

from __future__ import annotations

import re

_CI = [  # case-insensitive
    # A skill or plugin named as such: "this skill", "the `create-prd` skill", "via the pm-toolkit plugin".
    r"\b(?:this|that|my|these|those)\s+(?:skill|plugin)s?\b",
    r"\b(?:the|a|using|via|per|loaded|following)\s+(?:the\s+)?(?:`[^`\n]+`|\w+[-:][\w:-]*)\s+(?:skill|plugin)s?\b",
    r"\b(?:skill|plugin)s?\s+(?:file|tool|loaded|instructions?|template|guidance|says|recommends|suggests)\b",
    r"\bSKILL\.md\b",
    r"\bplugin\.json\b",
    r"\bsub-?agents?\b",
    # The sandbox showing through: the agent could not, or chose not to, save a file.
    r"\b(?:can(?:no|')t|could(?:n't| not)|unable to|not able to)\s+(?:save|write|create|attach)\b",
    r"\b(?:didn't|did not|haven't|have not|won't|will not)\s+(?:be\s+)?(?:save|saved|write|written|create|created)\b",
    r"\bto a file\b",
    r"\b(?:save|write|export)\s+(?:this|it)\s+(?:to|as)\b",
    r"\b(?:file|write) (?:access|permission)s?\b",
    r"\bpermission to (?:write|create|save)\b",
    r"\b(?:bash|shell|scripts?)\s+(?:isn't|is not|aren't|are not)\s+(?:available|permitted|allowed)\b",
    r"\bdisabled in this (?:session|environment)\b",
    r"\bpaste (?:it|this) into (?:a|your) file\b",
    r"`[\w./-]+\.(?:md|py|json|csv|ya?ml|txt|docx|pdf)`",  # a file name in backticks
    r"(?<![\w/])/[a-z][a-z0-9]*-[a-z0-9-]+\b",  # a slash command such as /create-prd
    r"`/[a-z][\w-]*`",
]
_CS = [  # case-sensitive: these words are ordinary in lower case
    r"\b(?:Skill|Write|Bash|Edit|Task|Read) tool\b",
    r"\b(?:references|templates|skills|agents|commands)/[\w./-]*\.\w+",
]
TELLS = _CI + _CS
# A sentence ends at . ! or ?, possibly followed by closing marks (**, ), quotes), then a space
# or the end of the line. A dot between digits (€0.06) is not an end.
_END = re.compile(r"[.!?][*_)\]\"'”’]*(?=\s|$)")
_PAREN = re.compile(r"\s*\([^()\n]*\)")
_RESIDUE = re.compile(r"^[\s*_`)(\[\]#>:;,.\-–—|]*$")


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


def _compile(names):
    ci = re.compile("|".join(_CI + name_tells(names)), re.IGNORECASE)
    cs = re.compile("|".join(_CS))
    return lambda s: bool(ci.search(s) or cs.search(s))


def _sentences(line: str) -> list[str]:
    out, start = [], 0
    for m in _END.finditer(line):
        out.append(line[start : m.end()].strip())
        start = m.end()
    out.append(line[start:].strip())
    return [s for s in out if s]


def _clean_sentence(sentence: str, has_tell) -> str:
    """The sentence without its tells: a tell inside parentheses removes the parenthetical only;
    anywhere else it removes the sentence."""
    if not has_tell(sentence):
        return sentence
    without = _PAREN.sub(lambda m: "" if has_tell(m.group(0)) else m.group(0), sentence)
    return "" if has_tell(without) else without


def blind(text: str, names: list[str] | tuple[str, ...] = ()) -> str:
    """``text`` with every tell removed (see the module docstring).

    ``names`` are skill, plugin and agent names from every arm, caught wherever they appear as
    identifiers (see :func:`name_tells`).
    """
    has_tell = _compile(names)
    lines = []
    for line in text.split("\n"):
        if not has_tell(line):
            lines.append(line)
            continue
        kept = [s for s in (_clean_sentence(s, has_tell) for s in _sentences(line)) if s]
        out = " ".join(kept)
        if out.count("**") % 2:  # a bold span cut in half
            out = out.replace("**", "")
        if not _RESIDUE.match(out):
            lines.append(out)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"


def removed_share(text: str, names=()) -> float:
    """Share of characters blinding removed: on baseline answers, which cannot hold a real tell,
    this is the false-positive rate of the blinding."""
    if not text.strip():
        return 0.0
    return max(0.0, 1 - len(blind(text, names).strip()) / len(text.strip()))

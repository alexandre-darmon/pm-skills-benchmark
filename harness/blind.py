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

_I = r"\bI(?:'ve|'m|'ll| have| am| will)?\s+"  # first person: the agent talking about itself
_CI = [  # case-insensitive
    # A skill or plugin named as such: "using this skill", "the `create-prd` skill", "via the
    # pm-execution:create-prd skill". Bare "these skills" or "a cross-functional skill" are PM words.
    r"\b(?:use|used|using|via|per|follow|followed|following|with|from|loaded)\s+(?:this|that|my|these|those)\s+"
    r"(?:skill|plugin)s?\b",
    r"\b(?:this|that|my)\s+(?:skill|plugin)(?:'s)?\s+(?:template|format|structure|guidance|instructions|workflow"
    r"|recommends|suggests|asks|requires|says)\b",
    r"\b(?:the|a|using|via|per|loaded|following)\s+(?:the\s+)?(?:`[^`\n]+`|\w[\w-]*:[\w:-]+)\s+(?:skill|plugin)s?\b",
    # A hyphenated name used as a tool, singular: "followed the create-prd skill's template", "drafted with
    # the pm-execution plugin" (but "with the cross-functional skills" is left alone).
    r"\b(?:used|using|via|per|loaded|followed|following|ran|invoked|applied|applying|with)\s+(?:the\s+)?"
    r"\w+(?:-\w+)+\s+(?:skill|plugin)(?:'s)?(?![\w-])",
    # "the skill's template", "the skills' reference files", "the skill asks", "following the skill"
    r"\b(?:the|this|that)\s+(?:skill|plugin)(?:'s\b|s'(?!\w)|\s+(?:asks|asked|says|notes|recommends|suggests"
    r"|requires|template|guidance|format|structure|instructions|workflow)\b)",
    # The agent saying which skills it ran: "I loaded both skills", "I ran the five skills", "the skills I loaded"
    _I + r"(?:\w+\s+){0,3}?(?:load|loaded|ran|run|used|applied|followed|invoked)\b[^.\n]{0,40}?(?<!\ba\s)\bskills?\b"
    r"(?![\w-]|\s+(?:gaps?|audits?|inventory|matrix|assessments?|mapping)\b)",  # not "a skills gap", "skills inventory"
    r"\bskills?\s+I\s+(?:used|loaded|ran|followed|applied|invoked)\b",
    # A skill as a source or an actor: "the probe skill's habits", "the two skills' templates",
    # "from the teardown skill", "of the launch-checklist skill", "the PoL skills fit", "the skill wants"
    r"\b(?:the|this|that|both|two|three|four|five|six|[\w-]+-[\w-]+|`[^`\n]+`)\s+(?:[\w-]+\s+)?skill(?:'s|s')(?=\s)",
    r"\b(?:from|of|in|per|by)\s+the\s+[\w-]+\s+skill\b(?![\w-]|\s+(?:sets?|mix|gaps?|levels?|matrix|base)\b|,)",
    r"\b(?:the|this|that)\s+(?:[\w-]+\s+){0,2}?skills?\s+(?:wants|wanted|calls|expects|treats|fits?\s+(?:this|here)"
    r"|(?:aren't|isn't|weren't|wasn't)\s+(?:needed|run|loaded|used))\b",
    r"\b(?:per|following|using|from|via)\s+the\s+(?:skill|plugin)s?\b",
    r"\b(?:skill|plugin)s?\s+(?:file|tool|loaded|instructions?|template|guidance|says|recommends|suggests)\b",
    r"\bSKILL\.md\b",
    r"\bplugin\.json\b",
    r"\bsub-?agents?\b",
    # The sandbox showing through, always in the first person ("I didn't save this to a file"), so
    # that ordinary content such as "the vendor will not save prompts" is never touched.
    _I + r"(?:can(?:no|')t|could(?:n't| not)|did(?:n't| not)|have(?:n't| not)|won't|will not|was unable to"
    r"|am unable to|am not able to)\s+(?:be\s+)?(?:save|saved|write|written|create|created|attach|export)\b",
    _I + r"can\s+(?:also\s+)?(?:save|write|export)\s+(?:this|it)\b",
    _I + r"(?:(?:do not|don't) have|have no|lack)\s+(?:any\s+)?(?:file|write) (?:access|permissions?)\b",
    r"\b(?:no|without)\s+(?:file|write) (?:access|permissions?)\s+(?:here|in this (?:session|environment|sandbox))\b",
    r"\bpermission to (?:write|create|save) (?:files?|to disk)\b",
    r"\b(?:bash|shell|scripts?)\s+(?:isn't|is not|aren't|are not)\s+(?:available|permitted|allowed)\b",
    r"\bdisabled in this (?:session|environment)\b",
    r"\bpaste (?:it|this) into (?:a|your) file\b",
    # A PM tool's saved memory or context: "I didn't pull memory files", "your PM Copilot memory"
    _I + r"(?:did(?:n't| not)|have(?:n't| not)|had(?:n't| not)|could(?:n't| not))\s+(?:\w+\s+)?(?:load|read|pull"
    r"|open|access|have|find|use)\b[^.\n]{0,40}?\b(?:memory|saved\s+(?:[\w-]+\s+)?profile"
    r"|(?:profile|tracker|context)(?:\s+or\s+[\w-]+)?\s+(?:files?|state))\b",
    r"\b(?:your|my)\s+(?:PM\s+Copilot\s+)?memory\s+(?:profile|files?)\b|\b(?:your|my)\s+PM\s+Copilot\s+memory\b",
    r"\b(?:did(?:n't| not)|have(?:n't| not))\s+(?:\w+\s+)?(?:load|read|pull|open|use)\b[^.\n]{0,40}?"
    r"\b(?:template|memory|reference|context|profile)\s+files?\b",  # "did not read any template or memory files"
    r"\b(?:paths?|files?|tools?|scripts?|they|it)\s+(?:weren't|wasn't|aren't|isn't|(?:is|are|was|were)\s+not)"
    r"\s+available\s+in\s+this\s+(?:environment|session|sandbox)\b",
    r"\*\*[A-Z][\w-]*\s+skill:\*\*",  # "**Briefings skill:** I used it only as a check"
    r"`/[\w-]*(?:prd|skill)[\w-]*`",  # a PRD or skill command in backticks (`/refund-requests` is an API path)
    r"`[\w./-]+\.md`",  # a Markdown file in backticks (a template or skill file)
    r"(?<![\w/`])\b[\w-]+\.md\b",  # a bare Markdown file name
    # Slash commands are caught by name (name_tells): a generic /a-b rule would catch API paths.
]
_CS = [  # case-sensitive: these words are ordinary in lower case
    r"\b(?:Skill|Write|Bash|Edit|Task|Read) tool\b",
    # The agent saying it saved or wrote something to a file ("Phase I exports ... as a file" is content).
    _I + r"(?:[\w']+\s+){0,3}?(?:save[ds]?|saving|write|wrote|written|put|export(?:ed)?)\b[^.\n]*\b(?:to|into|as)"
    r" a (?:local )?file\b",
    r"\b(?:references|templates|skills|agents|commands)/[\w./-]*\.\w+",
]
TELLS = _CI + _CS
# Status and phase markers a skill asks for ("STATUS: DONE_WITH_CONCERNS.", "[Sprint: Phase 5/6, Validate]"):
# removed where they stand, so that the concern that follows them is kept.
_MARKERS = re.compile(
    r"[*_`]*\bSTATUS:\s*[*_`]*\s*(?:DONE_WITH_CONCERNS|DONE|BLOCKED|NEEDS_CONTEXT)\b[*_`]*[.:]?[*_`]*\s*"
    r"|[*_]*\[Sprint: Phase [^\]\n]*\][*_]*\s*"
)
# A sentence ends at . ! or ?, possibly followed by closing marks (**, ), quotes), then a space
# or the end of the line. A dot between digits (€0.06) is not an end.
_END = re.compile(r"[.!?][*_)\]\"'”’]*(?=\s|$)")
_PAREN = re.compile(r"\s*\([^()\n]*\)")
_RESIDUE = re.compile(r"^[\s*_`)(\[\]#>:;,.\-–—|]*$")


# Names that are not PM vocabulary: repo or plugin ids ("phuryn-pm-skills", "pm-execution"),
# PRD-writing skills ("create-prd"), anything named after skills.
STRONG_NAME = re.compile(r"(?:^|-)pm(?:-|$)|prd|skills?(?:-|$)|^bench-")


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
        out += [rf"`{e}`", rf"(?<![\w-])/{e}\b", rf"[\w-]:{e}\b", rf"\b{e}\.md\b",
                rf"(?<![\w-]){e}\s+(?:skill|plugin|agent)s?\b"]  # "the pre-mortem skill" names it  # fmt: skip
        if STRONG_NAME.search(n):  # cannot be an ordinary PM word: a tell even as a bare word
            out.append(rf"(?<![\w-]){e}(?![\w-])")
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
    for line in (_MARKERS.sub("", raw) if _MARKERS.search(raw) else raw for raw in text.split("\n")):
        if not has_tell(line):
            lines.append(line)
            continue
        if line.lstrip().startswith("|"):  # a table row: blank the cell, keep the row and its columns
            cells = line.split("|")
            lines.append("|".join(" " if has_tell(c) else c for c in cells))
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

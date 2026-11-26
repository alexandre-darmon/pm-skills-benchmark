"""The figures of PRD §6.2 as self-contained SVG files in the author's visual identity (the
fifth only when a skills-forced arm exists).

1. PM Index: per repo, Claude alone (white circle) and Claude with the repo (violet dot) on the
   0-100 scale, the 95 % interval of the gain as a band, and the numbers in columns (the
   signature image);
2. task heatmap: repos × tasks, cell = gain on that task in points out of 10, from red (below
   Claude alone) through a light gray (no difference) to green (above), value in every cell;
3. quality vs cost: gain against fresh-token overhead, the 3× guardrail dashed;
4. trigger rate vs gain;
5. skills forced: per repo, the gain with its mapped skills forced next to its gain as installed.

The style is the one of the author's other repos (ai-pm-skills): a light card with a lavender
glow, Geist for text, Geist Mono for labels, ink #0A0A0A and violet #8C52EE. With fontTools and
the Geist TTFs (``make fonts``, or a folder in $PMSB_FONTS), text is outlined so it renders the
same everywhere, GitHub included; without them it falls back to <text> in Geist or the system
font. No plotting dependency. Every mark carries a <title> tooltip and every chart has a table
twin in summary.md.
"""

from __future__ import annotations

import html
import math
import os
import re
from pathlib import Path
from typing import ClassVar

ROOT = Path(__file__).resolve().parent.parent
# Names used by earlier versions: removed when the figures are written again.
OLD_FIGURES = ("1-win-rate.svg", "4-trigger-vs-win.svg", "1-gain.svg", "2-quality-vs-cost.svg", "3-task-heatmap.svg")
FONT_FILES = {"sans": "Geist-Regular.ttf", "medium": "Geist-Medium.ttf", "mono": "GeistMono-Regular.ttf"}
FONT_DIR_ENV = "PMSB_FONTS"
FONT_DIR = ROOT / ".cache" / "fonts"

INK, MUTED, FAINT, BORDER, VIOLET, WHITE = "#0A0A0A", "#5F5F66", "#6B6B70", "#E3E1E8", "#8C52EE", "#FFFFFF"
W, MARGIN = 1280, 56
# Diverging scale for gains: green above Claude alone, red below, a light gray around zero. The
# red leans orange and the green leans teal, so the two ends stay apart for most colour-blind
# readers; the value is written in every cell all the same.
ABOVE = ("#CDEBDF", "#8CCFB5", "#2E9C7A", "#17785F")
BELOW = ("#F6D3CC", "#EE9C8E", "#D9583F", "#B03A2B")
ORANGE = BELOW[2]  # a repo worse than Claude alone, in every figure
MID = "#E6E3EA"


def _num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _esc(s) -> str:
    return html.escape(str(s), quote=True)


def _pts(v: float, digits: int | None = 1) -> str:
    """A gain in points, signed; zero (and anything that rounds to it) without a sign. ``digits=None``:
    one decimal under 1 point, none above, as in the summary tables (so -0.2 never prints as 0)."""
    if digits is None:
        digits = 1 if abs(round(v, 1)) < 1 else 0  # float noise just under 1 is a whole point
    text = f"{v:+.{digits}f}"
    return text[1:] if float(text) == 0 else text


# ── text: outlined Geist when available, <text> otherwise ─────────────────────


class _Outlined:
    def __init__(self, path: Path):
        from fontTools.ttLib import TTFont  # noqa: PLC0415 (optional dependency)

        self.font = TTFont(path)
        self.glyphs, self.cmap = self.font.getGlyphSet(), self.font.getBestCmap()
        self.upem = self.font["head"].unitsPerEm
        self.fallback = self.cmap.get(ord("?"))

    def width(self, s: str, size: float) -> float:
        return sum(self.glyphs[self.cmap.get(ord(c), self.fallback)].width for c in s) * size / self.upem

    def __call__(self, s: str, x: float, y: float, size: float, fill: str, anchor: str = "start") -> str:  # noqa: PLR0917
        from fontTools.pens.svgPathPen import SVGPathPen  # noqa: PLC0415
        from fontTools.pens.transformPen import TransformPen  # noqa: PLC0415

        x -= {"start": 0, "middle": self.width(s, size) / 2, "end": self.width(s, size)}[anchor]
        scale = size / self.upem
        pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        for ch in s:
            glyph = self.glyphs[self.cmap.get(ord(ch), self.fallback)]
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
            x += glyph.width * scale
        return f'<path d="{pen.getCommands()}" fill="{fill}"/>'


class _Plain:
    FAMILY: ClassVar[dict] = {"sans": "Geist, system-ui, sans-serif", "medium": "Geist, system-ui, sans-serif",
              "mono": '"Geist Mono", ui-monospace, monospace'}  # fmt: skip

    def __init__(self, kind: str):
        self.kind = kind

    def width(self, s: str, size: float) -> float:
        return len(s) * size * (0.6 if self.kind == "mono" else 0.54)

    def __call__(self, s: str, x: float, y: float, size: float, fill: str, anchor: str = "start") -> str:  # noqa: PLR0917
        weight = ' font-weight="500"' if self.kind == "medium" else ""
        return (
            f'<text x="{x:.1f}" y="{y:.1f}" font-family=\'{self.FAMILY[self.kind]}\' font-size="{size}"{weight} '
            f'fill="{fill}" text-anchor="{anchor}">{_esc(s)}</text>'
        )


def fonts(folder: Path | None = None) -> dict:
    """{"sans", "medium", "mono"}: outlined Geist if fontTools and the three TTFs are there."""
    folder = Path(folder or os.environ.get(FONT_DIR_ENV) or FONT_DIR)
    try:
        if all((folder / f).is_file() for f in FONT_FILES.values()):
            return {k: _Outlined(folder / f) for k, f in FONT_FILES.items()}
    except ImportError:
        pass
    return {k: _Plain(k) for k in FONT_FILES}


# ── the card ──────────────────────────────────────────────────────────────────


LOGO_FILE = Path(__file__).resolve().parent.parent / "docs" / "assets" / "logo-light.svg"
LOGO_H = 15  # px: small, so a figure shared on its own still says whose it is


def _logo(h: int, width: int = W) -> str:
    """The author's light-mode wordmark, bottom right of the card; nothing if the file is absent."""
    try:
        svg = LOGO_FILE.read_text(encoding="utf-8")
    except OSError:
        return ""
    view = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S)
    if not view or not inner:
        return ""
    scale = LOGO_H / float(view[2])
    x, y = width - MARGIN + 16 - float(view[1]) * scale, h - 22 - LOGO_H
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.4f})" aria-label="alex darmon">{inner[1]}</g>'


def _card(h: int, label: str, body: list[str], width: int = W) -> str:
    return "".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {h}" width="{width}" height="{h}"'
            f' role="img" aria-label="{_esc(label)}"><title>{_esc(label)}</title>',
            f'<rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" rx="16" fill="#F4F2F5" stroke="#E6E3EA"/>',
            f'<defs><radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="{width + 40}" cy="-60" r="760">'
            '<stop offset="0" stop-color="#E0DFF0"/><stop offset="0.55" stop-color="#E9E7F2" stop-opacity="0.6"/>'
            '<stop offset="1" stop-color="#F4F2F5" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="r"><rect width="{width}" height="{h}" rx="16"/></clipPath></defs>',
            f'<rect width="{width}" height="{h}" fill="url(#glow)" clip-path="url(#r)"/>',
            *body,
            _logo(h, width),
            "</svg>\n",
        ]
    )


def _head(f, eyebrow: str, title: str, subtitle: str | None = None) -> list[str]:
    out = [f["mono"](eyebrow, MARGIN, 56, 18, FAINT), f["medium"](title, MARGIN, 100, 30, INK)]
    if subtitle:  # the finding, in one line under the title
        out.append(f["sans"](subtitle, MARGIN, 134, 16, MUTED))
    return out


def _notes(f, lines: list[str], y: float) -> list[str]:
    return [f["sans"](line, MARGIN, y + 24 * i, 14, MUTED) for i, line in enumerate(lines)]


def _short(repo: str, n: int = 36) -> str:
    """A repo name that fits: a long "owner/name-by-author" first drops its "-by-…" tail, then is cut."""
    if len(repo) > n and "-by-" in repo:
        repo = repo[: repo.index("-by-")] + "…"
    return repo if len(repo) <= n else repo[: n - 1] + "…"


def _eyebrow(meta: dict | None) -> str:
    meta = meta or {}
    parts = [p for p in (f"edition {meta['edition']}" if meta.get("edition") else None, meta.get("executor"),
                         f"judge {meta['judge']}" if meta.get("judge") else None,
                         f"{meta['runs']} runs per task" if meta.get("runs") else None) if p]  # fmt: skip
    return " · ".join(["pm-skills-benchmark", *parts])


# ── 1. PM Index ───────────────────────────────────────────────────────────────


GROUPS = {
    "yes": "Better than Claude alone",
    "tie": "Can't be told apart from Claude alone",
    "no": "Worse than Claude alone",
}
GREY = "#8E8A99"  # a repo that is not told apart from Claude alone: no colour, no claim


def _group(r: dict) -> str:
    v = str(r.get("beats_baseline") or "")
    return v if v in GROUPS else "n/a"


def _tone(r: dict) -> str:
    return {"yes": VIOLET, "no": ORANGE}.get(_group(r), GREY)


def _colour_note(rows: list[dict]) -> str:
    """The colour key of the verdict colours, naming only the groups present."""
    words = {"yes": "Violet: better than Claude alone", "tie": "Gray: can't be told apart from it",
             "no": "Red: worse than Claude alone", "n/a": "Gray: no verdict (under 3 tasks)"}  # fmt: skip
    seen = [g for g in ("yes", "tie", "no", "n/a") if any(_group(r) == g for r in rows)]
    return ". ".join(dict.fromkeys(words[g] for g in seen)) + "."


def _axis(values, lo_floor: float = -10.0, hi_floor: float = 20.0, step: float = 10.0) -> tuple[float, float]:
    vals = [v for v in values if v is not None]
    lo = min(lo_floor, step * math.floor(min(vals, default=0) / step))
    hi = max(hi_floor, step * math.ceil(max(vals, default=0) / step))
    return lo, hi


def pm_index(repos: list[dict], meta: dict | None = None, f=None) -> str:
    """Per repo, the gain over Claude alone in PM Index points with its 95% range, grouped by verdict
    (better / can't be told apart / worse), Claude alone as the line at 0. Order inside a group is
    the gain's, not a rank: repos whose ranges overlap are not ranked apart (PRD §5.7)."""
    f = f or fonts()
    rows = [r for r in repos if _num(r.get("gain")) is not None]
    groups = [g for g in ("yes", "tie", "no", "n/a") if any(_group(r) == g for r in rows)]
    row_h, head_h, top, label_w = 34, 40, 196, 330
    cols = [W - MARGIN - 330, W - MARGIN - 250]  # index, gain [range]
    x0, x1 = MARGIN + label_w, cols[0] - 50
    lo, hi = _axis([10 * _num(r.get(k)) for r in rows for k in ("gain_low", "gain_high", "gain")
                    if _num(r.get(k)) is not None])  # fmt: skip
    body_h = len(rows) * row_h + len(groups) * head_h
    base = next((10 * _num(r["baseline_score"]) for r in rows if _num(r.get("baseline_score")) is not None), None)
    beats = sum(1 for r in rows if _group(r) == "yes")
    notes = [
        "PM Index: mean score out of 100 on each task's strict 10-criterion rubric, each task counting once.",
        "A criterion counts only when the blind judge quotes the passage of the answer that proves it.",
        "Bar: likely range (95%), where the gain would probably fall on another set of similar tasks.",
        "Better: the whole range is above 0, with 3 tasks or more. Order inside a group is not a rank.",
    ]
    if any(str(r.get("flags") or "") for r in rows):
        notes.append("Flag: cost or latency above 3× Claude alone.")
    h = top + body_h + 92 + 24 * len(notes)

    def sx(v):
        return x0 + (x1 - x0) * (max(lo, min(hi, v)) - lo) / (hi - lo)

    title = "PM Index: gain over Claude alone"
    sub = (f"{beats} of {len(rows)} repos measurably better than Claude alone"
           + (f" (PM Index {base:.0f}/100)" if base is not None else "") + ".")  # fmt: skip
    out = _head(f, _eyebrow(meta), title, sub)
    v = lo
    while v <= hi:
        zero = v == 0
        dash = ' stroke-dasharray="4 3"' if zero else ""
        out.append(f'<path d="M{sx(v):.1f} {top - 18}V{top + body_h - 6}" stroke="{FAINT if zero else BORDER}"'
                   f' stroke-width="{1.4 if zero else 1}"{dash}/>')  # fmt: skip
        out.append(f["mono"](_pts(v, 0), sx(v), top - 26, 12, FAINT, "middle"))
        v += 10
    if base is not None:
        out.append(f["mono"](f"Claude alone · {base:.0f}", sx(0) + 6, top + body_h + 12, 12, FAINT))
    for x, t in zip(cols, ("index", "gain  [95% range]"), strict=True):
        out.append(f["mono"](t, x, top - 26, 12, FAINT))
    y = top
    for g in groups:
        members = [r for r in rows if _group(r) == g]
        out.append(f["mono"](f"{GROUPS.get(g, 'No verdict')} ({len(members)})", MARGIN, y + 24, 12.5,
                             VIOLET if g == "yes" else FAINT))  # fmt: skip
        out.append(f'<path d="M{MARGIN} {y + 32}H{W - MARGIN}" stroke="{BORDER}" stroke-width="1"/>')
        y += head_h
        for r in members:
            cy = y + 17
            gain, glo, ghi = 10 * _num(r["gain"]), _num(r.get("gain_low")), _num(r.get("gain_high"))
            tone = _tone(r)
            out.append(f["mono"](_short(r["repo"]), MARGIN, cy + 5, 13.5, INK))
            if glo is not None and ghi is not None:
                a, b = sx(10 * glo), sx(10 * ghi)
                out.append(f'<rect x="{min(a, b):.1f}" y="{cy - 6}" width="{max(2.0, abs(b - a)):.1f}" height="12"'
                           f' rx="6" fill="{tone}" fill-opacity="0.16"><title>likely range (95%):'
                           f" {_pts(10 * glo, None)} to {_pts(10 * ghi, None)}</title></rect>")  # fmt: skip
            out.append(f'<circle cx="{sx(gain):.1f}" cy="{cy}" r="7" fill="{tone}" stroke="{WHITE}" stroke-width="2">'
                       f"<title>{_esc(r['repo'])}: {_pts(gain, None)}</title></circle>")  # fmt: skip
            score = _num(r.get("score"))
            out.append(f["mono"]("—" if score is None else f"{10 * score:.0f}", cols[0], cy + 5, 13, INK))
            interval = "" if glo is None or ghi is None else f"  [{_pts(10 * glo, None)}, {_pts(10 * ghi, None)}]"
            flags = [x for x in str(r.get("flags") or "").split(";") if x]
            out.append(f["mono"](f"{_pts(gain, None)}{interval}" + (f"  {'+'.join(flags)} flag" if flags else ""),
                                 cols[1], cy + 5, 13, VIOLET if g == "yes" else INK))  # fmt: skip
            y += row_h
    ly = top + body_h + 40
    lx = MARGIN
    for g, colour, text in (("yes", VIOLET, "better than Claude alone"), ("tie", GREY, "can't be told apart"),
                            ("no", ORANGE, "worse than Claude alone"), ("n/a", GREY, "no verdict")):  # fmt: skip
        if g in groups:
            out += [f'<circle cx="{lx + 6}" cy="{ly}" r="7" fill="{colour}"/>',
                    f["sans"](text, lx + 20, ly + 5, 14, MUTED)]  # fmt: skip
            lx += 34 + f["sans"].width(text, 14)
    out += [
        f'<rect x="{lx}" y="{ly - 6}" width="34" height="12" rx="6" fill="{GREY}" fill-opacity="0.16"/>',
        f["sans"]("likely range (95%)", lx + 42, ly + 5, 14, MUTED),
    ]
    out += _notes(f, notes, ly + 40)
    return _card(h, "Gain over Claude alone per repo, grouped by verdict", out)


# ── 2. task heatmap ───────────────────────────────────────────────────────────


def _diverging(g: float) -> tuple[str, bool]:
    """(fill, strong) for a gain in points out of 10: gray within one criterion in one run (±0.34),
    then four steps per side (under 1, 2, 3 points and beyond), green above Claude alone, red
    below. ``strong`` steps take white text."""
    if abs(g) < 0.34:
        return MID, False
    step = 0 if abs(g) < 1 else 1 if abs(g) < 2 else 2 if abs(g) < 3 else 3
    return (ABOVE if g > 0 else BELOW)[step], step >= 2


def _task_name(task: str, names: dict | None) -> str:
    return (names or {}).get(task) or task


def task_heatmap(
    repos: list[dict], per_task: list[dict], meta: dict | None = None, f=None, fired: dict | None = None
) -> str:
    """Gain per repo and task (held-out tasks pooled as one column), with Claude alone's index on
    top, the mean over the repos and the count above / below at the bottom, columns sorted by that
    mean, and a dot where a skill of the repo fired on its own."""
    f = f or fonts()
    fired = fired or {}
    arms = [r["arm"] for r in repos]
    cell = {(g["arm"], g["task"]): g for g in per_task if g["arm"] in arms}
    tasks = sorted({g["task"] for g in cell.values()})

    def mean(t):
        vals = [_num(cell[(a, t)]["gain"]) for a in arms if (a, t) in cell and _num(cell[(a, t)]["gain"]) is not None]
        return sum(vals) / len(vals) if vals else None

    means = {t: mean(t) for t in tasks}
    tasks.sort(key=lambda t: (t == "held-out", -(means[t] if means[t] is not None else -99), t))
    label_w, top, ch = 330, 196, 34
    cw = max(48, min(76, (W - 2 * MARGIN - label_w) / max(1, len(tasks))))
    n_rows = len(repos) + 3  # Claude alone, the repos, the mean and the count
    h = top + n_rows * ch + 24 + 150
    worst = min((t for t in tasks if means[t] is not None), key=lambda t: means[t], default=None)
    best = max((t for t in tasks if means[t] is not None), key=lambda t: means[t], default=None)
    sub = None
    if best and worst and best != worst:
        sub = (f"Columns sorted by the mean over the {len(repos)} repos: best on {best}"
               f" ({_pts(10 * means[best], None)}), worst on {worst} ({_pts(10 * means[worst], None)}).")  # fmt: skip
    out = _head(f, _eyebrow(meta), "Gain over Claude alone, task by task", sub)
    for j, t in enumerate(tasks):
        out.append(f["mono"](t, MARGIN + label_w + j * cw + cw / 2, top - 14, 12, FAINT, "middle"))

    def box(x, y, fill, text, color, tip, stroke=""):  # noqa: PLR0917
        out.append(f'<rect x="{x + 2:.1f}" y="{y + 2}" width="{cw - 4:.1f}" height="{ch - 4}" rx="6" fill="{fill}"'
                   f"{stroke}><title>{_esc(tip)}</title></rect>")  # fmt: skip
        out.append(f["mono"](text, x + cw / 2, y + 21, 13, color, "middle"))

    # Claude alone's own index on each task: the reference every cell below is measured against.
    out.append(f["mono"]("Claude alone (index)", MARGIN, top + 21, 13.5, MUTED))
    for j, t in enumerate(tasks):
        refs = [_num(cell[(a, t)].get("baseline")) for a in arms if (a, t) in cell]
        ref = next((v for v in refs if v is not None), None)
        if ref is not None:
            box(MARGIN + label_w + j * cw, top, WHITE, f"{10 * ref:.0f}", MUTED, f"Claude alone on {t}: {10 * ref:.0f}",
                f' stroke="{BORDER}"')  # fmt: skip
    for i, r in enumerate(repos):
        y = top + (i + 1) * ch
        out.append(f["mono"](_short(r["repo"]), MARGIN, y + 21, 13.5, INK))
        for j, t in enumerate(tasks):
            c = cell.get((r["arm"], t))
            g = _num(c["gain"]) if c else None
            if g is None:
                continue
            fill, strong = _diverging(g)
            score, base = _num(c.get("score")), _num(c.get("baseline"))
            tip = f"{r['repo']} on {t}: {_pts(10 * g, 0)} points" + (
                f" ({10 * score:.0f} vs {10 * base:.0f} for Claude alone)" if score is not None and base is not None
                else "")  # fmt: skip
            n = fired.get((r["arm"], t), 0)
            if n:
                tip += f"; a skill fired in {n} run{'s' if n > 1 else ''}"
            cx = MARGIN + label_w + j * cw
            box(cx, y, fill, _pts(10 * g, 0), WHITE if strong else INK, tip)
            if n:
                out.append(f'<circle cx="{cx + cw - 9:.1f}" cy="{y + 9}" r="3.2" fill="{INK}" stroke="{WHITE}"'
                           f' stroke-width="1.2"><title>{_esc(tip)}</title></circle>')  # fmt: skip
    y = top + (len(repos) + 1) * ch + 12
    out.append(f'<path d="M{MARGIN} {y - 6}H{W - MARGIN}" stroke="{BORDER}" stroke-width="1"/>')
    out.append(f["mono"](f"Mean of {len(repos)} repos", MARGIN, y + 21, 13.5, INK))
    out.append(f["mono"]("Better / worse", MARGIN, y + ch + 21, 13.5, MUTED))
    for j, t in enumerate(tasks):
        cx = MARGIN + label_w + j * cw
        if means[t] is not None:
            fill, strong = _diverging(means[t])
            box(cx, y, fill, _pts(10 * means[t], 0), WHITE if strong else INK,
                f"mean gain of the repos on {t}: {_pts(10 * means[t], None)}")  # fmt: skip
        gs = [_num(cell[(a, t)]["gain"]) for a in arms if (a, t) in cell]
        up, down = sum(1 for v in gs if v is not None and v > 0), sum(1 for v in gs if v is not None and v < 0)
        out.append(f["mono"](f"{up}/{down}", cx + cw / 2, y + ch + 21, 12.5, MUTED, "middle"))
    y += 2 * ch + 22
    scale = [BELOW[3], BELOW[2], BELOW[1], BELOW[0], MID, ABOVE[0], ABOVE[1], ABOVE[2], ABOVE[3]]
    for k, fill in enumerate(scale):
        out.append(f'<rect x="{MARGIN + k * 44}" y="{y}" width="40" height="14" rx="4" fill="{fill}"/>')
    out += [f["mono"]("≤-30", MARGIN + 20, y + 32, 12, FAINT, "middle"),
            f["mono"]("0", MARGIN + 4 * 44 + 20, y + 32, 12, FAINT, "middle"),
            f["mono"]("≥+30", MARGIN + 8 * 44 + 20, y + 32, 12, FAINT, "middle"),
            f'<circle cx="{MARGIN + 430}" cy="{y + 7}" r="3.2" fill="{INK}"/>',
            f["sans"]("a skill of the repo fired on its own", MARGIN + 442, y + 12, 14, MUTED)]  # fmt: skip
    out += _notes(f, [
        "PM Index points: the repo's mean score on the task minus Claude alone's. Green: higher, red: lower,",
        "gray: within one criterion in one run (still counted by its sign in better / worse). One cell is 3 runs"
        " against 3: read the columns.",
    ], y + 62)  # fmt: skip
    return _card(h, "Gain over Claude alone, task by task", out)


# ── 3, 4 and 6. scatter plots ─────────────────────────────────────────────────


def _span(values, floor: float = 10.0) -> float:
    """Half-width of a symmetric axis around 0 that holds every value, rounded up to ten points."""
    return 10.0 * math.ceil(max([abs(v) for v in values if v is not None] + [floor]) / 10)


def _ticks(span: float) -> list[float]:
    step = 10.0 if span <= 30 else 20.0 if span <= 60 else 50.0
    n = int(span // step)
    return [i * step for i in range(-n, n + 1)]


def spearman(xs: list[float], ys: list[float]) -> float | None:
    """Rank correlation (ties share their mean rank); None under 3 pairs or with no spread."""
    pairs = [(x, y) for x, y in zip(xs, ys, strict=True) if x is not None and y is not None]
    if len(pairs) < 3:
        return None

    def ranks(vals):
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        out = [0.0] * len(vals)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            for k in range(i, j + 1):
                out[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return out

    rx, ry = ranks([p[0] for p in pairs]), ranks([p[1] for p in pairs])
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry, strict=True))
    vx, vy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    return cov / math.sqrt(vx * vy) if vx and vy else None


def _scatter(points, *, f, meta, xkey, xlabel, xmax, xticks, xfmt, title, notes, vline=None, subtitle=None,
             whiskers=False, xmin=0.0, log=False, highlight=False) -> str:  # fmt: skip
    """One dot per repo: gain over Claude alone (y) against ``xkey`` (x, linear or log). ``whiskers``
    draws each gain's 95% range; ``highlight`` colours only the repos told apart from Claude alone."""
    left, top, plot_h = MARGIN + 60, (196 if subtitle else 150), 380
    right = W - MARGIN - 40
    h = top + plot_h + 80 + 24 * len(notes)
    gains = [None if _num(p.get("gain")) is None else 10 * _num(p.get("gain")) for p in points]  # index points
    ends = [10 * _num(p.get(k)) for p in points for k in ("gain_low", "gain_high") if _num(p.get(k)) is not None]
    span = _span(gains + (ends if whiskers else []))

    def x(v):
        if log:
            a, b = math.log10(xmin), math.log10(xmax)
            return left + (right - left) * (math.log10(max(xmin, min(v, xmax))) - a) / (b - a)
        return left + (right - left) * (min(v, xmax) - xmin) / (xmax - xmin)

    def y(v):
        return top + plot_h * (1 - (v + span) / (2 * span))

    out = _head(f, _eyebrow(meta), title, subtitle)
    for v in _ticks(span):
        out.append(f'<path d="M{left} {y(v):.1f}H{right}" stroke="{BORDER}" stroke-width="1"/>')
        out.append(f["mono"](_pts(v, 0), left - 12, y(v) + 4, 12, FAINT, "end"))
    for v in xticks:
        out.append(f["mono"](xfmt(v), x(v), top + plot_h + 24, 12, FAINT, "middle"))
    out.append(f'<path d="M{left} {y(0):.1f}H{right}" stroke="{FAINT}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    out.append(f["mono"]("Claude alone", right, y(0) - 8, 12, FAINT, "end"))
    if vline is not None:
        out.append(
            f'<path d="M{x(vline):.1f} {top}V{top + plot_h}" stroke="{FAINT}" stroke-width="1.2" '
            'stroke-dasharray="4 3"/>'
        )
        out.append(f["mono"](f"guardrail {xfmt(vline)}", x(vline) + 6, top + plot_h - 8, 12, FAINT))
    out.append(f["mono"]("gain over Claude alone, PM Index points", MARGIN, top - 22, 12, FAINT))
    out.append(f["mono"](xlabel, (left + right) / 2, top + plot_h + 48, 12, FAINT, "middle"))
    dots = []
    for p, yv in zip(points, gains, strict=True):
        xv = _num(p.get(xkey))
        if xv is None or yv is None:
            continue
        dots.append((p, xv, yv, x(xv), y(yv)))
    if whiskers:  # under the dots
        for p, _xv, _yv, cx, _cy in dots:
            lo, hi = _num(p.get("gain_low")), _num(p.get("gain_high"))
            if lo is not None and hi is not None:
                tone = _tone(p) if highlight else VIOLET
                out.append(f'<path d="M{cx:.1f} {y(10 * lo):.1f}V{y(10 * hi):.1f}" stroke="{tone}"'
                           ' stroke-opacity="0.35" stroke-width="3" stroke-linecap="round"/>')  # fmt: skip
    for p, xv, yv, cx, cy in dots:
        tip = f"{p['repo']}: gain {_pts(yv, None)}; {xlabel.split(',')[0].split(':')[0]}: {xfmt(xv)}"
        out.append(  # a surface ring keeps overlapping dots apart
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" fill="{_tone(p) if highlight else VIOLET}" stroke="{WHITE}"'
            f' stroke-width="2"><title>{_esc(tip)}</title></circle>'
        )

    def through(seg, box) -> bool:
        """Whether a leader line runs through a box (sampled along the line)."""
        (x1, y1), (x2, y2) = seg
        return any(box[0] < x1 + (x2 - x1) * i / 24 < box[2] and box[1] < y1 + (y2 - y1) * i / 24 < box[3]
                   for i in range(25))  # fmt: skip

    def clash(box, mine, leader) -> float:
        """How far the box sits over other labels and other repos' dots, plus a penalty when its leader
        crosses one or an earlier leader crosses it: 0 is free, inf is out of the plot."""
        if box[0] < left - 40 or box[2] > right + 4 or box[1] < top - 6 or box[3] > top + plot_h + 6:
            return math.inf
        others = placed + [(d[3] - 10, d[4] - 10, d[3] + 10, d[4] + 10) for k, d in enumerate(dots) if k not in mine]
        area = sum(max(0, min(box[2], b[2]) - max(box[0], b[0])) * max(0, min(box[3], b[3]) - max(box[1], b[1]))
                   for b in others)  # fmt: skip
        crossed = (leader is not None and any(through(leader, b) for b in others)) or any(
            through(seg, box) for seg in leaders
        )
        over_bars = sum(max(0, min(box[2], b[2]) - max(box[0], b[0])) * max(0, min(box[3], b[3]) - max(box[1], b[1]))
                        for k, b in bars.items() if k not in mine)  # fmt: skip
        return area + 8 * over_bars + (1000.0 if crossed else 0.0)

    # Another repo's range bar under a label is an obstacle too.
    bars = {}
    if whiskers:
        for k, (p, _xv, _yv, cx, _cy) in enumerate(dots):
            lo, hi = _num(p.get("gain_low")), _num(p.get("gain_high"))
            if lo is not None and hi is not None:
                bars[k] = (cx - 2, y(10 * hi), cx + 2, y(10 * lo))
    # Dots at one x that overlap (centres under 16 px apart) form a stack: their labels go in one block, listed
    # top to bottom like the dots, so no label sits beside another repo's dot.
    stacks: list[list[int]] = []
    for k in sorted(range(len(dots)), key=lambda k: (round(dots[k][3], 1), dots[k][4])):
        last = stacks[-1][-1] if stacks else None
        if last is not None and abs(dots[last][3] - dots[k][3]) < 1 and dots[k][4] - dots[last][4] < 16:
            stacks[-1].append(k)
        else:
            stacks.append([k])
    placed: list[tuple] = []
    leaders: list[tuple] = []
    for stack in sorted(stacks, key=min):
        labels = [_short(dots[k][0]["repo"], 36) for k in stack]
        lw = max(f["mono"].width(label, 12.5) for label in labels)
        cx, cy = dots[stack[0]][3], (dots[stack[0]][4] + dots[stack[-1]][4]) / 2
        first = cy + 4 - 7.5 * (len(stack) - 1)  # baseline of the first line, 15 px apart, centred on the stack
        prefer_left = cx > left + (right - left) * 0.6  # near the right edge, the left side first
        sides = ("left", "right") if prefer_left else ("right", "left")
        best = None
        near = [(side, shift) for side in sides for shift in (0, 15, -15, 30, -30, 45, -45)]
        far = [(side, shift) for side in sides for shift in (60, -60, 75, -75, 90, -90)]
        for side, shift in near + far:
            x_lo = cx - 14 - lw if side == "left" else cx + 14
            box = (x_lo, first + shift - 11, x_lo + lw, first + shift + 15 * (len(stack) - 1) + 3)
            # Away from its dot, or a block: a leader line says whose label it is.
            ex = x_lo + lw - 3 if side == "left" else x_lo + 3
            leader = ((cx, cy), (ex, (box[1] + box[3]) / 2)) if abs(shift) > 15 or len(stack) > 1 else None
            # Overlap, crossings and distance from the dot all count: a slight graze beats a long leader.
            cost = clash(box, set(stack), leader) + 3 * abs(shift)
            if best is None or cost < best[0]:  # ties keep the earlier slot: the preferred side, nearer first
                best = (cost, side, shift, box, leader)
        _cost, side, shift, box, leader = best
        placed.append(box)
        lx, anchor = (cx - 14, "end") if side == "left" else (cx + 14, "start")
        if leader:
            leaders.append(leader)
            (x1, y1), (x2, y2) = leader
            out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{FAINT}" stroke-width="1"/>')
        for i, label in enumerate(labels):
            out.append(f["mono"](label, lx, first + shift + 15 * i, 12.5, INK, anchor))
    out += _notes(f, notes, top + plot_h + 80)
    return _card(h, title, out)


def quality_vs_cost(repos: list[dict], guardrail: float = 3.0, meta: dict | None = None, f=None) -> str:
    xs = [_num(r.get("token_overhead")) for r in repos]
    xmax = float(math.ceil(max([guardrail * 1.2] + [v * 1.1 for v in xs if v])))
    step = 1 if xmax <= 6 else 2 if xmax <= 12 else 5
    return _scatter(
        repos,
        f=f or fonts(),
        meta=meta,
        xkey="token_overhead",
        xlabel="fresh tokens per run, × Claude alone",
        xmax=xmax,
        xticks=[float(i) for i in range(0, int(xmax) + 1, step)],
        xfmt=lambda v: f"{v:g}×",
        title="Quality against cost",
        highlight=True,
        notes=["Fresh tokens: input, cache writes and output per run (cache reads re-count the same context).",
               f"Above {guardrail:g}× Claude alone a repo carries a cost flag; below, cost is not in the verdict."],
        vline=guardrail,
    )  # fmt: skip


def trigger_vs_gain(repos: list[dict], meta: dict | None = None, f=None) -> str:
    rates = [_num(r.get("trigger_rate")) for r in repos]
    gains = [_num(r.get("gain")) for r in repos]
    rho = spearman(rates, gains)
    top_rate = max([v for v in rates if v is not None], default=None)
    never = sum(1 for v in rates if v == 0)
    sub = None
    if top_rate is not None:
        sub = (f"No repo fired a skill in more than {top_rate:.0%} of its runs"
               + (f"; {never} never did" if never else "")
               + (f". Rank correlation between firing and gain: {rho:.2f}." if rho is not None else "."))  # fmt: skip
    meta = meta or {}
    notes = ["Each point is a repo, its gain over all the tasks.", _colour_note(repos)]
    return _scatter(
        repos,
        f=f or fonts(),
        meta=meta,
        xkey="trigger_rate",
        xlabel="trigger rate: runs where one of the repo's skills or agents ran on its own",
        xmax=1.0,
        xticks=[0, 0.25, 0.5, 0.75, 1.0],
        xfmt=lambda v: f"{v:.0%}",
        title="Does firing skills pay off?",
        subtitle=sub,
        notes=notes,
        highlight=True,
    )


def _stars(v: float) -> str:
    return f"{v / 1000:.0f}k" if v >= 1000 and v % 1000 == 0 else f"{v / 1000:g}k" if v >= 1000 else f"{v:.0f}"


def stars_vs_gain(repos: list[dict], meta: dict | None = None, f=None) -> str | None:
    """GitHub stars (log scale) against the gain: does popularity say anything about the effect?"""
    pts = [r for r in repos if (_num(r.get("stars")) or 0) > 0]
    if len(pts) < 3:
        return None
    stars = [_num(r["stars"]) for r in pts]
    rho = spearman(stars, [_num(r.get("gain")) for r in pts])
    xmin, xmax = min(stars) / 1.6, max(stars) * 1.6
    ticks = [v for v in (10, 30, 100, 300, 1000, 3000, 10_000, 30_000, 100_000, 300_000) if xmin <= v <= xmax]
    winners = [r for r in pts if _group(r) == "yes"]
    sub = f"{len(pts)} repos" + (f" · rank correlation between stars and gain: {rho:.2f}" if rho is not None else "")
    if winners:
        sub += " · " + ", ".join(f"{_short(r['repo'], 30)} ({_stars(_num(r['stars']))} stars)" for r in winners)
        sub += " is better than Claude alone" if len(winners) == 1 else " are better than Claude alone"
    return _scatter(
        pts,
        f=f or fonts(),
        meta=meta,
        xkey="stars",
        xlabel="GitHub stars, log scale",
        xmin=xmin,
        xmax=xmax,
        log=True,
        xticks=ticks,
        xfmt=_stars,
        title="Do stars predict the gain?",
        subtitle=sub,
        notes=["Stars noted when each repo was pinned for the edition. With 10 repos, an observation, not a law.",
               _colour_note(pts)],
        highlight=True,
    )  # fmt: skip


# ── 7. gain by task, as installed and skills forced ───────────────────────────


def gain_by_task(
    per_task: list[dict], forced_per_task: list[dict] | None = None, meta: dict | None = None, f=None
) -> str | None:
    """Per task: the mean gain of the repos as installed (gray) and, over the repos that map a skill
    to the task, their mean as installed (ring) and with those skills forced (violet dot), so the bar
    is what forcing changed for the same repos. Rows sorted by the installed mean."""
    f = f or fonts()
    meta = meta or {}
    names = meta.get("task_names") or {}
    by_task: dict[str, list[float]] = {}
    base: dict[str, float] = {}
    for g in per_task:
        v = _num(g.get("gain"))
        if v is not None and g["task"] != "held-out":
            by_task.setdefault(g["task"], []).append(10 * v)
            if _num(g.get("baseline")) is not None:
                base[g["task"]] = 10 * _num(g["baseline"])
    if not by_task:
        return None
    installed = {(g["arm"], g["task"]): 10 * _num(g["gain"]) for g in per_task if _num(g.get("gain")) is not None}
    forced: dict[str, dict[str, float]] = {}  # task -> repo -> gain with its skills forced
    for g in forced_per_task or []:
        v, arm = _num(g.get("gain")), g["arm"].removesuffix("--forced")
        if v is not None and (arm, g["task"]) in installed:
            forced.setdefault(g["task"], {})[arm] = 10 * v
    mean = {t: sum(v) / len(v) for t, v in by_task.items()}
    fmean = {t: sum(d.values()) / len(d) for t, d in forced.items()}
    # The same repos as installed: the start of the violet bar, so it shows what forcing changed for them.
    pmean = {t: sum(installed[(a, t)] for a in d) / len(d) for t, d in forced.items()}
    tasks = sorted(by_task, key=lambda t: -mean[t])
    row_h, top, label_w = 34, 196, 330
    cols = [W - MARGIN - 300, W - MARGIN - 190, W - MARGIN - 80]  # Claude alone, better / worse, forced n
    x0, x1 = MARGIN + label_w, cols[0] - 40
    lo, hi = _axis(list(mean.values()) + list(fmean.values()) + list(pmean.values()), -10.0, 20.0)
    n = max(len(v) for v in by_task.values())
    worst, best = tasks[-1], tasks[0]
    below = sum(1 for v in by_task[worst] if v < 0)
    above = sum(1 for v in by_task[best] if v > 0)
    sub = (f"{_task_name(worst, names)}: {below} of {len(by_task[worst])} repos below Claude alone."
           f" {_task_name(best, names)}: {above} of {len(by_task[best])} above"
           + (f", where Claude alone scores {base[best]:.0f}." if best in base else "."))  # fmt: skip
    notes = [
        f"Gray: mean gain of the {n} repos as installed (Claude decides).",
        "Violet: the repos that map a skill to the task, from their mean as installed (ring) to their mean with"
        " those skills forced (dot).",
        "Better/worse: how many repos score above / below Claude alone on the task, as installed.",
    ]
    h = top + len(tasks) * row_h + 92 + 24 * len(notes)

    def sx(v):
        return x0 + (x1 - x0) * (max(lo, min(hi, v)) - lo) / (hi - lo)

    out = _head(f, _eyebrow(meta), "Where installing a repo helps or hurts, task by task", sub)
    v = lo
    while v <= hi:
        zero = v == 0
        dash = ' stroke-dasharray="4 3"' if zero else ""
        out.append(f'<path d="M{sx(v):.1f} {top - 18}V{top + len(tasks) * row_h - 6}"'
                   f' stroke="{FAINT if zero else BORDER}" stroke-width="{1.4 if zero else 1}"{dash}/>')  # fmt: skip
        out.append(f["mono"](_pts(v, 0), sx(v), top - 26, 12, FAINT, "middle"))
        v += 10
    for x, t in zip(cols, ("Claude alone", "better/worse", "forced"), strict=True):
        out.append(f["mono"](t, x, top - 26, 12, FAINT))
    for i, t in enumerate(tasks):
        y = top + i * row_h + 14
        out.append(f["mono"](_short(f"{t} {_task_name(t, names) if t in names else ''}".strip(), 38), MARGIN, y + 5,
                             13.5, INK))  # fmt: skip
        if t in fmean:
            out.append(f'<path d="M{sx(pmean[t]):.1f} {y}H{sx(fmean[t]):.1f}" stroke="{VIOLET}" stroke-opacity="0.35"'
                       ' stroke-width="3"/>')  # fmt: skip
            out.append(f'<circle cx="{sx(pmean[t]):.1f}" cy="{y}" r="5" fill="none" stroke="{VIOLET}"'
                       f' stroke-width="1.6"><title>{t}, the same {len(forced[t])} repos as installed:'
                       f" {_pts(pmean[t], None)}</title></circle>")  # fmt: skip
        out.append(
            f'<circle cx="{sx(mean[t]):.1f}" cy="{y}" r="6.5" fill="{GREY}" stroke="{WHITE}" stroke-width="2">'
            f"<title>{t}, as installed: {_pts(mean[t], None)} (mean of {len(by_task[t])})</title></circle>"
        )
        if t in fmean:
            out.append(f'<circle cx="{sx(fmean[t]):.1f}" cy="{y}" r="6.5" fill="{VIOLET}" stroke="{WHITE}"'
                       f' stroke-width="2"><title>{t}, skills forced: {_pts(fmean[t], None)} against'
                       f" {_pts(pmean[t], None)} as installed, same {len(forced[t])} repos</title>"
                       "</circle>")  # fmt: skip
        up = sum(1 for v in by_task[t] if v > 0)
        down = sum(1 for v in by_task[t] if v < 0)
        out.append(f["mono"]("—" if t not in base else f"{base[t]:.0f}", cols[0], y + 5, 13, MUTED))
        out.append(f["mono"](f"{up} / {down}", cols[1], y + 5, 13, INK))
        out.append(f["mono"](f"{len(forced[t])} repos" if t in forced else "—", cols[2], y + 5, 13, MUTED))
    ly = top + len(tasks) * row_h + 34
    out += [
        f'<circle cx="{MARGIN + 6}" cy="{ly}" r="6.5" fill="{GREY}"/>',
        f["sans"]("as installed (Claude decides)", MARGIN + 20, ly + 5, 14, MUTED),
        f'<circle cx="{MARGIN + 250}" cy="{ly}" r="5" fill="none" stroke="{VIOLET}" stroke-width="1.6"/>',
        f'<path d="M{MARGIN + 255} {ly}H{MARGIN + 279}" stroke="{VIOLET}" stroke-opacity="0.35" stroke-width="3"/>',
        f'<circle cx="{MARGIN + 284}" cy="{ly}" r="6.5" fill="{VIOLET}"/>',
        f["sans"]("mapping repos: as installed → skills forced", MARGIN + 298, ly + 5, 14, MUTED),
    ]
    out += _notes(f, notes, ly + 40)
    return _card(h, "Gain over Claude alone per task, as installed and with the skills forced", out)


def write_all(
    out: Path,
    repos: list[dict],
    per_task: list[dict],
    *,
    guardrail: float = 3.0,
    meta: dict | None = None,
    forced: list[dict] | None = None,
    forced_per_task: list[dict] | None = None,
    fired: dict | None = None,
) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    for old in OLD_FIGURES:
        (out / old).unlink(missing_ok=True)
    f = fonts()
    figures = {
        "0-verdict.svg": verdict_card(repos, forced, meta, f),
        "1-pm-index.svg": pm_index(repos, meta, f),
        "2-task-heatmap.svg": task_heatmap(repos, per_task, meta, f, fired),
        "3-quality-vs-cost.svg": quality_vs_cost(repos, guardrail, meta, f),
        "4-trigger-vs-gain.svg": trigger_vs_gain(repos, meta, f),
        "5-skills-forced.svg": skills_forced(forced, meta, f, order=[r["repo"] for r in repos]) if forced else None,
        "6-stars-vs-gain.svg": stars_vs_gain(repos, meta, f),
        "7-gain-by-task.svg": gain_by_task(per_task, forced_per_task, meta, f),
    }
    paths = []
    for name, svg in figures.items():
        if svg is None:
            (out / name).unlink(missing_ok=True)
            continue
        (out / name).write_text(svg, encoding="utf-8")
        paths.append(out / name)
    return paths


# ── 5. skills forced ──────────────────────────────────────────────────────────


def skills_forced(rows: list[dict], meta: dict | None = None, f=None, order: list[str] | None = None) -> str:
    """Per repo, on the tasks it maps a skill to. Left: the gain over Claude alone when Claude decides
    (the repo as installed, gray) and when told to use its skills (violet), an arrow between them.
    Right: what forcing changed (forced minus installed, paired by task) with its 95% range. A repo
    with under 3 mapped tasks gets no range and no verdict, below a rule. Rows in Table 1's order."""
    f = f or fonts()
    meta = meta or {}
    rows = [r for r in rows if _num(r.get("gain")) is not None]
    rank = {repo: i for i, repo in enumerate(order or [])}
    pilot = [r for r in rows if r.get("interval_unit") == "runs"]
    rows = sorted((r for r in rows if r not in pilot), key=lambda r: (rank.get(r["repo"], 99), -_num(r["gain"])))
    row_h, top, label_w = 34, 230, 300
    a0, a1 = MARGIN + label_w + 20, MARGIN + label_w + 290  # left panel: gain over Claude alone
    b0, b1 = a1 + 60, a1 + 290  # right panel: what forcing changed
    cols = [b1 + 30, b1 + 190]  # told to use skills [95%], change [95%]
    lo, hi = _axis([10 * _num(r.get(k)) for r in rows + pilot for k in ("gain", "installed_gain")
                    if _num(r.get(k)) is not None])  # fmt: skip
    dl, dh = _axis([10 * _num(r.get(k)) for r in rows for k in ("diff_low", "diff_high")
                    if _num(r.get(k)) is not None], -10.0, 10.0)  # fmt: skip
    span = max(-dl, dh)
    dl, dh = -span, span
    n = len(rows) + len(pilot)
    body_h = n * row_h + (26 if pilot else 0)
    diffs = [10 * _num(r["forced_minus_installed"]) for r in rows if _num(r.get("forced_minus_installed")) is not None]
    clear = [r for r in rows if _num(r.get("diff_low")) is not None
             and (_num(r["diff_low"]) > 0 or _num(r["diff_high"]) < 0)]  # fmt: skip
    loaded = sum(round(_num(r.get("forced_ran")) * _num(r.get("runs"))) for r in rows + pilot
                 if _num(r.get("forced_ran")) is not None and _num(r.get("runs")) is not None)  # fmt: skip
    forced_runs = sum(int(_num(r.get("runs")) or 0) for r in rows + pilot)
    pilot_note = "; ".join(f"{_short(r['repo'], 30)}, {r.get('tasks')} tasks:"
                           f" {_pts(10 * _num(r['forced_minus_installed']), None)}, no range" for r in pilot
                           if _num(r.get("forced_minus_installed")) is not None)  # fmt: skip
    sub = []
    if diffs:
        sub.append(f"Forcing moved the gain by {_pts(min(diffs), None)} to {_pts(max(diffs), None)} points"
                   + (f" on the {len(rows)} repos with 3+ mapped tasks ({pilot_note})" if pilot_note else "") + ";"
                   + (f" {len(clear)} change{'' if len(clear) == 1 else 's'} clear of zero." if clear
                      else " no change clear of zero."))  # fmt: skip
    if forced_runs:
        text = f"The mapped skill loaded in {loaded} of {forced_runs} forced runs"
        if meta.get("repo_runs"):
            text += f", against {meta.get('fired_runs', 0)} of {meta['repo_runs']} runs when Claude decides"
        sub.append(text + ".")
    jointly = [r for r in rows if r.get("beats_jointly") == "yes"]
    beats = [r for r in rows if r.get("beats_baseline") == "yes"]
    notes = [
        "Scores cover only the tasks each repo maps a skill to (fixed before any run), so they differ from Table 1.",
        "Told to use its skills: one sentence before the brief asks Claude to load them; the judge never sees it.",
        "Bar: likely range (95%) of the change. If it crosses 0, forcing can't be told apart from no change.",
    ]
    if beats and not jointly:
        notes.append(f"Forced, {', '.join(_short(r['repo'], 30) for r in beats)} beat{'s' if len(beats) == 1 else ''}"
                     " Claude alone at 95%, but not with all the repos held together (99.5%).")  # fmt: skip
    if pilot:
        notes.append("Below the rule: under 3 mapped tasks, too few for a range or a verdict.")
    h = top + body_h + 94 + 24 * len(notes)

    def sx(v):
        return a0 + (a1 - a0) * (max(lo, min(hi, v)) - lo) / (hi - lo)

    def dx(v):
        return b0 + (b1 - b0) * (max(dl, min(dh, v)) - dl) / (dh - dl)

    title = "Told to use their skills, do repos do better?"
    out = [f["mono"](_eyebrow(meta), MARGIN, 56, 18, FAINT), f["medium"](title, MARGIN, 100, 30, INK)]
    for i, line in enumerate(sub):
        out.append(f["sans"](line, MARGIN, 134 + 24 * i, 16, MUTED))
    out.append(f["mono"]("gain over Claude alone, same tasks", a0, top - 52, 12, FAINT))
    out.append(f["mono"]("what forcing changed", b0, top - 52, 12, FAINT))
    for scale, (s0, s1, step) in ((sx, (lo, hi, 10)), (dx, (dl, dh, 10 if dh > 10 else 5))):
        v = s0
        while v <= s1:
            zero = v == 0
            dash = ' stroke-dasharray="4 3"' if zero else ""
            out.append(f'<path d="M{scale(v):.1f} {top - 18}V{top + body_h - 6}" stroke="{FAINT if zero else BORDER}"'
                       f' stroke-width="{1.4 if zero else 1}"{dash}/>')  # fmt: skip
            out.append(f["mono"](_pts(v, 0), scale(v), top - 26, 12, FAINT, "middle"))
            v += step
    out.append(f["mono"]("Claude alone", sx(0) + 5, top + body_h + 12, 12, FAINT))
    out.append(f["mono"]("no change", dx(0) + 5, top + body_h + 12, 12, FAINT))
    for x, t in zip(cols, ("told to use [95%]", "change [95%]"), strict=True):
        out.append(f["mono"](t, x, top - 26, 12, FAINT))

    def iv(a, b):
        return "" if a is None or b is None else f" [{_pts(10 * a, None)}, {_pts(10 * b, None)}]"

    def row(r, y, muted):
        gain, inst = 10 * _num(r["gain"]), _num(r.get("installed_gain"))
        ink = FAINT if muted else INK
        label = _short(r["repo"], 34) + (f"  ({r.get('tasks')} tasks)" if muted else "")
        out.append(f["mono"](label, MARGIN, y + 5, 13.5, ink))
        if inst is not None:
            xi, xf = sx(10 * inst), sx(gain)
            if abs(xf - xi) > 12:  # an arrow from "Claude decides" to "told to use its skills"
                d = 1 if xf > xi else -1
                out.append(f'<path d="M{xi + 7 * d:.1f} {y}H{xf - 9 * d:.1f}" stroke="{VIOLET}" stroke-opacity="0.45"'
                           ' stroke-width="2"/>')  # fmt: skip
                out.append(f'<path d="M{xf - 9 * d:.1f} {y - 4}L{xf - 3 * d:.1f} {y}L{xf - 9 * d:.1f} {y + 4}Z"'
                           f' fill="{VIOLET}" fill-opacity="0.6"/>')  # fmt: skip
            out.append(f'<circle cx="{xi:.1f}" cy="{y}" r="6" fill="{GREY}" stroke="{WHITE}" stroke-width="1.5">'
                       f"<title>Claude decides (as installed): {_pts(10 * inst, None)}</title></circle>")  # fmt: skip
        out.append(f'<circle cx="{sx(gain):.1f}" cy="{y}" r="7" fill="{VIOLET}" fill-opacity="{0.5 if muted else 1}"'
                   f' stroke="{WHITE}" stroke-width="2"><title>{_esc(r["repo"])}, told to use its skills:'
                   f" {_pts(gain, None)}</title></circle>")  # fmt: skip
        diff, a, b = _num(r.get("forced_minus_installed")), _num(r.get("diff_low")), _num(r.get("diff_high"))
        if diff is not None and not muted:
            if a is not None and b is not None:
                out.append(f'<path d="M{dx(10 * a):.1f} {y}H{dx(10 * b):.1f}" stroke="{INK}" stroke-opacity="0.3"'
                           ' stroke-width="4" stroke-linecap="round"/>')  # fmt: skip
            out.append(f'<circle cx="{dx(10 * diff):.1f}" cy="{y}" r="5.5" fill="{INK}"><title>change:'
                       f" {_pts(10 * diff, None)}{iv(a, b)}</title></circle>")  # fmt: skip
        glo, ghi = (None, None) if muted else (_num(r.get("gain_low")), _num(r.get("gain_high")))
        out.append(f["mono"](f"{_pts(gain, None)}{iv(glo, ghi)}", cols[0], y + 5, 12.5, ink))
        change = "—" if diff is None else _pts(10 * diff, None) + ("" if muted else iv(a, b))
        out.append(f["mono"](change + ("  no verdict" if muted else ""), cols[1], y + 5, 12.5, ink))

    for i, r in enumerate(rows):
        row(r, top + i * row_h + 8, False)
    if pilot:
        y = top + len(rows) * row_h + 6
        out.append(f'<path d="M{MARGIN} {y}H{W - MARGIN}" stroke="{BORDER}" stroke-width="1"/>')
        for i, r in enumerate(pilot):
            row(r, y + 22 + i * row_h, True)
    ly = top + body_h + 40
    out += [
        f'<circle cx="{MARGIN + 6}" cy="{ly}" r="6" fill="{GREY}"/>',
        f["sans"]("Claude decides (as installed)", MARGIN + 20, ly + 5, 14, MUTED),
        f'<circle cx="{MARGIN + 250}" cy="{ly}" r="7" fill="{VIOLET}"/>',
        f["sans"]("told to use its skills", MARGIN + 264, ly + 5, 14, MUTED),
        f'<circle cx="{MARGIN + 440}" cy="{ly}" r="5.5" fill="{INK}"/>',
        f'<path d="M{MARGIN + 424} {ly}H{MARGIN + 456}" stroke="{INK}" stroke-opacity="0.3" stroke-width="4"'
        ' stroke-linecap="round"/>',
        f["sans"]("change, with its likely range (95%)", MARGIN + 466, ly + 5, 14, MUTED),
    ]
    out += _notes(f, notes, ly + 40)
    return _card(h, "Gain over Claude alone when Claude decides and when told to use the mapped skills", out)


# ── 0. the verdict card, to share ─────────────────────────────────────────────


VERDICT_W, VERDICT_H = 1080, 1350  # portrait, as social feeds show it
REPO_URL = "github.com/alexandre-darmon/pm-skills-benchmark"


def _k(v: float) -> str:
    return f"{v / 1000:.1f}k".replace(".0k", "k") if v >= 1000 else f"{v:.0f}"


def verdict_card(repos: list[dict], forced: list[dict] | None = None, meta: dict | None = None, f=None) -> str | None:
    """The edition on one shareable card: how many repos are better than Claude alone, every repo's
    gain with its range on one axis, then three boxes (better / can't be told apart / better only
    when told to use their skills) and the conditions of the test."""
    f = f or fonts()
    meta = meta or {}
    rows = [r for r in repos if _num(r.get("gain")) is not None]
    if not rows:
        return None
    width, m = VERDICT_W, 64
    better = [r for r in rows if _group(r) == "yes"]
    worse = [r for r in rows if _group(r) == "no"]
    ties = [r for r in rows if _group(r) == "tie"]
    no_verdict = [r for r in rows if _group(r) == "n/a"]
    base = next((10 * _num(r["baseline_score"]) for r in rows if _num(r.get("baseline_score")) is not None), None)
    out = [f["mono"](f"pm-skills-benchmark · edition {meta.get('edition', '')}".strip(" ·"), m, 74, 20, FAINT)]
    k = len(better)
    head = (f"I tested {len(rows)} popular PM skill repos for Claude Code. "
            f"{k if k else 'None'} made Claude measurably better.")  # fmt: skip
    y = 140
    for line in _wrap(f["medium"], head, 46, width - 2 * m):
        out.append(f["medium"](line, m, y, 46, INK))
        y += 58
    y += 4
    for i, r in enumerate(rows):  # one square per repo, coloured by verdict
        out.append(
            f'<rect x="{m + i * 34}" y="{y}" width="26" height="26" rx="6" fill="{_tone(r)}"'
            f' fill-opacity="{1 if _group(r) == "yes" else 0.35}"><title>{_esc(r["repo"])}</title></rect>'
        )
    y += 70
    # Every repo's gain and likely range on one axis, Claude alone as the line at 0.
    lo, hi = _axis([10 * _num(r.get(k2)) for r in rows for k2 in ("gain_low", "gain_high")
                    if _num(r.get(k2)) is not None])  # fmt: skip
    x0, x1 = m + 10, width - m - 10

    def sx(v):
        return x0 + (x1 - x0) * (max(lo, min(hi, v)) - lo) / (hi - lo)

    strip_top, step = y + 58, 22
    strip_h = len(rows) * step
    out.append(f["mono"]("gain over Claude alone, PM Index points · bar: likely range (95%)", m, y, 19, FAINT))
    v = lo
    while v <= hi:
        zero = v == 0
        dash = ' stroke-dasharray="5 4"' if zero else ""
        out.append(f'<path d="M{sx(v):.1f} {strip_top - 6}V{strip_top + strip_h}" stroke="{INK if zero else BORDER}"'
                   f' stroke-width="{1.6 if zero else 1}"{dash}/>')  # fmt: skip
        out.append(f["mono"](_pts(v, 0), sx(v), strip_top + strip_h + 28, 19, FAINT, "middle"))
        v += 10
    for i, r in enumerate(sorted(rows, key=lambda r: -_num(r["gain"]))):
        cy = strip_top + i * step + 8
        glo, ghi, g = _num(r.get("gain_low")), _num(r.get("gain_high")), 10 * _num(r["gain"])
        tone = _tone(r)
        if glo is not None and ghi is not None:
            out.append(f'<path d="M{sx(10 * glo):.1f} {cy}H{sx(10 * ghi):.1f}" stroke="{tone}" stroke-opacity="0.3"'
                       ' stroke-width="8" stroke-linecap="round"/>')  # fmt: skip
        out.append(
            f'<circle cx="{sx(g):.1f}" cy="{cy}" r="6" fill="{tone}" stroke="{WHITE}" stroke-width="1.5">'
            f"<title>{_esc(r['repo'])}: {_pts(g, None)}</title></circle>"
        )
        if _group(r) == "yes":  # named: right of its range, else left of it, else the name only in the box below
            name = _short(r["repo"], 34)
            end = sx(10 * ghi) if ghi is not None else sx(g)
            start = sx(10 * glo) if glo is not None else sx(g)
            nw = f["mono"].width(name, 17)
            if end + 12 + nw <= width - m:
                out.append(f["mono"](name, end + 12, cy + 6, 17, VIOLET))
            elif start - 12 - nw >= m and start - 12 - nw > sx(0) + 6:
                out.append(f["mono"](name, start - 12, cy + 6, 17, VIOLET, "end"))
    label = "Claude alone" + (f" · {base:.0f}/100" if base is not None else "")
    out.append(f["mono"](label, sx(0) - 8, strip_top - 16, 19, INK, "end"))
    y = strip_top + strip_h + 72

    def card(title, body, fill, stroke, ink):
        nonlocal y
        lines = _wrap(f["sans"], body, 19, width - 2 * m - 48) if body else []
        bh = 64 + 28 * len(lines)
        out.append(f'<rect x="{m}" y="{y}" width="{width - 2 * m}" height="{bh}" rx="14" fill="{fill}"'
                   f' stroke="{stroke}"/>')  # fmt: skip
        out.append(f["medium"](title, m + 24, y + 40, 23, ink))
        for i, line in enumerate(lines):
            out.append(f["sans"](line, m + 24, y + 74 + 28 * i, 19, INK if ink != WHITE else WHITE))
        y += bh + 18

    def rng(r):
        lo_, hi_ = _num(r.get("gain_low")), _num(r.get("gain_high"))
        return "" if lo_ is None or hi_ is None else f" [{_pts(10 * lo_, None)}, {_pts(10 * hi_, None)}]"

    if better:
        parts = []
        for r in better:
            text = _short(r["repo"], 40)
            if _num(r.get("stars")):
                text += f" · {_k(_num(r['stars']))} stars"
            if base is not None and _num(r.get("score")) is not None:
                text += f" · PM Index {base:.0f} → {10 * _num(r['score']):.0f}"
            text += f" · {_pts(10 * _num(r['gain']), None)}{rng(r)}"
            if r.get("tasks_better") not in (None, ""):
                text += f" · better on {r['tasks_better']} of {r.get('tasks_scored')} tasks"
            if r.get("beats_jointly") == "yes":
                text += f" · holds with all {len(rows)} repos tested together"
            parts.append(text)
        card(f"Better than Claude alone, as installed: {len(better)}", ". ".join(parts) + ".", "#EFE7FD", VIOLET,
             INK)  # fmt: skip
    if no_verdict:
        card(f"No verdict, under 3 tasks: {len(no_verdict)}", ", ".join(_short(r["repo"], 40) for r in no_verdict)
             + ".", WHITE, BORDER, INK)  # fmt: skip
    if ties:
        gains = [10 * _num(r["gain"]) for r in ties]
        body = (f"Gains from {_pts(min(gains), None)} to {_pts(max(gains), None)} points; every range crosses zero."
                " No effect was found at this sample size, which is not proof of none.")  # fmt: skip
        starred = sorted((r for r in ties if _num(r.get("stars"))), key=lambda r: -_num(r["stars"]))[:3]
        if starred:
            body += (
                " Includes "
                + ", ".join(
                    f"{_short(r['repo'].split('/')[0], 20)} ({_k(_num(r['stars']))} stars,"
                    f" {_pts(10 * _num(r['gain']), None)})"
                    for r in starred
                )
                + "."
            )
        card(f"Can't be told apart from Claude alone: {len(ties)}", body, WHITE, BORDER, INK)
    if worse:
        card(f"Worse than Claude alone: {len(worse)}", ", ".join(_short(r["repo"], 40) for r in worse) + ".",
             "#FDEBDD", ORANGE, INK)  # fmt: skip
    if forced:
        installed = {r["repo"]: _group(r) for r in rows}
        only = [r for r in forced if r.get("beats_baseline") == "yes" and installed.get(r["repo"]) != "yes"]
        scored = [r for r in forced if r.get("interval_unit") != "runs"]  # 3+ mapped tasks: a range and a verdict
        pilot = [r for r in forced if r.get("interval_unit") == "runs"]
        diffs = [
            10 * _num(r["forced_minus_installed"]) for r in scored if _num(r.get("forced_minus_installed")) is not None
        ]
        clear = [r for r in forced if _num(r.get("diff_low")) is not None
                 and (_num(r["diff_low"]) > 0 or _num(r["diff_high"]) < 0)]  # fmt: skip
        loaded = sum(round(_num(r["forced_ran"]) * _num(r["runs"])) for r in forced
                     if _num(r.get("forced_ran")) is not None and _num(r.get("runs")) is not None)  # fmt: skip
        runs = sum(int(_num(r.get("runs")) or 0) for r in forced)
        aside = "; ".join(f"{_short(r['repo'].split('/')[0], 20)}, {r.get('tasks')} tasks,"
                          f" {_pts(10 * _num(r['forced_minus_installed']), None)} with no range" for r in pilot
                          if _num(r.get("forced_minus_installed")) is not None)  # fmt: skip
        body = ""
        if meta.get("repo_runs"):
            never = sum(1 for r in rows if _num(r.get("trigger_rate")) == 0)
            body += (f"Skills fired on their own in {meta.get('fired_runs', 0)} of {meta['repo_runs']} runs"
                     + (f"; {never} repos never fired one" if never else "") + ". ")  # fmt: skip
        if diffs:
            body += (f"Told to use them, they loaded in {loaded} of {runs} runs, and scores moved by"
                     f" {_pts(min(diffs), None)} to {_pts(max(diffs), None)} points"
                     + (f" on the {len(scored)} repos with 3+ mapped tasks ({aside})" if aside else "")
                     + f", {len(clear) or 'none'} clear of zero.")  # fmt: skip
        names = ", ".join(_short(r["repo"], 40) for r in only) if only else "none"
        card(f"Better only when told to use their skills: {names}", body.strip(), WHITE, BORDER, INK)
    tasks, per = meta.get("tasks"), meta.get("runs")
    judge, executor = meta.get("judge"), meta.get("executor")
    lines = [" · ".join(p for p in (f"{tasks} PM tasks × {per} runs" if tasks and per else None,
                                     f"executor {executor}" if executor else None,
                                     f"blind rubric scoring by {judge}" if judge else None) if p)]  # fmt: skip
    family = judge and executor and judge.split("-")[0] == executor.split("-")[0]
    status = meta.get("human")
    lines.append(" · ".join(p for p in ("same model family" if family else None,
                                         "human check pending" if status and status != "scored" else None,
                                         REPO_URL) if p))  # fmt: skip
    small = 15.5
    lines = [w for line in lines for w in _wrap(f["mono"], line, small, width - 2 * m)]
    h = max(VERDICT_H, int(y + 30 + 26 * len(lines) + 70))  # grows when there are more boxes, never overlaps
    for i, line in enumerate(lines):
        out.append(f["mono"](line, m, h - 70 - 26 * (len(lines) - i), small, FAINT))
    return _card(h, f"{k} of {len(rows)} PM skill repos made Claude measurably better", out, width=width)


def banner(path: Path, f=None) -> Path:
    """The README banner, in the same card as the figures."""
    f = f or fonts()
    h = 344
    title, tagline = "PM Skills Benchmark", "Does a PM skills repo make Claude better than Claude alone?"
    strip = "10 repos · 12 tasks · blind strict grading · PM Index"
    mark = (
        f'<rect x="72" y="106" width="88" height="88" rx="18" fill="{WHITE}" stroke="{BORDER}"/>'
        f'<path d="M98 150H134" stroke="{VIOLET}" stroke-opacity="0.35" stroke-width="5"/>'
        f'<circle cx="96" cy="150" r="9" fill="{WHITE}" stroke="{FAINT}" stroke-width="2.4"/>'
        f'<circle cx="136" cy="150" r="11" fill="{VIOLET}"/>'
    )  # Claude alone → with the repo, as in figure 1
    out = [
        f["mono"]("Claude Code · open benchmark · reruns with one command", 72, 82, 22, FAINT),
        mark,
        f["medium"](title, 188, 173.5, 62, INK),
        f["sans"](tagline, 72, 256, 33.5, MUTED),
        f["mono"](strip, 72, 319.5, 20, FAINT),
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_card(h, f"{title}: {tagline}", out))
    return path


def _wrap(f, text: str, size: float, width: float) -> list[str]:
    """Greedy line breaks on the real glyph widths."""
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and f.width(trial, size) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    return [*lines, line] if line else lines


METHOD_STEPS = (
    (
        "Eleven setups",
        "Claude alone, and Claude with each of 10 PM skills repos installed as its README says, at a pinned"
        " commit. Same model, same Claude Code version and a clean environment for all.",
    ),
    (
        "Twelve tasks, three runs",
        "Realistic PM briefs with traps a generic answer misses. No brief names a skill: the agent decides on"
        " its own whether to use one. 396 answers in all.",
    ),
    (
        "Blind, strict grading",
        "Repo and skill names are removed. A judge model checks the task's 10 criteria one by one: a"
        " criterion counts only if the judge quotes the passage that proves it, and the quote is found in"
        " the answer.",
    ),
    (
        "PM Index and gain",
        "PM Index: the mean score out of 100, each task counting once. Gain: the repo minus Claude alone,"
        " with a 95% interval over tasks. A repo beats Claude alone only when the whole interval is above 0.",
    ),
)
METHOD_CHECKS = (  # (text, done): a pending check is drawn open, never ticked
    ("Rubrics hardened on a separate calibration edition, never on the answers that are scored", True),
    ("Every rubric audited independently before grading: figures recomputed, ambiguities fixed", True),
    ("Judge consistency: a sample of answers judged twice, criterion by criterion", True),
    ("Human calibration: a person labels a blind sample, criterion by criterion (pending)", False),
)
METHOD_DIAGNOSTIC = (
    "Beside the ranking, never in it: each repo run again on the tasks it maps a skill to, told by one"
    " sentence to use those skills (279 answers), to measure the skills when they run."
)


def _step_visual(i: int, x: float, y: float, f) -> list[str]:
    """A small picture per step, in the marks of the figures (hollow = Claude alone, violet = a repo)."""
    out = []
    if i == 0:  # Claude alone, then the 10 repos
        out.append(f'<circle cx="{x + 12}" cy="{y + 22}" r="10" fill="{WHITE}" stroke="{FAINT}" stroke-width="2"/>')
        for k in range(10):
            cx, cy = x + 52 + (k % 5) * 22, y + 11 + (k // 5) * 22
            out.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{VIOLET}"/>')
    elif i == 1:  # 12 tasks × 3 runs
        for t in range(12):
            for r in range(3):
                out.append(f'<rect x="{x + t * 17}" y="{y + r * 15}" width="13" height="11" rx="3" fill="{VIOLET}"'
                           f' fill-opacity="{0.16 + 0.12 * r:.2f}"/>')  # fmt: skip
    elif i == 2:  # 10 criteria, met or not
        for c in range(10):
            met = c in (0, 2, 3, 6)
            fill = f'fill="{VIOLET}"' if met else f'fill="{WHITE}" stroke="{BORDER}" stroke-width="1.5"'
            out.append(f'<rect x="{x + c * 17}" y="{y + 12}" width="13" height="20" rx="3" {fill}/>')
        out.append(f["mono"]("4/10", x + 178, y + 27, 14, INK))
    else:  # Claude alone → with the repo, the interval behind
        out.append(
            f'<rect x="{x + 30}" y="{y + 15}" width="92" height="14" rx="7" fill="{VIOLET}" fill-opacity="0.14"/>'
        )
        out.append(f'<path d="M{x + 18} {y + 22}H{x + 104}" stroke="{VIOLET}" stroke-opacity="0.35" stroke-width="4"/>')
        out.append(f'<circle cx="{x + 14}" cy="{y + 22}" r="8" fill="{WHITE}" stroke="{FAINT}" stroke-width="2"/>')
        out.append(f'<circle cx="{x + 110}" cy="{y + 22}" r="10" fill="{VIOLET}"/>')
        out.append(f["mono"]("+gain", x + 128, y + 27, 13, INK))
    return out


def methodology(path: Path, f=None) -> Path:
    """The README diagram of how a repo is evaluated, in the same card as the figures."""
    f = f or fonts()
    n, gap, top = len(METHOD_STEPS), 36, 140
    cw = (W - 2 * MARGIN - (n - 1) * gap) / n
    pad, size, lead = 20, 14, 20
    bodies = [_wrap(f["sans"], text, size, cw - 2 * pad) for _t, text in METHOD_STEPS]
    ch = 132 + lead * max(len(b) for b in bodies) + pad
    out = _head(f, "pm-skills-benchmark · method", "How a repo is evaluated")
    for i, ((title, _text), body) in enumerate(zip(METHOD_STEPS, bodies, strict=True)):
        x = MARGIN + i * (cw + gap)
        out.append(
            f'<rect x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{ch}" rx="14" fill="{WHITE}" stroke="{BORDER}"/>'
        )
        out.append(f["mono"](f"{i + 1:02d}", x + pad, top + 34, 14, VIOLET))
        out.append(f["medium"](title, x + pad, top + 62, 19, INK))
        out += _step_visual(i, x + pad, top + 78, f)
        out += [f["sans"](line, x + pad, top + 148 + lead * k, size, MUTED) for k, line in enumerate(body)]
        if i < n - 1:  # the arrow to the next step
            ax, ay = x + cw + 6, top + ch / 2
            out.append(f'<path d="M{ax:.1f} {ay:.1f}H{ax + gap - 16:.1f}" stroke="{VIOLET}" stroke-width="2"/>')
            out.append(f'<path d="M{ax + gap - 18:.1f} {ay - 5:.1f}L{ax + gap - 11:.1f} {ay:.1f}L{ax + gap - 18:.1f}'
                       f' {ay + 5:.1f}Z" fill="{VIOLET}"/>')  # fmt: skip
    y = top + ch + 52
    out.append(f["mono"]("checks on the method itself", MARGIN, y, 14, FAINT))
    kw = (W - 2 * MARGIN - (len(METHOD_CHECKS) - 1) * 16) / len(METHOD_CHECKS)
    checks = [_wrap(f["sans"], text, 13.5, kw - 52) for text, _done in METHOD_CHECKS]
    kh = 26 + 19 * max(len(c) for c in checks)
    for i, (lines, (_text, done)) in enumerate(zip(checks, METHOD_CHECKS, strict=True)):
        x = MARGIN + i * (kw + 16)
        dash = "" if done else ' stroke-dasharray="5 4"'
        out.append(f'<rect x="{x:.1f}" y="{y + 16}" width="{kw:.1f}" height="{kh}" rx="12" fill="{WHITE}"'
                   f' fill-opacity="0.7" stroke="{BORDER}"{dash}/>')  # fmt: skip
        if done:
            out.append(f'<circle cx="{x + 24:.1f}" cy="{y + 39}" r="9" fill="{VIOLET}" fill-opacity="0.14"/>')
            out.append(f'<path d="M{x + 19.5:.1f} {y + 39}l3 3l6 -6" fill="none" stroke="{VIOLET}" stroke-width="2"'
                       ' stroke-linecap="round" stroke-linejoin="round"/>')  # fmt: skip
        else:  # pending: an open ring
            out.append(f'<circle cx="{x + 24:.1f}" cy="{y + 39}" r="8" fill="none" stroke="{FAINT}" stroke-width="1.6"'
                       ' stroke-dasharray="3 2.5"/>')  # fmt: skip
        out += [f["sans"](line, x + 42, y + 44 + 19 * k, 13.5, INK if done else MUTED) for k, line in enumerate(lines)]
    y += 16 + kh + 34
    diag = _wrap(f["sans"], METHOD_DIAGNOSTIC, 14, W - 2 * MARGIN)
    out.append(f["mono"]("diagnostic test", MARGIN, y, 14, FAINT))
    out += [f["sans"](line, MARGIN, y + 26 + 20 * k, 14, MUTED) for k, line in enumerate(diag)]
    h = int(y + 26 + 20 * len(diag) + 44)
    path.parent.mkdir(parents=True, exist_ok=True)
    label = "How a repo is evaluated: " + "; ".join(t for t, _x in METHOD_STEPS)
    path.write_text(_card(h, label, out))
    return path


if __name__ == "__main__":  # python -m harness.plots banner|methodology [path]
    import sys

    if sys.argv[1:2] == ["banner"]:
        print(banner(Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "docs" / "assets" / "banner.svg"))
    if sys.argv[1:2] == ["methodology"]:
        print(methodology(Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "docs" / "assets" / "methodology.svg"))

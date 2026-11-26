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
# Diverging scale for gains, red below Claude alone, green above, a light gray around zero. The
# red leans orange and the green leans teal, so the two ends stay apart for most colour-blind
# readers; the value is written in every cell all the same.
RED = ("#F6D3CC", "#EE9C8E", "#D9583F", "#B03A2B")
GREEN = ("#CDEBDF", "#8CCFB5", "#2E9C7A", "#17785F")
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


def _logo(h: int) -> str:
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
    x, y = W - MARGIN + 16 - float(view[1]) * scale, h - 22 - LOGO_H
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.4f})" aria-label="alex darmon">{inner[1]}</g>'


def _card(h: int, label: str, body: list[str]) -> str:
    return "".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" '
            f'aria-label="{_esc(label)}"><title>{_esc(label)}</title>',
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" fill="#F4F2F5" stroke="#E6E3EA"/>',
            f'<defs><radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="{W + 40}" cy="-60" r="760">'
            '<stop offset="0" stop-color="#E0DFF0"/><stop offset="0.55" stop-color="#E9E7F2" stop-opacity="0.6"/>'
            '<stop offset="1" stop-color="#F4F2F5" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="r"><rect width="{W}" height="{h}" rx="16"/></clipPath></defs>',
            f'<rect width="{W}" height="{h}" fill="url(#glow)" clip-path="url(#r)"/>',
            *body,
            _logo(h),
            "</svg>\n",
        ]
    )


def _head(f, eyebrow: str, title: str) -> list[str]:
    return [f["mono"](eyebrow, MARGIN, 56, 18, FAINT), f["medium"](title, MARGIN, 100, 30, INK)]


def _notes(f, lines: list[str], y: float) -> list[str]:
    return [f["sans"](line, MARGIN, y + 24 * i, 14, MUTED) for i, line in enumerate(lines)]


def _short(repo: str, n: int = 36) -> str:
    return repo if len(repo) <= n else repo[: n - 1] + "…"


def _eyebrow(meta: dict | None) -> str:
    meta = meta or {}
    parts = [p for p in (f"edition {meta['edition']}" if meta.get("edition") else None, meta.get("executor"),
                         f"{meta['runs']} runs per task" if meta.get("runs") else None) if p]  # fmt: skip
    return " · ".join(["pm-skills-benchmark", *parts])


# ── 1. PM Index ───────────────────────────────────────────────────────────────


def pm_index(repos: list[dict], meta: dict | None = None, f=None) -> str:
    """Claude alone and Claude with each repo on the 0-100 PM Index, sorted as in Table 1."""
    f = f or fonts()
    rows = [r for r in repos if _num(r.get("score")) is not None and _num(r.get("baseline_score")) is not None]
    row_h, top, label_w = 34, 150, 330
    cols = [W - MARGIN - 390, W - MARGIN - 320, W - MARGIN - 130]  # index, gain [interval], verdict
    x0, x1 = MARGIN + label_w, cols[0] - 40
    h = top + max(1, len(rows)) * row_h + 190

    def sx(v):
        return x0 + (x1 - x0) * max(0.0, min(100.0, v)) / 100

    out = _head(f, _eyebrow(meta), "PM Index: Claude alone and with each repo")
    for v in (0, 25, 50, 75, 100):
        out.append(
            f'<path d="M{sx(v):.1f} {top - 18}V{top + len(rows) * row_h - 10}" stroke="{BORDER}" stroke-width="1"/>'
        )
        out.append(f["mono"](str(v), sx(v), top - 26, 12, FAINT, "middle"))
    for x, t in zip(cols, ("index", "gain  [95% interval]", "beats Claude alone"), strict=True):
        out.append(f["mono"](t, x, top - 26, 12, FAINT))
    for i, r in enumerate(rows):
        y = top + i * row_h + 8
        alone, mine = 10 * _num(r["baseline_score"]), 10 * _num(r["score"])
        gain, lo, hi = _num(r.get("gain")), _num(r.get("gain_low")), _num(r.get("gain_high"))
        rank = f"{r.get('rank', '')}{'=' if str(r.get('tied')) == 'True' else ''}"
        out.append(f["mono"](f"{rank:>3}  {_short(r['repo'])}", MARGIN, y + 5, 13.5, INK))
        if lo is not None and hi is not None:
            a, b = sx(alone + 10 * lo), sx(alone + 10 * hi)
            out.append(f'<rect x="{min(a, b):.1f}" y="{y - 6}" width="{abs(b - a):.1f}" height="12" rx="6" '
                       f'fill="{VIOLET}" fill-opacity="0.14"><title>95% interval of the gain</title>'
                       "</rect>")  # fmt: skip
        out.append(
            f'<path d="M{sx(alone):.1f} {y}H{sx(mine):.1f}" stroke="{VIOLET}" stroke-opacity="0.35" stroke-width="3"/>'
        )
        out.append(f'<circle cx="{sx(alone):.1f}" cy="{y}" r="6" fill="{WHITE}" stroke="{FAINT}" stroke-width="1.6">'
                   f"<title>Claude alone: {alone:.0f}</title></circle>")  # fmt: skip
        out.append(f'<circle cx="{sx(mine):.1f}" cy="{y}" r="7" fill="{VIOLET}"><title>{_esc(r["repo"])}: {mine:.0f}'
                   "</title></circle>")  # fmt: skip
        out.append(f["mono"](f"{mine:.0f}", cols[0], y + 5, 13, INK))
        interval = "" if lo is None or hi is None else f"  [{_pts(10 * lo, None)}, {_pts(10 * hi, None)}]"
        verdict = str(r.get("beats_baseline") or "n/a")
        out.append(f["mono"](f"{_pts(10 * gain, None)}{interval}" if gain is not None else "—", cols[1], y + 5, 13,
                             VIOLET if verdict == "yes" else INK))  # fmt: skip
        flags = [x for x in str(r.get("flags") or "").split(";") if x]
        out.append(f["mono"](verdict + (f"  {'+'.join(flags)} flag" if flags else ""), cols[2], y + 5, 13,
                             VIOLET if verdict == "yes" else FAINT))  # fmt: skip
    y = top + len(rows) * row_h + 30
    out += [
        f'<circle cx="{MARGIN + 6}" cy="{y}" r="6" fill="{WHITE}" stroke="{FAINT}" stroke-width="1.6"/>',
        f["sans"]("Claude alone", MARGIN + 20, y + 5, 14, MUTED),
        f'<circle cx="{MARGIN + 150}" cy="{y}" r="7" fill="{VIOLET}"/>',
        f["sans"]("with the repo", MARGIN + 164, y + 5, 14, MUTED),
        f'<rect x="{MARGIN + 290}" y="{y - 6}" width="34" height="12" rx="6" fill="{VIOLET}" fill-opacity="0.14"/>',
        f["sans"]("95% interval of the gain", MARGIN + 332, y + 5, 14, MUTED),
    ]
    out += _notes(f, [
        "PM Index: mean score on the tasks' strict 10-criterion rubrics, out of 100, each task counting once.",
        "A criterion counts only when the blind judge quotes the passage of the answer that proves it.",
        "Gain: the repo's index minus Claude alone's on the same tasks.",
        "A repo beats Claude alone when the whole interval is above 0, with 3 tasks or more.",
        "Rank: repos whose intervals overlap share a rank (=). Flag: cost or latency above 3× Claude alone.",
    ], y + 40)  # fmt: skip
    return _card(h, "PM Index of Claude alone and with each repo", out)


# ── 2. task heatmap ───────────────────────────────────────────────────────────


def _diverging(g: float) -> tuple[str, bool]:
    """(fill, strong) for a gain in points: gray within ±0.25, then four steps per side up to ±3 and beyond.
    ``strong`` steps take white text."""
    if abs(g) < 0.25:
        return MID, False
    step = 0 if abs(g) < 1 else 1 if abs(g) < 2 else 2 if abs(g) < 3 else 3
    return (GREEN if g > 0 else RED)[step], step >= 2


def task_heatmap(repos: list[dict], per_task: list[dict], meta: dict | None = None, f=None) -> str:
    """Gain per repo and task (held-out tasks already pooled as one column)."""
    f = f or fonts()
    tasks = sorted({g["task"] for g in per_task}, key=lambda t: (t == "held-out", t))
    label_w, top, ch = 330, 150, 34
    cw = max(48, min(76, (W - 2 * MARGIN - label_w) / max(1, len(tasks))))
    h = top + max(1, len(repos)) * ch + 150
    out = _head(f, _eyebrow(meta), "Gain over Claude alone, task by task")
    for j, t in enumerate(tasks):
        out.append(f["mono"](t, MARGIN + label_w + j * cw + cw / 2, top - 14, 12, FAINT, "middle"))
    for i, r in enumerate(repos):
        y = top + i * ch
        out.append(f["mono"](_short(r["repo"]), MARGIN, y + 21, 13.5, INK))
        for j, t in enumerate(tasks):
            cell = next((g for g in per_task if g["arm"] == r["arm"] and g["task"] == t), None)
            g = _num(cell["gain"]) if cell else None
            if g is None:
                continue
            fill, strong = _diverging(g)
            score, base = _num(cell.get("score")), _num(cell.get("baseline"))
            tip = f"{r['repo']} on {t}: {_pts(10 * g, 0)} points" + (
                f" ({10 * score:.0f} vs {10 * base:.0f} for Claude alone)"
                if score is not None and base is not None
                else ""
            )
            cx = MARGIN + label_w + j * cw
            out.append(f'<rect x="{cx + 2:.1f}" y="{y + 2}" width="{cw - 4:.1f}" height="{ch - 4}" rx="6" '
                       f'fill="{fill}"><title>{_esc(tip)}</title></rect>')  # fmt: skip
            out.append(f["mono"](_pts(10 * g, 0), cx + cw / 2, y + 21, 13, WHITE if strong else INK, "middle"))
    y = top + len(repos) * ch + 34
    scale = [(-3.5, RED[3]), (-2.5, RED[2]), (-1.5, RED[1]), (-0.5, RED[0]), (0, MID),
             (0.5, GREEN[0]), (1.5, GREEN[1]), (2.5, GREEN[2]), (3.5, GREEN[3])]  # fmt: skip
    for k, (_v, fill) in enumerate(scale):
        out.append(f'<rect x="{MARGIN + k * 44}" y="{y}" width="40" height="14" rx="4" fill="{fill}"/>')
    out += [f["mono"]("-30", MARGIN + 20, y + 32, 12, FAINT, "middle"),
            f["mono"]("0", MARGIN + 4 * 44 + 20, y + 32, 12, FAINT, "middle"),
            f["mono"]("+30", MARGIN + 8 * 44 + 20, y + 32, 12, FAINT, "middle")]  # fmt: skip
    out += _notes(f, ["PM Index points: the repo's mean score on the task minus Claude alone's, out of 100.",
                      "Red: lower than Claude alone, green: higher, gray: within 2.5 points."], y + 62)  # fmt: skip
    return _card(h, "Gain over Claude alone, task by task", out)


# ── 3 and 4. scatter plots ────────────────────────────────────────────────────


def _span(values, floor: float = 10.0) -> float:
    """Half-width of a symmetric axis around 0 that holds every value, rounded up to ten points."""
    return 10.0 * math.ceil(max([abs(v) for v in values if v is not None] + [floor]) / 10)


def _ticks(span: float) -> list[float]:
    step = 10.0 if span <= 30 else 20.0 if span <= 60 else 50.0
    n = int(span // step)
    return [i * step for i in range(-n, n + 1)]


def _scatter(points, *, f, meta, xkey, xlabel, xmax, xticks, xfmt, title, notes, vline=None) -> str:
    left, top, plot_h = MARGIN + 60, 150, 380
    right = W - MARGIN - 40
    h = top + plot_h + 80 + 24 * len(notes)
    gains = [None if _num(p.get("gain")) is None else 10 * _num(p.get("gain")) for p in points]  # index points
    span = _span(gains)

    def x(v):
        return left + (right - left) * min(v, xmax) / xmax

    def y(v):
        return top + plot_h * (1 - (v + span) / (2 * span))

    out = _head(f, _eyebrow(meta), title)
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
        tip = f"{p['repo']}: gain {_pts(yv, 0)}, {xlabel} {xfmt(xv)}"
        out.append(  # a surface ring keeps overlapping dots apart
            f'<circle cx="{x(xv):.1f}" cy="{y(yv):.1f}" r="7" fill="{VIOLET}" stroke="{WHITE}" stroke-width="2">'
            f"<title>{_esc(tip)}</title></circle>"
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
        return area + (1000.0 if crossed else 0.0)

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
        notes=["Fresh tokens: input, cache writes and output per run (cache reads re-count the same context).",
               f"Above {guardrail:g}× Claude alone a repo carries a cost flag; below, cost is not in the verdict."],
        vline=guardrail,
    )  # fmt: skip


def trigger_vs_gain(repos: list[dict], meta: dict | None = None, f=None) -> str:
    return _scatter(
        repos,
        f=f or fonts(),
        meta=meta,
        xkey="trigger_rate",
        xlabel="trigger rate: runs where one of the repo's skills or agents ran",
        xmax=1.0,
        xticks=[0, 0.25, 0.5, 0.75, 1.0],
        xfmt=lambda v: f"{v:.0%}",
        title="Does firing skills pay off?",
        notes=["Each point is a repo. Up and right: its skills fire and its answers score higher than Claude alone."],
    )


def write_all(
    out: Path,
    repos: list[dict],
    per_task: list[dict],
    *,
    guardrail: float = 3.0,
    meta: dict | None = None,
    forced: list[dict] | None = None,
) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    for old in OLD_FIGURES:
        (out / old).unlink(missing_ok=True)
    f = fonts()
    figures = {
        "1-pm-index.svg": pm_index(repos, meta, f),
        "2-task-heatmap.svg": task_heatmap(repos, per_task, meta, f),
        "3-quality-vs-cost.svg": quality_vs_cost(repos, guardrail, meta, f),
        "4-trigger-vs-gain.svg": trigger_vs_gain(repos, meta, f),
    }
    if forced:
        figures["5-skills-forced.svg"] = skills_forced(forced, meta, f)
    else:
        (out / "5-skills-forced.svg").unlink(missing_ok=True)
    paths = []
    for name, svg in figures.items():
        (out / name).write_text(svg, encoding="utf-8")
        paths.append(out / name)
    return paths


# ── 5. skills forced ──────────────────────────────────────────────────────────


def skills_forced(rows: list[dict], meta: dict | None = None, f=None) -> str:
    """Per repo, on the tasks it maps a skill to: the gain as installed (hollow) and with the
    mapped skills forced (violet, with its interval), in PM Index points, and the change between
    the two, paired task by task. A repo with under 3 mapped tasks (a run-level interval, no
    verdict) is dashed and never sets the axis."""
    f = f or fonts()
    rows = [r for r in rows if _num(r.get("gain")) is not None]
    row_h, top, label_w = 34, 150, 330
    # skill ran, forced gain [interval], as installed, change [interval]
    cols = [W - MARGIN - 460, W - MARGIN - 375, W - MARGIN - 235, W - MARGIN - 130]
    x0, x1 = MARGIN + label_w, cols[0] - 40
    pilot = [r.get("interval_unit") == "runs" for r in rows]
    values = [10 * _num(r.get(k)) for r, p in zip(rows, pilot, strict=True)
              for k in (("installed_gain", "gain") if p else ("gain_low", "gain_high", "installed_gain", "gain"))
              if _num(r.get(k)) is not None]  # fmt: skip
    lo = min(-10.0, 10 * (min(values, default=0) // 10))
    hi = max(20.0, 10 * (-(-max(values, default=0) // 10)))
    notes = [
        "Gain over Claude alone in PM Index points, on the tasks each repo maps a skill to (fixed before any run).",
        "Skills forced: one sentence before the brief asks Claude to load the mapped skills; the judge never sees it.",
        "Skill ran: share of forced runs that loaded a mapped skill. Change: forced minus installed, paired by task.",
        "Diagnostic only: Table 1 ranks the repos as installed, where Claude decides on its own.",
    ]
    if any(pilot):
        notes.append("† Fewer than 3 mapped tasks, no verdict: the dashed interval redraws these few tasks and"
                     " their runs, and never sets the axis.")  # fmt: skip
    h = top + max(1, len(rows)) * row_h + 94 + 24 * len(notes)

    def sx(v):
        return x0 + (x1 - x0) * (max(lo, min(hi, v)) - lo) / (hi - lo)

    def iv(a, b):
        return "" if a is None or b is None else f"  [{_pts(10 * a, None)}, {_pts(10 * b, None)}]"

    out = _head(f, _eyebrow(meta), "Skills forced: gain over Claude alone")
    step = 10
    v = lo
    while v <= hi:
        dash = ' stroke-dasharray="4 4"' if v == 0 else ""
        color = FAINT if v == 0 else BORDER
        out.append(f'<path d="M{sx(v):.1f} {top - 18}V{top + len(rows) * row_h - 10}" stroke="{color}"'
                   f' stroke-width="1"{dash}/>')  # fmt: skip
        out.append(f["mono"](_pts(v, 0), sx(v), top - 26, 12, FAINT, "middle"))
        v += step
    for x, t in zip(cols, ("skill ran", "forced [95%]", "as installed", "change [95%]"), strict=True):
        out.append(f["mono"](t, x, top - 26, 12, FAINT))
    for i, r in enumerate(rows):
        y = top + i * row_h + 8
        gain, glo, ghi = 10 * _num(r["gain"]), _num(r.get("gain_low")), _num(r.get("gain_high"))
        inst = _num(r.get("installed_gain"))
        out.append(f["mono"](_short(r["repo"]), MARGIN, y + 5, 13.5, INK))
        if glo is not None and ghi is not None:
            a, b = sx(10 * glo), sx(10 * ghi)
            if pilot[i]:
                tip = f"95% interval over the runs of {r.get('tasks')} tasks only: no verdict"
                style = f' fill-opacity="0.06" stroke="{VIOLET}" stroke-opacity="0.5" stroke-dasharray="3 3"'
            else:
                tip, style = "95% interval, skills forced", ' fill-opacity="0.14"'
            out.append(f'<rect x="{min(a, b):.1f}" y="{y - 6}" width="{max(2.0, abs(b - a)):.1f}" height="12"'
                       f' rx="6" fill="{VIOLET}"{style}><title>{tip}</title></rect>')  # fmt: skip
        if inst is not None:
            out.append(f'<path d="M{sx(10 * inst):.1f} {y}H{sx(gain):.1f}" stroke="{VIOLET}" stroke-opacity="0.35"'
                       ' stroke-width="3"/>')  # fmt: skip
            tip = f"as installed: {_pts(10 * inst, None)}"
            out.append(f'<circle cx="{sx(10 * inst):.1f}" cy="{y}" r="6" fill="{WHITE}" stroke="{FAINT}"'
                       f' stroke-width="1.6"><title>{tip}</title></circle>')  # fmt: skip
        out.append(f'<circle cx="{sx(gain):.1f}" cy="{y}" r="7" fill="{VIOLET}" stroke="{WHITE}" stroke-width="2">'
                   f"<title>{_esc(r['repo'])}, skills forced: {_pts(gain, None)}</title></circle>")  # fmt: skip
        ran = _num(r.get("forced_ran"))
        out.append(f["mono"]("—" if ran is None else f"{100 * ran:.0f}%", cols[0], y + 5, 13, INK))
        mark = "†" if pilot[i] else ""
        out.append(f["mono"](f"{_pts(gain, None)}{iv(glo, ghi)}{mark}", cols[1], y + 5, 13, INK))
        out.append(f["mono"]("—" if inst is None else _pts(10 * inst, None), cols[2], y + 5, 13, FAINT))
        diff = _num(r.get("forced_minus_installed"))
        change = "—" if diff is None else _pts(10 * diff, None) + iv(_num(r.get("diff_low")), _num(r.get("diff_high")))
        out.append(f["mono"](change, cols[3], y + 5, 13, INK))
    y = top + len(rows) * row_h + 30
    out += [
        f'<circle cx="{MARGIN + 6}" cy="{y}" r="6" fill="{WHITE}" stroke="{FAINT}" stroke-width="1.6"/>',
        f["sans"]("repo as installed", MARGIN + 20, y + 5, 14, MUTED),
        f'<circle cx="{MARGIN + 180}" cy="{y}" r="7" fill="{VIOLET}"/>',
        f["sans"]("mapped skills forced", MARGIN + 194, y + 5, 14, MUTED),
        f'<rect x="{MARGIN + 360}" y="{y - 6}" width="34" height="12" rx="6" fill="{VIOLET}" fill-opacity="0.14"/>',
        f["sans"]("95% interval, skills forced", MARGIN + 402, y + 5, 14, MUTED),
    ]
    out += _notes(f, notes, y + 40)
    return _card(h, "Gain over Claude alone with each repo's mapped skills forced", out)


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
METHOD_CHECKS = (
    "Rubrics hardened on a separate calibration edition, never on the answers that are scored",
    "Every rubric audited independently before grading: figures recomputed, ambiguities fixed",
    "Judge consistency: a sample of answers judged twice, criterion by criterion",
    "Human calibration: a person labels a blind sample, criterion by criterion",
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
    checks = [_wrap(f["sans"], text, 13.5, kw - 52) for text in METHOD_CHECKS]
    kh = 26 + 19 * max(len(c) for c in checks)
    for i, lines in enumerate(checks):
        x = MARGIN + i * (kw + 16)
        out.append(f'<rect x="{x:.1f}" y="{y + 16}" width="{kw:.1f}" height="{kh}" rx="12" fill="{WHITE}"'
                   f' fill-opacity="0.7" stroke="{BORDER}"/>')  # fmt: skip
        out.append(f'<circle cx="{x + 24:.1f}" cy="{y + 39}" r="9" fill="{VIOLET}" fill-opacity="0.14"/>')
        out.append(f'<path d="M{x + 19.5:.1f} {y + 39}l3 3l6 -6" fill="none" stroke="{VIOLET}" stroke-width="2"'
                   ' stroke-linecap="round" stroke-linejoin="round"/>')  # fmt: skip
        out += [f["sans"](line, x + 42, y + 44 + 19 * k, 13.5, INK) for k, line in enumerate(lines)]
    h = int(y + 16 + kh + 40)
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

"""The four figures of PRD §6.2, as self-contained SVG files (no plotting dependency).

1. gain bars: each repo's rubric gain over Claude alone, in points out of 10, with its interval
   and the zero line (the signature image);
2. quality vs cost: gain against fresh-token overhead, point size = median latency, the 3×
   guardrail as a dashed line;
3. task heatmap: repos × tasks, cell = gain on that task, diverging blue (better than Claude
   alone) / red (worse) around a gray zero;
4. trigger rate vs gain.

Colours follow the dataviz reference palette (one series hue, a blue <-> red diverging pair
with a gray midpoint, recessive chrome), with light and dark steps switched by
``prefers-color-scheme`` inside the SVG. Every mark carries a ``<title>`` tooltip and every
heatmap cell its value as text, so colour never carries meaning alone; every chart has a table
twin in summary.md.
"""

from __future__ import annotations

import html
import math
from pathlib import Path

OLD_FIGURES = ("1-win-rate.svg", "4-trigger-vs-win.svg")  # names of the pairwise era
FONT = 'system-ui, -apple-system, "Segoe UI", sans-serif'
STYLE = """
<style>
  svg { --surface:#fcfcfb; --ink:#0b0b0b; --ink2:#52514e; --muted:#898781; --grid:#e1e0d9; --axis:#c3c2b7;
        --series:#2a78d6; --mid:#f0efec; --b1:#b7d3f6; --b2:#6da7ec; --b3:#2a78d6; --b4:#184f95;
        --r1:#f7cdcc; --r2:#ee9493; --r3:#e34948; --r4:#a8302f; --flag:#d03b3b; --on-strong:#ffffff; }
  @media (prefers-color-scheme: dark) {
    svg { --surface:#1a1a19; --ink:#f0efec; --ink2:#c3c2b7; --grid:#2c2c2a; --axis:#383835;
          --series:#3987e5; --mid:#383835; --b1:#184f95; --b2:#256abf; --b3:#5598e7; --b4:#9ec5f4;
          --r1:#6e2524; --r2:#a8302f; --r3:#e66767; --r4:#f4a9a8; --on-strong:#0b0b0b; }
  }
  .bg { fill: var(--surface); }
  .t { fill: var(--ink); font: 600 15px FONTFAMILY; }
  .st { fill: var(--ink2); font: 12px FONTFAMILY; }
  .lab { fill: var(--ink2); font: 12px FONTFAMILY; }
  .val { fill: var(--ink); font: 12px FONTFAMILY; font-variant-numeric: tabular-nums; }
  .tick { fill: var(--muted); font: 11px FONTFAMILY; font-variant-numeric: tabular-nums; }
  .grid { stroke: var(--grid); stroke-width: 1; }
  .axis { stroke: var(--axis); stroke-width: 1; }
  .ref { stroke: var(--ink2); stroke-width: 1.5; stroke-dasharray: 4 3; }
  .bar { fill: var(--series); }
  .ci { stroke: var(--ink); stroke-width: 1.5; }
  .dot { fill: var(--series); stroke: var(--surface); stroke-width: 2; }
  .flag { fill: var(--flag); font: 600 11px FONTFAMILY; }
  .cell { fill: var(--ink); font: 11px FONTFAMILY; font-variant-numeric: tabular-nums; }
  .cell.strong { fill: var(--on-strong); }
</style>
""".replace("FONTFAMILY", FONT)


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _esc(s) -> str:
    return html.escape(str(s), quote=True)


def _svg(width: int, height: int, title: str, subtitle: str, body: list[str]) -> str:
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{_esc(title)}">',
            f"<title>{_esc(title)}</title>",
            STYLE,
            f'<rect class="bg" width="{width}" height="{height}" rx="8"/>',
            f'<text class="t" x="16" y="26">{_esc(title)}</text>',
            f'<text class="st" x="16" y="44">{_esc(subtitle)}</text>',
            *body,
            "</svg>",
        ]
    )


def _short(repo: str) -> str:
    return repo if len(repo) <= 34 else repo[:33] + "…"


def _pts(v: float, digits: int = 1) -> str:
    """A gain in points, signed; zero (and anything that rounds to it) without a sign."""
    text = f"{v:+.{digits}f}"
    return text[1:] if float(text) == 0 else text


def _span(values, floor: float = 1.0) -> float:
    """Half-width of a symmetric axis around 0 that holds every value, rounded up to a whole point."""
    m = max([abs(v) for v in values if v is not None] + [floor])
    return float(math.ceil(m))


def _ticks(span: float) -> list[float]:
    step = 1.0 if span <= 3 else 2.0 if span <= 6 else 5.0
    n = int(span // step)
    return [i * step for i in range(-n, n + 1)]


def gain_bars(repos: list[dict]) -> str:
    """Figure 1: one horizontal bar per repo from the zero line, interval whiskers."""
    rows = [r for r in repos if _num(r.get("gain")) is not None]
    left, right, top, row_h = 250, 210, 70, 30
    width = 880
    plot_w = width - left - right
    height = top + row_h * max(1, len(rows)) + 40
    span = _span([_num(r.get(k)) for r in rows for k in ("gain", "gain_low", "gain_high")])

    def x(v):
        return left + plot_w * (v + span) / (2 * span)

    body = []
    for v in _ticks(span):
        body.append(f'<line class="grid" x1="{x(v):.1f}" y1="{top - 6}" x2="{x(v):.1f}" y2="{height - 34}"/>')
        body.append(f'<text class="tick" x="{x(v):.1f}" y="{height - 18}" text-anchor="middle">{_pts(v, 0)}</text>')
    for i, r in enumerate(rows):
        y = top + i * row_h
        g, lo, hi = _num(r["gain"]), _num(r.get("gain_low")), _num(r.get("gain_high"))
        rank = f"{r.get('rank', '')}{'=' if str(r.get('tied')) == 'True' else ''}"
        body.append(f'<text class="lab" x="{left - 10}" y="{y + 15}" text-anchor="end">{_esc(rank)}  '
                    f"{_esc(_short(r['repo']))}</text>")  # fmt: skip
        ci = f" [{_pts(lo)}, {_pts(hi)}]" if lo is not None and hi is not None else ""
        tip = f"{r['repo']}: {_pts(g)} points{ci}"
        x0, x1 = sorted((x(0), x(g)))
        w = max(2.0, x1 - x0)
        if g >= 0:  # rounded at the data end, square at the zero line
            d = f"M{x0:.1f},{y + 6} h{w - 4:.1f} a4,4 0 0 1 4,4 v4 a4,4 0 0 1 -4,4 h{-(w - 4):.1f} z"
        else:
            d = f"M{x1:.1f},{y + 6} h{-(w - 4):.1f} a4,4 0 0 0 -4,4 v4 a4,4 0 0 0 4,4 h{w - 4:.1f} z"
        body.append(f'<path class="bar" d="{d}"><title>{_esc(tip)}</title></path>')
        if lo is not None and hi is not None:
            body.append(f'<line class="ci" x1="{x(lo):.1f}" y1="{y + 12}" x2="{x(hi):.1f}" y2="{y + 12}"/>')
            for e in (lo, hi):
                body.append(f'<line class="ci" x1="{x(e):.1f}" y1="{y + 7}" x2="{x(e):.1f}" y2="{y + 17}"/>')
        label = f"{_pts(g)}{ci}"
        body.append(f'<text class="val" x="{x(span) + 8:.1f}" y="{y + 16}">{label}</text>')
        flags = [f for f in str(r.get("flags") or "").split(";") if f]
        if flags:
            body.append(
                f'<text class="flag" x="{width - 12}" y="{y + 16}" text-anchor="end">⚑ {_esc(", ".join(flags))}</text>'
            )
    body.append(f'<line class="ref" x1="{x(0):.1f}" y1="{top - 10}" x2="{x(0):.1f}" y2="{height - 34}"/>')
    body.append(f'<text class="tick" x="{x(0) + 4:.1f}" y="{top - 12}">Claude alone</text>')
    return _svg(
        width,
        height,
        "Rubric gain over Claude alone (points out of 10)",
        "Bars: repo's score minus Claude alone's, averaged over tasks. Whiskers: interval. Right of the line = better.",
        body,
    )


def _scatter(points, *, xkey, xlabel, xmax, title, subtitle, xfmt, xticks, vline=None, sizekey=None):
    left, right, top, bottom = 70, 30, 70, 50
    width, height = 760, 460
    pw, ph = width - left - right, height - top - bottom
    span = _span([_num(p.get("gain")) for p in points])

    def x(v):
        return left + pw * min(v, xmax) / xmax

    def y(v):
        return top + ph * (1 - (v + span) / (2 * span))

    body = []
    for v in _ticks(span):
        body.append(f'<line class="grid" x1="{left}" y1="{y(v):.1f}" x2="{width - right}" y2="{y(v):.1f}"/>')
        body.append(f'<text class="tick" x="{left - 8}" y="{y(v) + 4:.1f}" text-anchor="end">{_pts(v, 0)}</text>')
    for v in xticks:
        body.append(f'<text class="tick" x="{x(v):.1f}" y="{height - bottom + 18}" text-anchor="middle">'
                    f"{xfmt(v)}</text>")  # fmt: skip
    body.append(f'<line class="axis" x1="{left}" y1="{height - bottom}" x2="{width - right}" y2="{height - bottom}"/>')
    body.append(f'<line class="ref" x1="{left}" y1="{y(0):.1f}" x2="{width - right}" y2="{y(0):.1f}"/>')
    body.append(f'<text class="tick" x="{width - right}" y="{y(0) - 6:.1f}" text-anchor="end">Claude alone</text>')
    if vline is not None:
        body.append(f'<line class="ref" x1="{x(vline):.1f}" y1="{top}" x2="{x(vline):.1f}" y2="{height - bottom}"/>')
        body.append(f'<text class="tick" x="{x(vline) + 4:.1f}" y="{top + 12}">guardrail {xfmt(vline)}</text>')
    body.append(f'<text class="tick" x="{left + pw / 2:.1f}" y="{height - 10}" text-anchor="middle">{xlabel}</text>')
    body.append(f'<text class="tick" x="16" y="{top - 14}">Gain (points)</text>')
    sizes = [_num(p.get(sizekey)) for p in points] if sizekey else []
    smax = max([s for s in sizes if s] or [1])
    for p in points:
        xv, yv = _num(p.get(xkey)), _num(p.get("gain"))
        if xv is None or yv is None:
            continue
        r = 5 + (7 * (_num(p.get(sizekey)) or 0) / smax if sizekey else 0)
        tip = f"{p['repo']}: gain {_pts(yv)}, {xlabel.lower()} {xfmt(xv)}"
        body.append(
            f'<circle class="dot" cx="{x(xv):.1f}" cy="{y(yv):.1f}" r="{r:.1f}"><title>{_esc(tip)}</title></circle>'
        )
        right_half = x(xv) > left + pw * 0.6  # label on the left, so it never runs off the plot
        lx, anchor = (x(xv) - r - 4, "end") if right_half else (x(xv) + r + 4, "start")
        body.append(f'<text class="lab" x="{lx:.1f}" y="{y(yv) + 4:.1f}" text-anchor="{anchor}">'
                    f'{_esc(_short(p["repo"]))}</text>')  # fmt: skip
    return _svg(width, height, title, subtitle, body)


def quality_vs_cost(repos: list[dict], guardrail: float = 3.0) -> str:
    xs = [_num(r.get("token_overhead")) for r in repos]
    xmax = float(math.ceil(max([guardrail * 1.2] + [v * 1.1 for v in xs if v])))
    step = 1 if xmax <= 6 else 2 if xmax <= 12 else 5
    return _scatter(
        repos,
        xkey="token_overhead",
        xlabel="Fresh tokens per run vs Claude alone",
        xmax=xmax,
        title="Quality against cost",
        subtitle="Point size: median seconds per run. Dashed: the 3× cost guardrail and Claude alone (gain 0).",
        xfmt=lambda v: f"{v:g}×",
        xticks=[float(i) for i in range(0, int(xmax) + 1, step)],
        vline=guardrail,
        sizekey="median_seconds",
    )


def trigger_vs_gain(repos: list[dict]) -> str:
    return _scatter(
        repos,
        xkey="trigger_rate",
        xlabel="Trigger rate (runs where one of the repo's skills or agents ran)",
        xmax=1.0,
        title="Does firing skills pay off?",
        subtitle="Each point is a repo. Up and right: skills fire and the answers score higher.",
        xfmt=lambda v: f"{v:.0%}",
        xticks=[0, 0.25, 0.5, 0.75, 1.0],
    )


def _diverging(g: float) -> tuple[str, bool]:
    """Fill for a gain in points: gray within ±0.25, then four steps per side up to ±3 and beyond.
    Returns (fill, strong): the label takes the mode's on-strong ink on the two strongest steps."""
    if abs(g) < 0.25:
        return "var(--mid)", False
    step = 1 if abs(g) < 1 else 2 if abs(g) < 2 else 3 if abs(g) < 3 else 4
    return f"var(--{'b' if g > 0 else 'r'}{step})", step >= 3


def task_heatmap(repos: list[dict], per_task: list[dict]) -> str:
    """Figure 3: gain per repo and task (held-out tasks already pooled as one column)."""
    tasks = sorted({g["task"] for g in per_task}, key=lambda t: (t == "held-out", t))
    left, top, cw, ch = 250, 70, 56, 28
    width = max(560, left + cw * max(1, len(tasks)) + 30)
    height = top + ch * max(1, len(repos)) + 24
    body = []
    for j, t in enumerate(tasks):
        body.append(f'<text class="tick" x="{left + j * cw + cw / 2:.1f}" y="{top - 8}" text-anchor="middle">'
                    f"{_esc(t)}</text>")  # fmt: skip
    for i, r in enumerate(repos):
        y = top + i * ch
        body.append(
            f'<text class="lab" x="{left - 10}" y="{y + 18}" text-anchor="end">{_esc(_short(r["repo"]))}</text>'
        )
        for j, t in enumerate(tasks):
            cell = next((g for g in per_task if g["arm"] == r["arm"] and g["task"] == t), None)
            g = _num(cell["gain"]) if cell else None
            if g is None:
                continue
            fill, strong = _diverging(g)
            score = _num(cell.get("score"))
            tip = f"{r['repo']} on {t}: {_pts(g)} points" + (
                f" ({score:.1f} vs {_num(cell['baseline']):.1f} for Claude alone)" if score is not None else ""
            )
            cx = left + j * cw
            body.append(
                f'<rect x="{cx + 1}" y="{y + 1}" width="{cw - 2}" height="{ch - 2}" rx="3" fill="{fill}">'
                f"<title>{_esc(tip)}</title></rect>"
            )
            body.append(f'<text class="cell{" strong" if strong else ""}" x="{cx + cw / 2:.1f}" y="{y + 18}" '
                        f'text-anchor="middle">{_pts(g)}</text>')  # fmt: skip
    return _svg(
        width,
        height,
        "Per task: gain over Claude alone (points out of 10)",
        "Blue: the repo scores higher than Claude alone on that task; red: lower; gray: within a quarter point.",
        body,
    )


def write_all(out: Path, repos: list[dict], per_task: list[dict], *, guardrail: float = 3.0) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    for old in OLD_FIGURES:
        (out / old).unlink(missing_ok=True)
    figures = {
        "1-gain.svg": gain_bars(repos),
        "2-quality-vs-cost.svg": quality_vs_cost(repos, guardrail),
        "3-task-heatmap.svg": task_heatmap(repos, per_task),
        "4-trigger-vs-gain.svg": trigger_vs_gain(repos),
    }
    paths = []
    for name, svg in figures.items():
        (out / name).write_text(svg, encoding="utf-8")
        paths.append(out / name)
    return paths

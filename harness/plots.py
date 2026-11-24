"""The four figures of PRD §6.2, as self-contained SVG files (no plotting dependency).

1. win-rate bars with intervals and the 50 % line (the signature image);
2. quality vs cost: win rate against fresh-token overhead, point size = median latency, the
   3× guardrail as a dashed line;
3. task heatmap: repos × tasks, cell = share of runs won;
4. trigger rate vs win rate.

Colours follow the dataviz reference palette (one series hue, a one-hue sequential ramp,
recessive chrome), with light and dark steps switched by ``prefers-color-scheme`` inside the
SVG. Every mark carries a ``<title>`` tooltip; every chart has a table twin in summary.md.
"""

from __future__ import annotations

import html
from pathlib import Path

FONT = 'system-ui, -apple-system, "Segoe UI", sans-serif'
STYLE = """
<style>
  svg { --surface:#fcfcfb; --ink:#0b0b0b; --ink2:#52514e; --muted:#898781; --grid:#e1e0d9; --axis:#c3c2b7;
        --series:#2a78d6; --s0:#f0efec; --s1:#b7d3f6; --s2:#6da7ec; --s3:#2a78d6; --s4:#184f95; --flag:#d03b3b; }
  @media (prefers-color-scheme: dark) {
    svg { --surface:#1a1a19; --ink:#f0efec; --ink2:#c3c2b7; --grid:#2c2c2a; --axis:#383835;
          --series:#3987e5; --s0:#383835; --s1:#184f95; --s2:#256abf; --s3:#5598e7; --s4:#9ec5f4; }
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
  .cell { font: 11px FONTFAMILY; font-variant-numeric: tabular-nums; }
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


def win_rate_bars(repos: list[dict]) -> str:
    """Figure 1: one horizontal bar per repo, interval whiskers, 50 % reference line."""
    rows = [r for r in repos if _num(r.get("win_rate")) is not None]
    left, right, top, row_h = 250, 70, 70, 30
    width = 760
    plot_w = width - left - right
    height = top + row_h * max(1, len(rows)) + 40

    def x(v):
        return left + plot_w * v

    body = []
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        body.append(f'<line class="grid" x1="{x(v):.1f}" y1="{top - 6}" x2="{x(v):.1f}" y2="{height - 34}"/>')
        body.append(f'<text class="tick" x="{x(v):.1f}" y="{height - 18}" text-anchor="middle">{v:.0%}</text>')
    for i, r in enumerate(rows):
        y = top + i * row_h
        wr, lo, hi = _num(r["win_rate"]), _num(r.get("ci_low")), _num(r.get("ci_high"))
        rank = f"{r.get('rank', '')}{'=' if str(r.get('tied')) == 'True' else ''}"
        body.append(f'<text class="lab" x="{left - 10}" y="{y + 15}" text-anchor="end">{_esc(rank)}  '
                    f"{_esc(_short(r['repo']))}</text>")  # fmt: skip
        tip = f"{r['repo']}: {wr:.0%}" + (f" [{lo:.0%}, {hi:.0%}]" if lo is not None else "")
        w = max(2.0, plot_w * wr)
        body.append(
            f'<path class="bar" d="M{left},{y + 6} h{w - 4:.1f} a4,4 0 0 1 4,4 v4 a4,4 0 0 1 -4,4 h{-(w - 4):.1f} z">'
            f"<title>{_esc(tip)}</title></path>"
        )
        if lo is not None and hi is not None:
            body.append(f'<line class="ci" x1="{x(lo):.1f}" y1="{y + 12}" x2="{x(hi):.1f}" y2="{y + 12}"/>')
            for e in (lo, hi):
                body.append(f'<line class="ci" x1="{x(e):.1f}" y1="{y + 7}" x2="{x(e):.1f}" y2="{y + 17}"/>')
        label = f"{wr:.0%}" + (f"  [{lo:.0%}–{hi:.0%}]" if lo is not None else "")
        body.append(f'<text class="val" x="{x(max(wr, hi or 0)) + 8:.1f}" y="{y + 16}">{label}</text>')
        flags = [f for f in str(r.get("flags") or "").split(";") if f]
        if flags:
            body.append(
                f'<text class="flag" x="{width - 12}" y="{y + 16}" text-anchor="end">⚑ {_esc(", ".join(flags))}</text>'
            )
    body.append(f'<line class="ref" x1="{x(0.5):.1f}" y1="{top - 10}" x2="{x(0.5):.1f}" y2="{height - 34}"/>')
    body.append(f'<text class="tick" x="{x(0.5) + 4:.1f}" y="{top - 12}">Claude alone</text>')
    return _svg(
        width,
        height,
        "Win rate against Claude alone",
        "Bars: (wins + ½ ties) / pairs. Whiskers: interval. Right of the dashed line = better than Claude alone.",
        body,
    )


def _scatter(points, *, xkey, xlabel, xmax, title, subtitle, xfmt, vline=None, sizekey=None):
    left, right, top, bottom = 70, 30, 70, 50
    width, height = 760, 460
    pw, ph = width - left - right, height - top - bottom

    def x(v):
        return left + pw * min(v, xmax) / xmax

    def y(v):
        return top + ph * (1 - v)

    body = []
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        body.append(f'<line class="grid" x1="{left}" y1="{y(v):.1f}" x2="{width - right}" y2="{y(v):.1f}"/>')
        body.append(f'<text class="tick" x="{left - 8}" y="{y(v) + 4:.1f}" text-anchor="end">{v:.0%}</text>')
    for i in range(5):
        v = xmax * i / 4
        body.append(f'<text class="tick" x="{x(v):.1f}" y="{height - bottom + 18}" text-anchor="middle">'
                    f"{xfmt(v)}</text>")  # fmt: skip
    body.append(f'<line class="axis" x1="{left}" y1="{height - bottom}" x2="{width - right}" y2="{height - bottom}"/>')
    body.append(f'<line class="ref" x1="{left}" y1="{y(0.5):.1f}" x2="{width - right}" y2="{y(0.5):.1f}"/>')
    body.append(f'<text class="tick" x="{width - right}" y="{y(0.5) - 6:.1f}" text-anchor="end">Claude alone</text>')
    if vline is not None:
        body.append(f'<line class="ref" x1="{x(vline):.1f}" y1="{top}" x2="{x(vline):.1f}" y2="{height - bottom}"/>')
        body.append(f'<text class="tick" x="{x(vline) + 4:.1f}" y="{top + 12}">guardrail {xfmt(vline)}</text>')
    body.append(f'<text class="tick" x="{left + pw / 2:.1f}" y="{height - 10}" text-anchor="middle">{xlabel}</text>')
    body.append(f'<text class="tick" x="16" y="{top - 14}">Win rate</text>')
    sizes = [_num(p.get(sizekey)) for p in points] if sizekey else []
    smax = max([s for s in sizes if s] or [1])
    for p in points:
        xv, yv = _num(p.get(xkey)), _num(p.get("win_rate"))
        if xv is None or yv is None:
            continue
        r = 5 + (7 * (_num(p.get(sizekey)) or 0) / smax if sizekey else 0)
        tip = f"{p['repo']}: win rate {yv:.0%}, {xlabel.lower()} {xfmt(xv)}"
        body.append(
            f'<circle class="dot" cx="{x(xv):.1f}" cy="{y(yv):.1f}" r="{r:.1f}"><title>{_esc(tip)}</title></circle>'
        )
        body.append(f'<text class="lab" x="{x(xv) + r + 4:.1f}" y="{y(yv) + 4:.1f}">{_esc(_short(p["repo"]))}</text>')
    return _svg(width, height, title, subtitle, body)


def quality_vs_cost(repos: list[dict], guardrail: float = 3.0) -> str:
    xs = [_num(r.get("token_overhead")) for r in repos]
    xmax = max([guardrail * 1.2] + [v * 1.1 for v in xs if v])
    return _scatter(
        repos,
        xkey="token_overhead",
        xlabel="Fresh tokens per run vs Claude alone",
        xmax=xmax,
        title="Quality against cost",
        subtitle="Point size: median seconds per run. Dashed: the 3× cost guardrail and the 50% line.",
        xfmt=lambda v: f"{v:.1f}×",
        vline=guardrail,
        sizekey="median_seconds",
    )


def trigger_vs_win(repos: list[dict]) -> str:
    return _scatter(
        repos,
        xkey="trigger_rate",
        xlabel="Trigger rate (runs where one of the repo's skills or agents ran)",
        xmax=1.0,
        title="Does firing skills pay off?",
        subtitle="Each point is a repo. Up and right: skills fire and the answers win.",
        xfmt=lambda v: f"{v:.0%}",
    )


def task_heatmap(repos: list[dict], pairs: list[dict], held: set[str] | None = None) -> str:
    """Figure 3: share of runs won per repo and task (held-out tasks in one column)."""
    held = held or set()

    def alias(t):
        return "held-out" if t in held else t

    tasks = sorted({alias(p["task"]) for p in pairs}, key=lambda t: (t == "held-out", t))
    left, top, cw, ch = 250, 70, 52, 28
    width = max(560, left + cw * max(1, len(tasks)) + 30)
    height = top + ch * max(1, len(repos)) + 70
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
            v = [p["verdict"] for p in pairs if p["arm"] == r["arm"] and alias(p["task"]) == t and p["verdict"]]
            if not v:
                continue
            share = (v.count("win") + v.count("tie") / 2) / len(v)
            step = min(4, int(share * 4.999))
            ink = "#ffffff" if step >= 3 else "var(--ink)"
            tip = f"{r['repo']} on {t}: {v.count('win')} won, {v.count('tie')} tied, {v.count('loss')} lost"
            cx = left + j * cw
            body.append(
                f'<rect x="{cx + 1}" y="{y + 1}" width="{cw - 2}" height="{ch - 2}" rx="3" fill="var(--s{step})">'
                f"<title>{_esc(tip)}</title></rect>"
            )
            body.append(f'<text class="cell" x="{cx + cw / 2:.1f}" y="{y + 18}" text-anchor="middle" '
                        f'style="fill:{ink}">{share:.0%}</text>')  # fmt: skip
    return _svg(
        width,
        height,
        "Per task: share of runs won",
        "(wins + ½ ties) / runs against Claude alone; a stronger blue means more won.",
        body,
    )


def write_all(out: Path, repos: list[dict], pairs: list[dict], *, held=None, guardrail: float = 3.0) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    figures = {
        "1-win-rate.svg": win_rate_bars(repos),
        "2-quality-vs-cost.svg": quality_vs_cost(repos, guardrail),
        "3-task-heatmap.svg": task_heatmap(repos, pairs, held),
        "4-trigger-vs-win.svg": trigger_vs_win(repos),
    }
    paths = []
    for name, svg in figures.items():
        (out / name).write_text(svg, encoding="utf-8")
        paths.append(out / name)
    return paths

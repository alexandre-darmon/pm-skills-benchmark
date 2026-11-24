"""CSVs and Markdown for one edition: runs.csv, eval_cost.csv and summary.md (Tables 1 to 4).

Reads runs/<edition>/ (kept runs) and results/<edition>/{pairs,rubric,judge_calls}.csv.
Decisions follow the PRD: quality first; cost and latency flagged only above the guardrail
multiplier; "beats Claude alone" only when the whole interval is above 50 %; overlapping
intervals are ties.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import stats, traces
from .data import BASELINE, ROOT, Contestant
from .judge import judge_folder, provider
from .tables import read_csv, write_csv

README_START = "<!-- results:start -->"
README_END = "<!-- results:end -->"


def collect_runs(edition: str, root: Path = ROOT) -> list[dict]:
    """One row per kept run, with the arm's own skills and agents told apart from Claude Code's."""
    metas = []
    for f in sorted((root / "runs" / edition).glob("*/T*/*.json")):
        meta = json.loads(f.read_text())
        if not meta.get("error"):
            metas.append(meta)
    builtin_skills, builtin_agents = set(), set()
    for m in metas:
        if m["arm"] == BASELINE:
            builtin_skills |= set(m.get("init_skills") or [])
            builtin_agents |= set(m.get("init_agents") or [])
    rows = []
    for m in metas:
        mine = traces.own(m, builtin_skills, builtin_agents)
        rows.append(
            {
                "arm": m["arm"],
                "task": m["task"],
                "run": m["run"],
                "skills_invoked": ";".join(mine["skills"]),
                "skill_reads": len(mine["skill_reads"]),
                "agents_invoked": ";".join(mine["agents"]),
                "invoked": int(bool(mine["skills"] or mine["skill_reads"] or mine["agents"])),
                "tokens_in": traces.total_input_tokens(m),
                "tokens_out": m.get("output_tokens"),
                "usd_api_equiv": m.get("cost_usd"),
                "seconds": None if m.get("duration_ms") is None else round(m["duration_ms"] / 1000, 1),
                "turns": m.get("num_turns"),
                "model": m.get("model"),
                "claude_version": m.get("claude_version"),
            }
        )
    return rows


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _tokens(row):
    a, b = _num(row.get("tokens_in")), _num(row.get("tokens_out"))
    return None if a is None and b is None else (a or 0) + (b or 0)


def _pct(x):
    return "—" if x is None else f"{x * 100:.0f}%"


def _fmt(x, pattern):
    return "—" if x is None else pattern.format(x)


def _x(x):
    return "—" if x is None else f"{x:.1f}×"


def repo_table(
    runs: list[dict], pairs: list[dict], rubric: list[dict], contestants: list[Contestant], config: dict
) -> list[dict]:
    """Table 1 rows, one per repo with data, sorted by win rate."""
    draws = config.get("stats", {}).get("bootstrap_draws", 10_000)
    level = config.get("stats", {}).get("level", 0.95)
    g = config.get("guardrails", {})
    base_runs = [r for r in runs if r["arm"] == BASELINE]
    base_tokens = stats.median([_tokens(r) for r in base_runs])
    base_secs = stats.median([_num(r["seconds"]) for r in base_runs])
    by_id = {c.id: c for c in contestants}
    rows = []
    for arm in sorted({r["arm"] for r in runs} - {BASELINE}):
        mine = [r for r in runs if r["arm"] == arm]
        my_pairs = [p for p in pairs if p["arm"] == arm]
        by_task: dict = {}
        for p in my_pairs:
            by_task.setdefault(p["task"], []).append(p["verdict"] or None)
        wr = stats.win_rate(by_task, draws=draws, level=level)
        invoked = {(r["task"], str(r["run"])) for r in mine if str(r["invoked"]) == "1"}
        trig_task: dict = {}
        for p in my_pairs:
            if (p["task"], str(p["run"])) in invoked:
                trig_task.setdefault(p["task"], []).append(p["verdict"] or None)
        wr_trig = stats.win_rate(trig_task, draws=200, level=level)["win_rate"] if trig_task else None
        scores = [_num(r["score"]) for r in rubric if r["arm"] == arm and r.get("score") not in (None, "")]
        tokens = stats.median([_tokens(r) for r in mine])
        secs = stats.median([_num(r["seconds"]) for r in mine])
        tok_x = tokens / base_tokens if tokens and base_tokens else None
        sec_x = secs / base_secs if secs and base_secs else None
        flags = []
        if tok_x and tok_x > g.get("cost_multiplier", 3):
            flags.append("cost")
        if sec_x and sec_x > g.get("latency_multiplier", 3):
            flags.append("latency")
        c = by_id.get(arm)
        coverage = None
        if c and c.coverage:
            coverage = sum(1 for v in c.coverage.values() if v) / len(c.coverage)
        rows.append(
            {
                "arm": arm,
                "repo": c.repo if c else arm,
                **wr,
                "win_rate_triggered": wr_trig,
                "rubric_mean": sum(scores) / len(scores) if scores else None,
                "median_usd": stats.median([_num(r["usd_api_equiv"]) for r in mine]),
                "median_tokens": tokens,
                "token_overhead": tok_x,
                "median_seconds": secs,
                "p90_seconds": stats.p90([_num(r["seconds"]) for r in mine]),
                "latency_overhead": sec_x,
                "trigger_rate": len(invoked) / len(mine) if mine else None,
                "coverage": coverage,
                "flags": flags,
            }
        )
    rows.sort(key=lambda r: (r["win_rate"] is None, -(r["win_rate"] or 0)))
    return rows


def eval_cost(runs: list[dict], calls: list[dict]) -> list[dict]:
    """Table 4: per task, executor (API-equivalent estimate) and judge (billed), never merged.

    ``calls`` are the judge calls actually made (the judge's ledger, every pass and retry), so
    a call paid for and then retried still counts once for each time it was paid.
    """
    tasks = sorted({r["task"] for r in runs} | {c["task"] for c in calls})
    rows = []
    for t in [*tasks, "TOTAL"]:
        rr = runs if t == "TOTAL" else [r for r in runs if r["task"] == t]
        cc = calls if t == "TOTAL" else [c for c in calls if c["task"] == t]
        cc = [c for c in cc if str(c.get("no_call")) not in ("True", "true", "1")]  # failed runs: no call
        paid = cc  # each call is listed once; a cached reply keeps the cost billed when it was made
        rows.append(
            {
                "task": t,
                "executor_runs": len(rr),
                "executor_tokens": int(sum(_tokens(r) or 0 for r in rr)),
                "executor_usd_api_equiv": round(sum(_num(r["usd_api_equiv"]) or 0 for r in rr), 4),
                "judge_calls": len(cc),
                "judge_tokens": int(
                    sum((_num(c.get("input_tokens")) or 0) + (_num(c.get("output_tokens")) or 0) for c in paid)
                ),
                "judge_usd_billed": round(sum(_num(c.get("cost_usd")) or 0 for c in paid), 4),
            }
        )
    return rows


def markdown(
    edition: str,
    table1: list[dict],
    *,
    runs: list[dict],
    pairs: list[dict],
    cost: list[dict],
    config: dict,
    judge_model: str,
) -> str:
    on_claude = provider(judge_model) == "claude"
    level = int(config.get("stats", {}).get("level", 0.95) * 100)
    beats = sum(1 for r in table1 if r["beats_baseline"] == "yes")
    lines = [
        f"# Results, edition {edition}",
        "",
        f"**{beats} of {len(table1)} repos beat Claude alone.**",
        "",
        f"Executor: `{config['executor'].get('model')}` · Judge: `{judge_model}` · "
        f"Win rate = (wins + ½ ties) / pairs, {level}% interval over tasks. "
        '"Beats" means the whole interval is above 50%.',
        "",
        "## Table 1: per repo",
        "",
        "| Repo | Win rate [interval] | Beats Claude alone | Rubric (0-8) | Tasks won | Trigger rate "
        "| Win rate when triggered | Median USD (API-equiv.) | Token overhead | Median s | Latency overhead "
        "| Coverage | Flag |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in table1:
        ci = "" if r["ci_low"] is None else f" [{r['ci_low'] * 100:.0f}, {r['ci_high'] * 100:.0f}]"
        if r.get("interval_unit") == "runs":
            ci += "†"
        lines.append(
            f"| `{r['repo']}` | {_pct(r['win_rate'])}{ci} | {r['beats_baseline']} | "
            f"{_fmt(r['rubric_mean'], '{:.1f}')} | {r['tasks_won']}/{r['tasks_scored']} | "
            f"{_pct(r['trigger_rate'])} | {_pct(r['win_rate_triggered'])} | "
            f"{_fmt(r['median_usd'], '${:.3f}')} | {_x(r['token_overhead'])} | "
            f"{_fmt(r['median_seconds'], '{:.0f}')} | {_x(r['latency_overhead'])} | "
            f"{_pct(r['coverage'])} | {', '.join(r['flags']) or 'none'} |"
        )
    if any(r.get("interval_unit") == "runs" for r in table1):
        lines += [
            "",
            f"† Fewer than {stats.MIN_TASKS_FOR_TASK_INTERVAL} tasks: the interval resamples runs, so it covers"
            " run-to-run noise only, not which tasks were written. Read it as a pilot signal.",
        ]
    if not any(r["flags"] for r in table1):
        lines += [
            "",
            "Costs and latencies are comparable (no repo above "
            f"{config.get('guardrails', {}).get('cost_multiplier', 3)}× the baseline); the difference is in quality.",
        ]
    tasks = sorted({p["task"] for p in pairs})
    lines += [
        "",
        "## Table 2: per task (W/T/L across runs)",
        "",
        "| Repo | " + " | ".join(tasks) + " |",
        "| --- | " + " | ".join("---" for _ in tasks) + " |",
    ]
    for r in table1:
        cells = []
        for t in tasks:
            v = [p["verdict"] for p in pairs if p["arm"] == r["arm"] and p["task"] == t]
            cells.append(f"{v.count('win')}/{v.count('tie')}/{v.count('loss')}" if v else "—")
        lines.append(f"| `{r['repo']}` | " + " | ".join(cells) + " |")
    lines += [
        "",
        "## Table 3: skills invoked",
        "",
        "| Repo | Task | Runs with a skill | Skills and sub-agents called |",
        "| --- | --- | --- | --- |",
    ]
    for arm in sorted({x["arm"] for x in runs} - {BASELINE}):
        for t in sorted({x["task"] for x in runs if x["arm"] == arm}):
            rr = [x for x in runs if x["arm"] == arm and x["task"] == t]
            counts: dict = {}
            for x in rr:
                for name in filter(
                    None, (x["skills_invoked"] or "").split(";") + (x["agents_invoked"] or "").split(";")
                ):
                    counts[name] = counts.get(name, 0) + 1
            called = ", ".join(f"{k} ×{v}" for k, v in sorted(counts.items())) or "none"
            lines.append(f"| `{arm}` | {t} | {sum(int(x['invoked']) for x in rr)}/{len(rr)} | {called} |")
    lines += [
        "",
        "## Table 4: cost of the evaluation",
        "",
        "Executor cost is Claude Code's API-equivalent estimate (runs are covered by a subscription). "
        + (
            "The judge also ran on the Claude subscription: its cost is the same kind of estimate, not money billed."
            if on_claude
            else "Judge cost is what OpenRouter billed, once per call (a rerun reuses cached replies at no cost)."
        ),
        "",
        "| Task | Runs | Executor tokens | Executor USD (API-equiv.) | Judge calls | Judge tokens | "
        + ("Judge USD (API-equiv.) |" if on_claude else "Judge USD (billed) |"),
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for c in cost:
        lines.append(
            f"| {c['task']} | {c['executor_runs']} | {c['executor_tokens']:,} | ${c['executor_usd_api_equiv']:.2f} | "
            f"{c['judge_calls']} | {c['judge_tokens']:,} | ${c['judge_usd_billed']:.2f} |"
        )
    return "\n".join(lines) + "\n"


def inject_readme(readme: Path, table_md: str) -> bool:
    """Replace the block between the README markers with Table 1; False if the markers are missing."""
    text = readme.read_text(encoding="utf-8")
    if README_START not in text or README_END not in text:
        return False
    new = re.sub(
        rf"{re.escape(README_START)}.*?{re.escape(README_END)}",
        f"{README_START}\n{table_md}{README_END}",
        text,
        flags=re.DOTALL,
    )
    readme.write_text(new, encoding="utf-8")
    return True


def summarize(
    edition: str,
    contestants: list[Contestant],
    config: dict,
    *,
    judge_model: str | None = None,
    root: Path = ROOT,
    readme: bool = False,
) -> dict:
    """Tables for one judge's verdicts. The config's judge is the headline one: its summary is
    also written to results/<edition>/summary.md (and to the README with ``readme``)."""
    out = root / "results" / edition
    out.mkdir(parents=True, exist_ok=True)
    judge_model = judge_model or config["judge"]["model"]
    jdir = judge_folder(edition, judge_model, root)
    write_csv(out / "runs.csv", collect_runs(edition, root))
    runs = read_csv(out / "runs.csv")
    pairs = read_csv(jdir / "pairs.csv")
    rubric = read_csv(jdir / "rubric.csv")
    ledger = jdir / "judge_ledger.jsonl"
    calls = (
        [json.loads(line) for line in ledger.read_text().splitlines() if line.strip()]
        if ledger.is_file()
        else read_csv(jdir / "judge_calls.csv")
    )
    table1 = repo_table(runs, pairs, rubric, contestants, config)
    cost = eval_cost(runs, calls)
    write_csv(jdir / "eval_cost.csv", cost)
    md = markdown(edition, table1, runs=runs, pairs=pairs, cost=cost, config=config, judge_model=judge_model)
    jdir.mkdir(parents=True, exist_ok=True)
    (jdir / "summary.md").write_text(md, encoding="utf-8")
    headline = judge_model == config["judge"]["model"]
    if headline:
        (out / "summary.md").write_text(md, encoding="utf-8")
    if readme and headline:
        head = md.split("## Table 2")[0].split("## Table 1: per repo", 1)[-1]
        inject_readme(root / "README.md", head.strip() + "\n")
    return {"repos": len(table1), "beats": sum(1 for r in table1 if r["beats_baseline"] == "yes")}

"""CSVs and Markdown for one edition: runs.csv, repos.csv, eval_cost.csv and summary.md.

Reads the kept runs through ``judge.kept`` (the same set the judge graded, failed runs included)
and one judge's verdicts from results/<edition>/judges/<model>/. Decisions follow the PRD:

- quality first: repos are sorted by win rate, and repos whose intervals overlap are tied
  (same rank), never ranked apart (§5.7);
- "beats Claude alone" only when the whole interval is above 50 %, and only with 3 tasks or more;
- one named pick, best quality, which can be "none"; the two secondary picks only when some repo
  exceeds a guardrail (§5.7);
- cost and latency flagged only above the guardrail multipliers (§5.6). Tokens for the cost
  guardrail are "fresh" tokens (input + cache writes + output): cache reads re-count the same
  cached context on every turn, so they would turn the guardrail into a turn counter. Cache
  reads are reported apart;
- executor reruns (infrastructure errors, stale runs) are counted and shown apart (§5.9).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import jev, plots, stats, traces
from .data import BASELINE, ROOT, Contestant, Task, runs_root
from .judge import judge_folder, kept, provider
from .tables import read_csv, write_csv

README_START = "<!-- results:start -->"
README_END = "<!-- results:end -->"


def collect_runs(edition: str, config: dict, root: Path = ROOT, tasks: list[Task] | None = None) -> list[dict]:
    """One row per kept run (ok or failed), the arm's own skills and agents told apart from Claude Code's."""
    runs = kept(edition, root, {t.id: t for t in tasks or []}, config["executor"].get("model"), config["executor"])
    metas = [m for tasks_ in runs.values() for items in tasks_.values() for _n, m, _a in items]
    builtin_skills, builtin_agents = set(), set()
    for m in metas:
        if m["arm"] == BASELINE:
            builtin_skills |= set(m.get("init_skills") or [])
            builtin_agents |= set(m.get("init_agents") or [])
    rows = []
    for m in metas:
        mine = traces.own(m, builtin_skills, builtin_agents)
        seconds = m["duration_ms"] / 1000 if m.get("duration_ms") is not None else m.get("eval_duration_s")
        fresh = [m.get(k) for k in ("input_tokens", "cache_creation_tokens", "output_tokens")]
        rows.append(
            {
                "arm": m["arm"],
                "task": m["task"],
                "run": m["run"],
                "status": m.get("status", "ok"),
                "skills_invoked": ";".join(mine["skills"]),
                "skill_reads": len(mine["skill_reads"]),
                "agents_invoked": ";".join(mine["agents"]),
                "invoked": int(bool(mine["skills"] or mine["skill_reads"] or mine["agents"])),
                "tokens_in": m.get("input_tokens"),
                "tokens_cache_write": m.get("cache_creation_tokens"),
                "tokens_cache_read": m.get("cache_read_tokens"),
                "tokens_out": m.get("output_tokens"),
                "tokens_fresh": None if all(x is None for x in fresh) else sum(x or 0 for x in fresh),
                "usd_api_equiv": m.get("cost_usd") if m.get("cost_usd") is not None else m.get("eval_cost_usd"),
                "seconds": None if seconds is None else round(seconds, 1),
                "turns": m.get("num_turns"),
                "model": m.get("model"),
                "claude_version": m.get("claude_version"),
            }
        )
    return rows


def collect_reruns(edition: str, root: Path = ROOT) -> list[dict]:
    """Executor attempts that are not results: infra or limit failures (attempts.jsonl) and stale runs."""
    out = []
    arm_dirs = [d for held in (False, True) for d in sorted((root / runs_root(held) / edition).glob("*/"))]
    for arm_dir in arm_dirs:
        for task_dir in sorted(arm_dir.glob("T*/")):
            attempts = task_dir / "attempts.jsonl"
            if attempts.is_file():
                for line in attempts.read_text().splitlines():
                    if line.strip():
                        a = json.loads(line)
                        out.append({"arm": arm_dir.name, "task": task_dir.name, "kind": a.get("kind"),
                                    "usd_api_equiv": a.get("cost_usd")})  # fmt: skip
            for meta in sorted(task_dir.glob("stale/*/*.json")):
                m = json.loads(meta.read_text())
                out.append({"arm": arm_dir.name, "task": task_dir.name, "kind": "stale",
                            "usd_api_equiv": m.get("cost_usd")})  # fmt: skip
    return out


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _pct(x):
    return "—" if x is None else f"{x * 100:.0f}%"


def _fmt(x, pattern):
    return "—" if x is None else pattern.format(x)


def _hard_criteria(criteria: list[dict], table1: list[dict], held: set[str]) -> list[dict]:
    """Criteria of public tasks the baseline met in under half its runs, with the top 3 repos."""
    repo_of = {r["arm"]: r["repo"] for r in table1}
    base = {(c["task"], c["criterion"]): c["rate"] for c in criteria if c["arm"] == BASELINE}
    out = []
    for (task, crit), rate in sorted(base.items()):
        if rate >= 0.5 or task in held:
            continue
        others = sorted(
            ((repo_of.get(c["arm"], c["arm"]), c["rate"]) for c in criteria
             if c["arm"] != BASELINE and c["task"] == task and c["criterion"] == crit and c["rate"] > rate),
            key=lambda x: -x[1],
        )  # fmt: skip
        out.append({"task": task, "criterion": crit, "baseline": rate, "best": others[:3]})
    return out


def _gain(r) -> str:
    """Rubric gain in points, signed, with its interval."""
    g = r.get("rubric_gain")
    if g is None:
        return "—"
    lo, hi = r.get("rubric_gain_low"), r.get("rubric_gain_high")
    ci = "" if lo is None else f" [{lo:+.1f}, {hi:+.1f}]"
    return f"{g:+.1f}{ci}"


def _x(x):
    return "—" if x is None else f"{x:.1f}×"


def rubric_gain(arm: str, rubric: list[dict], draws: int = 10_000, level: float = 0.95) -> dict:
    """Rubric score of a repo minus the baseline's, run n against run n on each task (as in the
    pairwise judging), with a two-stage bootstrap interval over tasks then runs."""

    def scores(a):
        out: dict = {}
        for r in sorted(rubric, key=lambda r: (r["task"], int(r["run"]))):
            if r["arm"] == a and r.get("score") not in (None, ""):
                out.setdefault(r["task"], []).append(float(r["score"]))
        return out

    mine, base = scores(arm), scores(BASELINE)
    diffs = {t: [a - b for a, b in zip(v, base.get(t, []), strict=False)] for t, v in mine.items()}
    diffs = {t: d for t, d in diffs.items() if d}
    n = sum(len(d) for d in diffs.values())
    if not n:
        return {"rubric_gain": None, "rubric_gain_low": None, "rubric_gain_high": None}
    lo, hi = stats.two_stage_ci(list(diffs.values()), draws=draws, level=level) if n >= 2 else (None, None)
    return {"rubric_gain": sum(sum(d) for d in diffs.values()) / n, "rubric_gain_low": lo, "rubric_gain_high": hi}


def criteria_rates(rubric: list[dict]) -> list[dict]:
    """Share of runs meeting each criterion, per arm and task (criteria.csv)."""
    out: dict = {}
    for r in rubric:
        bits = r.get("criteria") or ""
        if not bits:
            continue
        for i, b in enumerate(bits, start=1):
            key = (r["arm"], r["task"], i)
            met, n = out.get(key, (0, 0))
            out[key] = (met + (b == "1"), n + 1)
    return [
        {"arm": a, "task": t, "criterion": i, "met": m, "runs": n, "rate": m / n}
        for (a, t, i), (m, n) in sorted(out.items())
    ]


def repo_table(
    runs: list[dict], pairs: list[dict], rubric: list[dict], contestants: list[Contestant], config: dict
) -> list[dict]:
    """Table 1 rows, one per repo with data, sorted by win rate, with tie ranks."""
    draws = config.get("stats", {}).get("bootstrap_draws", 10_000)
    level = config.get("stats", {}).get("level", 0.95)
    g = config.get("guardrails", {})
    base_runs = [r for r in runs if r["arm"] == BASELINE]
    base_tokens = stats.median([_num(r["tokens_fresh"]) for r in base_runs])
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
        tokens = stats.median([_num(r["tokens_fresh"]) for r in mine])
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
        usd = [_num(r["usd_api_equiv"]) for r in mine]
        rows.append(
            {
                "arm": arm,
                "repo": c.repo if c else arm,
                **wr,
                "win_rate_triggered": wr_trig,
                "rubric_mean": sum(scores) / len(scores) if scores else None,
                **rubric_gain(arm, rubric, draws=draws, level=level),
                "runs": len(mine),
                "failed_runs": sum(1 for r in mine if r.get("status") == "failed"),
                "median_usd": stats.median(usd),
                "cost_per_win": sum(u or 0 for u in usd) / wr["win"] if wr["win"] else None,
                "median_tokens_fresh": tokens,
                "median_tokens_in": stats.median([_num(r["tokens_in"]) for r in mine]),
                "median_tokens_out": stats.median([_num(r["tokens_out"]) for r in mine]),
                "median_tokens_cache_read": stats.median([_num(r["tokens_cache_read"]) for r in mine]),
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
    rank = 0
    for i, r in enumerate(rows):
        prev = rows[i - 1] if i else None
        tied = prev is not None and stats.overlaps((prev["ci_low"], prev["ci_high"]), (r["ci_low"], r["ci_high"]))
        rank = rank if tied else i + 1
        r["rank"] = rank
    for r in rows:
        r["tied"] = sum(1 for x in rows if x["rank"] == r["rank"]) > 1
    return rows


def picks(table1: list[dict]) -> dict:
    """The named picks of PRD §5.7: best quality (or none); two more only if a guardrail fired."""
    beating = [r for r in table1 if r["beats_baseline"] == "yes"]
    if not beating:
        best = "none"
    else:
        top = [r for r in beating if r["rank"] == beating[0]["rank"]]
        best = " = ".join(r["repo"] for r in top)
    out = {"best_quality": best}
    if any(r["flags"] for r in table1):
        unflagged = [r for r in beating if not r["flags"]]
        out["best_quality_for_cost"] = unflagged[0]["repo"] if unflagged else "none"
        if beating:
            top = [r for r in beating if r["rank"] == beating[0]["rank"]]
            fastest = min(top, key=lambda r: r["median_seconds"] or float("inf"))
            out["fastest_at_equal_quality"] = fastest["repo"]
    return out


def public_vs_held_out(table1: list[dict], pairs: list[dict], held: set[str], config: dict) -> list[dict]:
    """Per repo, the win rate on public tasks (with its interval) and on held-out tasks. A held-out
    rate outside the public interval is reported: the public briefs may have been tuned for (§5.1)."""
    draws = config.get("stats", {}).get("bootstrap_draws", 10_000)
    out = []
    for r in table1:
        public: dict = {}
        hidden: dict = {}
        for p in pairs:
            if p["arm"] == r["arm"]:
                (hidden if p["task"] in held else public).setdefault(p["task"], []).append(p["verdict"] or None)
        pw = stats.win_rate(public, draws=draws)
        hw = stats.win_rate(hidden, draws=200)
        diverges = (
            hw["win_rate"] is not None
            and pw["ci_low"] is not None
            and not (pw["ci_low"] <= hw["win_rate"] <= pw["ci_high"])
        )
        out.append({"repo": r["repo"], "public": pw["win_rate"], "public_low": pw["ci_low"],
                    "public_high": pw["ci_high"], "held_out": hw["win_rate"], "diverges": diverges})  # fmt: skip
    return out


def eval_cost(runs: list[dict], calls: list[dict], reruns: list[dict] | None = None) -> list[dict]:
    """Table 4: per task, executor (API-equivalent estimate) and judge, never merged.

    ``calls`` are the judge calls actually made (the judge's ledger, every pass and retry);
    ``reruns`` are executor attempts that produced no result, shown apart.
    """
    reruns = reruns or []
    tasks = sorted({r["task"] for r in runs} | {c["task"] for c in calls} | {r["task"] for r in reruns})
    rows = []
    for t in [*tasks, "TOTAL"]:
        rr = runs if t == "TOTAL" else [r for r in runs if r["task"] == t]
        cc = calls if t == "TOTAL" else [c for c in calls if c["task"] == t]
        cc = [c for c in cc if str(c.get("no_call")) not in ("True", "true", "1")]  # failed runs: no call
        re_ = reruns if t == "TOTAL" else [r for r in reruns if r["task"] == t]
        rows.append(
            {
                "task": t,
                "executor_runs": len(rr),
                "executor_tokens_fresh": int(sum(_num(r["tokens_fresh"]) or 0 for r in rr)),
                "executor_usd_api_equiv": round(sum(_num(r["usd_api_equiv"]) or 0 for r in rr), 4),
                "reruns": len(re_),
                "reruns_usd_api_equiv": round(sum(_num(r["usd_api_equiv"]) or 0 for r in re_), 4),
                "judge_calls": len(cc),
                "judge_tokens": int(
                    sum((_num(c.get("input_tokens")) or 0) + (_num(c.get("output_tokens")) or 0) for c in cc)
                ),
                "judge_usd": round(sum(_num(c.get("cost_usd")) or 0 for c in cc), 4),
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
    held: set[str] | None = None,
    split: list[dict] | None = None,
    criteria: list[dict] | None = None,
) -> str:
    """The summary page. Held-out tasks (``held``) appear only in aggregate (PRD §5.1)."""
    held = held or set()

    def alias(task: str) -> str:
        return "held-out" if task in held else task

    on_claude = provider(judge_model) == "claude"
    bias = stats.position_bias(pairs)
    level = int(config.get("stats", {}).get("level", 0.95) * 100)
    beats = sum(1 for r in table1 if r["beats_baseline"] == "yes")
    named = picks(table1)
    versions = sorted({r["claude_version"] for r in runs if r.get("claude_version")})
    lines = [
        f"# Results, edition {edition}",
        "",
        f"**{beats} of {len(table1)} repos beat Claude alone.** Best quality: **{named['best_quality']}**.",
        "",
        f"Executor: `{config['executor'].get('model')}` on Claude Code {', '.join(versions) or '?'} · "
        f"Judge: `{judge_model}` · Win rate = (wins + ½ ties) / pairs, {level}% interval resampling tasks then runs. "
        '"Beats" means the whole interval is above 50%; repos whose intervals overlap share a rank.',
    ]
    if bias["judged_pairs"]:
        lines += [
            "",
            f"Position bias of the judge: on {bias['same_slot']} of {bias['judged_pairs']} pairs "
            f"({bias['same_slot_rate']:.0%}) it picked the same slot in both orders; the two orders disagreed on "
            f"{bias['disagreement']} ({bias['disagreement_rate']:.0%}). Each disagreement counts as a tie.",
        ]
    if len(versions) > 1:
        lines += ["", "⚠ Runs come from several Claude Code versions; only same-version pairs were judged."]
    if jev.is_decision(judge_model):
        lines += [
            "",
            "Judge is a decision model: it returns a weighted preference level, not text, so its verdicts cannot be"
            " audited answer by answer.",
        ]
    if on_claude:
        lines += [
            "",
            "⚠ The judge is a Claude model, like the executor: same-family judging can favour Claude's own style."
            " Read these verdicts next to a judge from another vendor.",
        ]
    lines += [
        "",
        "## Table 1: per repo",
        "",
        "| Rank | Repo | Win rate [interval] | Beats Claude alone | Rubric (0-8) | Rubric gain [interval] "
        "| Tasks won | Trigger rate "
        "| Win rate when triggered | Failed runs | Median USD (API-equiv.) | Cost per win | Fresh tokens × "
        "| Median s | p90 s | Latency × | Coverage | Flag |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in table1:
        ci = "" if r["ci_low"] is None else f" [{r['ci_low'] * 100:.0f}, {r['ci_high'] * 100:.0f}]"
        if r.get("interval_unit") == "runs":
            ci += "†"
        rank = f"{r['rank']}{'=' if r['tied'] else ''}"
        lines.append(
            f"| {rank} | `{r['repo']}` | {_pct(r['win_rate'])}{ci} | {r['beats_baseline']} | "
            f"{_fmt(r['rubric_mean'], '{:.1f}')} | {_gain(r)} | {r['tasks_won']}/{r['tasks_scored']} | "
            f"{_pct(r['trigger_rate'])} | {_pct(r['win_rate_triggered'])} | {r['failed_runs']}/{r['runs']} | "
            f"{_fmt(r['median_usd'], '${:.3f}')} | {_fmt(r['cost_per_win'], '${:.2f}')} | {_x(r['token_overhead'])} | "
            f"{_fmt(r['median_seconds'], '{:.0f}')} | {_fmt(r['p90_seconds'], '{:.0f}')} | "
            f"{_x(r['latency_overhead'])} | {_pct(r['coverage'])} | {', '.join(r['flags']) or 'none'} |"
        )
    if any(r.get("interval_unit") == "runs" for r in table1):
        lines += [
            "",
            f"† Fewer than {stats.MIN_TASKS_FOR_TASK_INTERVAL} tasks: no verdict. The interval only describes"
            " these few tasks; read it as a pilot signal.",
        ]
    if any(r["flags"] for r in table1):
        lines += [
            "",
            f"Best quality for the cost: **{named.get('best_quality_for_cost')}** · "
            f"Fastest at equal quality: **{named.get('fastest_at_equal_quality', 'none')}**.",
        ]
    else:
        lines += [
            "",
            "Costs and latencies are comparable (no repo above "
            f"{config.get('guardrails', {}).get('cost_multiplier', 3)}× the baseline); the difference is in quality.",
        ]
    if split:
        lines += [
            "",
            "## Public and held-out tasks",
            "",
            "| Repo | Public win rate [interval] | Held-out win rate | Held-out outside the public interval |",
            "| --- | --- | --- | --- |",
        ]
        for r in split:
            ci = "" if r["public_low"] is None else f" [{r['public_low'] * 100:.0f}, {r['public_high'] * 100:.0f}]"
            lines.append(
                f"| `{r['repo']}` | {_pct(r['public'])}{ci} | {_pct(r['held_out'])} | "
                f"{'**yes**' if r['diverges'] else 'no'} |"
            )
    public = sorted({p["task"] for p in pairs} - held)
    tasks = public + (["held-out"] if held & {p["task"] for p in pairs} else [])
    lines += [
        "",
        "## Table 2: per task (W/T/L across runs)"
        + (f"; the {len(held)} held-out tasks in one column" if held else ""),
        "",
        "| Repo | " + " | ".join(tasks) + " |",
        "| --- | " + " | ".join("---" for _ in tasks) + " |",
    ]
    for r in table1:
        cells = []
        for t in tasks:
            v = [p["verdict"] for p in pairs if p["arm"] == r["arm"] and alias(p["task"]) == t]
            cells.append(f"{v.count('win')}/{v.count('tie')}/{v.count('loss')}" if v else "—")
        lines.append(f"| `{r['repo']}` | " + " | ".join(cells) + " |")
    hard = _hard_criteria(criteria or [], table1, held)
    if hard:
        lines += [
            "",
            "## Table 5: the criteria Claude alone misses",
            "",
            "Criteria the baseline met in fewer than half of its runs, and the repos that met them most often. "
            "The criteria are in tasks/<id>/rubric.md.",
            "",
            "| Task | Criterion | Claude alone | Best repos |",
            "| --- | --- | --- | --- |",
        ]
        for h in hard:
            best = ", ".join(f"`{repo}` {rate:.0%}" for repo, rate in h["best"]) or "none higher"
            lines.append(f"| {h['task']} | {h['criterion']} | {h['baseline']:.0%} | {best} |")
    lines += [
        "",
        "## Table 3: skills invoked",
        "",
        "| Repo | Task | Runs with a skill | Skills and sub-agents called |",
        "| --- | --- | --- | --- |",
    ]
    for arm in sorted({x["arm"] for x in runs} - {BASELINE}):
        for t in sorted({alias(x["task"]) for x in runs if x["arm"] == arm}):
            rr = [x for x in runs if x["arm"] == arm and alias(x["task"]) == t]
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
        )
        + " Reruns are executor attempts that gave no result (infrastructure errors, stale runs).",
        "",
        "| Task | Runs | Fresh tokens | Executor USD (API-equiv.) | Reruns | Reruns USD | Judge calls | Judge tokens | "
        + ("Judge USD (API-equiv.) |" if on_claude else "Judge USD (billed) |"),
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for c in cost:
        lines.append(
            f"| {c['task']} | {c['executor_runs']} | {c['executor_tokens_fresh']:,} | "
            f"${c['executor_usd_api_equiv']:.2f} | {c['reruns']} | ${c['reruns_usd_api_equiv']:.2f} | "
            f"{c['judge_calls']} | {c['judge_tokens']:,} | ${c['judge_usd']:.2f} |"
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
    tasks: list[Task] | None = None,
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
    write_csv(out / "runs.csv", collect_runs(edition, config, root, tasks))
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
    held = {t.id for t in tasks or [] if t.held_out}
    split = public_vs_held_out(table1, pairs, held, config) if held else None

    def hide(rows):  # Table 4 shows the held-out tasks as one row
        return [{**r, "task": "held-out" if r.get("task") in held else r.get("task")} for r in rows]

    cost = eval_cost(hide(runs), hide(calls), hide(collect_reruns(edition, root)))
    jdir.mkdir(parents=True, exist_ok=True)
    write_csv(jdir / "eval_cost.csv", cost)
    repo_rows = [{**r, "flags": ";".join(r["flags"])} for r in table1]
    write_csv(jdir / "repos.csv", repo_rows)
    crit = criteria_rates(rubric)
    write_csv(jdir / "criteria.csv", [c for c in crit if c["task"] not in held])
    plots.write_all(
        jdir / "figures", repo_rows, pairs, held=held, guardrail=config.get("guardrails", {}).get("cost_multiplier", 3)
    )
    md = markdown(
        edition,
        table1,
        runs=runs,
        pairs=pairs,
        cost=cost,
        config=config,
        judge_model=judge_model,
        held=held,
        split=split,
        criteria=crit,
    )
    bias = stats.position_bias(pairs)
    (jdir / "position_bias.json").write_text(json.dumps(bias, indent=2) + "\n")
    (jdir / "summary.md").write_text(md, encoding="utf-8")
    headline = judge_model == config["judge"]["model"]
    if headline:
        (out / "summary.md").write_text(md, encoding="utf-8")
        for fig in (jdir / "figures").glob("*.svg"):
            (out / "figures").mkdir(exist_ok=True)
            (out / "figures" / fig.name).write_text(fig.read_text(encoding="utf-8"), encoding="utf-8")
    if readme and headline:
        head = md.split("## Table 2")[0].split("## Table 1: per repo", 1)[-1]
        inject_readme(root / "README.md", head.strip() + "\n")
    return {"repos": len(table1), "beats": sum(1 for r in table1 if r["beats_baseline"] == "yes")}

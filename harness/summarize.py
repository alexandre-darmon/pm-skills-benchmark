"""CSVs and Markdown for one edition: runs.csv, repos.csv, eval_cost.csv and summary.md.

Reads the kept runs through ``judge.kept`` (the same set the judge graded, failed runs included)
and one judge's rubric scores from results/<edition>/judges/<model>/. Decisions follow the PRD:

- quality first: repos are sorted by rubric gain over Claude alone (points out of 10), and repos
  whose intervals overlap are tied (same rank), never ranked apart (§5.7);
- "beats Claude alone" only when the whole gain interval is above 0, and only with 3 tasks or more;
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
import sys
from pathlib import Path

from . import calibrate, jev, plots, retest, stats, traces
from .arms import FORCED, HOST_NAME, SKILLS_ONLY
from .data import BASELINE, ROOT, RUBRIC_SETS, RUBRIC_SIZE, Contestant, Task, control_ids, runs_root
from .judge import JUDGE_DIR, digest, judge_folder, judge_hash, kept, provider, read_ledger, rubric_hash
from .tables import read_csv, write_csv

README_START = "<!-- results:start -->"
README_END = "<!-- results:end -->"


def collect_runs(
    edition: str, config: dict, root: Path = ROOT, tasks: list[Task] | None = None, *, with_files: bool = True
) -> list[dict]:
    """One row per kept run (ok or failed), the arm's own skills and agents told apart from Claude Code's."""
    runs = kept(
        edition, root, {t.id: t for t in tasks or []}, config["executor"].get("model"), config["executor"],
        with_files=with_files,
    )  # fmt: skip
    pairs = [(m, a) for tasks_ in runs.values() for items in tasks_.values() for _n, m, a in items]
    metas = [m for m, _a in pairs]
    builtin_skills, builtin_agents = set(), set()
    for m in metas:
        if m["arm"] == BASELINE:
            builtin_skills |= set(m.get("init_skills") or [])
            builtin_agents |= set(m.get("init_agents") or [])
    rows = []
    for m, answer in pairs:
        own_plugins = set() if m["arm"] == BASELINE else set(m.get("init_plugins") or []) - {HOST_NAME}
        mine = traces.own(m, builtin_skills, builtin_agents | traces.BUILTIN_AGENTS, own_plugins)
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
                "answer_hash": digest(answer),  # matched against the verdict's, in summarize
                "forced_skills": ";".join(m.get("forced_skills") or []),  # skills-forced arms only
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
             if c["arm"] in repo_of and c["task"] == task and c["criterion"] == crit and c["rate"] > rate),
            key=lambda x: -x[1],
        )  # fmt: skip
        out.append({"task": task, "criterion": crit, "baseline": rate, "best": others[:3]})
    return out


def _index(score) -> str:
    """A rubric score (out of RUBRIC_SIZE) as PM Index points out of 100."""
    return "—" if score is None else f"{score * 100 / RUBRIC_SIZE:.0f}"


def _gain_pts(g) -> str:
    """Index points, signed; one decimal under 1 point, so +0.4 and -0.4 never both print as 0."""
    v = g * 100 / RUBRIC_SIZE
    text = f"{v:+.1f}" if abs(round(v, 1)) < 1 else f"{v:+.0f}"
    return text[1:] if float(text) == 0 else text


def flat_criteria(criteria: list[dict], held: set[str], high: float = 0.9, arms: set[str] | None = None) -> list[dict]:
    """Criteria of public tasks that cannot separate the arms: met in at least ``high`` of the runs
    of every arm (too easy, no room to gain), or met by no arm at all (too hard, or badly posed).
    ``arms`` limits the arms compared (Table 1's: diagnostic arms never decide what to revise)."""
    by_crit: dict = {}
    for c in criteria:
        if c["task"] not in held and (arms is None or c["arm"] in arms):
            by_crit.setdefault((c["task"], c["criterion"]), {})[c["arm"]] = c["rate"]
    out = []
    for (task, crit), rates in sorted(by_crit.items()):
        if len(rates) < 2 or BASELINE not in rates:
            continue
        kind = "always met" if min(rates.values()) >= high else "never met" if max(rates.values()) == 0 else None
        if kind:
            out.append({"task": task, "criterion": crit, "kind": kind, "baseline": rates[BASELINE],
                        "arms": len(rates)})  # fmt: skip
    return out


def _signed(g, lo=None, hi=None) -> str:
    """A gain in PM Index points (out of 100), signed, with its interval when there is one."""
    if g is None:
        return "—"
    ci = "" if lo is None or hi is None else f" [{_gain_pts(lo)}, {_gain_pts(hi)}]"
    return f"{_gain_pts(g)}{ci}"


def _x(x):
    return "—" if x is None else f"{x:.1f}×"


def points(row: dict) -> float | None:
    """A rubric row's score out of RUBRIC_SIZE (rows judged against another criteria count are rescaled)."""
    score = _num(row.get("score"))
    if score is None:
        return None
    top = _num(row.get("max")) or len(row.get("criteria") or "") or RUBRIC_SIZE
    return score * RUBRIC_SIZE / top


def scores_by_task(rubric: list[dict], arm: str, only: set | None = None) -> dict[str, list[float]]:
    """{task: [scores of the arm's runs]}; ``only`` keeps the (task, run) pairs it lists."""
    out: dict = {}
    for r in sorted(rubric, key=lambda r: (r["task"], int(r["run"]))):
        if r["arm"] != arm or (only is not None and (r["task"], str(r["run"])) not in only):
            continue
        p = points(r)
        if p is not None:
            out.setdefault(r["task"], []).append(p)
    return out


VENDORS = {
    "google": "Google",
    "typesafe": "TypeSafe",
    "openai": "OpenAI",
    "anthropic": "Anthropic",
    "deepseek": "DeepSeek",
    "mistralai": "Mistral",
    "x-ai": "xAI",
    "qwen": "Qwen",
}


def _disputed(table1: list[dict], others: dict | None) -> bool:
    """A winner that some other judge does not find better than Claude alone."""
    return any(o.get("beats") != "yes" for r in table1 if r["beats_baseline"] == "yes"
               for o in (others or {}).get(r["arm"], []))  # fmt: skip


def other_judges(edition: str, root: Path, judge_model: str, arms: list[str], config: dict) -> dict:
    """For each arm, its gain over Claude alone under every other judge of the edition's main rubric
    (one folder per judge; retests, quality and spot-check folders left out), on that judge's
    current verdicts. Shown on the verdict card so a shared figure says when the judges differ."""
    out: dict = {}
    folder = root / "results" / edition / "judges"
    draws = config.get("stats", {}).get("bootstrap_draws", 10_000)
    level = config.get("stats", {}).get("level", 0.95)
    for d in sorted(folder.iterdir()) if folder.is_dir() else []:
        meta = d / "judge.json"
        if not meta.is_file() or "--retest" in d.name or d.name.endswith(("--quality", "--check")):
            continue
        model = json.loads(meta.read_text()).get("model")
        if not model or model == judge_model or "/" not in model:
            continue
        jh = judge_hash(model, config["judge"], JUDGE_DIR) if (JUDGE_DIR / "system.md").is_file() else None
        rows = [
            r for r in read_rows(d, "rubric.csv") if r.get("criteria") and (jh is None or r.get("judge_hash") == jh)
        ]
        base = scores_by_task(rows, BASELINE)
        for arm in arms:
            mine = scores_by_task(rows, arm)
            if not base or not mine:
                continue
            g = stats.gain(mine, base, draws=draws, level=level)
            out.setdefault(arm, []).append({"vendor": VENDORS.get(model.split("/")[0], model.split("/")[0]),
                                            "gain": g["gain"], "low": g["gain_low"], "high": g["gain_high"],
                                            "beats": g["beats_baseline"]})  # fmt: skip
    return out


ACRONYMS = {"prd": "PRD", "genai": "GenAI", "ai": "AI", "q1": "Q1"}


def task_name(slug: str) -> str:
    """ "T06-experiment-design" -> "Experiment design", for figure labels."""
    words = slug.split("-")[1:] if slug[:1] == "T" else slug.split("-")
    words = [ACRONYMS.get(w, w) for w in words]
    return " ".join(words)[:1].upper() + " ".join(words)[1:] if words else slug


def task_gains(rubric: list[dict], held: set[str]) -> list[dict]:
    """Per repo and task: mean score, baseline mean score and gain; held-out tasks pooled as one."""
    base = scores_by_task(rubric, BASELINE)
    out = []
    for arm in sorted({r["arm"] for r in rubric} - {BASELINE}):
        mine = scores_by_task(rubric, arm)
        public = [t for t in mine if t not in held and t in base]
        for t in public:
            score, ref = sum(mine[t]) / len(mine[t]), sum(base[t]) / len(base[t])
            out.append({"arm": arm, "task": t, "score": score, "baseline": ref, "gain": score - ref})
        hidden = [t for t in mine if t in held and t in base]
        if hidden:
            g = stats.mean_gain({t: mine[t] for t in hidden}, {t: base[t] for t in hidden})
            out.append({"arm": arm, "task": "held-out", "score": None, "baseline": None, "gain": g})
    return out


def valid_verdicts(
    rubric: list[dict], runs: list[dict], tasks: list[Task] | None, judge_hash: str | None = None
) -> tuple[list[dict], dict]:
    """The rubric rows that score the kept runs as they are now, plus a 0 for every failed run.

    A row counts only if it was given on the kept run's answer (answer hash) and, when the tasks are
    loaded, on the current brief and criteria: a run replaced under the same number, a revised
    rubric or an interrupted judge pass never lend an old verdict to a new answer. A failed run
    scores 0 even without a row (PRD §5.4). Returns (rows, counts) where counts has ``stale`` (rows
    left out) and ``unscored`` ({arm: kept ok runs with no usable score}).
    """
    by_run = {(r["arm"], r["task"], str(r["run"])): r for r in runs}
    current = {t.id: (digest(t.prompt), rubric_hash(t)) for t in tasks or []}
    rows, stale = [], 0
    for r in rubric:
        run_ = by_run.get((r["arm"], r["task"], str(r["run"])))
        if run_ is None:
            continue
        brief_rub = current.get(r["task"])
        if (
            r.get("answer_hash") != run_.get("answer_hash")
            or (brief_rub and (r.get("task_hash"), r.get("rubric_hash")) != brief_rub)
            or (judge_hash and r.get("judge_hash") != judge_hash)  # another judge prompt or setting
        ):
            stale += 1
            continue
        rows.append(r)
    scored = {(r["arm"], r["task"], str(r["run"])) for r in rows if _num(r.get("score")) is not None}
    unscored: dict = {}
    for key, run_ in by_run.items():
        if key in scored:
            continue
        if run_.get("status") == "failed":
            rows.append({"arm": key[0], "task": key[1], "run": key[2], "score": 0, "max": RUBRIC_SIZE,
                         "criteria": "", "judged": "False"})  # fmt: skip
        else:
            unscored[key[0]] = unscored.get(key[0], 0) + 1
    return rows, {"stale": stale, "unscored": unscored}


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
    runs: list[dict],
    rubric: list[dict],
    contestants: list[Contestant],
    config: dict,
    *,
    pairs: list[dict] | None = None,
    arms: set[str] | None = None,
) -> list[dict]:
    """Table 1 rows, one per repo with data, sorted by rubric gain, with tie ranks.

    ``arms`` limits the rows (Table 1 holds the contestants only; diagnostic arms go to an
    appendix). ``pairs`` (optional pairwise verdicts) only add a secondary win-rate column.
    """
    draws = config.get("stats", {}).get("bootstrap_draws", 10_000)
    level = config.get("stats", {}).get("level", 0.95)
    g = config.get("guardrails", {})
    base_runs = [r for r in runs if r["arm"] == BASELINE]
    base_tokens = stats.median([_num(r["tokens_fresh"]) for r in base_runs])
    base_secs = stats.median([_num(r["seconds"]) for r in base_runs])
    base_scores = scores_by_task(rubric, BASELINE)
    by_id = {c.id: c for c in contestants}
    rows = []
    candidates = [a for a in sorted({r["arm"] for r in runs} - {BASELINE}) if arms is None or a in arms]
    # Several repos are compared with the same baseline: held together (Bonferroni), each interval
    # is widened so that the chance of any false "beats" stays at 1 - level for the whole table.
    joint = 1 - (1 - level) / max(1, len(candidates))
    for arm in candidates:
        mine = [r for r in runs if r["arm"] == arm]
        my_scores = scores_by_task(rubric, arm)
        gain = stats.gain(my_scores, base_scores, draws=draws, level=level)
        held_together = stats.gain(my_scores, base_scores, draws=draws, level=joint)
        invoked = {(r["task"], str(r["run"])) for r in mine if str(r["invoked"]) == "1"}
        shared = [t for t in my_scores if t in base_scores]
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
        row = {
            "arm": arm,
            "repo": c.repo if c else arm,
            "stars": c.stars if c else None,
            # each task counts once, as in the gain: score - baseline_score == gain
            "score": stats.macro_mean([my_scores[t] for t in shared]) if shared else None,
            "baseline_score": stats.macro_mean([base_scores[t] for t in shared]) if shared else None,
            **gain,
            "joint_level": joint,
            "joint_low": held_together["gain_low"],
            "joint_high": held_together["gain_high"],
            "beats_jointly": held_together["beats_baseline"],
            "gain_triggered": stats.mean_gain(scores_by_task(rubric, arm, invoked), base_scores),
            "runs_triggered": len(invoked),
            "runs": len(mine),
            "failed_runs": sum(1 for r in mine if r.get("status") == "failed"),
            "median_usd": stats.median(usd),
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
        if pairs:
            by_task: dict = {}
            for p in pairs:
                if p["arm"] == arm:
                    by_task.setdefault(p["task"], []).append(p["verdict"] or None)
            wr = stats.win_rate(by_task, draws=draws, level=level)
            row.update({"pairwise_win_rate": wr["win_rate"], "pairwise_low": wr["ci_low"],
                        "pairwise_high": wr["ci_high"], "pairwise_pairs": wr["pairs"]})  # fmt: skip
        rows.append(row)
    return tie_ranks(rows)


def tie_ranks(rows: list[dict]) -> list[dict]:
    """Sort by gain and rank, repos whose intervals overlap sharing a rank (PRD §5.7).

    Ties are the connected groups of the overlap relation over every pair, not only neighbours: a
    wide interval below a tight one that it overlaps shares its rank even when a repo sits between
    them. A group takes the rank of its best member, 1 + the number of repos in groups above it.
    """
    rows = sorted(rows, key=lambda r: (r["gain"] is None, -(r["gain"] or 0)))
    parent = list(range(len(rows)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i], rows[j]
            if stats.overlaps((a["gain_low"], a["gain_high"]), (b["gain_low"], b["gain_high"])):
                parent[find(j)] = find(i)
    groups: dict = {}
    for i in range(len(rows)):
        groups.setdefault(find(i), []).append(i)
    rank = 1
    for members in sorted(groups.values(), key=min):
        for i in members:
            rows[i]["rank"] = rank
            rows[i]["tied"] = len(members) > 1
        rank += len(members)
    return sorted(rows, key=lambda r: (r["rank"], r["gain"] is None, -(r["gain"] or 0)))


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
        # Best quality for the cost: the best beating repos within the cost guardrail.
        cheap = [r for r in beating if "cost" not in r["flags"]]
        out["best_quality_for_cost"] = (
            " = ".join(r["repo"] for r in cheap if r["rank"] == cheap[0]["rank"]) if cheap else "none"
        )
        # Fastest at equal quality: within the best tie group, the quickest repo not over the latency guardrail.
        top = [r for r in beating if r["rank"] == beating[0]["rank"]] if beating else []
        quick = [r for r in top if "latency" not in r["flags"]]
        out["fastest_at_equal_quality"] = (
            min(quick, key=lambda r: r["median_seconds"] or float("inf"))["repo"] if quick else "none"
        )
    return out


def public_vs_held_out(table1: list[dict], rubric: list[dict], held: set[str], config: dict) -> list[dict]:
    """Per repo, the gain on public tasks (with its interval) and on held-out tasks, and whether
    they differ: the interval of (held-out - public), each side's per-task gains resampled apart,
    excludes 0. A difference suggests the public briefs may have been tuned for (§5.1)."""
    draws = config.get("stats", {}).get("bootstrap_draws", 10_000)
    level = config.get("stats", {}).get("level", 0.95)
    base = scores_by_task(rubric, BASELINE)
    out = []
    for r in table1:
        mine = scores_by_task(rubric, r["arm"])
        public = stats.gain({t: v for t, v in mine.items() if t not in held}, base, draws=draws, level=level)
        hidden = stats.mean_gain({t: v for t, v in mine.items() if t in held}, base)

        public_d = [stats.mean_gain({t: v}, base) for t, v in mine.items() if t not in held and base.get(t)]
        held_d = [stats.mean_gain({t: v}, base) for t, v in mine.items() if t in held and base.get(t)]
        lo, hi = stats.difference_interval(held_d, public_d, draws=draws, level=level)
        out.append({"repo": r["repo"], "public": public["gain"], "public_low": public["gain_low"],
                    "public_high": public["gain_high"], "held_out": hidden,
                    "diverges": lo is not None and (lo > 0 or hi < 0)})  # fmt: skip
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


def _human_note(human: dict | None) -> list[str]:
    """One line on how far the judge's calls are from a person's (PRD §5.4)."""
    if not human:
        return []
    state = human.get("status")
    if state != "scored":
        why = {
            "stale": "the labelled sheet no longer matches the current criteria",
            "not scored": "the blind sheet is drawn but not yet labelled",
        }.get(state, "no person has labelled a sample of answers yet")
        return ["", f"⚠ Human calibration: not done ({why}). The judge's calls are not yet checked against a person's."]
    bar = f"{human['threshold']:.0%}"
    verdict = (
        f"meets the {bar} bar"
        if human.get("passes")
        else f"below the {bar} bar or on fewer than {human['min_answers']} answers: read the scores with care"
    )
    kappa = "—" if human.get("kappa") is None else format(human["kappa"], ".2f")
    return [
        "",
        f"Human calibration: on {human['answers_labelled']} answers ({human['criteria_labelled']} criteria) labelled"
        f" blind by a person, the judge made the same call on {human['agreement']:.0%} (kappa {kappa}); too lenient"
        f" on {human['judge_lenient']}, too strict on {human['judge_strict']}. It {verdict}.",
    ]


def _mean(values: list[float]) -> float:
    return sum(values) / len(values)


def forced_table(runs: list[dict], rubric: list[dict], contestants: list[Contestant], config: dict) -> list[dict]:
    """The skills-forced arms (``<repo>--forced``), each against Claude alone and against the repo
    as installed, on the tasks it was run on (the tasks contestants.yaml maps a skill to)."""
    draws = config.get("stats", {}).get("bootstrap_draws", 10_000)
    level = config.get("stats", {}).get("level", 0.95)
    base = scores_by_task(rubric, BASELINE)
    by_id = {c.id: c for c in contestants}
    arms_ = sorted({r["arm"] for r in runs if r["arm"].endswith(FORCED)})
    joint = 1 - (1 - level) / max(1, len(arms_))
    rows = []
    for arm in arms_:
        repo_id = arm[: -len(FORCED)]
        c = by_id.get(repo_id)
        mapped = {t for t, v in (c.coverage if c else {}).items() if v}
        mine = [r for r in runs if r["arm"] == arm and (not c or r["task"] in mapped)]
        forced = scores_by_task(rubric, arm, {(r["task"], str(r["run"])) for r in mine})
        tasks = sorted(t for t in forced if base.get(t))
        forced = {t: forced[t] for t in tasks}
        installed_all = scores_by_task(rubric, repo_id)
        installed = {t: installed_all[t] for t in tasks if installed_all.get(t)}
        gain = stats.gain(forced, base, draws=draws, level=level)
        held_together = stats.gain(forced, base, draws=draws, level=joint)
        if len(tasks) < stats.MIN_TASKS_FOR_TASK_INTERVAL:  # every task the repo maps: too few, not a pilot
            short = f"n/a ({len(tasks)} task{'' if len(tasks) == 1 else 's'})"
            for g in (gain, held_together):
                g["beats_baseline"] = short if g["beats_baseline"] == "n/a (pilot)" else g["beats_baseline"]
        as_installed = stats.gain(installed, base, draws=draws, level=level)
        diffs = [_mean(forced[t]) - _mean(installed[t]) for t in tasks if t in installed]
        enough = len(diffs) >= stats.MIN_TASKS_FOR_TASK_INTERVAL
        d_lo, d_hi = stats.task_interval(diffs, draws=draws, level=level) if enough else (None, None)
        dj_lo, dj_hi = stats.task_interval(diffs, draws=draws, level=joint) if enough else (None, None)

        def ran(r) -> bool:
            wanted = [s for s in (r.get("forced_skills") or "").split(";") if s]
            return bool(wanted) and any(s in (r.get("skills_invoked") or "").split(";") for s in wanted)

        tokens = stats.median([_num(r["tokens_fresh"]) for r in mine])
        base_tokens = stats.median(
            [_num(r["tokens_fresh"]) for r in runs if r["arm"] == BASELINE and r["task"] in tasks]
        )
        rows.append(
            {
                "arm": arm,
                "repo": c.repo if c else repo_id,
                "tasks": len(tasks),
                "runs": len(mine),
                "forced_ran": sum(1 for r in mine if ran(r)) / len(mine) if mine else None,
                "score": stats.macro_mean(list(forced.values())) if forced else None,
                "baseline_score": stats.macro_mean([base[t] for t in tasks]) if tasks else None,
                **gain,
                "joint_level": joint,
                "joint_low": held_together["gain_low"],
                "joint_high": held_together["gain_high"],
                "beats_jointly": held_together["beats_baseline"],
                "installed_gain": as_installed["gain"],
                "installed_low": as_installed["gain_low"],
                "installed_high": as_installed["gain_high"],
                "forced_minus_installed": _mean(diffs) if diffs else None,
                "diff_low": d_lo,
                "diff_high": d_hi,
                "diff_joint_low": dj_lo,
                "diff_joint_high": dj_hi,
                "token_overhead": tokens / base_tokens if tokens and base_tokens else None,
                "failed_runs": sum(1 for r in mine if r.get("status") == "failed"),
            }
        )
    return sorted(rows, key=lambda r: -(r["gain"] if r["gain"] is not None else -1e9))


def _forced_section(rows: list[dict], level_pct: int) -> list[str]:
    """The skills-forced diagnostic, after Table 1: never ranked with the repos as installed."""
    if not rows:
        return []
    lines = [
        "",
        "## Skills forced: what the skills are worth when they run",
        "",
        "A diagnostic, not ranked with Table 1. Each repo is installed as in Table 1, the same files byte for"
        " byte. On every task that `contestants.yaml` maps at least one of its skills to (a map fixed before any"
        ' run), one sentence is put before the brief: "Before you answer, use the Skill tool to load the `…`'
        ' skill, and follow it for this request." A task mapped to several skills gets them all in the same'
        ' sentence ("load the `…` and `…` skills, and follow them"). The judge reads the brief without that'
        " sentence, and the answer blinded as always. Gains are over Claude alone on the same tasks;"
        " \"as installed\" is the repo's own gain on those tasks in Table 1's runs. The skills each run was asked"
        " to load are in runs.csv (`forced_skills`), the skills it loaded in `skills_invoked`.",
        "",
        "| Repo | Tasks | Forced skill ran | Gain, skills forced [interval] | Beats Claude alone"
        " | Gain as installed, same tasks | Forced minus as installed [interval] | Fresh tokens × | Failed runs |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        dagger = "†" if r.get("interval_unit") == "runs" else ""
        lines.append(
            f"| `{r['repo']}` | {r['tasks']} | {_pct(r['forced_ran'])} | "
            f"{_signed(r['gain'], r['gain_low'], r['gain_high'])}{dagger} | {r['beats_baseline']} | "
            f"{_signed(r['installed_gain'])} | "
            f"{_signed(r['forced_minus_installed'], r['diff_low'], r['diff_high'])} | {_x(r['token_overhead'])} | "
            f"{r['failed_runs']}/{r['runs']} |"
        )
    lines += _joint_note(rows, level_pct)
    lines += _diff_joint_note(rows)
    if any(r.get("interval_unit") == "runs" for r in rows):
        lines += [
            "",
            f"† Fewer than {stats.MIN_TASKS_FOR_TASK_INTERVAL} mapped tasks: no verdict. The interval redraws these"
            " few tasks and the runs within them, so it does not compare with the other rows; read it as a pilot"
            " signal.",
        ]
    elif any(r["tasks"] < stats.MIN_TASKS_FOR_TASK_INTERVAL for r in rows):
        lines += ["", f"A repo with fewer than {stats.MIN_TASKS_FOR_TASK_INTERVAL} mapped tasks gets no verdict."]
    return lines


def _diff_joint_note(rows: list[dict]) -> list[str]:
    """Whether a forced-minus-installed interval clear of zero stays so with the repos held together."""
    clear = [r for r in rows if r.get("diff_low") is not None and (r["diff_low"] > 0 or r["diff_high"] < 0)]
    if len(rows) < 2 or not clear or not rows[0].get("joint_level"):
        return []
    joint = rows[0]["joint_level"] * 100

    def kept(r):
        lo, hi = r.get("diff_joint_low"), r.get("diff_joint_high")
        return lo is not None and hi is not None and (lo > 0 or hi < 0)

    def shown(r):
        return f"`{r['repo']}` [{_gain_pts(r['diff_joint_low'])}, {_gain_pts(r['diff_joint_high'])}]"

    held = ", ".join(shown(r) for r in clear if kept(r))
    lost = ", ".join(shown(r) for r in clear if not kept(r))
    text = f"Forced minus as installed, held together the same way ({joint:.1f}% intervals):"
    text += f" still clear of zero: {held}." if held else " none stays clear of zero."
    if lost:
        text += f" Not robust to this check: {lost}."
    return ["", text]


VERDICT_GROUPS = (
    ("yes", "Better than Claude alone"),
    ("tie", "Can't be told apart from Claude alone"),
    ("no", "Worse than Claude alone"),
    ("n/a", "No verdict (fewer than 3 tasks)"),
)


def _table1_rows(table1: list[dict], base_mean) -> list[str]:
    """Table 1's body: the repos grouped by verdict, in gain order inside a group (not a rank: PRD
    §5.7 never ranks repos whose intervals overlap), and Claude alone as an unranked reference row
    where its index falls."""
    flags = any(r["flags"] for r in table1)
    blank = " |" * (6 + flags)
    lines, placed = [], base_mean is None
    reference = (f"| *Claude alone (reference)* | — | {_index(base_mean)} | 0 | — | — | — |"
                 + (" — |" if flags else ""))  # fmt: skip

    def group(r):
        return r["beats_baseline"] if r["beats_baseline"] in ("yes", "tie", "no") else "n/a"

    has_tie = any(group(r) == "tie" for r in table1)
    for key, title in VERDICT_GROUPS:
        members = [r for r in table1 if group(r) == key]
        if not members:
            continue
        if not placed and not has_tie and key != "yes":  # no tie group: between "better" and the rest
            lines.append(reference)
            placed = True
        lines.append(f"| **{title} ({len(members)})** |{blank}")
        for r in members:
            if not placed and key == "tie" and r["gain"] is not None and r["gain"] < 0:
                lines.append(reference)
                placed = True
            ci = _signed(r["gain"], r["gain_low"], r["gain_high"])
            if r.get("interval_unit") == "runs":
                ci += "†"
            fired = _pct(r["trigger_rate"])
            if r.get("runs_triggered"):
                fired += f" ({r['runs_triggered']} of {r['runs']} runs)"
            lines.append(
                f"| `{r['repo']}` | {_stars(r.get('stars'))} | {_index(r['score'])} | {ci} | {r['beats_baseline']} | "
                f"{r['tasks_better']} / {r['tasks_worse']} of {r['tasks_scored']} | {fired} |"
                + (f" {', '.join(r['flags']) or 'none'} |" if flags else "")
            )
        if not placed and key == "tie":
            lines.append(reference)
            placed = True
    if not placed:
        lines.append(reference)
    return [*lines, "", "Order inside a group is not a rank: their intervals overlap."]


def _stars(n) -> str:
    try:
        n = int(n)
    except (TypeError, ValueError):
        return "—"
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def _table1b(table1: list[dict]) -> list[str]:
    """Cost, latency, runs and the gain on the few runs where a skill fired: Table 1's detail,
    out of the headline while no repo passes a guardrail (PRD §5.6)."""
    lines = [
        "",
        "## Table 1b: cost, latency and runs per repo",
        "",
        "Gain when triggered rests on the few runs where a skill fired, with no interval: read it as anecdotal.",
        "",
        "| Repo | Gain when triggered | Failed runs | Median USD (API-equiv.) | Fresh tokens × | Median s | p90 s "
        "| Latency × | Coverage | Flag |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in table1:
        lines.append(
            f"| `{r['repo']}` | {_signed(r['gain_triggered'])}{_runs_note(r.get('runs_triggered'))} | "
            f"{r['failed_runs']}/{r['runs']} | {_fmt(r['median_usd'], '${:.3f}')} | {_x(r['token_overhead'])} | "
            f"{_fmt(r['median_seconds'], '{:.0f}')} | {_fmt(r['p90_seconds'], '{:.0f}')} | "
            f"{_x(r['latency_overhead'])} | {_pct(r['coverage'])} | {', '.join(r['flags']) or 'none'} |"
        )
    return lines


def _runs_note(n) -> str:
    """How many runs a 'gain when triggered' rests on: a few runs make it noisy."""
    return f" ({n} run{'s' if n != 1 else ''})" if n else ""


def _joint_note(table1: list[dict], level_pct: int) -> list[str]:
    """Whether each "beats" holds when all the repos are held together (Bonferroni)."""
    winners = [r for r in table1 if r.get("beats_baseline") == "yes"]
    if len(table1) < 2 or not winners or not table1[0].get("joint_level"):
        return []
    joint = table1[0]["joint_level"] * 100
    kept_rows = [r for r in winners if r.get("beats_jointly") == "yes"]
    held = ", ".join(f"`{r['repo']}` [{_gain_pts(r['joint_low'])}, {_gain_pts(r['joint_high'])}]" for r in kept_rows)
    lost = ", ".join(f"`{r['repo']}`" for r in winners if r.get("beats_jointly") != "yes")
    text = (
        f"With {len(table1)} repos compared with the same Claude alone, {level_pct}% intervals leave a real chance"
        f' that one repo "beats" by luck. Held together (Bonferroni: {joint:.1f}% intervals),'
    )
    if kept_rows:
        verb = "beats" if len(kept_rows) == 1 else "beat"
        text += f" {len(kept_rows)} of {len(winners)} still {verb} Claude alone: {held}."
    else:
        text += " none of them still beats Claude alone."
    if lost:
        text += f" Not robust to this check: {lost}."
    return ["", text]


def _judge_notes(
    judge_model: str,
    judge_meta: dict,
    calls: list[dict],
    consistency: dict | None = None,
    human: dict | None = None,
) -> list[str]:
    """What the reader must know about the judge: its family, how it samples, its blind spots,
    how often it agrees with itself when asked again, and with a person."""
    lines = _human_note(human)
    if consistency and consistency.get("answers"):
        c = consistency
        lines += [
            "",
            f"Judge consistency: asked again on {c['answers']} answers, the judge gave the same call on"
            f" {c['agreement']:.0%} of {c['criteria']} criteria (kappa, agreement corrected for chance where 1 is"
            " perfect:"
            f" {'—' if c.get('kappa') is None else format(c['kappa'], '.2f')}); one answer's score moved by"
            f" {c['mean_score_gap']:.1f} points out of 10 on average, at most {c['max_score_gap']}. Each answer is"
            " judged once, so this noise is already inside the run-to-run spread the intervals cover.",
        ]
    if provider(judge_model) == "claude":
        lines += [
            "",
            "⚠ The judge is a Claude model, like the executor: same-family judging can favour Claude's own style."
            " Judges from other vendors grade the same answers to check it (`harness judge --model <id>`).",
            "",
            "The Claude judge runs through `claude -p`, which has no temperature setting: judging the same answer"
            " again can give a different score. Each answer is judged once and the reply is cached.",
        ]
    elif jev.is_decision(judge_model):
        long_calls = [c for c in calls if c.get("long_context") in (True, "True", "true")]
        made = [c for c in calls if c.get("long_context") is not None and c.get("long_context") != ""]
        lines += [
            "",
            "Judge is a decision model: it returns a weighted level per criterion, not text or quotes, so its"
            " scores cannot be audited answer by answer.",
        ]
        if made:
            lines.append(
                f"{len(long_calls)} of {len(made)} of its calls ({len(long_calls) / len(made):.0%}) were long enough"
                f" (over {jev.LONG_CONTEXT_BYTES:,} bytes) to run in its slower, less accurate long-context mode."
            )
    else:
        lines += ["", f"The judge samples at {judge_meta.get('settings', {}).get('sampling', 'temperature 0')}."]
    return lines


def markdown(
    edition: str,
    table1: list[dict],
    *,
    runs: list[dict],
    rubric: list[dict],
    cost: list[dict],
    config: dict,
    judge_model: str,
    held: set[str] | None = None,
    split: list[dict] | None = None,
    criteria: list[dict] | None = None,
    pairs: list[dict] | None = None,
    judge_meta: dict | None = None,
    calls: list[dict] | None = None,
    appendix: list[dict] | None = None,
    warnings: list[str] | None = None,
    consistency: dict | None = None,
    human: dict | None = None,
    forced: list[dict] | None = None,
    rubric_set: str = "main",
    others: dict | None = None,
) -> str:
    """The summary page. ``others``: each winner's verdicts under the other judges (the headline
    says so when one of them does not find it better). Held-out tasks (``held``) appear only in
    aggregate (PRD §5.1).
    ``appendix``: rows of diagnostic arms, never ranked with the repos. ``warnings``: missing or
    stale verdicts, shown at the top."""
    held = held or set()
    pairs = pairs or []

    def alias(task: str) -> str:
        return "held-out" if task in held else task

    on_claude = provider(judge_model) == "claude"
    level = int(config.get("stats", {}).get("level", 0.95) * 100)
    beats = sum(1 for r in table1 if r["beats_baseline"] == "yes")
    named = picks(table1)
    versions = sorted({r["claude_version"] for r in runs if r.get("claude_version")})
    base_tasks = [v for v in scores_by_task(rubric, BASELINE).values() if v]
    base_mean = stats.macro_mean(base_tasks) if base_tasks else None
    lines = [
        f"# Results, edition {edition}",
        "",
        f"**{beats} of {len(table1)} repos beat Claude alone"
        + (" with this judge; judges from other vendors do not all agree" if _disputed(table1, others) else "")
        + f".** Best quality: **{named['best_quality']}**. "
        f"PM Index of Claude alone: **{_index(base_mean)}**/100.",
        "",
        f"Executor: `{config['executor'].get('model')}` on Claude Code {', '.join(versions) or '?'} · "
        f"Judge: `{judge_model}` · Each answer is scored blind against its task's {RUBRIC_SETS[rubric_set][1]} strict"
        + (" PM-quality criteria" if rubric_set == "quality" else " criteria")
        + (
            " (the judge returns a probability per criterion, no quote)."
            if jev.is_decision(judge_model)
            else " (met only with a quoted passage that proves it)."
        )
        + " PM Index = mean score out of 100, each task counting"
        " once. Gain = repo's index minus Claude alone's on the same tasks;"
        f" {level}% interval resampling the tasks (each task's gain carries its run-to-run noise). "
        '"Beats" means the whole interval is above 0; repos whose intervals overlap are never ranked apart.',
    ]
    if len(versions) > 1:
        lines += ["", "⚠ Runs come from several Claude Code versions: compare them with care."]
    for w in warnings or []:
        lines += ["", f"⚠ {w}"]
    lines += _judge_notes(judge_model, judge_meta or {}, calls or [], consistency, human)
    lines += [
        "",
        "## Table 1: per repo",
        "",
        "| Repo | Stars | PM Index (0-100) | Gain vs Claude alone [95% interval] | Beats Claude alone "
        "| Tasks better / worse | Skills fired on their own |" + (" Flag |" if any(r["flags"] for r in table1) else ""),
        "| --- | --- | --- | --- | --- | --- | --- |" + (" --- |" if any(r["flags"] for r in table1) else ""),
    ]
    lines += _table1_rows(table1, base_mean)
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
    lines += _joint_note(table1, level)
    lines += _forced_section(forced or [], level)
    if split:
        lines += [
            "",
            "## Public and held-out tasks",
            "",
            "| Repo | Public gain [interval] | Held-out gain | Held-out differs (difference interval excludes 0) |",
            "| --- | --- | --- | --- |",
        ]
        for r in split:
            lines.append(
                f"| `{r['repo']}` | {_signed(r['public'], r['public_low'], r['public_high'])} | "
                f"{_signed(r['held_out'])} | {'**yes**' if r['diverges'] else 'no'} |"
            )
    per_task = task_gains(rubric, held)
    tasks = sorted({g["task"] for g in per_task} - {"held-out"})
    if any(g["task"] == "held-out" for g in per_task):
        tasks.append("held-out")
    base_by_task = scores_by_task(rubric, BASELINE)
    lines += [
        "",
        "## Table 2: PM Index per task (gain vs Claude alone)"
        + (f"; the {len(held)} held-out tasks in one column, gain only" if held else ""),
        "",
        "| Repo | " + " | ".join(tasks) + " |",
        "| --- | " + " | ".join("---" for _ in tasks) + " |",
        "| Claude alone | "
        + " | ".join(
            "—" if t == "held-out" or t not in base_by_task else _index(sum(base_by_task[t]) / len(base_by_task[t]))
            for t in tasks
        )
        + " |",
    ]
    for r in table1:
        cells = []
        for t in tasks:
            g = next((x for x in per_task if x["arm"] == r["arm"] and x["task"] == t), None)
            if g is None:
                cells.append("—")
            elif g["score"] is None:
                cells.append(_signed(g["gain"]))
            else:
                cells.append(f"{_index(g['score'])} ({_gain_pts(g['gain'])})")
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
    flat = flat_criteria(criteria or [], held, arms={BASELINE} | {r["arm"] for r in table1})
    if flat:
        lines += [
            "",
            "## Table 6: criteria that do not separate",
            "",
            "Met in 90% of the runs of every arm, or by no arm at all: they move no score apart and are the first"
            " to revise before the next edition.",
            "",
            "| Task | Criterion | Kind | Claude alone | Arms |",
            "| --- | --- | --- | --- | --- |",
        ]
        lines += [f"| {f['task']} | {f['criterion']} | {f['kind']} | {f['baseline']:.0%} | {f['arms']} |" for f in flat]
    lines += [
        "",
        "## Table 3: skills invoked",
        "",
        "| Repo | Task | Runs with a skill | Skills and sub-agents called |",
        "| --- | --- | --- | --- |",
    ]
    # Forced arms load their mapped skills by construction: their runs.csv rows list which ones.
    for arm in sorted({x["arm"] for x in runs if not x["arm"].endswith(FORCED)} - {BASELINE}):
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
    if appendix:
        lines += [
            "",
            "## Appendix: diagnostic arms",
            "",
            "Not ranked with the repos: a repo's skills without its hooks, agents or commands (`--skills-only`),"
            " or an arm no longer in contestants.yaml.",
            "",
            "| Arm | PM Index (0-100) | Gain vs Claude alone [interval] | Trigger rate | Failed runs |",
            "| --- | --- | --- | --- | --- |",
        ]
        for r in appendix:
            lines.append(
                f"| `{r['arm']}` | {_index(r['score'])} | {_signed(r['gain'], r['gain_low'], r['gain_high'])} | "
                f"{_pct(r['trigger_rate'])} | {r['failed_runs']}/{r['runs']} |"
            )
    diagnostic_kinds = (
        (["skills forced"] if forced else [])
        + (["skills only"] if any(r["arm"].endswith(SKILLS_ONLY) for r in appendix or []) else [])
        + (["repos no longer in contestants.yaml"]
           if any(not r["arm"].endswith(SKILLS_ONLY) for r in appendix or []) else [])
    )  # fmt: skip
    lines += _table1b(table1)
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
        + " Reruns are executor attempts that gave no result (infrastructure errors, stale runs)."
        + (
            " The task rows and TOTAL cover Table 1's arms (the repos and Claude alone, test-retest calls"
            ' included): what reproducing the ranking costs. "Diagnostic arms" adds up the arms never ranked'
            + (f" ({', '.join(diagnostic_kinds)})" if diagnostic_kinds else "")
            + '; "TOTAL, all arms" counts everything.'
            if any(c["task"] == "Diagnostic arms" for c in cost)
            else ""
        ),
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
    if pairs:
        bias = stats.position_bias(pairs)
        lines += [
            "",
            "## Secondary: pairwise comparison",
            "",
            "Pairwise judging was switched on for this edition (`judge.pairwise`). It is not the ranking measure:"
            " a judge comparing two answers is more swayed by length and tone than one checking criteria.",
            "",
            "| Repo | Pairwise win rate [interval] | Pairs |",
            "| --- | --- | --- |",
        ]
        for r in table1:
            if r.get("pairwise_pairs"):
                lo, hi = r.get("pairwise_low"), r.get("pairwise_high")
                ci = "" if lo is None else f" [{lo * 100:.0f}, {hi * 100:.0f}]"
                lines.append(f"| `{r['repo']}` | {_pct(r['pairwise_win_rate'])}{ci} | {r['pairwise_pairs']} |")
        if bias["judged_pairs"]:
            lines += [
                "",
                f"Position bias of the judge: on {bias['same_slot']} of {bias['judged_pairs']} pairs "
                f"({bias['same_slot_rate']:.0%}) it picked the same slot in both orders; the two orders disagreed"
                f" on {bias['disagreement']} ({bias['disagreement_rate']:.0%}). Each disagreement counts as a tie.",
            ]
    return "\n".join(lines) + "\n"


def inject_readme(readme: Path, table_md: str) -> bool:
    """Replace the block between the README markers with Table 1; False if the markers are missing."""
    text = readme.read_text(encoding="utf-8")
    if README_START not in text or README_END not in text:
        return False
    new = re.sub(
        rf"{re.escape(README_START)}.*?{re.escape(README_END)}",
        lambda _m: f"{README_START}\n{table_md}{README_END}",  # literal: no backslash escapes in the block
        text,
        flags=re.DOTALL,
    )
    readme.write_text(new, encoding="utf-8")
    return True


def read_rows(folder: Path, name: str) -> list[dict]:
    """Public rows and held-out rows (``private/``) of one results file."""
    return read_csv(folder / name) + read_csv(folder / "private" / name)


def summarize(
    edition: str,
    contestants: list[Contestant],
    config: dict,
    *,
    tasks: list[Task] | None = None,
    judge_model: str | None = None,
    root: Path = ROOT,
    readme: bool = False,
    rubric_set: str = "main",
) -> dict:
    """Tables for one judge's scores (``rubric_set`` "quality": the PM-quality sub-score, in its
    own folder, never the headline). The config's judge is the headline one: its summary is
    also written to results/<edition>/summary.md (and to the README with ``readme``).

    Held-out tasks (PRD §5.1) never appear by id in a public file: their rows go to the
    git-ignored private/ subfolders and every public table pools them as "held-out".
    """
    out = root / "results" / edition
    out.mkdir(parents=True, exist_ok=True)
    judge_model = judge_model or config["judge"]["model"]
    jdir = judge_folder(edition, judge_model, root, rubric_set=rubric_set)
    held = {t.id for t in tasks or [] if t.held_out}
    # Control arms (controls.yaml) have their own report (`harness controls`): never in these tables.
    controls = control_ids(root / "controls.yaml")
    collected = [r for r in collect_runs(edition, config, root, tasks) if r["arm"] not in controls]
    write_csv(out / "runs.csv", [r for r in collected if r["task"] not in held])
    if held or (out / "private" / "runs.csv").exists():
        write_csv(out / "private" / "runs.csv", [r for r in collected if r["task"] in held])
    runs = read_rows(out, "runs.csv")
    # Only verdicts on the kept runs as they are now (answer, brief and criteria), and a 0 for
    # every failed run: an old verdict never scores a new answer.
    jh = judge_hash(judge_model, config["judge"], JUDGE_DIR) if (JUDGE_DIR / "system.md").is_file() else None
    rubric, counts = valid_verdicts(read_rows(jdir, "rubric.csv"), runs, tasks, jh)
    kept_runs = {(r["arm"], r["task"], str(r["run"])) for r in runs}
    ledger = jdir / "judge_ledger.jsonl"
    calls = [c for c in read_ledger(ledger) or read_rows(jdir, "judge_calls.csv") if c.get("arm") not in controls]
    # The judge's test-retest passes are judge calls too: Table 4 counts them.
    for folder in retest.folders(edition, judge_model, root=root):
        calls += [
            {**c, "kind": f"retest-{c.get('kind')}"}
            for c in read_ledger(folder / "judge_ledger.jsonl")
            if c.get("arm") not in controls
        ]
    meta_file = jdir / "judge.json"
    judge_meta = json.loads(meta_file.read_text()) if meta_file.is_file() else {}
    # pairs.csv left by an earlier pass with pairwise on is not this pass's: read it only if it is
    pairs = read_rows(jdir, "pairs.csv") if judge_meta.get("pairwise") else []
    pairs = [p for p in pairs if (p["arm"], p["task"], str(p["run"])) in kept_runs
             and (BASELINE, p["task"], str(p["baseline_run"])) in kept_runs]  # fmt: skip
    listed = {c.id for c in contestants}
    table1 = repo_table(runs, rubric, contestants, config, pairs=pairs, arms=listed)
    forced = forced_table(runs, rubric, contestants, config)
    others = {r["arm"] for r in runs} - listed - {BASELINE} - {r["arm"] for r in forced}  # skills-only, dropped repos
    appendix = repo_table(runs, rubric, contestants, config, arms=others) if others else []
    split = public_vs_held_out(table1, rubric, held, config) if held else None
    warnings = []
    if counts["stale"]:
        warnings.append(f"{counts['stale']} verdict(s) were given on another answer, brief, rubric or judge prompt"
                        " and are left out:"
                        f" run `harness judge --model {judge_model}` again.")  # fmt: skip
    if counts["unscored"]:
        detail = ", ".join(f"{a} {n}" for a, n in sorted(counts["unscored"].items()))
        warnings.append(f"Kept runs with no usable score ({detail}) are left out of the means:"
                        f" run `harness judge --model {judge_model}` again.")  # fmt: skip
    # A repo (or the baseline) without scored runs on some tasks would be compared on fewer tasks.
    expected_tasks = {t.id for t in tasks} if tasks else {r["task"] for r in runs}
    for arm in sorted({r["arm"] for r in runs if r["arm"] in listed or r["arm"] == BASELINE}):
        have = set(scores_by_task(rubric, arm))
        lacking = sorted(expected_tasks - have)
        if lacking:
            shown = ", ".join("held-out" if t in held else t for t in lacking)
            warnings.append(f"{'Claude alone' if arm == BASELINE else arm} has no scored run on {shown}:"
                            " its index and gain cover fewer tasks (finish harness run and judge).")  # fmt: skip
    # Once any repo is run with its skills forced, every repo with a mapped task is, on all of them.
    if forced:
        done = {r["arm"] for r in forced}
        for c in contestants:
            mapped = {t for t, v in c.coverage.items() if v} & expected_tasks
            if not mapped:
                continue
            if c.id + FORCED not in done:
                warnings.append(f"{c.id} has no skills-forced runs (finish `harness run --forced` and judge).")
                continue
            lacking = sorted(mapped - set(scores_by_task(rubric, c.id + FORCED)))
            if lacking:
                shown = ", ".join("held-out" if t in held else t for t in lacking)
                warnings.append(f"{c.id}{FORCED} has no scored run on {shown}, a task it maps a skill to"
                                " (finish `harness run --forced` and judge).")  # fmt: skip
    for w in warnings:
        print(f"⚠ {w}", file=sys.stderr)

    def hide(rows):  # Table 4 shows the held-out tasks as one row
        return [{**r, "task": "held-out" if r.get("task") in held else r.get("task")} for r in rows]

    reruns = collect_reruns(edition, root)
    ranked = listed | {BASELINE}  # Table 1's arms: the cost of reproducing the ranking

    def scoped(rows, inside):
        return hide([r for r in rows if (r.get("arm") in ranked) == inside])

    cost = eval_cost(scoped(runs, True), scoped(calls, True), scoped(reruns, True))
    if any(r.get("arm") not in ranked for r in [*runs, *calls, *reruns]):
        apart = eval_cost(scoped(runs, False), scoped(calls, False), scoped(reruns, False))[-1]
        everything = eval_cost(hide(runs), hide(calls), hide(reruns))[-1]
        cost += [{**apart, "task": "Diagnostic arms"}, {**everything, "task": "TOTAL, all arms"}]
    jdir.mkdir(parents=True, exist_ok=True)
    write_csv(jdir / "eval_cost.csv", cost)
    repo_rows = [{**r, "flags": ";".join(r["flags"])} for r in table1]
    write_csv(jdir / "repos.csv", repo_rows)
    crit = criteria_rates(rubric)
    write_csv(jdir / "criteria.csv", [c for c in crit if c["task"] not in held])
    per_task = task_gains(rubric, held)
    write_csv(jdir / "task_gains.csv", [g for g in per_task if g["arm"] in listed])
    # Where a skill fired on its own: runs per repo and task, for the heatmap's markers.
    fired: dict[tuple[str, str], int] = {}
    for r in runs:
        if r["arm"] in listed and str(r.get("invoked")) == "1":
            key = (r["arm"], "held-out" if r["task"] in held else r["task"])
            fired[key] = fired.get(key, 0) + 1
    # The human calibration step can be turned off (judge.human_calibration: false): no note, no status.
    human = calibrate.status(edition, judge_model, tasks or [], root=root) if config["judge"].get(
        "human_calibration", True) else None  # fmt: skip
    repo_runs = [r for r in runs if r["arm"] in listed]
    others = (other_judges(edition, root, judge_model, [r["arm"] for r in table1 if r["beats_baseline"] == "yes"],
                           config) if rubric_set == "main" else {})  # fmt: skip
    plots.write_all(
        jdir / "figures",
        repo_rows,
        [g for g in per_task if g["arm"] in listed],
        guardrail=config.get("guardrails", {}).get("cost_multiplier", 3),
        meta={"edition": edition, "executor": config["executor"].get("model"),
              "runs": config["executor"].get("runs_per_task"), "judge": judge_model,
              "human": (human or {}).get("status"), "tasks": len(expected_tasks),
              "repo_runs": len(repo_runs), "fired_runs": sum(fired.values()),
              "task_names": {t.id: task_name(t.slug) for t in tasks or [] if t.id not in held},
              "other_judges": others},
        forced=forced,
        forced_per_task=[g for g in per_task if g["arm"].endswith(FORCED)],
        fired=fired,
    )  # fmt: skip
    if forced:
        write_csv(jdir / "forced.csv", forced)
    else:
        (jdir / "forced.csv").unlink(missing_ok=True)
    md = markdown(
        edition,
        table1,
        runs=runs,
        rubric=rubric,
        cost=cost,
        config=config,
        judge_model=judge_model,
        held=held,
        split=split,
        criteria=crit,
        pairs=pairs,
        judge_meta=judge_meta,
        calls=calls,
        appendix=appendix,
        warnings=warnings,
        consistency=retest.latest(edition, judge_model, root=root, recompute=True) if rubric_set == "main" else None,
        human=human,
        forced=forced,
        rubric_set=rubric_set,
        others=others,
    )
    if pairs:
        (jdir / "position_bias.json").write_text(json.dumps(stats.position_bias(pairs), indent=2) + "\n")
    (jdir / "summary.md").write_text(md, encoding="utf-8")
    headline = judge_model == config["judge"]["model"] and rubric_set == "main"
    if headline:
        (out / "summary.md").write_text(md, encoding="utf-8")
        for old in plots.OLD_FIGURES:
            (out / "figures" / old).unlink(missing_ok=True)
        if not forced:
            (out / "figures" / "5-skills-forced.svg").unlink(missing_ok=True)
        written = {p.name for p in (jdir / "figures").glob("*.svg")}
        for stale in (out / "figures").glob("*.svg") if (out / "figures").is_dir() else []:
            if stale.name not in written:
                stale.unlink()  # a figure this pass no longer draws (no forced runs, too few stars)
        for fig in (jdir / "figures").glob("*.svg"):
            (out / "figures").mkdir(exist_ok=True)
            (out / "figures" / fig.name).write_text(fig.read_text(encoding="utf-8"), encoding="utf-8")
    if readme and headline:
        if warnings:
            print("⚠ README not updated while verdicts are missing or stale", file=sys.stderr)
        else:
            cost_figure = any(r.get("flags") for r in table1)
            figures = {p.name for p in (out / "figures").glob("*.svg")}
            inject_readme(root / "README.md", readme_block(md, edition, cost_figure=cost_figure, figures=figures))
    return {"repos": len(table1), "beats": sum(1 for r in table1 if r["beats_baseline"] == "yes")}


FIGURE_ALT = {
    "0-verdict.svg": "Verdict card: how many repos made Claude measurably better, every repo's gain with its likely"
    " range, and three boxes: better, can't be told apart, better only when told to use their skills",
    "1-pm-index.svg": "Gain over Claude alone per repo with its likely range, grouped: better, can't be told apart",
    "2-task-heatmap.svg": "Gain over Claude alone, task by task, from red (lower) to green (higher), with"
    " Claude alone's index on top and the mean over the repos below",
    "3-quality-vs-cost.svg": "Gain over Claude alone against fresh tokens per run",
    "4-trigger-vs-gain.svg": "Gain over Claude alone against the share of runs where a skill of the repo ran on its"
    " own",
    "5-skills-forced.svg": "Per repo, on the tasks it maps a skill to: gain over Claude alone when Claude decides"
    " and when told to use its skills, and what forcing changed with its likely range",
    "6-stars-vs-gain.svg": "GitHub stars, log scale, against the gain over Claude alone",
    "7-gain-by-task.svg": "Per task: the mean gain of the repos as installed and with the mapped skills forced",
}
FORCED_HEADING = "## Skills forced: what the skills are worth when they run"


def readme_block(md: str, edition: str | None = None, cost_figure: bool = True, figures: set[str] | None = None) -> str:
    """The README's results: the headline, the method line, the judge's caveats, Table 1 and its
    notes (PRD §6.3), down to the next section of the summary; with ``edition``, the figures and a
    link to the full summary too. ``cost_figure``: the quality-vs-cost figure in the main body only
    when a repo exceeds a guardrail (PRD §5.6), else as an appendix link. ``figures``: the files
    written; a figure not drawn this pass (no forced runs, too few repos with stars) is not linked."""
    body = md.split("\n", 2)[2] if md.startswith("# ") else md  # without the page title
    for marker in ("## Public and held-out tasks", "## Table 2"):
        body = body.split(marker)[0]
    body = body.replace("## Table 1: per repo", "**Table 1: per repo**").strip()
    if not edition:
        return body + "\n"
    fig = f"results/{edition}/figures"

    def img(name: str, width: str = "100%") -> str:
        if figures is not None and name not in figures:
            return ""
        return f'<p align="center"><img src="{fig}/{name}" alt="{FIGURE_ALT[name]}" width="{width}"></p>'

    body, _f, forced = body.partition(FORCED_HEADING)
    head, _sep, table = body.partition("**Table 1: per repo**")
    parts = [head.strip(), "", img("0-verdict.svg", "75%"), "", img("1-pm-index.svg"), ""]
    if _sep:
        parts += ["**Table 1: per repo**" + table.rstrip(), ""]
    parts += [img("2-task-heatmap.svg"), ""]
    if cost_figure:  # PRD §5.6 / §6.2: main body only when a repo exceeds a guardrail
        parts += [img("3-quality-vs-cost.svg"), ""]
    parts += [img("4-trigger-vs-gain.svg"), "", img("6-stars-vs-gain.svg"), ""]
    if _f:
        parts += ["**Skills forced: what the skills are worth when they run**" + forced.rstrip(), "",
                  img("5-skills-forced.svg"), ""]  # fmt: skip
    parts += [img("7-gain-by-task.svg"), ""]
    parts += [
              f"Full results, per task and per criterion: [`results/{edition}/summary.md`]"
              f"(results/{edition}/summary.md)."
              f" Every answer is in [`outputs/{edition}/`](outputs/{edition}/), every verdict with its quotes in"
              f" [`results/{edition}/judges/`](results/{edition}/judges/)."
              + ("" if cost_figure else " Appendix: quality against cost, with no repo above a guardrail:"
                 f" [`3-quality-vs-cost.svg`]({fig}/3-quality-vs-cost.svg).")]  # fmt: skip
    text = "\n".join(parts).strip() + "\n"
    while "\n\n\n" in text:  # a figure not drawn leaves an empty slot
        text = text.replace("\n\n\n", "\n\n")
    return text

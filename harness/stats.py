"""Rubric gains, win rates and intervals. Pure Python, no model call.

The bootstrap is ai-pm-skills' eval_stats.bootstrap_ci: cases (here, tasks) are resampled,
runs of one task are averaged first since they share the same brief, and each resampled
group mean is stretched by sqrt(n / (n - 1)) (Rao-Wu) so small groups do not give intervals
narrower than the data allow.
"""

from __future__ import annotations

import math
import random
import statistics

VERDICT_POINTS = {"win": 1.0, "tie": 0.5, "loss": 0.0}


def macro_mean(groups):
    return sum(sum(g) / len(g) for g in groups) / len(groups)


def bootstrap_ci(groups, draws=10_000, level=0.95, seed=0):
    """Percentile interval for macro_mean(groups), resampling within each group."""
    groups = [list(g) for g in groups if g]
    if not groups:
        return None, None
    rng = random.Random(seed)
    fixed = [(len(g), sum(g) / len(g), math.sqrt(len(g) / (len(g) - 1)) if len(g) > 1 else 0.0) for g in groups]
    stats = []
    for _ in range(draws):
        total = 0.0
        for g, (n, m, stretch) in zip(groups, fixed, strict=True):
            resampled = sum(g[int(rng.random() * n)] for _ in range(n)) / n
            total += m + stretch * (resampled - m)
        stats.append(total / len(groups))
    stats.sort()
    tail = (1 - level) / 2
    return stats[int(draws * tail)], stats[min(draws - 1, int(draws * (1 - tail)))]


def pair_verdict(first: str | None, second: str | None) -> str | None:
    """The repo's verdict from two judge passes, or None if a pass failed.

    ``first`` is the judge's pick with the repo's answer shown as A, ``second`` with it shown
    as B; each is "A", "B" or "tie". Both orders must agree for a win or a loss; any
    disagreement, one tie included, is a tie.
    """
    if first is None or second is None:
        return None
    one = {"A": "win", "B": "loss", "tie": "tie"}[first]
    two = {"A": "loss", "B": "win", "tie": "tie"}[second]
    return one if one == two else "tie"


MIN_TASKS_FOR_TASK_INTERVAL = 3


def two_stage_ci(points_by_task: list[list[float]], draws=10_000, level=0.95, seed=0):
    """Percentile interval for the pooled rate sum(points) / count(points).

    Each draw resamples tasks with replacement, then the runs within each drawn task: the interval
    covers both which tasks were written and run-to-run noise, and it stays wide when every task
    has the same mixed rate (2 wins and 1 loss everywhere is not certainty). The estimator is the
    pooled rate of PRD 5.4, so the point estimate always sits inside its own interval in the
    limit of many draws.
    """
    groups = [g for g in points_by_task if g]
    if not groups:
        return None, None
    rng = random.Random(seed)
    k = len(groups)
    stats = []
    for _ in range(draws):
        total = count = 0.0
        for _t in range(k):
            g = groups[int(rng.random() * k)]
            n = len(g)
            total += sum(g[int(rng.random() * n)] for _ in range(n))
            count += n
        stats.append(total / count)
    stats.sort()
    tail = (1 - level) / 2
    return stats[int(draws * tail)], stats[min(draws - 1, int(draws * (1 - tail)))]


def win_rate(verdicts_by_task: dict[str, list[str | None]], draws=10_000, level=0.95) -> dict:
    """Win rate (wins + ½ ties) / scored pairs, with a two-stage bootstrap interval.

    The verdict ``beats_baseline`` needs at least ``MIN_TASKS_FOR_TASK_INTERVAL`` tasks: with
    fewer, the interval only describes these few tasks and the verdict is ``n/a (pilot)``. Pairs
    without a verdict are left out and counted.
    """
    counts = {"win": 0, "tie": 0, "loss": 0, "errors": 0}
    by_task = {}
    for task, verdicts in verdicts_by_task.items():
        points = []
        for v in verdicts:
            if v is None:
                counts["errors"] += 1
            else:
                counts[v] += 1
                points.append(VERDICT_POINTS[v])
        if points:
            by_task[task] = points
    scored = counts["win"] + counts["tie"] + counts["loss"]
    rate = (counts["win"] + counts["tie"] / 2) / scored if scored else None
    lo, hi = two_stage_ci(list(by_task.values()), draws=draws, level=level) if scored >= 2 else (None, None)
    enough = len(by_task) >= MIN_TASKS_FOR_TASK_INTERVAL
    verdict = verdict_vs_baseline(lo, hi) if enough else ("n/a (pilot)" if lo is not None else "n/a")
    return {
        **counts,
        "pairs": scored,
        "win_rate": rate,
        "ci_low": lo,
        "ci_high": hi,
        "interval_unit": "tasks" if enough else ("runs" if lo is not None else None),
        "tasks_won": sum(1 for p in by_task.values() if sum(p) / len(p) > 0.5),
        "tasks_scored": len(by_task),
        "beats_baseline": verdict,
    }


def verdict_vs_baseline(lo, hi) -> str:
    """'yes' when the whole interval is above 50 %, 'no' when below, else 'tie' (PRD §5.7)."""
    if lo is None:
        return "n/a"
    if lo > 0.5:
        return "yes"
    if hi < 0.5:
        return "no"
    return "tie"


def overlaps(a: tuple, b: tuple) -> bool:
    """Two intervals overlap: the repos are reported as tied, never ranked apart."""
    return a[0] is not None and b[0] is not None and a[0] <= b[1] and b[0] <= a[1]


def median(values):
    values = [v for v in values if v is not None]
    return statistics.median(values) if values else None


def p90(values):
    values = sorted(v for v in values if v is not None)
    if not values:
        return None
    k = max(0, math.ceil(0.9 * len(values)) - 1)
    return values[k]


def position_bias(pairs: list[dict]) -> dict:
    """How much the judge's pick depended on the order, over pairs a judge actually decided.

    ``same_slot``: the judge picked the same position in both orders (A then A, or B then B), so
    the position, not the content, decided; the two-order rule turns these into ties.
    ``disagreement``: the two orders gave different verdicts for the repo (same_slot included).
    """

    def decided(p):
        return (
            str(p.get("judged", "True")) == "True"
            and p.get("first") not in (None, "")
            and p.get("second") not in (None, "")
        )

    judged = [p for p in pairs if decided(p)]
    same = sum(1 for p in judged if p["first"] == p["second"] and p["first"] != "tie")
    disagree = sum(1 for p in judged if pair_verdict(p["first"], p["second"]) == "tie" and p["first"] != p["second"])
    disagree += same
    n = len(judged)
    return {
        "judged_pairs": n,
        "same_slot": same,
        "same_slot_rate": same / n if n else None,
        "disagreement": disagree,
        "disagreement_rate": disagree / n if n else None,
    }


def mean_gain(arm_by_task: dict[str, list[float]], base_by_task: dict[str, list[float]]) -> float | None:
    """Mean over shared tasks of (repo's mean score - baseline's mean score) on that task."""
    shared = [t for t, v in arm_by_task.items() if v and base_by_task.get(t)]
    if not shared:
        return None
    return sum(sum(arm_by_task[t]) / len(arm_by_task[t]) - sum(base_by_task[t]) / len(base_by_task[t])
               for t in shared) / len(shared)  # fmt: skip


def gain(
    arm_by_task: dict[str, list[float]], base_by_task: dict[str, list[float]], draws=10_000, level=0.95, seed=0
) -> dict:
    """Rubric gain of a repo over the baseline, in points, with a two-stage bootstrap interval.

    The gain on a task is the repo's mean score minus the baseline's; the headline is the mean
    over tasks, each task counting once. Runs are independent samples, so the repo's and the
    baseline's runs are never paired: each draw resamples tasks with replacement, then, within
    each drawn task, the repo's runs and the baseline's runs separately. The interval therefore
    covers which tasks were written and the run-to-run noise of both arms.

    ``beats_baseline`` needs at least ``MIN_TASKS_FOR_TASK_INTERVAL`` tasks: "yes" when the whole
    interval is above 0, "no" when below, "tie" otherwise; with fewer tasks "n/a (pilot)".
    """
    shared = sorted(t for t, v in arm_by_task.items() if v and base_by_task.get(t))
    point = mean_gain(arm_by_task, base_by_task)
    runs = sum(len(arm_by_task[t]) for t in shared)
    lo = hi = None
    if shared and runs + sum(len(base_by_task[t]) for t in shared) > 2:
        rng = random.Random(seed)
        groups = [(arm_by_task[t], base_by_task[t]) for t in shared]
        k = len(groups)

        def resampled_mean(g):  # Rao-Wu stretch, as in bootstrap_ci: 3 runs must not look like certainty
            n = len(g)
            m = sum(g) / n
            stretch = math.sqrt(n / (n - 1)) if n > 1 else 0.0
            return m + stretch * (sum(g[int(rng.random() * n)] for _ in range(n)) / n - m)

        draws_out = []
        for _ in range(draws):
            total = 0.0
            for _t in range(k):
                a, b = groups[int(rng.random() * k)]
                total += resampled_mean(a) - resampled_mean(b)
            draws_out.append(total / k)
        draws_out.sort()
        tail = (1 - level) / 2
        lo, hi = draws_out[int(draws * tail)], draws_out[min(draws - 1, int(draws * (1 - tail)))]
    enough = len(shared) >= MIN_TASKS_FOR_TASK_INTERVAL
    if lo is None:
        verdict = "n/a"
    elif not enough:
        verdict = "n/a (pilot)"
    else:
        verdict = "yes" if lo > 0 else "no" if hi < 0 else "tie"
    by_task = {t: mean_gain({t: arm_by_task[t]}, {t: base_by_task[t]}) for t in shared}
    return {
        "gain": point,
        "gain_low": lo,
        "gain_high": hi,
        "runs_scored": runs,
        "interval_unit": "tasks" if enough else ("runs" if lo is not None else None),
        "tasks_better": sum(1 for g in by_task.values() if g > 0),
        "tasks_worse": sum(1 for g in by_task.values() if g < 0),
        "tasks_scored": len(shared),
        "beats_baseline": verdict,
    }

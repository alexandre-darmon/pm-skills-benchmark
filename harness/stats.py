"""Win rates and intervals. Pure Python, no model call.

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


def win_rate(verdicts_by_task: dict[str, list[str | None]], draws=10_000, level=0.95) -> dict:
    """Win rate with an interval, from per-task lists of verdicts.

    With at least ``MIN_TASKS_FOR_TASK_INTERVAL`` tasks, runs of a task are averaged first (one
    point per task) and tasks are resampled: the interval says how much the rate depends on
    which tasks were written. With fewer tasks there is nothing to resample across, so the pairs
    themselves are resampled and the interval only covers run-to-run noise (``interval_unit``
    says which). With fewer than two scored pairs there is no interval and no verdict. Pairs
    without a verdict are left out and counted.
    """
    per_task, counts, points_all = {}, {"win": 0, "tie": 0, "loss": 0, "errors": 0}, []
    for task, verdicts in verdicts_by_task.items():
        points = []
        for v in verdicts:
            if v is None:
                counts["errors"] += 1
            else:
                counts[v] += 1
                points.append(VERDICT_POINTS[v])
        if points:
            per_task[task] = sum(points) / len(points)
            points_all += points
    scored = counts["win"] + counts["tie"] + counts["loss"]
    rate = (counts["win"] + counts["tie"] / 2) / scored if scored else None
    if len(per_task) >= MIN_TASKS_FOR_TASK_INTERVAL:
        unit, groups = "tasks", [list(per_task.values())]
    elif len(points_all) >= 2:
        unit, groups = "runs", [points_all]
    else:
        unit, groups = None, None
    lo, hi = bootstrap_ci(groups, draws=draws, level=level) if groups else (None, None)
    if lo is not None:  # the Rao-Wu stretch can step past the bounds of a rate
        lo, hi = max(0.0, lo), min(1.0, hi)
    return {
        **counts,
        "pairs": scored,
        "win_rate": rate,
        "ci_low": lo,
        "ci_high": hi,
        "interval_unit": unit,
        "tasks_won": sum(1 for s in per_task.values() if s > 0.5),
        "tasks_scored": len(per_task),
        "beats_baseline": verdict_vs_baseline(lo, hi),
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

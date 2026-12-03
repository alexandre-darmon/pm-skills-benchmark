"""The control arms' report (controls.yaml, pre-registered in docs/controls-2026-12.md).

Reads the same kept runs and verdicts as the summary, with the same statistics (stats.gain:
per-task mean gains, tasks resampled), and writes results/<edition>/controls/<judge>/:
controls.csv and summary.md. Nothing here changes Table 1: the control arms are left out of it.
"""

from __future__ import annotations

from pathlib import Path

from . import stats
from .data import BASELINE, ROOT, Task, control_ids, load_controls
from .judge import JUDGE_DIR, judge_folder, judge_hash
from .summarize import collect_runs, read_rows, scores_by_task, valid_verdicts
from .tables import write_csv

WINNER = "mohitagw15856-pm-claude-skills"
REPEAT = WINNER + "--repeat"
BASELINE_REPEAT = "baseline-repeat"
OFFTOPIC = "placebo-offtopic"
LISTING = "placebo-pm-listing"

LABELS = {
    BASELINE: "Claude alone",
    BASELINE_REPEAT: "Claude alone, second set",
    WINNER: "mohitagw15856/pm-claude-skills",
    REPEAT: "mohitagw15856/pm-claude-skills, second set",
    OFFTOPIC: "Placebo: off-topic skills",
    LISTING: "Placebo: the same skill list, empty skills",
}

# The pre-registered comparisons, in this order: (arm, reference, question).
COMPARISONS = [
    (BASELINE_REPEAT, BASELINE, "Do two sets of Claude alone differ? (expected: no)"),
    (REPEAT, BASELINE, "Does the win come back on a second set of runs?"),
    (OFFTOPIC, BASELINE, "Does installing any plugin of that size change the score?"),
    (LISTING, BASELINE, "Does the skill list alone, with empty skills, change the score?"),
    (WINNER, OFFTOPIC, "Does the repo beat the off-topic placebo?"),
    (WINNER, LISTING, "Does the repo beat its own skill list with empty skills?"),
]


def _pool(*parts: dict[str, list[float]]) -> dict[str, list[float]]:
    out: dict[str, list[float]] = {}
    for part in parts:
        for task, values in part.items():
            out.setdefault(task, []).extend(values)
    return out


def _fmt(x: float | None) -> str:
    if x is None:
        return "n/a"
    v = 10 * x
    return "0" if abs(v) < 0.05 else (f"{v:+.1f}" if abs(round(v, 1)) < 1 else f"{v:+.0f}")


def report(edition: str, config: dict, tasks: list[Task], *, judge_model: str | None = None, root: Path = ROOT) -> dict:
    judge_model = judge_model or config["judge"]["model"]
    jdir = judge_folder(edition, judge_model, root)
    controls = {c.id for c in load_controls(root / "controls.yaml")} if (root / "controls.yaml").is_file() else set()
    wanted = controls | {BASELINE, WINNER}
    runs = [r for r in collect_runs(edition, config, root, tasks) if r["arm"] in wanted]
    jh = judge_hash(judge_model, config["judge"], JUDGE_DIR) if (JUDGE_DIR / "system.md").is_file() else None
    rubric, counts = valid_verdicts(read_rows(jdir, "rubric.csv"), runs, tasks, jh)
    scores = {arm: scores_by_task(rubric, arm) for arm in wanted}
    expected = {t.id for t in tasks}
    rows = []
    for arm, ref, question in COMPARISONS:
        a, b = scores.get(arm) or {}, scores.get(ref) or {}
        complete = expected <= set(a) and expected <= set(b)
        g = stats.gain(a, b) if a and b else {}
        fired = sum(int(r.get("invoked") or 0) for r in runs if r["arm"] == arm)
        rows.append({
            "arm": arm, "reference": ref, "question": question,
            "runs": sum(1 for r in runs if r["arm"] == arm),
            "runs_scored": g.get("runs_scored"), "tasks_scored": g.get("tasks_scored"), "complete": complete,
            "gain": g.get("gain"), "gain_low": g.get("gain_low"), "gain_high": g.get("gain_high"),
            "verdict": g.get("beats_baseline"), "runs_fired": fired,
        })  # fmt: skip
    # Sensitivity, also pre-registered: both sets of the repo against both sets of Claude alone.
    pooled_a = _pool(scores.get(WINNER) or {}, scores.get(REPEAT) or {})
    pooled_b = _pool(scores.get(BASELINE) or {}, scores.get(BASELINE_REPEAT) or {})
    pooled = stats.gain(pooled_a, pooled_b) if pooled_a and pooled_b else {}
    rows.append({
        "arm": f"{WINNER} (both sets)", "reference": "Claude alone (both sets)",
        "question": "With 6 runs a side, does the repo beat Claude alone?",
        "runs": sum(len(v) for v in pooled_a.values()), "runs_scored": pooled.get("runs_scored"),
        "tasks_scored": pooled.get("tasks_scored"),
        "complete": expected <= set(pooled_a) and expected <= set(pooled_b),
        "gain": pooled.get("gain"), "gain_low": pooled.get("gain_low"), "gain_high": pooled.get("gain_high"),
        "verdict": pooled.get("beats_baseline"), "runs_fired": None,
    })  # fmt: skip
    out = root / "results" / edition / "controls" / jdir.name
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "controls.csv", rows)
    (out / "summary.md").write_text(markdown(rows, judge_model, counts), encoding="utf-8")
    return {"folder": str(out), "rows": rows}


def markdown(rows: list[dict], judge_model: str, counts: dict) -> str:
    lines = [
        f"# Control arms, edition 2026-12 (judge: {judge_model})",
        "",
        "Pre-registered in [`docs/controls-2026-12.md`](../../../../docs/controls-2026-12.md) before any of these runs."
        " Same tasks, executor, judge and statistics as Table 1 (per-task mean gains, 95% intervals over tasks)."
        " Points are PM Index points (0 to 100). These arms are never ranked with the repos.",
        "",
        "| Question | Arm | Compared with | Runs | Gain [95%] | Verdict | Runs where a skill fired |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        ci = f" [{_fmt(r['gain_low'])}, {_fmt(r['gain_high'])}]" if r["gain_low"] is not None else ""
        verdict = {"yes": "above", "no": "below", "tie": "tie"}.get(r["verdict"], r["verdict"] or "n/a")
        if not r["complete"]:
            verdict += " (incomplete)"
        fired = "" if r["runs_fired"] is None else str(r["runs_fired"])
        lines.append(
            f"| {r['question']} | {LABELS.get(r['arm'], r['arm'])} | {LABELS.get(r['reference'], r['reference'])}"
            f" | {r['runs']} | {_fmt(r['gain'])}{ci} | {verdict} | {fired} |"
        )
    if counts.get("stale") or counts.get("unscored"):
        lines += ["", f"⚠ Stale verdicts left out: {counts.get('stale', 0)}; unscored runs: {counts.get('unscored')}."]
    lines += ["", "How to read it: see the decision rules in the pre-registration. Nothing here changes Table 1."]
    return "\n".join(lines) + "\n"


__all__ = ["control_ids", "report"]

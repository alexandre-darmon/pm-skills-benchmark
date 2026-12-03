"""The control arms' report (controls.yaml, pre-registered in docs/controls-2026-12.md).

Reads the same kept runs and verdicts as the summary, with the same statistics (stats.gain:
per-task mean gains, tasks resampled), and writes results/<edition>/controls/<judge>/:
controls.csv and summary.md. Nothing here changes Table 1: the control arms are left out of it.
"""

from __future__ import annotations

from pathlib import Path

from . import artifacts, stats
from .data import BASELINE, ROOT, Task, control_ids, load_controls, outputs_root
from .judge import JUDGE_DIR, judge_folder, judge_hash, kept
from .summarize import collect_runs, read_rows, scores_by_task, valid_verdicts
from .tables import write_csv

WINNER = "mohitagw15856-pm-claude-skills"
REPEAT = WINNER + "--repeat"
BASELINE_REPEAT = "baseline-repeat"
OFFTOPIC = "placebo-offtopic"
LISTING = "placebo-pm-listing"

BASE_TOOLS = "baseline--tools"
TOOL_REPOS = ["alirezarezvani-claude-skills", WINNER, "phuryn-pm-skills"]

LABELS = {
    BASE_TOOLS: "Claude alone, tools enabled",
    **{f"{r}--tools": f"{r}, tools enabled" for r in TOOL_REPOS},
    **{r: r for r in TOOL_REPOS},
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


def tools_change(repo_off: dict, base_off: dict, repo_on: dict, base_on: dict, level: float = 0.95) -> dict:
    """How enabling tools changes a repo's gain over Claude alone: per task, (repo on - Claude alone
    on) - (repo off - Claude alone off), each a difference of run means; then the mean over tasks
    with the same task-resampling interval as every gain (stats.task_interval)."""
    mean = lambda v: sum(v) / len(v)  # noqa: E731
    tasks = sorted(t for t in repo_off if base_off.get(t) and repo_on.get(t) and base_on.get(t) and repo_off[t])
    values = [(mean(repo_on[t]) - mean(base_on[t])) - (mean(repo_off[t]) - mean(base_off[t])) for t in tasks]
    if not values:
        return {"tasks": 0, "change": None, "low": None, "high": None, "verdict": None}
    low, high = stats.task_interval(values, level=level)
    verdict = None if low is None else ("yes" if low > 0 else "no" if high < 0 else "tie")
    return {"tasks": len(tasks), "change": sum(values) / len(values), "low": low, "high": high, "verdict": verdict}


def tool_usage(edition: str, config: dict, tasks: list[Task], root: Path = ROOT) -> dict[str, dict]:
    """Per tools-enabled arm: runs that used Bash, Bash calls that failed (and failed on the
    sandbox), runs that left a judged document, and runs that wrote outside their working folder."""
    runs = kept(edition, root, {t.id: t for t in tasks}, config["executor"].get("model"), config["executor"])
    out = {}
    for arm, by_task in runs.items():
        if not arm.endswith("--tools"):
            continue
        rows = [(task, n, m) for task, items in by_task.items() for n, m, _a in items]
        left = masked = 0
        terms = artifacts.tells(root)
        for task, n, _m in rows:
            held = (root / outputs_root(True) / edition / arm / task).is_dir()
            files = artifacts.judged_files(root / outputs_root(held) / edition / arm / task / f"{n}.files")
            left += bool(files)
            masked += sum(artifacts.mask(f.read_text(encoding="utf-8", errors="replace"), terms)[1] for f in files)
        out[arm] = {
            "runs_bash": sum(1 for *_x, m in rows if (m.get("tool_calls") or {}).get("Bash")),
            "bash_errors": sum(m.get("bash_errors") or 0 for *_x, m in rows),
            "sandbox_errors": sum(m.get("sandbox_errors") or 0 for *_x, m in rows),
            "runs_with_documents": left,
            "repo_names_masked": masked,
            "runs_wrote_outside": sum(
                1 for *_x, m in rows
                if any(m.get("cwd") and not str(f).startswith(str(m["cwd"]).rstrip("/") + "/")
                       for f in m.get("files_written") or [])
            ),
        }  # fmt: skip
    return out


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


def report(
    edition: str, config: dict, tasks: list[Task], *, judge_model: str | None = None, root: Path = ROOT,
    reply_only: bool = False,
) -> dict:  # fmt: skip
    judge_model = judge_model or config["judge"]["model"]
    jdir = judge_folder(edition, judge_model, root)
    controls = {c.id for c in load_controls(root / "controls.yaml")} if (root / "controls.yaml").is_file() else set()
    wanted = controls | {BASELINE, WINNER, *TOOL_REPOS}
    runs = [r for r in collect_runs(edition, config, root, tasks) if r["arm"] in wanted]
    jh = judge_hash(judge_model, config["judge"], JUDGE_DIR) if (JUDGE_DIR / "system.md").is_file() else None
    rubric, counts = valid_verdicts(read_rows(jdir, "rubric.csv"), runs, tasks, jh)
    if reply_only:
        # Secondary scoring: the tools arms judged on their reply alone (`judge --reply-only --arms
        # <tools arms>`, into <judge>--reply/); every other arm has no files, so its verdicts are
        # the main pass's.
        jdir = judge_folder(edition, judge_model, root, reply_only=True)
        replies = [
            r for r in collect_runs(edition, config, root, tasks, with_files=False) if r["arm"].endswith("--tools")
        ]
        tools_rubric, tools_counts = valid_verdicts(read_rows(jdir, "rubric.csv"), replies, tasks, jh)
        rubric = [r for r in rubric if not r["arm"].endswith("--tools")] + tools_rubric
        runs = [r for r in runs if not r["arm"].endswith("--tools")] + replies
        counts = {"stale": counts["stale"] + tools_counts["stale"],
                  "unscored": {**counts["unscored"], **tools_counts["unscored"]}}  # fmt: skip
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
        "complete": all(expected <= set(scores.get(x) or {}) for x in (WINNER, REPEAT, BASELINE, BASELINE_REPEAT)),
        "gain": pooled.get("gain"), "gain_low": pooled.get("gain_low"), "gain_high": pooled.get("gain_high"),
        "verdict": pooled.get("beats_baseline"), "runs_fired": None,
    })  # fmt: skip
    # Tools enabled (docs/tools-2026-12.md): the same comparisons with Bash, Write and Edit.
    usage = tool_usage(edition, config, tasks, root)
    tool_rows = [(BASE_TOOLS, BASELINE, "U1. Do tools change Claude alone's score?"),
                 (BASE_TOOLS, BASELINE_REPEAT, "U1b. Same, against Claude alone's second set (run alongside)")] + [
        (f"{r}--tools", BASE_TOOLS, f"U{2 + i}. With tools on both sides, does the repo beat Claude alone?")
        for i, r in enumerate(TOOL_REPOS)
    ]  # fmt: skip
    for arm, ref, question in tool_rows:
        a, b = scores.get(arm) or {}, scores.get(ref) or {}
        g = stats.gain(a, b) if a and b else {}
        rows.append({
            "arm": arm, "reference": ref, "question": question,
            "runs": sum(1 for r in runs if r["arm"] == arm), "runs_scored": g.get("runs_scored"),
            "tasks_scored": g.get("tasks_scored"), "complete": expected <= set(a) and expected <= set(b),
            "gain": g.get("gain"), "gain_low": g.get("gain_low"), "gain_high": g.get("gain_high"),
            "verdict": g.get("beats_baseline"),
            "runs_fired": sum(int(r.get("invoked") or 0) for r in runs if r["arm"] == arm),
            **usage.get(arm, {}),
        })  # fmt: skip
    # Primary (U5 to U7): how enabling tools changes each repo's gain. The winning repo's "tools
    # off" term is its independent second set against Claude alone's second set (the Table 1 runs
    # selected it as the winner); its Table 1 runs give a sensitivity row.
    off = {r: (r, BASELINE) for r in TOOL_REPOS} | {WINNER: (REPEAT, BASELINE_REPEAT)}
    primary = []
    for i, r in enumerate(TOOL_REPOS):
        repo_off, base_off = off[r]
        primary.append((f"U{5 + i}", r, repo_off, base_off))
    primary.append(("U6s", WINNER, WINNER, BASELINE))  # sensitivity: the Table 1 runs
    for code, r, repo_off, base_off in primary:
        four = [scores.get(x) or {} for x in (repo_off, base_off, f"{r}--tools", BASE_TOOLS)]
        d = tools_change(*four)
        joint = tools_change(*four, level=1 - 0.05 / 3)
        label = "sensitivity, Table 1 runs as the tools-off term" if code.endswith("s") else "primary"
        rows.append({
            "arm": f"{r} (tools on vs off)", "reference": f"tools off: {repo_off} vs {base_off}",
            "question": f"{code}. Does enabling tools change the repo's gain over Claude alone? ({label})",
            "runs": None, "runs_scored": None, "tasks_scored": d["tasks"], "complete": d["tasks"] == len(expected),
            "gain": d["change"], "gain_low": d["low"], "gain_high": d["high"], "verdict": d["verdict"],
            "joint_low": joint["low"], "joint_high": joint["high"], "joint_verdict": joint["verdict"],
            "runs_fired": None,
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
        if r.get("runs_bash") is not None:
            fired += (f" (Bash in {r['runs_bash']} runs, {r['bash_errors']} failed Bash calls of which"
                      f" {r['sandbox_errors']} on the sandbox; documents judged in {r['runs_with_documents']} runs;"
                      f" {r['runs_wrote_outside']} runs wrote outside their folder;"
                      f" {r['repo_names_masked']} repo names masked in the files)")  # fmt: skip
        if r.get("joint_low") is not None:
            ci += f", joint 98.3% [{_fmt(r['joint_low'])}, {_fmt(r['joint_high'])}]"
        lines.append(
            f"| {r['question']} | {LABELS.get(r['arm'], r['arm'])} | {LABELS.get(r['reference'], r['reference'])}"
            f" | {'' if r['runs'] is None else r['runs']} | {_fmt(r['gain'])}{ci} | {verdict} | {fired} |"
        )
    if counts.get("stale") or counts.get("unscored"):
        lines += ["", f"⚠ Stale verdicts left out: {counts.get('stale', 0)}; unscored runs: {counts.get('unscored')}."]
    lines += ["", "How to read it: see the decision rules in the pre-registration. Nothing here changes Table 1."]
    return "\n".join(lines) + "\n"


__all__ = ["control_ids", "report"]

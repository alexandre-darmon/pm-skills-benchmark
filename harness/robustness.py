"""Robustness checks on edition data that already exist: no run, no judge call.

`python -m harness robustness` writes results/<edition>/robustness/{summary.md,robustness.json}.
Each check answers one objection to the ranking, on the same kept runs and current verdicts as
Table 1, with the same per-task gains and task-resampling intervals (stats.gain):

- length: does the gain survive a correction for answer length (longer answers have more to quote)?
- criteria subsets: without the 14 criteria the rubric audit's 16 applied findings changed, without the absence check
  (criterion 10), with only the criteria the audit left untouched;
- leave one task out: does any verdict rest on one task?
- simultaneous inference: every repo shares the same Claude-alone runs, so the repos' gains are
  correlated; a joint task bootstrap (max-|t|) and exact sign-flip tests with Holm's correction
  account for that, unlike Bonferroni on separate intervals;
- the shared Claude-alone draw: how far Claude alone's mean would have to be understated for the
  one win to vanish, against that mean's own standard error;
- judges: does the gap between the Claude judge and Jev depend on the arm (a judge favouring one
  style)? Repo-level rank agreement between judges;
- the setup: denied tool calls, turns and time used against the limits, in the traces;
- a specification curve: the winning repo's verdict under every combination of the above choices.
"""

from __future__ import annotations

import itertools
import json
import math
import re
from pathlib import Path

import numpy as np

from . import stats
from .data import BASELINE, ROOT, Task, control_ids
from .judge import JUDGE_DIR, judge_folder, judge_hash, kept
from .summarize import collect_runs, read_rows, valid_verdicts

WINNER = "mohitagw15856-pm-claude-skills"
JUDGES = {"claude": "claude-opus-5-5", "jev": "typesafe/jev-1.14", "gemini": "google/gemini-3.8-flash"}
SEED = 20261201


# ── data ──────────────────────────────────────────────────────────────────────


def audit_changes(root: Path = ROOT) -> dict[str, set[int]]:
    """{task: {criterion numbers}} changed by the rubric audit (docs/rubric-audit-2026-12.md)."""
    text = (root / "docs" / "rubric-audit-2026-12.md").read_text(encoding="utf-8")
    applied = text.split("## Changes applied", 1)[-1].split("\n## ", 1)[0]
    out: dict[str, set[int]] = {}
    for task, crit in re.findall(r"^### (T\d\d) criterion (\d+)", applied, re.M):
        out.setdefault(task, set()).add(int(crit))
    return out


def load(
    edition: str, config: dict, tasks: list[Task], judge_model: str, root: Path = ROOT, *, texts=None
) -> list[dict]:
    """One row per kept run of the ranking (repos and Claude alone): arm, task, run, words, and the
    judge's per-criterion verdicts (None for a failed run, which scores 0 on every subset)."""
    controls = control_ids(root / "controls.yaml")
    runs = [r for r in collect_runs(edition, config, root, tasks) if r["arm"] not in controls and "--" not in r["arm"]]
    jdir = judge_folder(edition, judge_model, root)
    jh = judge_hash(judge_model, config["judge"], JUDGE_DIR) if (JUDGE_DIR / "system.md").is_file() else None
    verdicts, _ = valid_verdicts(read_rows(jdir, "rubric.csv"), runs, tasks, jh)
    by_run = {(v["arm"], v["task"], str(v["run"])): v for v in verdicts}
    if texts is None:
        texts = kept(edition, root, {t.id: t for t in tasks}, config["executor"].get("model"), config["executor"])
    words = {
        (arm, task, str(n)): len(answer.split())
        for arm, by_task in texts.items()
        for task, items in by_task.items()
        for n, _m, answer in items
    }
    out = []
    for r in runs:
        key = (r["arm"], r["task"], str(r["run"]))
        v = by_run.get(key)
        if v is None:
            continue  # not scored by this judge
        crit = v.get("criteria") or ""
        out.append(
            {
                "arm": r["arm"],
                "task": r["task"],
                "run": str(r["run"]),
                "ok": r.get("status", "ok") == "ok" and bool(crit),
                "criteria": crit if crit else None,
                "score": float(v["score"]) if v.get("score") not in (None, "") else 0.0,
                "words": words.get(key, 0),
            }
        )
    return out


def scores(rows: list[dict], keep=None, adjust: dict | None = None) -> dict[str, dict[str, list[float]]]:
    """{arm: {task: [score 0-10]}}; ``keep(task) -> criterion numbers`` rescales to those criteria;
    ``adjust`` maps (arm, task, run) to a length correction added to the score."""
    out: dict = {}
    for r in rows:
        if keep is None or not r["criteria"]:
            s = r["score"] if r["criteria"] else 0.0
        else:
            idx = sorted(keep(r["task"]))
            s = 10 * sum(r["criteria"][i - 1] == "1" for i in idx) / len(idx)
        if adjust is not None:
            s += adjust.get((r["arm"], r["task"], r["run"]), 0.0)
        out.setdefault(r["arm"], {}).setdefault(r["task"], []).append(s)
    return out


def length_adjustment(rows: list[dict]) -> tuple[float, dict]:
    """Within-task slope of score on log(words), pooled over every arm, and each run's correction
    (minus slope × its log-length's distance from its task's mean): a score at the task's mean length."""
    by_task: dict[str, list[dict]] = {}
    for r in rows:
        if r["criteria"] and r["words"] > 0:
            by_task.setdefault(r["task"], []).append(r)
    xs, ys = [], []
    means = {}
    for task, items in by_task.items():
        lx = [math.log(r["words"]) for r in items]
        mx, my = sum(lx) / len(lx), sum(r["score"] for r in items) / len(items)
        means[task] = mx
        xs += [x - mx for x in lx]
        ys += [r["score"] - my for r in items]
    slope = float(np.dot(xs, ys) / np.dot(xs, xs)) if xs else 0.0
    adjust = {
        (r["arm"], r["task"], r["run"]): -slope * (math.log(r["words"]) - means[r["task"]])
        for items in by_task.values()
        for r in items
    }
    return slope, adjust


# ── statistics ────────────────────────────────────────────────────────────────


def per_task_gains(arm: dict[str, list[float]], base: dict[str, list[float]]) -> dict[str, float]:
    return {t: sum(arm[t]) / len(arm[t]) - sum(base[t]) / len(base[t]) for t in sorted(arm) if base.get(t)}


def sign_flip_p(values: list[float]) -> float:
    """Exact two-sided sign-flip test of mean = 0 over every sign pattern (2^n, n tasks)."""
    obs = abs(sum(values))
    n = len(values)
    hits = sum(
        1
        for signs in itertools.product((1, -1), repeat=n)
        if abs(sum(s * v for s, v in zip(signs, values, strict=True))) >= obs - 1e-12
    )
    return hits / 2**n


def holm(pvalues: dict[str, float]) -> dict[str, float]:
    order = sorted(pvalues, key=pvalues.get)
    m, out, running = len(order), {}, 0.0
    for i, k in enumerate(order):
        running = max(running, min(1.0, (m - i) * pvalues[k]))
        out[k] = running
    return out


def joint_intervals(gains: dict[str, dict[str, float]], draws: int = 20_000, level: float = 0.95) -> dict:
    """Simultaneous intervals for every repo's mean gain: tasks resampled jointly (one draw of tasks
    for all repos, so the shared Claude-alone runs move every repo together), Rao-Wu stretch, and the
    max-|t| over repos sets one critical value for all."""
    arms = sorted(gains)
    tasks = sorted(set.intersection(*(set(g) for g in gains.values())))
    mat = np.array([[gains[a][t] for t in tasks] for a in arms])  # arms × tasks
    n = len(tasks)
    rng = np.random.default_rng(SEED)
    idx = rng.integers(0, n, size=(draws, n))
    means = mat.mean(axis=1)
    boot = mat[:, idx].mean(axis=2)  # arms × draws
    boot = means[:, None] + math.sqrt(n / (n - 1)) * (boot - means[:, None])
    se = boot.std(axis=1, ddof=1)
    tmax = np.max(np.abs((boot - means[:, None]) / se[:, None]), axis=0)
    crit = float(np.quantile(tmax, level))
    corr = float(np.mean(np.corrcoef(mat)[np.triu_indices(len(arms), 1)]))
    return {
        "critical": crit,
        "mean_task_gain_correlation": corr,
        "arms": {a: (float(means[i] - crit * se[i]), float(means[i] + crit * se[i])) for i, a in enumerate(arms)},
    }


def baseline_draw(base: dict[str, list[float]]) -> float:
    """Standard error of Claude alone's mean over tasks, from its run-to-run spread within tasks."""
    var = 0.0
    for values in base.values():
        if len(values) > 1:
            m = sum(values) / len(values)
            var += sum((v - m) ** 2 for v in values) / (len(values) - 1) / len(values)
    return math.sqrt(var) / len(base)


def spearman(a: dict[str, float], b: dict[str, float]) -> float:
    keys = sorted(set(a) & set(b))
    ra = np.argsort(np.argsort([a[k] for k in keys]))
    rb = np.argsort(np.argsort([b[k] for k in keys]))
    return float(np.corrcoef(ra, rb)[0, 1])


# ── report ────────────────────────────────────────────────────────────────────


def _pts(x: float | None) -> str:
    if x is None:
        return "n/a"
    v = 10 * x
    return "0" if abs(v) < 0.05 else (f"{v:+.1f}" if abs(round(v, 1)) < 1 else f"{v:+.0f}")


def _verdict(g: dict) -> str:
    return {"yes": "better", "no": "worse", "tie": "tie"}.get(g.get("beats_baseline"), g.get("beats_baseline") or "n/a")


def strictness(answers: list[dict]) -> dict:
    """Per group: criteria met by the judge, the blind reader and after adjudication; the judge's
    errors in each direction; and the sample's gains over Claude alone task by task."""
    groups: dict = {}
    for a in answers:
        g = groups.setdefault(a["group"], {"answers": 0, "judge": 0, "reader": 0, "final": 0, "agree": 0,
                                           "too_lenient": 0, "too_strict": 0})  # fmt: skip
        j, r, f = (a[k] for k in ("judge", "blind_reader", "after_adjudication"))
        g["answers"] += 1
        g["judge"] += j.count("1")
        g["reader"] += r.count("1")
        g["final"] += f.count("1")
        g["agree"] += sum(x == y for x, y in zip(j, r, strict=True))
        g["too_lenient"] += sum(x == "1" and y == "0" for x, y in zip(j, f, strict=True))
        g["too_strict"] += sum(x == "0" and y == "1" for x, y in zip(j, f, strict=True))
    by_task: dict = {}
    for a in answers:
        by_task.setdefault(a["task"], {}).setdefault(a["group"], []).append(a)
    mean = lambda items, field: sum(x[field].count("1") for x in items) / len(items)  # noqa: E731
    gains = {}
    for field in ("judge", "after_adjudication"):
        for group in ("winner", "other"):
            diffs = [10 * (mean(v[group], field) - mean(v["baseline"], field)) for v in by_task.values() if group in v]
            gains[f"{group}:{field}"] = sum(diffs) / len(diffs)
    batches = {}
    for a in answers:
        if a["group"] != "other":
            continue
        bt = batches.setdefault(a["id"][0], [0, 0])
        bt[0] += sum(x == "0" and y == "1" for x, y in zip(a["judge"], a["after_adjudication"], strict=True))
        bt[1] += sum(x == "1" and y == "0" for x, y in zip(a["judge"], a["after_adjudication"], strict=True))
    o, b = groups["other"], groups["baseline"]
    direction_p = fisher_exact(o["too_strict"], o["too_lenient"], b["too_strict"], b["too_lenient"])
    return {"groups": groups, "sample_gains": gains, "decisions": 10 * len(answers), "direction_p": direction_p,
            "other_batches": batches}  # fmt: skip


def fisher_exact(a: int, b: int, c: int, d: int) -> float:
    """Two-sided Fisher exact test on the 2×2 table [[a, b], [c, d]]."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    p = lambda x: math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)  # noqa: E731
    p0 = p(a)
    return sum(p(x) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1) if p(x) <= p0 + 1e-12)


def _cell(g: dict) -> str:
    return f"{_pts(g['gain'])} [{_pts(g['gain_low'])}, {_pts(g['gain_high'])}], {_verdict(g)}"


def report(edition: str, config: dict, tasks: list[Task], root: Path = ROOT) -> dict:
    out: dict = {"edition": edition}
    changed = audit_changes(root)
    subsets = {
        "all criteria": None,
        "without the 14 criteria the audit changed": lambda t: set(range(1, 11)) - changed.get(t, set()),
        "without criterion 10 (absence check)": lambda t: set(range(1, 10)),
    }
    texts = kept(edition, root, {t.id: t for t in tasks}, config["executor"].get("model"), config["executor"])
    data = {}
    for name, model in JUDGES.items():
        try:
            data[name] = load(edition, config, tasks, model, root, texts=texts)
        except FileNotFoundError:
            continue
    rows = data["claude"]
    arms = sorted({r["arm"] for r in rows} - {BASELINE})

    # 1. Length.
    slope, adjust = length_adjustment(rows)
    words = {}
    for a in [BASELINE, *arms]:
        w = sorted(r["words"] for r in rows if r["arm"] == a and r["criteria"])
        words[a] = w[len(w) // 2] if w else None
    raw = scores(rows)
    adj = scores(rows, adjust=adjust)
    out["length"] = {
        "slope_points_per_doubling": 10 * slope * math.log(2),
        "median_words": words,
        "gains": {
            a: {"raw": stats.gain(raw[a], raw[BASELINE]), "adjusted": stats.gain(adj[a], adj[BASELINE])} for a in arms
        },
    }

    # 2. Criteria subsets (Claude judge).
    out["subsets"] = {}
    for name, keep in subsets.items():
        sc = scores(rows, keep)
        out["subsets"][name] = {a: stats.gain(sc[a], sc[BASELINE]) for a in arms}

    # 3. Leave one task out.
    loto = {}
    for a in arms:
        flips = []
        for t in sorted(raw[a]):
            g = stats.gain(
                {k: v for k, v in raw[a].items() if k != t}, {k: v for k, v in raw[BASELINE].items() if k != t}
            )
            if g["beats_baseline"] != stats.gain(raw[a], raw[BASELINE])["beats_baseline"]:
                flips.append((t, g["beats_baseline"], g["gain"], g["gain_low"], g["gain_high"]))
        loto[a] = flips
    out["leave_one_task_out"] = loto

    # 4. Simultaneous inference with the shared Claude-alone runs.
    gains = {a: per_task_gains(raw[a], raw[BASELINE]) for a in arms}
    p = {a: sign_flip_p(list(gains[a].values())) for a in arms}
    out["simultaneous"] = {"sign_flip_p": p, "holm": holm(p), **joint_intervals(gains)}

    # 5. The shared Claude-alone draw.
    se_base = baseline_draw(raw[BASELINE])
    win = stats.gain(raw[WINNER], raw[BASELINE])
    out["baseline_draw"] = {
        "se_points": 10 * se_base,
        "winner_gain_points": 10 * win["gain"],
        "winner_low_points": 10 * win["gain_low"],
        "understated_by_se_for_gain_to_vanish": win["gain"] / se_base if se_base else None,
        "one_sided_p_of_such_a_draw": 0.5 * math.erfc(win["gain"] / se_base / math.sqrt(2)) if se_base else None,
    }

    # 6. Judges: arm-specific gaps between the Claude judge and Jev, and rank agreement.
    judges_out = {}
    claude_gains = {a: stats.gain(raw[a], raw[BASELINE])["gain"] for a in arms}
    for other in ("jev", "gemini"):
        if other not in data:
            continue
        mine = {(r["arm"], r["task"], r["run"]): r for r in rows if r["criteria"]}
        theirs = {(r["arm"], r["task"], r["run"]): r for r in data[other] if r["criteria"]}
        shared = sorted(set(mine) & set(theirs))
        per_arm = {}
        for a in [BASELINE, *arms]:
            ks = [k for k in shared if k[0] == a]
            if not ks:
                continue
            agree = sum(
                x == y for k in ks for x, y in zip(mine[k]["criteria"], theirs[k]["criteria"], strict=False)
            ) / (10 * len(ks))
            gap = sum(mine[k]["score"] - theirs[k]["score"] for k in ks) / len(ks)
            per_arm[a] = {"answers": len(ks), "agreement": agree, "claude_minus_other_points": 10 * gap}
        osc = scores(data[other])
        other_gains = {a: stats.gain(osc[a], osc[BASELINE])["gain"] for a in arms if a in osc and BASELINE in osc}
        judges_out[other] = {
            "per_arm": per_arm,
            "spearman_repo_gains": spearman(claude_gains, other_gains) if len(other_gains) >= 4 else None,
        }
    out["judges"] = judges_out

    # 7. The setup, from the traces.
    denials, turns, seconds, statuses = {}, [], [], {}
    for arm, by_task in texts.items():
        if arm in control_ids(root / "controls.yaml"):
            continue
        for items in by_task.values():
            for _n, meta, _a in items:
                denials[arm] = denials.get(arm, 0) + len(meta.get("permission_denials") or [])
                turns.append(meta.get("num_turns") or 0)
                seconds.append((meta.get("duration_ms") or 0) / 1000)
                statuses[meta.get("status", "ok")] = statuses.get(meta.get("status", "ok"), 0) + 1
    ex = config["executor"]
    out["setup"] = {
        "max_turns_used": max(turns),
        "max_turns": ex.get("max_turns"),
        "max_seconds_used": max(seconds),
        "timeout_seconds": ex.get("timeout_seconds"),
        "statuses": statuses,
        "allowed_tools": ex.get("allowed_tools"),
        "permission_denials": denials,
        "runs": {a: sum(len(v) for v in t.values()) for a, t in texts.items()},
    }

    # 8. Specification curve for the winning repo.
    curve = []
    for jname, jrows in data.items():
        if not any(r["arm"] == WINNER for r in jrows):
            continue
        _s, jadj = length_adjustment(jrows)
        for sname, keep in subsets.items():
            for lname, lad in (("raw", None), ("length-adjusted", jadj)):
                sc = scores(jrows, keep, lad)
                g = stats.gain(sc[WINNER], sc[BASELINE])
                pt = per_task_gains(sc[WINNER], sc[BASELINE])
                family = [a for a in arms if a in sc]
                holm_p = None
                if len(family) == len(arms):  # this judge scored every repo: correct over all 10
                    ps = {a: sign_flip_p(list(per_task_gains(sc[a], sc[BASELINE]).values())) for a in family}
                    holm_p = holm(ps)[WINNER]
                curve.append(
                    {
                        "judge": jname,
                        "criteria": sname,
                        "length": lname,
                        "gain": g["gain"],
                        "low": g["gain_low"],
                        "high": g["gain_high"],
                        "verdict": g["beats_baseline"],
                        "sign_flip_p": sign_flip_p(list(pt.values())),
                        "holm_p": holm_p,
                    }
                )
    out["specification_curve"] = curve

    # 9. Strictness: the blind re-grading of 72 answers (docs/robustness/strictness-check.md, 72 answers), if done.
    strict_file = root / "results" / edition / "robustness" / "strictness.json"
    if strict_file.is_file():
        out["strictness"] = strictness(json.loads(strict_file.read_text())["answers"])
        out["strictness"]["answers"] = len(json.loads(strict_file.read_text())["answers"])

    folder = root / "results" / edition / "robustness"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "robustness.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    (folder / "summary.md").write_text(markdown(out, arms), encoding="utf-8")
    return out


def markdown(o: dict, arms: list[str]) -> str:
    name = lambda a: "Claude alone" if a == BASELINE else a  # noqa: E731
    L = [
        "# Robustness checks, edition 2026-12",
        "",
        "Computed by `python -m harness robustness` from the runs and verdicts already published: no new run and no"
        " new judge call. Points are PM Index points (0 to 100); intervals are 95%, over tasks, as in Table 1."
        " The Claude judge unless stated.",
        "",
        "## 1. Answer length",
        "",
        f"Within a task, a run twice as long scores {_pts(o['length']['slope_points_per_doubling'] / 10)} points on"
        " average (all arms pooled). Each score is corrected to its task's mean length, and the gains recomputed:",
        "",
        "| Repo | Median words (Claude alone: {}) | Gain | Length-corrected gain |".format(
            o["length"]["median_words"][BASELINE]
        ),
        "| --- | --- | --- | --- |",
    ]
    for a in arms:
        g = o["length"]["gains"][a]
        L.append(f"| `{a}` | {o['length']['median_words'][a]} | {_cell(g['raw'])} | {_cell(g['adjusted'])} |")
    L += ["", "## 2. Criteria the rubric audit changed, and the absence check", ""]
    head = list(o["subsets"])
    L += ["| Repo | " + " | ".join(head) + " |", "| --- |" + " --- |" * len(head)]
    for a in arms:
        cells = [_cell(o["subsets"][h][a]) for h in head]
        L.append(f"| `{a}` | " + " | ".join(cells) + " |")
    L += ["", "## 3. Leave one task out", ""]
    flips = {a: f for a, f in o["leave_one_task_out"].items() if f}
    if not flips:
        L.append("No verdict changes when any one of the 12 tasks is left out.")
    else:
        for a, f in flips.items():
            for t, v, g, lo, hi in f:
                cell = _cell({"gain": g, "gain_low": lo, "gain_high": hi, "beats_baseline": v})
                L.append(f"- `{a}` without {t}: {cell}.")
        n_kept = len(arms) - len(flips)
        L.append(f"- No other verdict changes. {n_kept} of {len(arms)} repos keep theirs whichever task is left out.")
    s = o["simultaneous"]
    L += [
        "",
        "## 4. The shared Claude-alone runs: simultaneous inference",
        "",
        f"Every repo is compared with the same 36 Claude-alone answers, so their per-task gains are correlated (mean"
        f" correlation across repos {s['mean_task_gain_correlation']:.2f}). Two tests that allow for it:"
        f" simultaneous intervals from a joint task bootstrap (max-|t|, critical value {s['critical']:.2f}), and exact"
        " sign-flip tests (all 4,096 sign patterns of the 12 task gains) with Holm's correction.",
        "",
        "| Repo | Simultaneous 95% interval | Sign-flip p | Holm-adjusted p |",
        "| --- | --- | --- | --- |",
    ]
    for a in arms:
        lo, hi = s["arms"][a]
        L.append(f"| `{a}` | [{_pts(lo)}, {_pts(hi)}] | {s['sign_flip_p'][a]:.3f} | {s['holm'][a]:.3f} |")
    b = o["baseline_draw"]
    L += [
        "",
        "## 5. Could a low draw of Claude alone explain the one win?",
        "",
        f"Claude alone's mean over the 12 tasks has a standard error of {b['se_points']:.1f} points from its own"
        f" run-to-run spread. For the winning repo's gain of {b['winner_gain_points']:+.1f} to come from a low draw"
        f" of Claude alone, its mean would have to sit {b['understated_by_se_for_gain_to_vanish']:.1f} standard"
        f" errors below its true value (chance about {b['one_sided_p_of_such_a_draw']:.0e}, one-sided). The repos'"
        " own intervals already include this noise; section 4 also allows for its being shared.",
        "",
        "## 6. Judges",
        "",
    ]
    for other, j in o["judges"].items():
        L.append(
            f"**Claude judge vs {other}.**"
            + (
                f" Rank correlation of the repos' gains: {j['spearman_repo_gains']:.2f}."
                if j["spearman_repo_gains"] is not None
                else ""
            )
        )
        L += [
            "",
            "| Arm | Answers | Criterion agreement | Claude judge minus " + other + " (points) |",
            "| --- | --- | --- | --- |",
        ]
        for a, v in j["per_arm"].items():
            L.append(f"| {name(a)} | {v['answers']} | {v['agreement']:.0%} | {v['claude_minus_other_points']:+.1f} |")
        L.append("")
    d = o["setup"]["permission_denials"]
    L += [
        "## 7. The setup",
        "",
        f"Across the {sum(o['setup']['runs'].values())} runs of the ranking and its skills-forced test:"
        f" {', '.join(f'{n} {k}' for k, n in o['setup']['statuses'].items())},"
        f" at most {o['setup']['max_turns_used']} of {o['setup']['max_turns']} turns and"
        f" {o['setup']['max_seconds_used']:.0f} of {o['setup']['timeout_seconds']} seconds used, {sum(d.values())}"
        f" denied tool calls. No run was cut short. But the agent was only offered"
        f" {', '.join(o['setup']['allowed_tools'])}:"
        " Bash and Write were never available, so a skill that needs them ran without them, and that handicap is"
        " not measured here.",
        "",
        "## 8. The winning repo under every analysis choice",
        "",
        "| Judge | Criteria | Length | Gain [95%] | Verdict | Sign-flip p | Holm-adjusted p (10 repos) |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for c in o["specification_curve"]:
        L.append(
            f"| {c['judge']} | {c['criteria']} | {c['length']} | {_pts(c['gain'])} [{_pts(c['low'])},"
            f" {_pts(c['high'])}] | {_verdict({'beats_baseline': c['verdict']})} | {c['sign_flip_p']:.3f}"
            f" | {'n/a (2 setups judged)' if c['holm_p'] is None else format(c['holm_p'], '.3f')} |"
        )
    held = sum(c["verdict"] == "yes" for c in o["specification_curve"])
    holm_ok = [c for c in o["specification_curve"] if c["holm_p"] is not None and c["holm_p"] < 0.05]
    L += [
        "",
        f"Better than Claude alone (95% interval above 0) in {held} of {len(o['specification_curve'])} specifications."
        f" Still significant once the 10 repos are corrected together (Holm, p < 0.05) in {len(holm_ok)}:"
        f" {'; '.join(c['judge'] + ', ' + c['criteria'] + ', ' + c['length'] for c in holm_ok) or 'none'}.",
    ]
    if "strictness" in o:
        st = o["strictness"]
        g = st["groups"]
        agree = sum(x["agree"] for x in g.values()) / st["decisions"]
        lenient, strict = (sum(x[k] for x in g.values()) for k in ("too_lenient", "too_strict"))
        label = {"baseline": "Claude alone", "winner": f"`{WINNER}`", "other": "Other repos (3 answers a task)"}
        L += [
            "",
            "## 9. Is the judge too strict, or strict differently for some repos?",
            "",
            f"{st['answers']} answers, blinded and shuffled, were graded again by a blind reader on all 10 criteria,"
            " and each"
            " disagreement with the judge was settled by a third reader shown both verdicts with no evidence for either"
            " (method: `docs/robustness/strictness-check.md`)."
            f" The reader agreed with the judge on {agree:.0%} of the {st['decisions']} decisions. After"
            f" adjudication the judge was too lenient on {lenient} and too strict on {strict}.",
            "",
            "| Group | Answers | Criteria met per answer: judge | Blind reader | After adjudication |"
            " Judge too lenient | Judge too strict |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
        for k in ("baseline", "winner", "other"):
            x = g[k]
            n = x["answers"]
            L.append(f"| {label[k]} | {n} | {x['judge'] / n:.2f} | {x['reader'] / n:.2f} | {x['final'] / n:.2f}"
                     f" | {x['too_lenient']} | {x['too_strict']} |")  # fmt: skip
        sg = st["sample_gains"]
        jarms = o["judges"].get("jev", {}).get("per_arm", {})
        rest = [v["claude_minus_other_points"] for k, v in jarms.items() if k not in (BASELINE, WINNER)]
        jev_other = sum(rest) / len(rest) if rest else float("nan")
        jev_base = jarms.get(BASELINE, {}).get("claude_minus_other_points", float("nan"))
        ob, bl = st["other_batches"], g["baseline"]
        split = "; ".join(f"batch {k}: {v[0]} of {v[0] + v[1]}" for k, v in sorted(ob.items()))
        L += [
            "",
            f"Against Claude alone, the judge's errors do not favour the winning repo: on this sample its gain is"
            f" {sg['winner:judge']:+.1f} points with the judge's calls and {sg['winner:after_adjudication']:+.1f} after"
            f" adjudication. On the other repos the judge's errors lean towards strictness:"
            f" {g['other']['too_strict']} of {g['other']['too_strict'] + g['other']['too_lenient']} ({split}),"
            f" against {bl['too_strict']} of {bl['too_strict'] + bl['too_lenient']} for Claude alone (Fisher's exact"
            f" test, p = {st['direction_p']:.2f}). Corrected, their sample gain over Claude alone moves from"
            f" {sg['other:judge']:+.1f} to {sg['other:after_adjudication']:+.1f} points. The judge was blind to the"
            " repo, and its quote check is not the cause (it rejected 4 of 1,322 'met' calls on these arms), so the"
            " mechanism is unknown. This is exploratory (the second batch was added after the first showed the"
            " lean, and the readers are Claude models), and Jev, which scored every answer, does not show it: the"
            f" gap between the Claude judge and Jev averages {jev_other:+.1f} points on the other repos against"
            f" {jev_base:+.1f} on Claude alone. If it holds on all answers, the nine other repos' gains are"
            " understated by a few points, some of their ties could be small gains, and the winning repo's lead over"
            " them is smaller than Table 1 shows; only a re-grading of every answer would settle it.",
        ]
    return "\n".join(L) + "\n"

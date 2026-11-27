"""Human calibration of the rubric judge (PRD §5.4): a blind sheet, then agreement per criterion.

``sample`` draws answers the judge has scored, spread at random over arms (baseline included) and tasks, blinded as the
judge saw them, and writes ``sheet.md`` for the person: the request, the answer, then each
criterion with a blank ``Met (y/n):`` line. ``key.json`` keeps which arm wrote each answer and
the judge's call on each criterion; the person never sees it. ``score`` reads the filled sheet
and compares it with the judge criterion by criterion: agreement rate, Cohen's kappa, and in
which direction the judge errs (met where the person said not met = too lenient). The judge
passes at 80 % agreement or more over at least ``MIN_ANSWERS`` answers (PRD §3). Adapted from
ai-pm-skills' human_rating.py. No model call.
"""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

from . import blind
from .data import ROOT, Task
from .judge import blind_names, digest, judge_folder, kept, rubric_hash
from .tables import read_csv

THRESHOLD = 0.80
MIN_ANSWERS = 10  # 10 answers × 10 criteria = 100 human calls (short version, agreed 2026-11-27; was 20)
LABELS = (True, False)


def sample(
    edition: str,
    tasks: list[Task],
    model: str,
    *,
    n: int = MIN_ANSWERS,
    seed: int = 0,
    root: Path = ROOT,
    executor: dict | None = None,
) -> dict:
    """Draw ``n`` answers that judge ``model`` scored; the sheet is stored with that judge's results.

    Only verdicts on the kept runs as they are now count: the answer, the brief and the criteria
    the judge saw must be the ones the person will see.
    """
    out = judge_folder(edition, model, root) / "calibration"
    by_task = {t.id: t for t in tasks}
    runs = kept(edition, root, by_task, (executor or {}).get("model"), executor)
    answers = {(arm, t, str(r)): a for arm, ts in runs.items() for t, items in ts.items() for r, _m, a in items}
    held = {t.id for t in tasks if t.held_out}

    def current(r) -> bool:
        task, answer = by_task.get(r["task"]), answers.get((r["arm"], r["task"], str(r["run"])))
        return (
            task is not None
            and answer is not None
            and r.get("answer_hash") == digest(answer)
            and r.get("task_hash") == digest(task.prompt)
            and r.get("rubric_hash") == rubric_hash(task)
        )

    rows = [
        r
        for r in read_csv(judge_folder(edition, model, root) / "rubric.csv")
        if r.get("criteria")
        and r.get("judged", "True") == "True"  # only answers a judge actually read (not failed runs)
        and r["task"] not in held  # held-out briefs are never shown outside the private folder
        and current(r)
    ]
    if len(rows) < n:
        raise SystemExit(f"only {len(rows)} judged answers in results/{edition}: run the judge first, or lower --n")
    rng = random.Random(seed)
    # Spread over arms and tasks: shuffle, then take round-robin by (arm, task).
    rng.shuffle(rows)
    groups: dict = {}
    for r in rows:
        groups.setdefault((r["arm"], r["task"]), []).append(r)
    chosen, keys = [], list(groups)
    rng.shuffle(keys)
    while len(chosen) < n:
        for k in keys:
            if groups[k] and len(chosen) < n:
                chosen.append(groups[k].pop())
    rng.shuffle(chosen)  # the arm order of the round-robin must not show through
    names = blind_names(runs)

    def answer(arm, task, run):
        return blind.blind(answers[(arm, task, str(run))], names)

    sheet = [
        "# Calibration sheet",
        "",
        "For each answer, read the request, then the answer, then mark every criterion: **y** if the answer meets"
        " it fully and correctly and you could point at the passage that shows it, **n** otherwise. When in doubt,"
        " n. Judge substance only, not length, tone or format. You do not know which setup wrote the answer.",
        "",
    ]
    key = {"edition": edition, "model": model, "seed": seed, "items": []}
    for i, r in enumerate(chosen, start=1):
        t = by_task[r["task"]]
        sheet += [f"## Item {i}", "", "### Request", "", t.prompt.strip(), "", "### Answer", "",
                  answer(r["arm"], r["task"], r["run"]).strip(), "", "### Criteria", ""]  # fmt: skip
        for c, text in enumerate(t.rubric, start=1):
            sheet += [f"**C{c}.** {text}", "", "Met (y/n): ", ""]
        sheet += ["---", ""]
        key["items"].append({"item": i, "arm": r["arm"], "task": r["task"], "run": r["run"], "judge": r["criteria"],
                             "rubric_hash": rubric_hash(t)})  # fmt: skip
    out.mkdir(parents=True, exist_ok=True)
    (out / "sheet.md").write_text("\n".join(sheet), encoding="utf-8")
    (out / "key.json").write_text(json.dumps(key, indent=2) + "\n")
    return {"items": len(chosen), "sheet": str(out / "sheet.md"), "key": str(out / "key.json")}


_ITEM = re.compile(r"^## Item (\d+)\b(.*?)(?=^## Item \d+\b|\Z)", re.M | re.S)
_CRIT = re.compile(r"^\*\*C(\d+)\.\*\*.*?^Met \(y/n\):[ \t]*(\S*)", re.M | re.S)
_YES, _NO = {"y", "yes", "met", "1"}, {"n", "no", "not", "0"}


def read_sheet(text: str) -> dict[tuple[int, int], bool]:
    """``{(item, criterion): met}`` from a filled sheet; blank or unreadable marks are left out."""
    marks = {}
    for item in _ITEM.finditer(text):
        for m in _CRIT.finditer(item.group(2)):
            value = m.group(2).strip().lower().rstrip(".")
            if value in _YES or value in _NO:
                marks[(int(item.group(1)), int(m.group(1)))] = value in _YES
    return marks


def kappa(a: list, b: list, labels=LABELS) -> float | None:
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in labels)
    return None if pe == 1 else (po - pe) / (1 - pe)


def status(edition: str, model: str, tasks: list[Task], *, root: Path = ROOT) -> dict:
    """Where the human calibration of this judge stands, for the summary: ``not drawn``,
    ``not scored`` (sheet drawn, not yet filled and scored), ``stale`` (a rubric changed since the
    sheet was drawn, or the sheet was edited after it was scored) or ``scored`` with the agreement."""
    out = judge_folder(edition, model, root) / "calibration"
    if not (out / "key.json").is_file():
        return {"status": "not drawn"}
    key = json.loads((out / "key.json").read_text())
    hashes = {t.id: rubric_hash(t) for t in tasks}
    if any(hashes.get(it["task"]) != it.get("rubric_hash") for it in key["items"]):
        return {"status": "stale"}
    if not (out / "agreement.json").is_file():
        return {"status": "not scored"}
    if (out / "sheet.md").stat().st_mtime > (out / "agreement.json").stat().st_mtime:
        return {"status": "stale"}
    return {"status": "scored", **json.loads((out / "agreement.json").read_text())}


def score(edition: str, model: str, *, root: Path = ROOT, tasks: list[Task] | None = None) -> dict:
    out = judge_folder(edition, model, root) / "calibration"
    key = json.loads((out / "key.json").read_text())
    if tasks is not None:  # the person labelled the criteria printed on the sheet: they must still be current
        hashes = {t.id: rubric_hash(t) for t in tasks}
        changed = sorted({it["task"] for it in key["items"] if hashes.get(it["task"]) != it.get("rubric_hash")})
        if changed:
            raise SystemExit(f"the rubric of {', '.join(changed)} changed since the sheet was drawn: judge again,"
                             " then draw a new sheet")  # fmt: skip
    marks = read_sheet((out / "sheet.md").read_text(encoding="utf-8"))
    human, judge, answers, gaps = [], [], 0, []
    for it in key["items"]:
        bits = [b == "1" for b in it["judge"]]
        mine = [(c, marks[(it["item"], c)]) for c in range(1, len(bits) + 1) if (it["item"], c) in marks]
        if not mine:
            continue
        for c, h in mine:
            human.append(h)
            judge.append(bits[c - 1])
        if len(mine) == len(bits):  # a fully labelled answer: compare the scores too
            answers += 1
            gaps.append(sum(bits) - sum(h for _c, h in mine))
    n = len(human)
    agreement = sum(h == j for h, j in zip(human, judge, strict=True)) / n if n else None
    result = {
        "criteria_labelled": n,
        "answers_labelled": answers,
        "agreement": agreement,
        "kappa": kappa(human, judge),
        "passes": agreement is not None and agreement >= THRESHOLD and answers >= MIN_ANSWERS,
        "threshold": THRESHOLD,
        "min_answers": MIN_ANSWERS,
        # the judge's errors, by direction: lenient = met where the person said not met
        "judge_lenient": sum(1 for h, j in zip(human, judge, strict=True) if j and not h),
        "judge_strict": sum(1 for h, j in zip(human, judge, strict=True) if h and not j),
        "met_rate_human": sum(human) / n if n else None,
        "met_rate_judge": sum(judge) / n if n else None,
        # judge score minus human score, per fully labelled answer (points out of 10)
        "mean_score_gap": sum(gaps) / len(gaps) if gaps else None,
        "within_one_point": sum(1 for g in gaps if abs(g) <= 1) / len(gaps) if gaps else None,
    }
    (out / "agreement.json").write_text(json.dumps(result, indent=2) + "\n")
    return result

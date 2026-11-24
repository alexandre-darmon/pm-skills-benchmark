"""Human calibration of the pairwise judge (PRD §5.4): a blind sheet, then agreement.

``sample`` draws pairs that the judge has already decided, shows each as Answer 1 and
Answer 2 in a random order (blinded as the judge saw them), and writes ``sheet.md`` for
the person and ``key.json`` (which answer is the repo's) for the scorer. The person never
sees the key. ``score`` reads the filled sheet, maps each pick back to win / tie / loss for
the repo, and compares with the judge: agreement rate and Cohen's kappa. The judge passes
at 80 % agreement or more (PRD §3). Adapted from ai-pm-skills' human_rating.py. No model call.
"""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

from . import blind
from .data import ROOT, Task
from .judge import blind_names, judge_folder, kept, numbered
from .tables import read_csv

THRESHOLD = 0.80
LABELS = ("win", "tie", "loss")


def sample(edition: str, tasks: list[Task], model: str, *, n: int = 30, seed: int = 0, root: Path = ROOT) -> dict:
    """Draw ``n`` pairs that judge ``model`` decided; the sheet is stored with that judge's results."""
    out = judge_folder(edition, model, root) / "calibration"
    pairs = [
        p
        for p in read_csv(judge_folder(edition, model, root) / "pairs.csv")
        if p.get("verdict")
        and p.get("judged", "True") == "True"  # only pairs a judge actually decided
        # held-out briefs are never shown outside the private folder
        and not any(t.held_out for t in tasks if t.id == p["task"])
    ]
    if len(pairs) < n:
        raise SystemExit(f"only {len(pairs)} judged pairs in results/{edition}: run the judge first, or lower --n")
    rng = random.Random(seed)
    # Spread over repos and tasks: shuffle, then take round-robin by (arm, task).
    rng.shuffle(pairs)
    groups: dict = {}
    for p in pairs:
        groups.setdefault((p["arm"], p["task"]), []).append(p)
    chosen, keys = [], list(groups)
    while len(chosen) < n:
        for k in keys:
            if groups[k] and len(chosen) < n:
                chosen.append(groups[k].pop())
    runs = kept(edition, root)
    names = blind_names(runs)
    by_task = {t.id: t for t in tasks}

    def answer(arm, task, run):
        for r, _meta, text in runs[arm][task]:
            if r == int(run):
                return blind.blind(text, names)
        raise KeyError((arm, task, run))

    sheet = [
        "# Calibration sheet",
        "",
        "For each item, read the request and the criteria, then both answers. Write 1, 2 or tie after "
        "**Better:**, judged as the judge was asked: substance against the criteria, not length or format.",
        "",
    ]
    key = {"edition": edition, "seed": seed, "items": []}
    for i, p in enumerate(chosen, start=1):
        repo_first = rng.random() < 0.5
        mine = answer(p["arm"], p["task"], p["run"])
        theirs = answer("baseline", p["task"], p["baseline_run"])
        one, two = (mine, theirs) if repo_first else (theirs, mine)
        t = by_task[p["task"]]
        sheet += [
            f"## Item {i}",
            "",
            "### Request",
            "",
            t.prompt.strip(),
            "",
            "### Criteria",
            "",
            numbered(t.rubric),
            "",
            "### Answer 1",
            "",
            one.strip(),
            "",
            "### Answer 2",
            "",
            two.strip(),
            "",
            "**Better:** ",
            "",
            "---",
            "",
        ]
        key["items"].append(
            {
                "item": i,
                "arm": p["arm"],
                "task": p["task"],
                "run": p["run"],
                "baseline_run": p["baseline_run"],
                "repo_is": 1 if repo_first else 2,
                "judge": p["verdict"],
            }
        )
    out.mkdir(parents=True, exist_ok=True)
    (out / "sheet.md").write_text("\n".join(sheet), encoding="utf-8")
    (out / "key.json").write_text(json.dumps(key, indent=2) + "\n")
    return {"items": len(chosen), "sheet": str(out / "sheet.md"), "key": str(out / "key.json")}


def read_sheet(text: str) -> dict[int, str]:
    """``{item: "1" | "2" | "tie"}`` from a filled sheet; blank items are left out."""
    picks = {}
    for m in re.finditer(r"^## Item (\d+)\b.*?^\*\*Better:\*\*[ \t]*(\S*)", text, flags=re.M | re.S):
        value = m.group(2).strip().lower().rstrip(".")
        if value in ("1", "2", "tie"):
            picks[int(m.group(1))] = value
    return picks


def kappa(a: list[str], b: list[str], labels=LABELS) -> float | None:
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in labels)
    return None if pe == 1 else (po - pe) / (1 - pe)


def score(edition: str, model: str, *, root: Path = ROOT) -> dict:
    out = judge_folder(edition, model, root) / "calibration"
    key = json.loads((out / "key.json").read_text())
    picks = read_sheet((out / "sheet.md").read_text(encoding="utf-8"))
    human, judge = [], []
    for it in key["items"]:
        pick = picks.get(it["item"])
        if pick is None:
            continue
        label = "tie" if pick == "tie" else "win" if int(pick) == it["repo_is"] else "loss"
        human.append(label)
        judge.append(it["judge"])
    n = len(human)
    agreement = sum(h == j for h, j in zip(human, judge, strict=True)) / n if n else None
    result = {
        "labelled": n,
        "agreement": agreement,
        "kappa": kappa(human, judge),
        "passes": agreement is not None and agreement >= THRESHOLD and n >= 30,
        "threshold": THRESHOLD,
        "human": {lab: human.count(lab) for lab in LABELS},
        "judge": {lab: judge.count(lab) for lab in LABELS},
    }
    (out / "agreement.json").write_text(json.dumps(result, indent=2) + "\n")
    return result

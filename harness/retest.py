"""How consistent is the judge? The same answers judged twice, criterion by criterion.

`harness judge --retest 2 --first-runs 1` asks the judge again (its own cache key and folder,
<model>--retest2/) on a sample of answers; `harness retest --retest 2` compares that pass with
the main one. Only answers both passes judged on the same answer, brief and criteria are
compared. A judge that disagrees with itself on many criteria cannot separate repos whose gains
are smaller than that noise; the summary reports the result next to the judge's name.
"""

from __future__ import annotations

import json
from pathlib import Path

from .calibrate import kappa
from .data import ROOT
from .judge import judge_folder
from .tables import read_csv

KEYS = ("answer_hash", "task_hash", "rubric_hash")


def _rows(folder: Path) -> dict:
    rows = read_csv(folder / "rubric.csv") + read_csv(folder / "private" / "rubric.csv")
    return {
        (r["arm"], r["task"], str(r["run"])): r
        for r in rows
        if r.get("criteria") and str(r.get("judged", "True")) == "True"  # judged answers, not failed runs
    }


def compare(edition: str, model: str, retest: int, *, root: Path = ROOT) -> dict:
    """Agreement of the two passes; written to the retest folder's retest.json."""
    main, again = _rows(judge_folder(edition, model, root)), _rows(judge_folder(edition, model, root, retest))
    pairs = [(main[k], again[k]) for k in sorted(main.keys() & again.keys())
             if all(main[k].get(x) == again[k].get(x) for x in KEYS)]  # fmt: skip
    first = [b == "1" for a, _ in pairs for b in a["criteria"]]
    second = [b == "1" for _, a in pairs for b in a["criteria"]]
    gaps = [abs(int(a["score"]) - int(b["score"])) for a, b in pairs]
    by_task: dict = {}
    for a, b in pairs:
        same = sum(x == y for x, y in zip(a["criteria"], b["criteria"], strict=True))
        t = by_task.setdefault(a["task"], [0, 0])
        t[0] += same
        t[1] += len(a["criteria"])
    n = len(first)
    result = {
        "answers": len(pairs),
        "criteria": n,
        "agreement": sum(x == y for x, y in zip(first, second, strict=True)) / n if n else None,
        "kappa": kappa(first, second, labels=(True, False)),
        "mean_score_gap": sum(gaps) / len(gaps) if gaps else None,
        "max_score_gap": max(gaps) if gaps else None,
        "within_one_point": sum(1 for g in gaps if g <= 1) / len(gaps) if gaps else None,
        "agreement_by_task": {t: round(same / total, 3) for t, (same, total) in sorted(by_task.items())},
    }
    out = judge_folder(edition, model, root, retest)
    out.mkdir(parents=True, exist_ok=True)
    # Held-out ids stay private: the public file pools them.
    public = {**result, "agreement_by_task": {t: v for t, v in result["agreement_by_task"].items()
                                              if (main_task_public(main, t))}}  # fmt: skip
    (out / "retest.json").write_text(json.dumps(public, indent=2) + "\n")
    return result


def main_task_public(rows: dict, task: str) -> bool:
    return not any(str(r.get("held_out")) == "True" for (_a, t, _n), r in rows.items() if t == task)


def folders(edition: str, model: str, *, root: Path = ROOT) -> list[Path]:
    """The retest folders of this judge, in the order of their number (2, 3, ..., 10)."""
    main = judge_folder(edition, model, root)
    found = [f for f in main.parent.glob(main.name + "--retest*") if f.name.rsplit("--retest", 1)[-1].isdigit()]
    return sorted(found, key=lambda f: int(f.name.rsplit("--retest", 1)[-1]))


def latest(edition: str, model: str, *, root: Path = ROOT, recompute: bool = False) -> dict | None:
    """The most recent retest of this judge, if any (for the summary). With ``recompute``, the
    comparison is made again, so only verdicts on the current answers, briefs and criteria count."""
    for folder in reversed(folders(edition, model, root=root)):
        k = int(folder.name.rsplit("--retest", 1)[-1])
        if recompute and (folder / "rubric.csv").is_file():
            return compare(edition, model, k, root=root)
        if (folder / "retest.json").is_file():
            return json.loads((folder / "retest.json").read_text())
    return None

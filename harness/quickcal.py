"""A spot check of the rubric judge by a judge from a third vendor (2026-11-27; it replaces the checker
calibration, dropped). Two short parts, first drawn for a person, answered by Google's Gemini.

A. Quote check: 30 criteria the rubric judge marked met, each with the passage it quoted (and the
   paragraph around it). The checker, given the whole answer, says whether the criterion is met. It
   measures how lenient the judge is: the share of its "met" calls the checker does not grant.
B. PM-quality check: 10 answers, the 3 PM-quality criteria of their task (quality.md). The checker
   marks each met or not; agreement is compared with both judges of the quality sub-score.

``build`` writes the items (no arm, no verdict in them) and a key kept apart; ``score`` reads the
checker's answers against the key. No model call.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

from . import blind
from .calibrate import kappa
from .data import ROOT, Task
from .judge import blind_names, digest, judge_folder, kept, rubric_hash
from .tables import read_csv

QUOTES, ANSWERS = 30, 10


def _paragraph(text: str, quote: str) -> str:
    """The paragraph (blank-line block) that holds the quote, or the quote alone if not found."""
    for block in text.split("\n\n"):
        if quote and quote in " ".join(block.split()):
            return block.strip()
        if quote and quote in block:
            return block.strip()
    return quote


def _verdicts(jdir: Path) -> dict:
    """(arm, task, run) -> the judge's parsed reply for the verdict on record (met + evidence)."""
    rows = {(r["arm"], r["task"], str(r["run"])): r for r in read_csv(jdir / "rubric.csv") if r.get("criteria")}
    out = {}
    for line in (jdir / "judge_ledger.jsonl").read_text().splitlines():
        e = json.loads(line)
        k = (e.get("arm"), e.get("task"), str(e.get("run")))
        cache = jdir / "cache" / f"{e.get('key')}.json"
        if e.get("kind") != "rubric" or k not in rows or not cache.is_file():
            continue
        try:
            reply = json.loads(json.loads(cache.read_text())["text"])
        except (KeyError, ValueError):
            continue
        met = "".join("1" if m else "0" for m in reply.get("met", []))
        if met == rows[k]["criteria"]:  # the reply behind the verdict on record, not an older one
            out[k] = reply
    return out


def build(edition: str, tasks: list[Task], quality: list[Task], model: str, *, executor: dict, root: Path = ROOT,
          seed: int = 7) -> dict:  # fmt: skip
    by_task, q_task = {t.id: t for t in tasks}, {t.id: t for t in quality}
    runs = kept(edition, root, by_task, executor.get("model"), executor)
    answers = {(arm, t, str(r)): a for arm, ts in runs.items() for t, items in ts.items() for r, _m, a in items}
    names = blind_names(runs)
    rng = random.Random(seed)
    jdir = judge_folder(edition, model, root)
    rows = {(r["arm"], r["task"], str(r["run"])): r for r in read_csv(jdir / "rubric.csv") if r.get("criteria")}
    replies = _verdicts(jdir)

    def current(k):
        r, t = rows.get(k), by_task.get(k[1])
        return r and t and not t.held_out and k in answers and r.get("answer_hash") == digest(answers[k]) \
            and r.get("rubric_hash") == rubric_hash(t)  # fmt: skip

    # A: met calls with a quote, criterion 10 (an absence check) and harness-checked criteria left out,
    # spread over tasks (at most 3 per task).
    pool = []
    for k, reply in replies.items():
        if not current(k):
            continue
        t = by_task[k[1]]
        for c, (m, ev) in enumerate(zip(reply.get("met", []), reply.get("evidence", []), strict=False), start=1):
            if m and ev and c != len(t.rubric) and (c - 1) not in t.checks:
                pool.append((k, c, ev))
    rng.shuffle(pool)
    per_task: dict = {}
    quotes = []
    for k, c, ev in pool:
        if per_task.get(k[1], 0) < 3 and len(quotes) < QUOTES:
            per_task[k[1]] = per_task.get(k[1], 0) + 1
            quotes.append((k, c, ev))
    # B: answers judged on the quality criteria by both judges, one per task where possible.
    qdir = judge_folder(edition, model, root, rubric_set="quality")
    qc = {(r["arm"], r["task"], str(r["run"])): r["criteria"]
          for r in read_csv(qdir / "rubric.csv") if r.get("criteria")}  # fmt: skip
    qj = {(r["arm"], r["task"], str(r["run"])): r["criteria"]
          for r in read_csv(judge_folder(edition, "typesafe/jev-1.14", root, rubric_set="quality") / "rubric.csv")
          if r.get("criteria")}  # fmt: skip
    cands = [k for k in qc if k in qj and k in answers and k[1] in q_task and not q_task[k[1]].held_out]
    rng.shuffle(cands)
    seen, picked = set(), []
    for k in cands:
        if k[1] not in seen and len(picked) < ANSWERS:
            seen.add(k[1])
            picked.append(k)
    items = {"quotes": [], "answers": []}
    key = {"edition": edition, "model": model, "seed": seed, "quotes": [], "answers": []}
    for i, (k, c, ev) in enumerate(quotes, start=1):
        t = by_task[k[1]]
        text = blind.blind(answers[k], names)
        items["quotes"].append({"id": f"A{i}", "task": t.id, "criterion": t.rubric[c - 1], "quote": ev,
                                "context": _paragraph(text, ev)})  # fmt: skip
        key["quotes"].append({"id": f"A{i}", "arm": k[0], "task": k[1], "run": k[2], "criterion": c})
    for i, k in enumerate(picked, start=1):
        t = q_task[k[1]]
        items["answers"].append({"id": f"B{i}", "task": t.id, "request": t.prompt.strip(),
                                 "answer": blind.blind(answers[k], names).strip(), "criteria": t.rubric})  # fmt: skip
        key["answers"].append({"id": f"B{i}", "arm": k[0], "task": k[1], "run": k[2], "claude": qc[k], "jev": qj[k]})
    return {"items": items, "key": key}


def score(key: dict, labels: dict) -> dict:
    """``labels``: {"A1": true, ..., "B1": [true, false, true], ...} from the checker."""
    quotes = [labels[q["id"]] for q in key["quotes"] if isinstance(labels.get(q["id"]), bool)]
    checker, claude, jev = [], [], []
    for a in key["answers"]:
        marks = labels.get(a["id"])
        if not isinstance(marks, list):
            continue
        for c, h in enumerate(marks):
            if isinstance(h, bool):
                checker.append(h)
                claude.append(a["claude"][c] == "1")
                jev.append(a["jev"][c] == "1")

    def agree(x, y):
        return sum(a == b for a, b in zip(x, y, strict=True)) / len(x) if x else None

    return {
        "quotes_checked": len(quotes),
        "quotes_upheld": sum(quotes),
        "quote_precision": sum(quotes) / len(quotes) if quotes else None,  # share of the judge's met calls upheld
        "quality_calls": len(checker),
        "agreement_claude": agree(checker, claude),
        "kappa_claude": kappa(checker, claude),
        "agreement_jev": agree(checker, jev),
        "kappa_jev": kappa(checker, jev),
        "met_rate_checker": sum(checker) / len(checker) if checker else None,
        "met_rate_claude": sum(claude) / len(claude) if claude else None,
        "met_rate_jev": sum(jev) / len(jev) if jev else None,
    }

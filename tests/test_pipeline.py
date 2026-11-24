"""The chain run → judge → summarize on fakes: no claude, no network."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from harness import judge, openrouter, run, summarize
from harness.data import ROOT, Contestant, load_tasks

from conftest import trace_lines

EXECUTOR = {"model": "claude-test", "runs_per_task": 2, "max_turns": 5, "concurrency": 1}
CONFIG = {
    "edition": "test",
    "executor": EXECUTOR,
    "judge": {"model": "vendor/judge-1", "concurrency": 2},
    "guardrails": {"cost_multiplier": 3, "latency_multiplier": 3},
    "stats": {"bootstrap_draws": 500, "level": 0.95},
}


def fake_eval(tmp_path, answers, fail_first=None):
    """A stand-in for `claude plugin eval`: writes traces and the --json result file.

    ``answers(arm_host, task_slug, i)`` returns trace kwargs for run i. ``fail_first`` makes the
    first call's first run end on a usage limit.
    """
    calls = []

    def call(cmd, cwd=None):
        calls.append(cmd)
        host = Path(cmd[3])
        case = cmd[cmd.index("--case") + 1]
        n = int(cmd[cmd.index("--runs") + 1])
        raw = Path(cmd[cmd.index("--json") + 1])
        runs = []
        for i in range(n):
            d = tmp_path / "tmp" / f"claude-eval-{len(calls)}-{i}" / "out"
            d.mkdir(parents=True)
            kw = answers(host, case, i)
            if fail_first and len(calls) == 1 and i == 0:
                kw = {**kw, "is_error": True, "subtype": "error", "answer": "Claude usage limit reached"}
            (d / "trace.jsonl").write_text(trace_lines(**kw))
            runs.append({"tracePath": str(d / "trace.jsonl"), "error": None, "costUsd": 0.1, "durationSeconds": 30,
                         "startedAt": "2026-12-01T00:00:00Z"})
        raw.parent.mkdir(parents=True, exist_ok=True)
        raw.write_text(json.dumps({"claudeVersion": "2.1.331", "cases": [{"name": case, "arms": {"with": runs}}]}))

    return call, calls


@pytest.fixture
def workspace(tmp_path, git_repo):
    repo, commit = git_repo
    root = tmp_path / "ws"
    (root / "judge").mkdir(parents=True)
    for f in (ROOT / "judge").iterdir():
        (root / "judge" / f.name).write_text(f.read_text())
    (root / "README.md").write_text("# x\n<!-- results:start -->\nold\n<!-- results:end -->\n")
    c = Contestant(id="acme", repo="acme/pm", url=str(repo), commit=commit, mode="plugin", plugins=["plug"],
                   coverage={"T01": ["write-prd"], "T12": []})
    return root, c


def answers_for(host, case, i):
    if "baseline" in str(host):
        return {"answer": f"Baseline answer {i}. No-shows are 11%.", "init_skills": ["dataviz"],
                "init_agents": ["general-purpose"], "duration_ms": 20000}
    return {"answer": f"Following the write-prd skill.\nBetter answer {i}. No-shows are 11%.",
            "skills": ["plug:write-prd"], "init_skills": ["dataviz", "plug:write-prd"],
            "init_agents": ["general-purpose"], "duration_ms": 30000}


def test_end_to_end(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(ids=["T01", "T12"])
    call, calls = fake_eval(tmp_path, answers_for, fail_first=True)
    cache, build = tmp_path / "cache", tmp_path / "build"

    # Baseline: the first run hits a usage limit, so the arm stops and keeps 1 of 2 runs for T01.
    report = run.run_arm(None, tasks, "test", EXECUTOR, 2, cache, build, root=root, call=call)
    assert report["T01"]["limit"] == 1 and report["stopped"] == "usage limit"
    assert len(run.done_runs("test", "baseline", tasks[0], root)) == 1
    # Rerun resumes: only the missing run for T01, then T12.
    report = run.run_arm(None, tasks, "test", EXECUTOR, 2, cache, build, root=root, call=call)
    assert calls[1][calls[1].index("--runs") + 1] == "1"
    assert "--ablation" in calls[1] and calls[1][calls[1].index("--ablation") + 1] == "none"
    assert len(run.done_runs("test", "baseline", tasks[1], root)) == 2
    # A third call does nothing.
    n = len(calls)
    report = run.run_arm(None, tasks, "test", EXECUTOR, 2, cache, build, root=root, call=call)
    assert len(calls) == n and report["T01"]["skipped"]

    run.run_arm(c, tasks, "test", EXECUTOR, 2, cache, build, root=root, call=call)
    prompt = (build / "test" / "acme" / "evals" / tasks[0].slug / "prompt.md").read_text()
    assert "plugins:" in prompt and "plugins/plug" in prompt
    assert (root / "outputs" / "test" / "acme" / "T01" / "1.md").read_text().startswith("Following")
    meta = json.loads((root / "runs" / "test" / "acme" / "T01" / "1.json").read_text())
    assert meta["skills"] == ["write-prd"] and meta["claude_version"] == "2.1.331"
    assert json.loads((root / "runs" / "test" / "acme" / "arm.json").read_text())["commit"] == c.commit

    # Judge: prefers the answer that says "Better"; the rubric meets 6 of 8 for it, 4 for the baseline.
    seen = []

    def fake_judge(prompt):
        seen.append(prompt)
        if "<answer_a>" in prompt:
            a = re.search(r"<answer_a>(.*?)</answer_a>", prompt, re.S).group(1)
            b = re.search(r"<answer_b>(.*?)</answer_b>", prompt, re.S).group(1)
            w = "A" if "Better" in a else "B" if "Better" in b else "tie"
            return {"text": json.dumps({"reasoning": "r", "winner": w}), "cost_usd": 0.002,
                    "input_tokens": 900, "output_tokens": 40}
        ans = re.search(r"<answer>(.*?)</answer>", prompt, re.S).group(1)
        k = 6 if "Better" in ans else 4
        return {"text": "```json\n" + json.dumps({"met": [True] * k + [False] * (8 - k), "reasoning": "x"}) + "\n```",
                "cost_usd": 0.001, "input_tokens": 800, "output_tokens": 30}

    result = judge.judge_edition("test", tasks, CONFIG, root=root, call=fake_judge, judge_dir=root / "judge")
    assert result == {"calls": 16, "errors": 0, "pairs": 4}  # 8 rubric + 4 pairs × 2 orders
    assert all("write-prd" not in p and "skill" not in p.split("<answer")[1] for p in seen if "<answer" in p)
    pairs = summarize.read_csv(root / "results" / "test" / "pairs.csv")
    assert {p["verdict"] for p in pairs} == {"win"}

    # A rerun reuses the cache: no new judge call.
    seen.clear()
    judge.judge_edition("test", tasks, CONFIG, root=root, call=fake_judge, judge_dir=root / "judge")
    assert seen == []

    out = summarize.summarize("test", [c], CONFIG, root=root, readme=True)
    assert out == {"repos": 1, "beats": 1}  # every pair a win: the whole interval is above 50 %
    md = (root / "results" / "test" / "summary.md").read_text()
    assert "**1 of 1 repos beat Claude alone.**" in md
    assert "| `acme/pm` | 100% [100, 100] | yes | 6.0 | 2/2 | 100% | 100% |" in md
    assert "1.5×" in md  # 30 s against 20 s
    assert "| write-prd ×2 |" in md.replace("| `acme` | T01 | 2/2 ", "| ")
    assert "Costs and latencies are comparable" in md
    runs_csv = summarize.read_csv(root / "results" / "test" / "runs.csv")
    base = [r for r in runs_csv if r["arm"] == "baseline"]
    assert {r["invoked"] for r in base} == {"0"}  # Claude Code's own skills never count
    cost = summarize.read_csv(root / "results" / "test" / "eval_cost.csv")
    assert cost[-1]["task"] == "TOTAL" and float(cost[-1]["judge_usd_billed"]) == pytest.approx(0.024)
    readme = (root / "README.md").read_text()
    assert "old" not in readme and "acme/pm" in readme


def test_judge_failures_are_counted_not_cached(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    run.run_arm(None, tasks, "t2", EXECUTOR, 1, tmp_path / "c", tmp_path / "b", root=root, call=call)
    run.run_arm(c, tasks, "t2", EXECUTOR, 1, tmp_path / "c", tmp_path / "b", root=root, call=call)

    def broken(prompt):
        if "<answer_a>" in prompt:
            raise openrouter.BilledError("bad", 0.003)
        return {"text": "no json here", "cost_usd": 0.001}

    result = judge.judge_edition("t2", tasks, CONFIG, root=root, call=broken, judge_dir=root / "judge")
    assert result["errors"] == 4
    pairs = summarize.read_csv(root / "results" / "t2" / "pairs.csv")
    assert pairs[0]["verdict"] == ""
    assert list((root / "results" / "t2" / "judge-cache").iterdir()) == []


def test_judge_needs_a_baseline(workspace):
    root, _ = workspace
    with pytest.raises(SystemExit, match="no baseline"):
        judge.judge_edition("empty", [], CONFIG, root=root, call=lambda p: None)


def test_openrouter_refuses_aliases():
    for bad in ("claude-haiku", "openai/gpt-latest", "~openai/x", "meta/llama:free"):
        with pytest.raises(SystemExit):
            openrouter.check_model(bad)
    openrouter.check_model("openai/gpt-6.1-sol")


def test_openrouter_chat_parses_usage():
    sent = []

    def send(body):
        sent.append(body)
        return {"choices": [{"message": {"content": "{}"}}], "usage": {"cost": 0.01, "prompt_tokens": 5,
                "completion_tokens": 2}, "model": "v/m"}

    out = openrouter.chat("sys", "hello", "v/m", send=send)
    assert out == {"text": "{}", "cost_usd": 0.01, "input_tokens": 5, "output_tokens": 2, "served_model": "v/m"}
    assert sent[0]["temperature"] == 0 and sent[0]["provider"] == {"data_collection": "deny"}
    with pytest.raises(openrouter.BilledError):
        openrouter.chat("s", "p", "v/m", send=lambda b: {"error": "x", "usage": {"cost": 0.02}})


def test_calibration_sheet_and_score(workspace, tmp_path, monkeypatch):
    from harness import calibrate

    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(ids=["T01", "T12"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "cal", EXECUTOR, 2, tmp_path / "c", tmp_path / "b", root=root, call=call)

    def fake_judge(prompt):
        if "<answer_a>" in prompt:
            a = re.search(r"<answer_a>(.*?)</answer_a>", prompt, re.S).group(1)
            return {"text": json.dumps({"winner": "A" if "Better" in a else "B"}), "cost_usd": 0.0}
        return {"text": json.dumps({"met": [True] * 8}), "cost_usd": 0.0}

    judge.judge_edition("cal", tasks, CONFIG, root=root, call=fake_judge, judge_dir=root / "judge")
    with pytest.raises(SystemExit, match="only 4 judged pairs"):
        calibrate.sample("cal", tasks, n=30, root=root)
    out = calibrate.sample("cal", tasks, n=4, root=root)
    sheet = Path(out["sheet"]).read_text()
    assert sheet.count("## Item") == 4 and "write-prd" not in sheet and "skill" not in sheet.split("### Answer 1")[1]
    key = json.loads(Path(out["key"]).read_text())
    # The person agrees with the judge on 3 items and calls the last one a tie.
    filled = sheet
    for it in key["items"][:3]:
        filled = filled.replace(f"## Item {it['item']}\n", f"## Item {it['item']}\n", 1)
    parts = filled.split("**Better:** ")
    picks = [str(it["repo_is"]) for it in key["items"][:3]] + ["tie"]
    filled = parts[0] + "".join(f"**Better:** {pk}{rest}" for pk, rest in zip(picks, parts[1:]))
    Path(out["sheet"]).write_text(filled)
    result = calibrate.score("cal", root=root)
    assert result["labelled"] == 4 and result["agreement"] == 0.75
    assert result["passes"] is False  # under 80 % and under 30 labels
    assert calibrate.kappa(["win", "loss"], ["win", "loss"]) == 1.0

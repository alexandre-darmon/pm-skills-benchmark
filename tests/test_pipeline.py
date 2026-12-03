"""The chain run → judge → summarize on fakes: no claude, no network."""

from __future__ import annotations

import dataclasses
import hashlib
import json
import os
import re
from pathlib import Path

import pytest
import yaml
from conftest import FIXTURE_TASKS, trace_lines

from harness import judge, openrouter, run, summarize
from harness.data import ROOT, Contestant, DataError, load_tasks
from harness.tables import read_csv

EXECUTOR = {"model": "claude-test", "runs_per_task": 2, "max_turns": 5, "concurrency": 1}
CONFIG = {
    "edition": "test",
    "executor": EXECUTOR,
    "judge": {"model": "vendor/judge-1", "concurrency": 2},  # an OpenRouter id: billed costs
    "guardrails": {"cost_multiplier": 3, "latency_multiplier": 3},
    "stats": {"bootstrap_draws": 500, "level": 0.95},
}


def fake_eval(tmp_path, answers, fail_first=None):
    """A stand-in for `claude plugin eval`: writes traces and the --json result file.

    ``answers(arm_host, task_slug, i)`` returns trace kwargs for run i. ``fail_first`` makes the
    first call's first run end on a usage limit.
    """
    calls = []

    def call(cmd, cwd=None, env=None):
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
            runs.append(
                {
                    "tracePath": str(d / "trace.jsonl"),
                    "error": None,
                    "costUsd": 0.1,
                    "durationSeconds": 30,
                    "startedAt": "2026-12-01T00:00:00Z",
                }
            )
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
    c = Contestant(
        id="acme",
        repo="acme/pm",
        url=str(repo),
        commit=commit,
        mode="plugin",
        plugins=["plug"],
        coverage={"T01": ["write-prd"], "T12": []},
    )
    return root, c


def answers_for(host, case, i):
    if "baseline" in str(host):
        return {
            "answer": f"Baseline answer {i}. No-shows are 11%.",
            "init_skills": ["dataviz"],
            "init_agents": ["general-purpose"],
            "duration_ms": 20000,
        }
    return {
        "init_plugins": ["plug"],  # a repo arm lists its own plugins, not the host
        "answer": f"Following the write-prd skill.\nBetter answer {i}. No-shows are 11%.",
        "skills": ["plug:write-prd"],
        "init_skills": ["dataviz", "plug:write-prd"],
        "init_agents": ["general-purpose"],
        "duration_ms": 30000,
    }


def quoting_reply(prompt: str, k: int, **extra) -> str:
    """A strict judge's reply: k criteria met, each with a quote taken from the answer."""
    ans = re.search(r"<answer>(.*?)</answer>", prompt, re.S).group(1).strip()
    quote = ans.split("\n")[-1][:40] or ans[:40]
    met = [True] * k + [False] * (10 - k)
    return json.dumps({"met": met, "evidence": [quote if m else "" for m in met], "reasoning": "x", **extra})


def rubric_judge(seen=None, met_better=6, met_other=4, cost=0.001):
    """A fake rubric judge: ``met_better`` criteria for an answer saying "Better", else ``met_other``."""

    def call(prompt):
        if seen is not None:
            seen.append(prompt)
        ans = re.search(r"<answer>(.*?)</answer>", prompt, re.S).group(1)
        k = met_better if "Better" in ans else met_other
        return {
            "text": "```json\n" + quoting_reply(prompt, k) + "\n```",
            "cost_usd": cost,
            "input_tokens": 800,
            "output_tokens": 30,
        }

    return call


def pairwise_judge(seen=None):
    """A fake judge for both kinds of call: prefers the answer that says "Better"."""
    rubric = rubric_judge(seen)

    def call(prompt):
        if "<answer_a>" not in prompt:
            return rubric(prompt)
        if seen is not None:
            seen.append(prompt)
        a = re.search(r"<answer_a>(.*?)</answer_a>", prompt, re.S).group(1)
        b = re.search(r"<answer_b>(.*?)</answer_b>", prompt, re.S).group(1)
        w = "A" if "Better" in a else "B" if "Better" in b else "tie"
        return {"text": json.dumps({"reasoning": "r", "winner": w}), "cost_usd": 0.002}

    return call


def test_end_to_end(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01", "T12"])
    call, calls = fake_eval(tmp_path, answers_for, fail_first=True)
    cache, build = tmp_path / "cache", tmp_path / "build"

    # Baseline: the first run hits a usage limit, so the arm stops and keeps 1 of 2 runs for T01.
    report = run.run_arm(None, tasks, "test", EXECUTOR, 2, cache=cache, build=build, root=root, call=call)
    assert report["T01"]["limit"] == 1 and report["stopped"] == "usage limit"
    assert len(run.done_runs("test", "baseline", tasks[0], root=root)) == 1
    # Rerun resumes: only the missing run for T01, then T12.
    report = run.run_arm(None, tasks, "test", EXECUTOR, 2, cache=cache, build=build, root=root, call=call)
    assert calls[1][calls[1].index("--runs") + 1] == "1"
    assert "--ablation" in calls[1] and calls[1][calls[1].index("--ablation") + 1] == "none"
    assert len(run.done_runs("test", "baseline", tasks[1], root=root)) == 2
    # A third call does nothing.
    n = len(calls)
    report = run.run_arm(None, tasks, "test", EXECUTOR, 2, cache=cache, build=build, root=root, call=call)
    assert len(calls) == n and report["T01"]["skipped"]

    run.run_arm(c, tasks, "test", EXECUTOR, 2, cache=cache, build=build, root=root, call=call)
    prompt = (build / "test" / "acme" / "evals" / tasks[0].slug / "prompt.md").read_text()
    assert "plugins:" in prompt and "plugins/plug" in prompt
    assert (root / "outputs" / "test" / "acme" / "T01" / "1.md").read_text().startswith("Following")
    meta = json.loads((root / "runs" / "test" / "acme" / "T01" / "1.json").read_text())
    assert meta["skills"] == ["plug:write-prd"] and meta["claude_version"] == "2.1.331"
    assert json.loads((root / "runs" / "test" / "acme" / "arm.json").read_text())["commit"] == c.commit

    # Judge: the rubric meets 6 of 10 criteria for the answer that says "Better", 4 for the baseline.
    seen = []
    result = judge.judge_edition("test", tasks, CONFIG, root=root, call=rubric_judge(seen), judge_dir=root / "judge")
    assert result == {"calls": 8, "errors": 0, "answers": 8, "pairs": 0}  # one call per answer, no pairs
    assert all("write-prd" not in p and "skill" not in p.split("<answer>")[1] for p in seen)
    jdir = root / "results" / "test" / "judges" / "vendor--judge-1"
    assert not (jdir / "pairs.csv").exists()
    scores = {(r["arm"], r["task"], r["run"]): r["score"] for r in read_csv(jdir / "rubric.csv")}
    assert set(scores.values()) == {"6", "4"} and scores[("acme", "T01", "1")] == "6"

    # A rerun reuses the cache: no new judge call.
    seen.clear()
    judge.judge_edition("test", tasks, CONFIG, root=root, call=rubric_judge(seen), judge_dir=root / "judge")
    assert seen == []

    out = summarize.summarize("test", [c], CONFIG, root=root, readme=True)
    assert (jdir / "summary.md").read_text() == (root / "results" / "test" / "summary.md").read_text()
    assert out == {"repos": 1, "beats": 0}  # 2 tasks: no verdict before 3 tasks, even with a gain everywhere
    md = (root / "results" / "test" / "summary.md").read_text()
    assert "**0 of 1 repos beat Claude alone.**" in md and "PM Index of Claude alone: **40**/100" in md
    # Table 1: grouped by verdict, no rank column, Claude alone as an unranked reference row.
    assert "| Rank |" not in md and "| **No verdict (fewer than 3 tasks) (1)** |" in md
    assert "| `acme/pm` | — | 60 | +20 [+20, +20]† | n/a (pilot) | 2 / 0 of 2 | 100% (4 of 4 runs) |" in md
    # With no "can't be told apart" group, the reference row sits between "better" and the other groups.
    assert md.index("| *Claude alone (reference)* | — | 40 | 0 |") < md.index("| **No verdict (fewer than 3 tasks)")
    assert "## Table 1b: cost, latency and runs per repo" in md and "| `acme/pm` | +20 (4 runs) | 0/4 |" in md
    assert "| Claude alone | 40 | 40 |" in md and "| `acme/pm` | 60 (+20) | 60 (+20) |" in md
    assert "## Table 5: the criteria Claude alone misses" in md  # the baseline met criteria 5-10 in no run
    assert "1.5×" in md  # 30 s against 20 s
    assert "| plug:write-prd ×2 |" in md.replace("| `acme` | T01 | 2/2 ", "| ")
    assert "Judge USD (billed)" in md and "Costs and latencies are comparable" in md
    assert "pairwise" not in md.lower() and "Position bias" not in md
    assert not (jdir / "position_bias.json").exists()
    figures = sorted(f.name for f in (root / "results" / "test" / "figures").iterdir())
    # No stars figure under 3 repos with stars; no skills-forced figure without forced runs.
    assert figures == ["0-verdict.svg", "1-pm-index.svg", "2-task-heatmap.svg", "3-quality-vs-cost.svg",
                       "4-trigger-vs-gain.svg", "7-gain-by-task.svg"]  # fmt: skip
    gains = read_csv(jdir / "task_gains.csv")
    assert {(g["task"], float(g["gain"])) for g in gains} == {("T01", 2.0), ("T12", 2.0)}
    runs_csv = read_csv(root / "results" / "test" / "runs.csv")
    base = [r for r in runs_csv if r["arm"] == "baseline"]
    assert {r["invoked"] for r in base} == {"0"}  # Claude Code's own skills never count
    cost = read_csv(jdir / "eval_cost.csv")
    assert cost[-1]["task"] == "TOTAL" and float(cost[-1]["judge_usd"]) == pytest.approx(0.008)
    readme = (root / "README.md").read_text()
    assert "\nold\n" not in readme and "acme/pm" in readme
    # The figures and the full summary are linked from the README, Table 1 between figures 1 and 2.
    for name in ("1-pm-index", "2-task-heatmap", "3-quality-vs-cost", "4-trigger-vs-gain"):
        assert (root / "results" / "test" / "figures" / f"{name}.svg").is_file()
    for name in ("1-pm-index", "2-task-heatmap", "4-trigger-vs-gain"):
        assert f'src="results/test/figures/{name}.svg"' in readme
    # No repo exceeds a guardrail: quality vs cost is an appendix link, not a main-body figure (PRD §5.6).
    assert 'src="results/test/figures/3-quality-vs-cost.svg"' not in readme
    assert "Appendix: quality against cost" in readme and "](results/test/figures/3-quality-vs-cost.svg)" in readme
    assert readme.index("1-pm-index") < readme.index("**Table 1: per repo**") < readme.index("2-task-heatmap")
    assert "](results/test/summary.md)" in readme

    # Pairwise is an option: on, it adds two calls per pair and a secondary section.
    paired = {**CONFIG, "judge": {**CONFIG["judge"], "pairwise": True}}
    result = judge.judge_edition("test", tasks, paired, root=root, call=pairwise_judge(seen), judge_dir=root / "judge")
    assert result == {"calls": 16, "errors": 0, "answers": 8, "pairs": 4}
    assert {p["verdict"] for p in read_csv(jdir / "pairs.csv")} == {"win"}
    summarize.summarize("test", [c], paired, root=root)
    md = (root / "results" / "test" / "summary.md").read_text()
    assert "## Secondary: pairwise comparison" in md and "| `acme/pm` | 100% [100, 100] | 4 |" in md
    assert "Position bias of the judge" in md
    # Switched off again, the stale pairs.csv of that pass is not read.
    judge.judge_edition("test", tasks, CONFIG, root=root, call=rubric_judge(seen), judge_dir=root / "judge")
    summarize.summarize("test", [c], CONFIG, root=root)
    assert "pairwise" not in (root / "results" / "test" / "summary.md").read_text().lower()


def test_judge_failures_are_counted_not_cached(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    run.run_arm(None, tasks, "t2", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    run.run_arm(c, tasks, "t2", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)

    def broken(prompt):
        if "Better" in prompt:
            raise openrouter.BilledError("bad", 0.003)
        return {"text": "no json here", "cost_usd": 0.001}

    result = judge.judge_edition("t2", tasks, CONFIG, root=root, call=broken, judge_dir=root / "judge")
    assert result["errors"] == 2
    jdir = root / "results" / "t2" / "judges" / "vendor--judge-1"
    ledger = (jdir / "judge_ledger.jsonl").read_text().splitlines()
    assert len(ledger) == 2 and sum(json.loads(x)["cost_usd"] for x in ledger) == pytest.approx(0.004)
    # A reply that parses as JSON but holds no usable verdict is not cached either.
    judge.judge_edition("t2", tasks, CONFIG, root=root, call=lambda p: {"text": '{"met": 3}'}, judge_dir=root / "judge")
    assert list((jdir / "cache").iterdir()) == []
    assert {r["score"] for r in read_csv(jdir / "rubric.csv")} == {""}
    assert len((jdir / "judge_ledger.jsonl").read_text().splitlines()) == 4  # every paid call is in the ledger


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
        return {
            "choices": [{"message": {"content": "{}"}}],
            "usage": {"cost": 0.01, "prompt_tokens": 5, "completion_tokens": 2},
            "model": "v/m",
        }

    out = openrouter.chat("sys", "hello", "v/m", send=send)
    assert out == {"text": "{}", "cost_usd": 0.01, "input_tokens": 5, "output_tokens": 2, "served_model": "v/m"}
    assert sent[0]["temperature"] == 0 and sent[0]["provider"] == {"data_collection": "deny"}
    with pytest.raises(openrouter.BilledError):
        openrouter.chat("s", "p", "v/m", send=lambda b: {"error": "x", "usage": {"cost": 0.02}})


def test_calibration_sheet_and_score(workspace, tmp_path, monkeypatch):
    from harness import calibrate

    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01", "T12"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "cal", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition("cal", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    with pytest.raises(SystemExit, match="only 8 judged answers"):
        calibrate.sample("cal", tasks, "vendor/judge-1", n=30, root=root)
    out = calibrate.sample("cal", tasks, "vendor/judge-1", n=4, root=root)
    sheet = Path(out["sheet"]).read_text()
    assert sheet.count("## Item") == 4 and sheet.count("Met (y/n): ") == 40
    assert "write-prd" not in sheet and "acme" not in sheet and "skill" not in sheet.split("### Answer")[1]
    key = json.loads(Path(out["key"]).read_text())
    assert {it["arm"] for it in key["items"]} == {"acme", "baseline"}  # every arm, baseline included
    # The person agrees with the judge everywhere but once: criterion 1 of item 1, met for the judge.
    marks = []
    for it in key["items"]:
        for ci, bit in enumerate(it["judge"], start=1):
            agree = not (it["item"] == 1 and ci == 1)
            marks.append(("y" if bit == "1" else "n") if agree else ("n" if bit == "1" else "y"))
    parts = sheet.split("Met (y/n): ")
    filled = parts[0] + "".join(f"Met (y/n): {m}{rest}" for m, rest in zip(marks, parts[1:], strict=True))
    Path(out["sheet"]).write_text(filled)
    result = calibrate.score("cal", "vendor/judge-1", root=root)
    assert result["criteria_labelled"] == 40 and result["answers_labelled"] == 4
    assert result["agreement"] == pytest.approx(39 / 40) and result["judge_lenient"] == 1
    assert result["judge_strict"] == 0 and result["mean_score_gap"] == pytest.approx(0.25)
    assert result["within_one_point"] == 1.0
    assert result["passes"] is False  # above 80 %, but under 20 answers
    # The summary reports it: scored, then stale once a rubric changes.
    from harness.summarize import _human_note

    state = calibrate.status("cal", "vendor/judge-1", tasks, root=root)
    assert state["status"] == "scored" and state["agreement"] == pytest.approx(39 / 40)
    assert "same call on 98%" in _human_note(state)[1] and "read the scores with care" in _human_note(state)[1]
    changed = [dataclasses.replace(tasks[0], rubric=[*tasks[0].rubric[:-1], "Something else."]), tasks[1]]
    assert calibrate.status("cal", "vendor/judge-1", changed, root=root)["status"] == "stale"
    assert calibrate.status("cal", "vendor/other", tasks, root=root)["status"] == "not drawn"
    assert "not done" in _human_note({"status": "not drawn"})[1]
    assert calibrate.kappa([True, False], [True, False]) == 1.0
    one = "## Item 3\n**C2.** x\n\nMet (y/n): yes\n**C3.** y\n\nMet (y/n): maybe\n"
    assert calibrate.read_sheet(one) == {(3, 2): True}


def test_claude_judge_runs_on_the_account(monkeypatch):
    from harness import claude_judge

    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-should-not-be-used")
    seen = {}

    def runner(cmd, **kw):
        seen.update(cmd=cmd, **kw)

        class Done:
            returncode = 0
            stderr = ""
            stdout = json.dumps(
                {
                    "result": '{"winner": "A"}',
                    "total_cost_usd": 0.01,
                    "is_error": False,
                    "usage": {"input_tokens": 3, "cache_read_input_tokens": 100, "output_tokens": 20},
                    "modelUsage": {"claude-opus-5-5": {}},
                }
            )

        return Done()

    out = claude_judge.chat("sys", "the prompt", "claude-opus-5-5", runner=runner)
    assert out == {
        "text": '{"winner": "A"}',
        "cost_usd": 0.01,
        "input_tokens": 103,
        "output_tokens": 20,
        "served_model": "claude-opus-5-5",
    }
    assert "ANTHROPIC_API_KEY" not in seen["env"]  # the subscription, never an API key
    assert seen["input"] == "the prompt"
    cmd = seen["cmd"]
    assert cmd[:4] == ["claude", "-p", "--model", "claude-opus-5-5"]
    assert cmd[cmd.index("--tools") + 1] == "" and "--strict-mcp-config" in cmd


def test_claude_judge_errors_and_aliases():
    from harness import claude_judge

    class Bad:
        returncode = 1
        stdout = "not json"
        stderr = "boom"

    with pytest.raises(RuntimeError, match="no JSON"):
        claude_judge.chat("s", "p", "claude-opus-5-5", runner=lambda *a, **k: Bad())

    class Err:
        returncode = 0
        stderr = ""
        stdout = json.dumps({"is_error": True, "result": "Claude usage limit reached"})

    with pytest.raises(RuntimeError, match="usage limit"):
        claude_judge.chat("s", "p", "claude-opus-5-5", runner=lambda *a, **k: Err())
    for bad in ("opus", "sonnet", "claude-opus"):
        with pytest.raises(SystemExit):
            claude_judge.check_model(bad)
    claude_judge.check_model("claude-haiku-4-5-20251001")
    assert judge.provider("claude-opus-5-5") == "claude" and judge.provider("openai/x") == "openrouter"


def test_summary_labels_claude_judge_cost_as_estimate(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "cj", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    config = {**CONFIG, "judge": {"model": "claude-opus-5-5"}}

    def fake(prompt):
        if "<answer_a>" in prompt:
            return {"text": '{"winner": "tie"}', "cost_usd": 0.01}
        return {"text": quoting_reply(prompt, 10), "cost_usd": 0.01}

    judge.judge_edition("cj", tasks, config, root=root, call=fake, judge_dir=root / "judge")
    summarize.summarize("cj", [c], config, root=root)
    md = (root / "results" / "cj" / "judges" / "claude-opus-5-5" / "summary.md").read_text()
    assert "Judge USD (API-equiv.)" in md and "not money billed" in md
    assert "no temperature setting" in md and "same-family judging" in md  # how the Claude judge samples


# ── runner rules (PRD §5.2) ───────────────────────────────────────────────────


def scripted_eval(tmp_path, script):
    """A fake claude plugin eval whose runs follow ``script``: a list of (error, trace kwargs) per call."""
    calls = []

    def call(cmd, cwd=None, env=None):
        calls.append(cmd)
        case = cmd[cmd.index("--case") + 1]
        raw = Path(cmd[cmd.index("--json") + 1])
        runs = []
        for i, (error, kw) in enumerate(script[len(calls) - 1]):
            d = tmp_path / "tmp" / f"claude-eval-s{len(calls)}-{i}" / "out"
            d.mkdir(parents=True)
            (d / "trace.jsonl").write_text(trace_lines(**kw))
            runs.append({"tracePath": str(d / "trace.jsonl"), "error": error, "costUsd": 0.1, "durationSeconds": 5})
        raw.write_text(json.dumps({"claudeVersion": "2.1.331", "cases": [{"name": case, "arms": {"with": runs}}]}))

    return call, calls


OK = (None, {"answer": "A fine answer to the brief."})


def test_task_failure_is_kept_as_a_loss_and_infra_is_rerun(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    script = [
        [
            ("timed out after 600s", {"answer": "partial"}),
            (None, {"is_error": True, "subtype": "error_during_execution", "answer": "boom"}),
            OK,
        ],
        [OK],
    ]
    call, calls = scripted_eval(tmp_path, script)
    rep = run.run_arm(None, [task], "r1", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    assert rep["T01"] == {"kept": 1, "failed": 1, "infra": 1, "limit": 0}
    metas = sorted((root / "runs" / "r1" / "baseline" / "T01").glob("*.json"), key=lambda p: int(p.stem))
    statuses = [json.loads(p.read_text())["status"] for p in metas]
    assert statuses == ["failed", "ok"]
    assert (root / "outputs" / "r1" / "baseline" / "T01" / "1.md").read_text() == ""  # a failed run has no answer
    attempts = (root / "runs" / "r1" / "baseline" / "T01" / "attempts.jsonl").read_text().splitlines()
    assert len(attempts) == 1 and json.loads(attempts[0])["kind"] == "unknown"  # rerun, not scored yet
    # The next call asks only for the one missing run.
    run.run_arm(None, [task], "r1", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    assert calls[1][calls[1].index("--runs") + 1] == "1"


def test_repeated_infra_failures_end_as_a_failed_run(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    boom = ("hook crashed", {"answer": ""})
    call, _ = scripted_eval(tmp_path, [[boom], [boom], [boom]])
    for _ in range(3):
        rep = run.run_arm(
            None, [task], "r2", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call
        )
    assert rep["T01"]["failed"] == 1  # third time: scored, not retried forever


def test_plugins_missing_from_init_are_rerun(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = scripted_eval(tmp_path, [[(None, {"answer": "x", "init_plugins": ["bench-host"]})]])
    rep = run.run_arm(c, [task], "r3", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    assert rep["T01"]["infra"] == 1 and rep["T01"]["kept"] == 0
    assert "plugins not loaded: plug" in (root / "runs" / "r3" / "acme" / "T01" / "attempts.jsonl").read_text()


def test_usage_limit_from_api_status(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = scripted_eval(
        tmp_path, [[(None, {"is_error": True, "subtype": "error", "answer": "x", "api_error_status": 429})]]
    )
    rep = run.run_arm(None, [task], "r4", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    assert rep["stopped"] == "usage limit" and rep["T01"]["limit"] == 1


def test_stale_runs_are_set_aside_and_rerun(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, calls = scripted_eval(tmp_path, [[OK], [OK]])
    run.run_arm(None, [task], "r5", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    other = {**EXECUTOR, "max_turns": 99}  # a setting the run depends on
    run.run_arm(None, [task], "r5", other, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    assert len(calls) == 2
    d = root / "runs" / "r5" / "baseline" / "T01"
    assert [p.name for p in d.glob("*.json")] == ["1.json"]
    [stale] = list((d / "stale").iterdir())
    assert {p.name for p in stale.iterdir()} >= {"1.json", "1.jsonl", "1.answer.md"}


def test_raw_result_from_a_previous_call_is_never_reread(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = scripted_eval(tmp_path, [[OK]])
    run.run_arm(
        None,
        [task],
        "r6",
        EXECUTOR,
        2,
        cache=tmp_path / "c",
        build=tmp_path / "b",
        root=root,
        call=lambda cmd, cwd=None, env=None: (call(cmd), None)[1],
    )
    rep = run.run_arm(
        None,
        [task],
        "r6",
        EXECUTOR,
        2,
        cache=tmp_path / "c",
        build=tmp_path / "b",
        root=root,
        call=lambda cmd, cwd=None, env=None: None,
    )  # writes nothing this time
    assert rep["T01"]["error"] == "claude plugin eval wrote no result"
    assert len(list((root / "runs" / "r6" / "baseline" / "T01").glob("*.json"))) == 1


def test_failed_runs_score_zero_without_a_judge_call(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = scripted_eval(tmp_path, [[OK], [("max_turns reached", {"answer": "", "init_plugins": ["plug"]})]])
    run.run_arm(None, [task], "r7", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    run.run_arm(c, [task], "r7", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    seen = []

    def fake(prompt):
        seen.append(prompt)
        return {"text": quoting_reply(prompt, 10), "cost_usd": 0.01}

    judge.judge_edition("r7", [task], CONFIG, root=root, call=fake, judge_dir=root / "judge")
    jdir = root / "results" / "r7" / "judges" / "vendor--judge-1"
    assert len(seen) == 1  # only the baseline's rubric call
    rows = {r["arm"]: r for r in read_csv(jdir / "rubric.csv")}
    assert {a: r["score"] for a, r in rows.items()} == {"acme": "0", "baseline": "10"}
    assert rows["acme"]["judged"] == "False"


def test_real_repo_trace_is_kept_ok(workspace, tmp_path, monkeypatch):
    """Regression: a real phuryn init event lists its 8 plugins and never the host."""
    import shutil as sh

    from harness import arms

    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    real = Path(__file__).parent / "fixtures" / "real_phuryn_run.jsonl"
    d = tmp_path / "tmp" / "claude-eval-real" / "out"
    d.mkdir(parents=True)
    sh.copy(real, d / "trace.jsonl")
    run_entry = {"tracePath": str(d / "trace.jsonl"), "error": None, "costUsd": 0.13, "durationSeconds": 50}
    raw = {"claudeVersion": "2.1.331", "cases": [{"name": task.slug, "arms": {"with": [run_entry]}}]}
    names = [
        "pm-toolkit",
        "pm-product-strategy",
        "pm-product-discovery",
        "pm-market-research",
        "pm-data-analytics",
        "pm-marketing-growth",
        "pm-go-to-market",
        "pm-execution",
    ]
    key = {"task_hash": "h", "arm_fingerprint": "a", "executor_fingerprint": "e"}
    # That session also loaded three plugins of the machine's Claude Code build: refused, rerun.
    counts = run.keep_runs(raw, "real", "phuryn-pm-skills", task, key=key, model="m", expected_plugins=names, root=root)
    assert counts == {"kept": 0, "failed": 0, "infra": 1, "limit": 0}
    attempt = json.loads((root / "runs" / "real" / "phuryn-pm-skills" / "T01" / "attempts.jsonl").read_text())
    assert "unexpected plugins loaded: cc-plugin-agents-md" in attempt["error"]
    # The same session without them is kept.
    lines = []
    for line in real.read_text().splitlines():
        e = json.loads(line)
        if e.get("type") == "system" and e.get("subtype") == "init":
            e["plugins"] = [x for x in e["plugins"] if not x["name"].startswith("cc-plugin-")]
        lines.append(json.dumps(e))
    (d / "trace.jsonl").write_text("\n".join(lines) + "\n")
    counts = run.keep_runs(raw, "real", "phuryn-pm-skills", task, key=key, model="m", expected_plugins=names, root=root)
    assert counts == {"kept": 1, "failed": 0, "infra": 0, "limit": 0}
    meta = json.loads((root / "runs" / "real" / "phuryn-pm-skills" / "T01" / "1.json").read_text())
    assert meta["status"] == "ok" and meta["skills"] == ["pm-execution:create-prd"]
    assert arms.HOST_NAME not in meta["init_plugins"]
    assert list((root / "runs" / "real" / "phuryn-pm-skills" / "T01" / "raw").glob("*.json"))  # the eval's own result


def test_unknown_errors_escalate_per_call_not_per_run(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    boom = ("hook crashed", {"answer": ""})
    call, _ = scripted_eval(tmp_path, [[boom, boom, boom]])  # three failing runs in ONE call
    rep = run.run_arm(None, [task], "r8", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    assert rep["T01"] == {"kept": 0, "failed": 0, "infra": 3, "limit": 0}
    rows = (root / "runs" / "r8" / "baseline" / "T01" / "attempts.jsonl").read_text().splitlines()
    assert len({json.loads(x)["call"] for x in rows}) == 1


def test_known_infra_errors_are_never_scored(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    api = ("API error 503", {"answer": ""})
    call, _ = scripted_eval(tmp_path, [[api]] * 5)
    for _ in range(5):
        rep = run.run_arm(
            None, [task], "r9", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call
        )
    assert rep["T01"]["failed"] == 0 and rep["T01"]["infra"] == 1
    row = json.loads((root / "runs" / "r9" / "baseline" / "T01" / "attempts.jsonl").read_text().splitlines()[0])
    assert row["cost_usd"] == 0.1 and row["trace"].startswith("attempts/")


def test_claude_version_is_pinned_per_edition(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = scripted_eval(tmp_path, [[OK]])
    run.run_arm(
        None,
        [task],
        "rv",
        EXECUTOR,
        1,
        cache=tmp_path / "c",
        build=tmp_path / "b",
        root=root,
        call=call,
        claude_version="2.1.331",
    )
    with pytest.raises(SystemExit, match=r"ran on 2\.1\.331"):
        run.run_arm(
            None,
            [task],
            "rv",
            EXECUTOR,
            1,
            cache=tmp_path / "c",
            build=tmp_path / "b",
            root=root,
            call=call,
            claude_version="2.1.400",
        )
    # Once `make claude-pinned` installed 2.1.331, run and judge put it first on PATH, once.
    env = {"PATH": "/usr/bin"}
    assert run.use_pinned_client("rv", root, environ=env) is None and env["PATH"] == "/usr/bin"
    client = root / ".cache" / "claude-2.1.331" / "node_modules" / ".bin"
    client.mkdir(parents=True)
    (client / "claude").write_text("#!/bin/sh\n")
    assert run.use_pinned_client("rv", root, environ=env) == client
    run.use_pinned_client("rv", root, environ=env)
    assert env["PATH"].split(":") == [str(client), "/usr/bin"]
    assert run.use_pinned_client("no-such-edition", root, environ=env) is None


def test_child_env_strips_behaviour_variables():
    from harness.env import child_env

    env = child_env(
        {"MAX_THINKING_TOKENS": "8000"},
        base={
            "PATH": "/bin",
            "CLAUDE_EFFORT": "xhigh",
            "MAX_THINKING_TOKENS": "31999",
            "ANTHROPIC_API_KEY": "k",
            "CLAUDECODE": "1",
        },
        drop_api_key=True,
    )
    assert env == {"PATH": "/bin", "MAX_THINKING_TOKENS": "8000", "DISABLE_AUTOUPDATER": "1"}


# ── summary rules (PRD §5.6, §5.7, §5.9) ──────────────────────────────────────


def _row(arm, wr, lo, hi, *, beats="yes", flags=(), secs=60.0):
    return {
        "arm": arm,
        "repo": arm,
        "win_rate": wr,
        "ci_low": lo,
        "ci_high": hi,
        "beats_baseline": beats,
        "flags": list(flags),
        "median_seconds": secs,
    }


def _grow(arm, g, lo, hi, *, beats="yes", flags=(), secs=60.0):
    return {"arm": arm, "repo": arm, "gain": g, "gain_low": lo, "gain_high": hi, "beats_baseline": beats,
            "flags": list(flags), "median_seconds": secs}  # fmt: skip


def test_ties_share_a_rank_and_picks_follow_the_prd():
    rows = summarize.tie_ranks(
        [_grow("a", 2.0, 1.0, 3.0), _grow("b", 1.5, 0.5, 2.5), _grow("c", 0.5, -0.5, 1.2, beats="tie")]
    )
    assert [(r["repo"], r["rank"]) for r in rows] == [("a", 1), ("b", 1), ("c", 1)]  # a overlaps b, b overlaps c
    assert summarize.picks(rows) == {"best_quality": "a = b"}
    # A cost flag: the best repo within the cost guardrail is named, and the fastest of the top group.
    flagged = summarize.tie_ranks([_grow("a", 3.0, 2.5, 3.5, flags=["cost"]), _grow("b", 1.0, 0.5, 1.5)])
    assert summarize.picks(flagged) == {
        "best_quality": "a",
        "best_quality_for_cost": "b",
        "fastest_at_equal_quality": "a",
    }
    # A latency flag only: still the best for the cost; never named fastest.
    slow = summarize.tie_ranks([_grow("a", 3.0, 2.5, 3.5, flags=["latency"], secs=400), _grow("b", 1.0, 0.5, 1.5)])
    assert summarize.picks(slow) == {
        "best_quality": "a",
        "best_quality_for_cost": "a",
        "fastest_at_equal_quality": "none",
    }
    assert summarize.picks(summarize.tie_ranks([_grow("a", 0.5, -0.3, 1.3, beats="tie")])) == {"best_quality": "none"}


def test_summary_keeps_failed_runs_and_counts_reruns(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    slow_fail = ("timed out after 600s", {"answer": "", "init_plugins": ["plug"], "duration_ms": 600000, "cost": 0.9})
    api = ("API error 503", {"answer": "", "init_plugins": ["plug"]})
    ok_repo = (None, {"answer": "A fine answer from the repo.", "init_plugins": ["plug"]})
    call, _ = scripted_eval(tmp_path, [[OK, OK], [slow_fail, api], [ok_repo]])
    run.run_arm(None, [task], "s1", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    run.run_arm(c, [task], "s1", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    run.run_arm(c, [task], "s1", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition(
        "s1",
        [task],
        CONFIG,
        root=root,
        judge_dir=root / "judge",
        call=lambda p: {"text": quoting_reply(p, 10), "cost_usd": 0.0},
    )
    summarize.summarize("s1", [c], CONFIG, root=root, tasks=[task])
    runs_csv = read_csv(root / "results" / "s1" / "runs.csv")
    assert {r["status"] for r in runs_csv if r["arm"] == "acme"} == {"ok", "failed"}
    [row] = read_csv(root / "results" / "s1" / "judges" / "vendor--judge-1" / "repos.csv")
    assert row["failed_runs"] == "1" and float(row["p90_seconds"]) == 600.0
    cost = read_csv(root / "results" / "s1" / "judges" / "vendor--judge-1" / "eval_cost.csv")
    assert cost[-1]["reruns"] == "1" and float(cost[-1]["reruns_usd_api_equiv"]) == pytest.approx(0.1)


def test_cost_guardrail_uses_fresh_tokens_not_cache_rereads():
    base = [
        {
            "arm": "baseline",
            "tokens_fresh": 10000,
            "seconds": 60,
            "invoked": 0,
            "task": "T01",
            "run": 1,
            "usd_api_equiv": 0.1,
            "status": "ok",
            "tokens_in": 2,
            "tokens_out": 5000,
            "tokens_cache_read": 6000,
        }
    ]
    # A repo that re-reads a big cached prefix on 3 turns: cache reads 60k, fresh tokens only 2×.
    repo = [
        {
            "arm": "r",
            "tokens_fresh": 20000,
            "seconds": 70,
            "invoked": 1,
            "task": "T01",
            "run": 1,
            "usd_api_equiv": 0.2,
            "status": "ok",
            "tokens_in": 2,
            "tokens_out": 6000,
            "tokens_cache_read": 60000,
        }
    ]
    [row] = summarize.repo_table(base + repo, [], [], {"guardrails": {"cost_multiplier": 3}})
    assert row["token_overhead"] == 2.0 and row["flags"] == []


def test_judge_cache_survives_corruption(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, [task], "jc", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)

    def ok(prompt):
        return {"text": quoting_reply(prompt, 10, winner="A"), "cost_usd": 0.0}

    judge.judge_edition("jc", [task], CONFIG, root=root, call=ok, judge_dir=root / "judge")
    cache = root / "results" / "jc" / "judges" / "vendor--judge-1" / "cache"
    for f in cache.iterdir():
        f.write_text("")  # truncated by a crash or a full disk
    result = judge.judge_edition("jc", [task], CONFIG, root=root, call=ok, judge_dir=root / "judge")
    assert result["errors"] == 0 and all(f.read_text() for f in cache.iterdir())


def test_runs_from_different_claude_versions_are_flagged(workspace, tmp_path, monkeypatch, capsys):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, [task], "jv", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    meta = root / "runs" / "jv" / "acme" / "T01" / "1.json"
    meta.write_text(meta.read_text().replace('"2.1.331"', '"2.1.400"'))
    judge.judge_edition("jv", [task], CONFIG, root=root, judge_dir=root / "judge", call=rubric_judge())
    summarize.summarize("jv", [c], CONFIG, root=root, tasks=[task])
    assert "several Claude Code versions" in (root / "results" / "jv" / "summary.md").read_text()
    # With the optional pairwise comparison, such runs are never paired.
    paired = {**CONFIG, "judge": {**CONFIG["judge"], "pairwise": True}}
    result = judge.judge_edition("jv", [task], paired, root=root, judge_dir=root / "judge", call=pairwise_judge())
    assert result["pairs"] == 0
    assert "not paired: Claude Code 2.1.400 vs baseline 2.1.331" in capsys.readouterr().err


def test_calibration_skips_answers_no_judge_read(workspace, tmp_path, monkeypatch):
    from harness import calibrate

    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    fail = ("max_turns reached", {"answer": "", "init_plugins": ["plug"]})
    call, _ = scripted_eval(
        tmp_path, [[OK, OK], [fail, (None, {"answer": "An answer from the repo.", "init_plugins": ["plug"]})]]
    )
    run.run_arm(None, [task], "jk", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    run.run_arm(c, [task], "jk", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition("jk", [task], CONFIG, root=root, judge_dir=root / "judge", call=rubric_judge())
    rows = read_csv(root / "results" / "jk" / "judges" / "vendor--judge-1" / "rubric.csv")
    assert sorted(r["judged"] for r in rows) == ["False", "True", "True", "True"]
    with pytest.raises(SystemExit, match="only 3 judged answers"):
        calibrate.sample("jk", [task], "vendor/judge-1", n=4, root=root)


def test_position_bias_counts_same_slot_and_disagreements():
    from harness import stats

    pairs = [
        {"first": "A", "second": "B", "judged": "True"},  # agree: win
        {"first": "A", "second": "A", "judged": "True"},  # same slot
        {"first": "tie", "second": "B", "judged": "True"},  # disagree
        {"first": "tie", "second": "tie", "judged": "True"},  # agree: tie
        {"first": "B", "second": "A", "judged": "False"},  # decided without a judge: left out
        {"first": "", "second": "A", "judged": "True"},  # a failed call: left out
    ]
    bias = stats.position_bias(pairs)
    assert bias == {
        "judged_pairs": 4,
        "same_slot": 1,
        "same_slot_rate": 0.25,
        "disagreement": 2,
        "disagreement_rate": 0.5,
    }


def test_held_out_tasks_stay_private_and_aggregate(workspace, tmp_path, monkeypatch):
    import shutil as sh

    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    private = tmp_path / "private"
    private.mkdir()
    sh.copytree(FIXTURE_TASKS / "T12-genai-feature-spec", private / "T12-genai-feature-spec")
    public_root = tmp_path / "public"
    public_root.mkdir()
    sh.copytree(FIXTURE_TASKS / "T01-prd-from-brief", public_root / "T01-prd-from-brief")
    tasks = load_tasks(public_root, private=private)
    assert [(t.id, t.held_out) for t in tasks] == [("T01", False), ("T12", True)]
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "ho", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    # Held-out traces and answers quote the brief: never in the public folders.
    assert (root / "runs-private" / "ho" / "acme" / "T12" / "1.json").is_file()
    assert (root / "outputs-private" / "ho" / "acme" / "T12" / "1.md").is_file()
    assert not (root / "runs" / "ho" / "acme" / "T12").exists()

    judge.judge_edition("ho", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    jdir = root / "results" / "ho" / "judges" / "vendor--judge-1"
    assert any((jdir / "cache-private").iterdir()) and any((jdir / "cache").iterdir())
    assert {r["task"] for r in read_csv(jdir / "rubric.csv")} == {"T01"}  # public rows only
    assert {r["task"] for r in read_csv(jdir / "private" / "rubric.csv")} == {"T12"}
    summarize.summarize("ho", [c], CONFIG, root=root, tasks=tasks)
    md = (root / "results" / "ho" / "summary.md").read_text()
    assert "| Repo | T01 | held-out |" in md and "T12" not in md
    assert "## Public and held-out tasks" in md and "| `acme/pm` | +20 | +20 | no |" in md
    assert "| `acme/pm` | 60 (+20) | +20 |" in md  # the held-out column shows the pooled gain only
    assert "T12" not in (jdir / "criteria.csv").read_text() and "T12" not in (jdir / "task_gains.csv").read_text()
    # No public file names the held-out task: runs.csv and the judge's ledger split into private/.
    public = [f for f in (root / "results").rglob("*") if f.is_file()
              and "private" not in f.parts and "cache-private" not in f.parts]  # fmt: skip
    leaks = [str(f.relative_to(root)) for f in public if "T12" in f.read_text(errors="replace")]
    assert leaks == []
    assert "T12" in (root / "results" / "ho" / "private" / "runs.csv").read_text()
    assert "T12" in (jdir / "private" / "judge_ledger.jsonl").read_text()
    cost = read_csv(jdir / "eval_cost.csv")
    assert [r["task"] for r in cost] == ["T01", "held-out", "TOTAL"] and cost[1]["judge_calls"] == "2"
    cost = read_csv(jdir / "eval_cost.csv")
    assert [r["task"] for r in cost] == ["T01", "held-out", "TOTAL"]
    with pytest.raises(DataError, match="already used"):
        sh.copytree(FIXTURE_TASKS / "T01-prd-from-brief", private / "T01-prd-from-brief")
        load_tasks(public_root, private=private)


def test_jev_pairwise_and_rubric_mapping():
    from harness import jev

    sent = []

    def send(body):
        sent.append(body)
        if "preference" in body["questions"]:
            return {"answers": {"preference": {"score": 0.8}}, "usage": {"cost": 0.004}, "model": "typesafe/jev-1.14"}
        return {"answers": {f"c{i}": {"score": 0.9 if i < 7 else 0.2} for i in range(1, 9)}, "usage": {"cost": 0.01}}

    pair = {"kind": "pairwise", "item": {"brief": "b", "rubric": "1. x", "answer_a": "a", "answer_b": "c"}}
    out = jev.call(pair, "typesafe/jev-1.14", send=send)
    assert json.loads(out["text"])["winner"] == "A" and out["cost_usd"] == 0.004 and not out["long_context"]
    assert (
        sent[0]["state"]["answer_b"] == "c" and sent[0]["questions"]["preference"]["criteria"][2] == "neither is better"
    )
    rub = {"kind": "rubric", "item": {"brief": "b", "criteria": [f"crit {i}" for i in range(8)], "answer": "a"}}
    assert json.loads(jev.call(rub, "typesafe/jev-1.14", send=send)["text"])["met"] == [True] * 6 + [False] * 2
    for score, winner in ((2.0, "tie"), (1.49, "A"), (2.51, "B")):
        reply = {"answers": {"preference": {"score": score}}}
        assert json.loads(jev.call(pair, "m", send=lambda b, r=reply: r)["text"])["winner"] == winner
    with pytest.raises(openrouter.BilledError):
        jev.call(pair, "m", send=lambda b: {"answers": {}, "usage": {"cost": 0.003}})


def test_jev_judge_end_to_end(workspace, tmp_path, monkeypatch):
    from harness import jev

    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, [task], "jv2", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)

    def send(body):
        if "preference" in body["questions"]:
            better_a = "Better" in body["state"]["answer_a"]
            return {"answers": {"preference": {"score": 0.5 if better_a else 3.5}}, "usage": {"cost": 0.002}}
        return {"answers": {k: {"score": 1} for k in body["questions"]}, "usage": {"cost": 0.002}}

    monkeypatch.setattr(jev.openrouter, "post", lambda body, path=None: send(body))
    monkeypatch.setattr(jev.openrouter, "check_model", lambda m: None)
    result = judge.judge_edition("jv2", [task], CONFIG, model="typesafe/jev-1.14", root=root, judge_dir=root / "judge")
    assert result == {"calls": 2, "errors": 0, "answers": 2, "pairs": 0}
    jdir = root / "results" / "jv2" / "judges" / "typesafe--jev-1.14"
    assert {r["score"] for r in read_csv(jdir / "rubric.csv")} == {"10"}
    summarize.summarize("jv2", [c], CONFIG, root=root, tasks=[task], judge_model="typesafe/jev-1.14")
    md = (jdir / "summary.md").read_text()
    assert "decision model" in md and "0 of 2 of its calls (0%)" in md and "long-context mode" in md
    paired = {**CONFIG, "judge": {**CONFIG["judge"], "pairwise": True}}
    result = judge.judge_edition("jv2", [task], paired, model="typesafe/jev-1.14", root=root, judge_dir=root / "judge")
    assert result == {"calls": 4, "errors": 0, "answers": 2, "pairs": 1}
    [pair] = read_csv(jdir / "pairs.csv")
    assert pair["verdict"] == "win"


# ── diagnostic arms, baseline reuse, proxy check ──────────────────────────────


def test_skills_only_variant_drops_everything_but_skills(git_repo, tmp_path):
    from harness import arms

    repo, commit = git_repo
    (repo / "plug" / "hooks").mkdir()
    (repo / "plug" / "hooks" / "hooks.json").write_text("{}")
    c = Contestant(id="acme", repo="acme/pm", url=str(repo), commit=commit, mode="plugin", plugins=["plug"])
    v = arms.skills_only_variant(c, repo)
    assert (v.id, v.mode, v.skills) == ("acme--skills-only", "skills", ["plug/skills/write-prd"])
    info = arms.build_arm(v, repo, tmp_path / "arm")
    proxy = tmp_path / "arm" / "plugins" / "acme--skills-only"
    assert (proxy / "skills" / "write-prd" / "SKILL.md").is_file() and not (proxy / "hooks").exists()
    assert info["proxy"]


def test_skills_only_run_uses_the_repo_checkout(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = scripted_eval(tmp_path, [[(None, {"answer": "x", "init_plugins": ["acme--skills-only"]})]])
    rep = run.run_arm(
        c, [task], "so", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call, skills_only=True
    )
    assert rep["T01"]["kept"] == 1
    assert (root / "runs" / "so" / "acme--skills-only" / "T01" / "1.json").is_file()
    assert [p.name for p in (tmp_path / "c").iterdir()] == ["acme"]  # one checkout, shared


def test_baseline_runs_are_reused_across_editions(workspace, tmp_path, monkeypatch):
    root, _c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, calls = scripted_eval(tmp_path, [[OK, OK], [OK]])
    run.run_arm(
        None,
        [task],
        "e1",
        EXECUTOR,
        2,
        cache=tmp_path / "c",
        build=tmp_path / "b",
        root=root,
        call=call,
        claude_version="2.1.331",
    )
    rep = run.run_arm(
        None,
        [task],
        "e2",
        EXECUTOR,
        3,
        cache=tmp_path / "c",
        build=tmp_path / "b",
        root=root,
        call=call,
        claude_version="2.1.331",
        reuse_from="e1",
    )
    assert len(calls) == 2 and calls[1][calls[1].index("--runs") + 1] == "1"  # 2 reused, 1 new
    metas = [json.loads(p.read_text()) for p in sorted((root / "runs" / "e2" / "baseline" / "T01").glob("*.json"))]
    assert [m.get("reused_from") for m in metas][:2] == ["e1/1", "e1/2"]
    assert rep["T01"]["kept"] == 1
    # Another Claude Code version: nothing is reused.
    call2, calls2 = scripted_eval(tmp_path / "second", [[OK, OK]])
    run.run_arm(
        None,
        [task],
        "e3",
        EXECUTOR,
        2,
        cache=tmp_path / "c",
        build=tmp_path / "b",
        root=root,
        call=call2,
        claude_version="2.1.400",
        reuse_from="e1",
    )
    assert calls2[0][calls2[0].index("--runs") + 1] == "2"


def test_proxy_check_compares_bare_and_proxy(git_repo, tmp_path):
    from harness import proxycheck

    repo, commit = git_repo
    c = Contestant(
        id="acme", repo="acme/pm", url=str(repo), commit=commit, mode="skills", skills=["skills/roadmap", "skills/okrs"]
    )
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    seen = []

    def call(cmd, **kw):
        seen.append((cmd, kw))
        assert (Path(kw["cwd"]) / ".claude" / "skills" / "roadmap" / "SKILL.md").is_file()

        class Done:
            stdout = trace_lines(
                skills=["roadmap"] if len(seen) == 1 else [],
                init_skills=["dataviz", "roadmap", "okrs", "my-private-skill"],
            )

        return Done()

    bare = proxycheck.run_bare(c, repo, task, EXECUTOR, runs=2, out=tmp_path / "pc", call=call)
    assert seen[0][1]["input"] == task.prompt and "--setting-sources" in seen[0][0]
    proxy = [{"skills": ["acme:roadmap"], "skill_reads": []}] * 3
    result = proxycheck.compare(bare, proxy, ["roadmap", "okrs"], builtin={"dataviz"})
    assert result["bare_trigger_rate"] == 0.5 and result["proxy_trigger_rate"] == 1.0
    assert result["unexpected_skills_in_bare_run"] == ["my-private-skill"]
    with pytest.raises(SystemExit, match="ships plugins"):
        proxycheck.run_bare(
            Contestant(id="p", repo="p", url="u", commit=commit, mode="plugin", plugins=["plug"]),
            repo,
            task,
            EXECUTOR,
            runs=1,
            out=tmp_path / "x",
            call=call,
        )


def test_rubric_gain_and_hard_criteria():
    from harness import stats

    rubric = [
        {"arm": "baseline", "task": "T01", "run": "1", "score": "4", "max": "10", "criteria": "1111000000"},
        {"arm": "baseline", "task": "T01", "run": "2", "score": "5", "max": "10", "criteria": "1111100000"},
        {"arm": "acme", "task": "T01", "run": "1", "score": "7", "max": "10", "criteria": "1111111000"},
        {"arm": "acme", "task": "T01", "run": "2", "score": "6", "max": "10", "criteria": "1111110000"},
        {"arm": "acme", "task": "T01", "run": "3", "score": "", "max": "10", "criteria": ""},  # judge error: left out
        {"arm": "old", "task": "T01", "run": "1", "score": "4", "max": "8", "criteria": "11110000"},
    ]
    g = stats.gain(summarize.scores_by_task(rubric, "acme"), summarize.scores_by_task(rubric, "baseline"), draws=500)
    assert g["gain"] == 2.0 and g["gain_low"] is not None and g["runs_scored"] == 2
    assert summarize.scores_by_task(rubric, "old") == {"T01": [5.0]}  # rescaled to 10
    crit = summarize.criteria_rates(rubric)
    hard = summarize._hard_criteria(crit, [{"arm": "acme", "repo": "acme/pm"}], held=set())
    assert [(h["criterion"], h["baseline"]) for h in hard] == [(6, 0.0), (7, 0.0), (8, 0.0), (9, 0.0), (10, 0.0)]
    assert hard[0]["best"] == [("acme/pm", 1.0)] and hard[1]["best"] == [("acme/pm", 0.5)] and hard[-1]["best"] == []


def test_identical_answers_share_one_judge_call(workspace, tmp_path, monkeypatch):
    root, _ = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = scripted_eval(tmp_path, [[OK, OK, OK]])  # three baseline runs, the same answer
    run.run_arm(None, [task], "same", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    seen = []
    big = {**CONFIG, "judge": {**CONFIG["judge"], "concurrency": 3}}
    result = judge.judge_edition("same", [task], big, root=root, call=rubric_judge(seen), judge_dir=root / "judge")
    assert result["errors"] == 0 and len(seen) == 1  # one paid call, the two others read its cache entry
    jdir = root / "results" / "same" / "judges" / "vendor--judge-1"
    assert len((jdir / "judge_ledger.jsonl").read_text().splitlines()) == 1
    assert [p.suffix for p in (jdir / "cache").iterdir()] == [".json"]  # no temporary file left


def test_a_repo_added_later_runs_and_is_judged_alone(workspace, tmp_path, monkeypatch):
    """Adding a contestant to an edition: only its runs and its answers cost anything."""
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01", "T12"])

    def answers(host, case, i):  # the newcomer writes its own answers
        kw = answers_for(host, case, i)
        return {**kw, "answer": f"Better answer from the newcomer {i}."} if "beta" in str(host) else kw

    call, calls = fake_eval(tmp_path, answers)
    kw = {"cache": tmp_path / "c", "build": tmp_path / "b", "root": root, "call": call}
    for arm in (None, c):
        run.run_arm(arm, tasks, "inc", EXECUTOR, 2, **kw)
    judge.judge_edition("inc", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    summarize.summarize("inc", [c], CONFIG, root=root, tasks=tasks)

    newcomer = Contestant(id="beta", repo="beta/pm", url=c.url, commit=c.commit, mode="plugin", plugins=["plug"],
                          coverage={"T01": ["write-prd"], "T12": []})  # fmt: skip
    n = len(calls)
    for arm in (None, c):  # `make bench` again: every earlier run is still valid, nothing is called
        run.run_arm(arm, tasks, "inc", EXECUTOR, 2, **kw)
    assert len(calls) == n
    run.run_arm(newcomer, tasks, "inc", EXECUTOR, 2, **kw)
    assert len(calls) == n + 2 and all("/beta" in cmd[3] for cmd in calls[n:])  # one eval call per task
    seen = []
    judge.judge_edition("inc", tasks, CONFIG, root=root, call=rubric_judge(seen), judge_dir=root / "judge")
    assert len(seen) == 4  # the newcomer's 2 tasks × 2 runs; the others come from the cache
    summarize.summarize("inc", [c, newcomer], CONFIG, root=root, tasks=tasks)
    md = (root / "results" / "inc" / "summary.md").read_text()
    assert "`acme/pm`" in md and "`beta/pm`" in md and "**0 of 2 repos beat Claude alone.**" in md


def test_stale_verdicts_never_score_a_new_answer_or_rubric(workspace, tmp_path, monkeypatch, capsys):
    import shutil as sh

    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    folder = tmp_path / "tasks"
    sh.copytree(FIXTURE_TASKS / "T01-prd-from-brief", folder / "T01-prd-from-brief")
    tasks = load_tasks(folder)
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "st", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition("st", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    summarize.summarize("st", [c], CONFIG, root=root, tasks=tasks)
    assert "verdict(s) were given" not in (root / "results" / "st" / "summary.md").read_text()
    # A run replaced under the same number: its old verdict must not score the new answer.
    (root / "outputs" / "st" / "acme" / "T01" / "1.md").write_text("A different answer.\n")
    summarize.summarize("st", [c], CONFIG, root=root, tasks=tasks)
    md = (root / "results" / "st" / "summary.md").read_text()
    assert "1 verdict(s) were given on another answer, brief, rubric or judge prompt" in md
    assert "Kept runs with no usable score (acme 1)" in md
    # A revised rubric: every verdict on that task is stale until the judge runs again.
    rubric = folder / "T01-prd-from-brief" / "rubric.md"
    rubric.write_text(rubric.read_text().replace("1. ", "1. Strictly: ", 1))
    tasks = load_tasks(folder)
    summarize.summarize("st", [c], CONFIG, root=root, tasks=tasks, readme=True)
    assert "4 verdict(s) were given" in (root / "results" / "st" / "summary.md").read_text()
    assert "README not updated" in capsys.readouterr().err
    judge.judge_edition("st", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    summarize.summarize("st", [c], CONFIG, root=root, tasks=tasks)
    head = (root / "results" / "st" / "summary.md").read_text().split("## Table 1")[0]
    for known in ("⚠ The judge is a Claude model", "⚠ Human calibration: not done"):
        head = head.replace(known, "")
    assert "⚠" not in head  # no stale-verdict warning once the stale rows are gone


def test_diagnostic_arms_go_to_an_appendix(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "ap", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition("ap", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    out = summarize.summarize("ap", [], CONFIG, root=root, tasks=tasks)  # acme is not a listed contestant
    md = (root / "results" / "ap" / "summary.md").read_text()
    assert out == {"repos": 0, "beats": 0} and "**0 of 0 repos beat Claude alone.**" in md
    assert "## Appendix: diagnostic arms" in md and "| `acme` | 60 |" in md


def test_failed_runs_score_zero_even_without_a_verdict():
    runs = [{"arm": "a", "task": "T01", "run": "1", "status": "failed", "answer_hash": "x"},
            {"arm": "a", "task": "T01", "run": "2", "status": "ok", "answer_hash": "y"}]  # fmt: skip
    rows, counts = summarize.valid_verdicts([], runs, None)
    assert [(r["run"], r["score"]) for r in rows] == [("1", 0)] and counts == {"stale": 0, "unscored": {"a": 1}}


def test_a_text_judge_must_quote(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "q", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    no_quotes = lambda p: {"text": json.dumps({"met": [True] * 10, "reasoning": "x"}), "cost_usd": 0.001}  # noqa: E731
    result = judge.judge_edition("q", tasks, CONFIG, root=root, call=no_quotes, judge_dir=root / "judge")
    assert result["errors"] == 2  # unusable, ledgered, not cached: retried next pass


def test_length_limits_are_counted_not_judged():
    from harness.data import machine_met, rubric_checks

    crit, checks = rubric_checks(["Says no.", "Stays within 300 words. [check: words <= 5]"])
    assert crit == ["Says no.", "Stays within 300 words."] and checks == {1: ("max_words", 5)}
    assert machine_met(checks, "One two three four five.") == {1: True}
    assert machine_met(checks, "One two three four five six.") == {1: False}
    answer = "We say no to the launch on 3 March."
    job = {"kind": "rubric", "task": "T01", "arm": "a", "run": 1, "n_criteria": 2, "answer": answer, "strict": True,
           "machine": {1: False}, "text": json.dumps({"met": [True, True], "evidence": [answer, answer]})}  # fmt: skip
    _pairs, rows, _calls = judge.read_replies([job])
    assert rows[0]["criteria"] == "10" and rows[0]["score"] == 1  # the judge said met; the count says no


def test_claude_judge_error_keeps_its_cost():
    from harness import claude_judge

    def runner(cmd, **kw):
        class Done:
            returncode = 1
            stderr = ""
            stdout = json.dumps({"is_error": True, "subtype": "error_during_execution", "total_cost_usd": 0.04})

        return Done()

    with pytest.raises(openrouter.BilledError) as e:
        claude_judge.chat("s", "p", "claude-opus-5-5", runner=runner)
    assert e.value.cost_usd == 0.04


def test_baseline_reuse_never_copies_a_run_twice(workspace, tmp_path, monkeypatch):
    root, _ = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    run.run_arm(None, [task], "e1", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    key = run.run_key(task, json.loads((root / "runs" / "e1" / "baseline" / "arm.json").read_text())["fingerprint"],
                      run.executor_fingerprint(EXECUTOR))  # fmt: skip
    assert run.reuse_runs("e1", "e2", task, key, 2, claude_version="2.1.331", root=root) == 2
    assert run.reuse_runs("e1", "e2", task, key, 3, claude_version="2.1.331", root=root) == 1  # e1/3, not e1/1 again
    sources = [
        json.loads(f.read_text())["reused_from"]
        for f in sorted((root / "runs" / "e2" / "baseline" / "T01").glob("*.json"))
    ]
    assert sorted(sources) == ["e1/1", "e1/2", "e1/3"]
    with pytest.raises(SystemExit, match="its own runs"):
        run.reuse_runs("e2", "e2", task, key, 3, claude_version="2.1.331", root=root)


def test_judge_retest_measures_consistency(workspace, tmp_path, monkeypatch):
    from harness import retest

    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01", "T12"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "rt", EXECUTOR, 2, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition("rt", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    seen = []
    # Asked again on runs 1 only, the judge now meets one criterion more on the repo's answers.
    result = judge.judge_edition("rt", tasks, CONFIG, root=root, call=rubric_judge(seen, met_better=7),
                                 judge_dir=root / "judge", retest=2, first_runs=1)  # fmt: skip
    assert len(seen) == 4 and result["errors"] == 0  # 2 arms × 2 tasks × run 1, all called again (own cache key)
    out = retest.compare("rt", "vendor/judge-1", 2, root=root)
    assert out["answers"] == 4 and out["criteria"] == 40
    assert out["agreement"] == pytest.approx(38 / 40) and out["max_score_gap"] == 1 and out["within_one_point"] == 1.0
    summarize.summarize("rt", [c], CONFIG, root=root, tasks=tasks)
    md = (root / "results" / "rt" / "summary.md").read_text()
    assert "Judge consistency: asked again on 4 answers, the judge gave the same call on 95% of 40 criteria" in md


def test_a_repo_missing_tasks_is_flagged_and_keeps_the_readme(workspace, tmp_path, monkeypatch, capsys):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01", "T12"])
    call, _ = fake_eval(tmp_path, answers_for)
    run.run_arm(None, tasks, "mt", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    run.run_arm(c, tasks[:1], "mt", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition("mt", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    summarize.summarize("mt", [c], CONFIG, root=root, tasks=tasks, readme=True)
    md = (root / "results" / "mt" / "summary.md").read_text()
    assert "acme has no scored run on T12" in md and "README not updated" in capsys.readouterr().err


def test_a_revised_judge_prompt_makes_old_verdicts_stale(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01"])
    call, _ = fake_eval(tmp_path, answers_for)
    for arm in (None, c):
        run.run_arm(arm, tasks, "jp", EXECUTOR, 1, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call)
    judge.judge_edition("jp", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    monkeypatch.setattr(summarize, "JUDGE_DIR", root / "judge")
    summarize.summarize("jp", [c], CONFIG, root=root, tasks=tasks)
    assert "verdict(s) were given" not in (root / "results" / "jp" / "summary.md").read_text()
    prompt = root / "judge" / "rubric_prompt.md"
    prompt.write_text(prompt.read_text().replace("Rules:", "Rules (revised):"))
    summarize.summarize("jp", [c], CONFIG, root=root, tasks=tasks)
    assert (
        "2 verdict(s) were given on another answer, brief, rubric or judge prompt"
        in (root / "results" / "jp" / "summary.md").read_text()
    )


def test_a_partial_eval_result_is_rerun_not_dropped(workspace, tmp_path, monkeypatch):
    root, _ = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    [task] = load_tasks(FIXTURE_TASKS, ids=["T01"])
    d = tmp_path / "tmp" / "claude-eval-partial" / "out"
    d.mkdir(parents=True)
    (d / "trace.jsonl").write_text(trace_lines(answer="An answer to the brief."))
    one = {"tracePath": str(d / "trace.jsonl"), "error": None, "costUsd": 0.1, "durationSeconds": 30}
    raw = {"claudeVersion": "2.1.331", "partial": True, "partialReason": "cost_ceiling",
           "cases": [{"name": task.slug, "arms": {"with": [one]}}]}  # fmt: skip
    key = {"task_hash": "h", "arm_fingerprint": "a", "executor_fingerprint": "e"}
    counts = run.keep_runs(raw, "p", "baseline", task, key=key, model="m", expected_plugins=["bench-host"],
                           root=root, asked=3)  # fmt: skip
    assert counts == {"kept": 1, "failed": 0, "infra": 2, "limit": 0}
    attempt = json.loads((root / "runs" / "p" / "baseline" / "T01" / "attempts.jsonl").read_text())
    assert attempt["missing_runs"] == 2 and "cost_ceiling" in attempt["error"]


def test_forced_variant_keeps_the_repo_skill_names(git_repo, tmp_path):
    from harness import arms

    repo, commit = git_repo
    c = Contestant(id="acme", repo="acme/pm", url=str(repo), commit=commit, mode="skills",
                   skills=["skills/roadmap", "skills/okrs"], coverage={"T01": ["okrs"], "T12": []})  # fmt: skip
    v = arms.forced_variant(c)
    assert (v.id, v.mode, v.skills) == ("acme--forced", "skills", ["skills/roadmap", "skills/okrs"])
    info = arms.build_arm(v, repo, tmp_path / "arm")
    assert info["plugin_names"] == ["acme"]  # the proxy keeps the repo's name: same skill names as its arm
    # Installed exactly as in the repo's own arm: the same files, byte for byte, manifest included.
    assert arms.fingerprint(info) == arms.fingerprint(arms.build_arm(c, repo, tmp_path / "base"))
    assert arms.resolve_skills(info, ["okrs", "roadmap", "okrs"]) == ["acme:okrs", "acme:roadmap"]
    with pytest.raises(ValueError, match="no skill named 'nope'"):
        arms.resolve_skills(info, ["nope"])
    with pytest.raises(ValueError, match="no task has a mapped skill"):
        arms.forced_variant(dataclasses.replace(c, coverage={"T01": []}))


def test_skills_forced_arm_end_to_end(workspace, tmp_path, monkeypatch):
    root, c = workspace
    monkeypatch.setattr(run, "_remove_temp", lambda p: None)
    tasks = load_tasks(FIXTURE_TASKS, ids=["T01", "T12"])
    sent = []

    def answers(host, case, i):
        if "baseline" in str(host):
            return answers_for(host, case, i)
        forced = "--forced" in str(host)
        if forced:
            sent.append((host / "evals" / case / "prompt.md").read_text())
        return {
            "init_plugins": ["plug"],
            "answer": ("Better" if forced else "Plain") + f" answer {i}. No-shows are 11%.",
            "skills": ["plug:write-prd"] if forced else [],
            "init_skills": ["dataviz", "plug:write-prd"],
            "init_agents": ["general-purpose"],
            "duration_ms": 30000,
        }

    call, calls = fake_eval(tmp_path, answers)
    reports = {}
    for arm, forced in ((None, False), (c, False), (c, True)):
        reports[forced] = run.run_arm(arm, tasks, "fx", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b",
                                      root=root, call=call, forced=forced)  # fmt: skip
    # Only the task the repo maps a skill to runs, with the sentence before the unchanged brief.
    assert reports[True]["T12"] == {"kept": 0, "skipped": "no mapped skill"} and reports[True]["T01"]["kept"] == 3
    assert not (root / "runs" / "fx" / "acme--forced" / "T12").exists()
    line = "Before you answer, use the Skill tool to load the `plug:write-prd` skill, and follow it for this request."
    assert sent and sent[0].split("---\n\n", 1)[1] == line + "\n\n" + tasks[0].prompt
    meta = json.loads((root / "runs" / "fx" / "acme--forced" / "T01" / "1.json").read_text())
    assert meta["forced_skills"] == ["plug:write-prd"] and meta["task_hash"] == suites_hash(tasks[0])
    n = len(calls)
    run.run_arm(c, tasks, "fx", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b", root=root, call=call,
                forced=True)  # fmt: skip
    assert len(calls) == n  # resumes: the forced runs are kept, under their own key
    # The judge reads the brief without the sentence, blind.
    seen = []
    judge.judge_edition("fx", tasks, CONFIG, root=root, call=rubric_judge(seen), judge_dir=root / "judge")
    assert len(seen) == 3 * 2 + 3 * 2 + 3 and not any("use the Skill tool to load" in p for p in seen)
    out = summarize.summarize("fx", [c], CONFIG, root=root, tasks=tasks, readme=True)
    assert out["repos"] == 1  # the forced arm is not ranked with the repos
    md = (root / "results" / "fx" / "summary.md").read_text()
    section = md.split("## Skills forced: what the skills are worth when they run")[1].split("\n## ")[0]
    assert "| `acme/pm` | 1 | 100% | +20 [+20, +20]† | n/a (1 task) | 0.0 | +20 |" in section
    assert "† Fewer than 3 mapped tasks: no verdict" in section and "## Appendix" not in md
    forced_rows = read_csv(root / "results" / "fx" / "judges" / "vendor--judge-1" / "forced.csv")
    assert forced_rows[0]["arm"] == "acme--forced" and float(forced_rows[0]["forced_ran"]) == 1.0
    assert (root / "results" / "fx" / "figures" / "5-skills-forced.svg").is_file()
    readme = (root / "README.md").read_text()
    assert "**Skills forced: what the skills are worth when they run**" in readme
    assert readme.index("4-trigger-vs-gain") < readme.index("**Skills forced") < readme.index("5-skills-forced")
    assert "| 0/3 |" in section  # failed forced runs are shown
    assert "| `acme--forced` |" not in md  # Table 3 lists the arms as installed only
    cost = read_csv(root / "results" / "fx" / "judges" / "vendor--judge-1" / "eval_cost.csv")
    by_label = {r["task"]: r for r in cost}
    assert [r["task"] for r in cost][-3:] == ["TOTAL", "Diagnostic arms", "TOTAL, all arms"]
    assert int(by_label["Diagnostic arms"]["executor_runs"]) == 3  # the forced runs of T01
    assert int(by_label["TOTAL, all arms"]["executor_runs"]) == int(by_label["TOTAL"]["executor_runs"]) + 3
    assert '"Diagnostic arms" adds up the arms never ranked' in md

    # A task the map now covers but the forced arm never ran: the README waits.
    wider = dataclasses.replace(c, coverage={"T01": ["write-prd"], "T12": ["write-prd"]})
    (root / "README.md").write_text("# x\n<!-- results:start -->\nold\n<!-- results:end -->\n")
    summarize.summarize("fx", [wider], CONFIG, root=root, tasks=tasks, readme=True)
    assert "acme--forced has no scored run on T12" in (root / "results" / "fx" / "summary.md").read_text()
    assert "\nold\n" in (root / "README.md").read_text()
    # A task the map no longer covers: its forced runs are set aside and stop counting.
    narrower = dataclasses.replace(c, coverage={"T01": [], "T12": ["write-prd"]})
    run.run_arm(narrower, tasks, "fx", EXECUTOR, 3, cache=tmp_path / "c", build=tmp_path / "b", root=root,
                call=call, forced=True)  # fmt: skip
    assert not list((root / "runs" / "fx" / "acme--forced" / "T01").glob("*.json"))
    assert list((root / "runs" / "fx" / "acme--forced" / "T01" / "stale").glob("*/1.json"))
    judge.judge_edition("fx", tasks, CONFIG, root=root, call=rubric_judge(), judge_dir=root / "judge")
    summarize.summarize("fx", [narrower], CONFIG, root=root, tasks=tasks)
    rows = read_csv(root / "results" / "fx" / "judges" / "vendor--judge-1" / "forced.csv")
    assert rows[0]["tasks"] == "1" and rows[0]["runs"] == "3"  # T12 only


def suites_hash(task):
    from harness import suites

    return suites.task_hash(task)


# ── control arms (controls.yaml) ──────────────────────────────────────────────


def _controls_file(tmp_path, entries):
    p = tmp_path / "controls.yaml"
    p.write_text(yaml.safe_dump({"controls": entries}))
    return p


def test_controls_load_and_build(git_repo, tmp_path, monkeypatch):
    from harness import arms, data

    repo, commit = git_repo
    base = Contestant(id="acme", repo="acme/pm", url=str(repo), commit=commit, mode="plugin", plugins=["plug"],
                      raw={"id": "acme"})  # fmt: skip
    root = tmp_path / "bench"
    (root / "controls" / "placebo" / "p1" / ".claude-plugin").mkdir(parents=True)
    (root / "controls" / "placebo" / "p1" / ".claude-plugin" / "plugin.json").write_text('{"name": "p1"}\n')
    path = _controls_file(tmp_path, [
        {"id": "baseline-repeat", "kind": "baseline"},
        {"id": "acme--repeat", "kind": "repeat", "of": "acme"},
        {"id": "placebo-x", "kind": "placebo", "path": "controls/placebo", "plugins": ["p1"]},
    ])  # fmt: skip
    ctl = {c.id: c for c in data.load_controls(path, [base])}
    assert data.control_ids(path) == {"baseline-repeat", "acme--repeat", "placebo-x"}
    # Claude alone under its own id: nothing fetched, the host plugin only.
    assert arms.fetch(ctl["baseline-repeat"], tmp_path / "cache") is None
    info = arms.build_arm(ctl["baseline-repeat"], None, tmp_path / "b2")
    assert info["arm"] == "baseline-repeat" and info["plugins"] == []
    assert arms.fingerprint(info) == arms.fingerprint(arms.build_arm(None, None, tmp_path / "b1"))
    # A repeat is the repo installed exactly as in its own arm.
    rep = ctl["acme--repeat"]
    assert rep.raw["variant_of"] == "acme"
    assert arms.fingerprint(arms.build_arm(rep, repo, tmp_path / "r")) == arms.fingerprint(
        arms.build_arm(base, repo, tmp_path / "a")
    )
    # A placebo is a folder of this repo, used in place.
    monkeypatch.setattr(arms, "ROOT", root)
    folder = arms.fetch(ctl["placebo-x"], tmp_path / "cache")
    assert folder == (root / "controls" / "placebo").resolve()
    assert arms.build_arm(ctl["placebo-x"], folder, tmp_path / "p")["plugin_names"] == ["p1"]
    assert arms.neutral_folder("placebo-x").startswith("arm-") and "placebo" not in arms.neutral_folder("placebo-x")


def test_controls_reject_bad_entries(tmp_path):
    from harness import data

    for entry, msg in [
        ({"id": "x", "kind": "nope"}, "kind must be"),
        ({"id": "baseline", "kind": "baseline"}, "must be new"),
        ({"id": "r", "kind": "repeat", "of": "ghost"}, "'of' must name"),
        ({"id": "p", "kind": "placebo", "path": "../out", "plugins": ["a"]}, "path must be"),
        ({"id": "p", "kind": "placebo", "path": "controls/p", "plugins": []}, "plugins must list"),
    ]:
        with pytest.raises(data.DataError, match=msg):
            data.load_controls(_controls_file(tmp_path, [entry]), [])


def test_child_env_hands_prefixed_credentials_to_the_child_only():
    from harness.env import child_env

    base = {"PATH": "/bin", "PMSB_ANTHROPIC_API_KEY": "k", "PMSB_CLAUDE_CODE_OAUTH_TOKEN": "t", "SECRET": "x"}
    env = child_env(base=base)
    assert env["ANTHROPIC_API_KEY"] == "k" and env["CLAUDE_CODE_OAUTH_TOKEN"] == "t" and "SECRET" not in env
    assert "ANTHROPIC_API_KEY" not in child_env(base=base, drop_api_key=True)  # the judge: subscription only
    assert child_env(base={**base, "PMSB_JUDGE_ON_API_KEY": "1"}, drop_api_key=True)["ANTHROPIC_API_KEY"] == "k"
    assert child_env(base={**base, "ANTHROPIC_API_KEY": "own"})["ANTHROPIC_API_KEY"] == "own"


# ── tools-enabled control arms ────────────────────────────────────────────────


def test_artifacts_collected_only_from_the_eval_run_folder(tmp_path):
    from harness import artifacts

    root = tmp_path / "claude-eval-abc"
    cwd = root / "home" / "cwd"
    (cwd / "docs").mkdir(parents=True)
    (cwd / "docs" / "prd-template.md").write_text("# PRD\nThe plan.\n")
    (cwd / "manifest.json").write_text('{"agent": "file"}')  # a file named like the harness manifest
    (cwd / "calc.py").write_text("print(1)\n")  # code: listed, not judged
    (cwd / ".claude").mkdir()
    (cwd / ".claude" / "state.json").write_text("{}")
    (cwd / "chart.bin").write_bytes(b"\xff\xfe\x00")
    (cwd / "big.md").write_text("x" * (artifacts.MAX_FILE_BYTES + 1))
    (cwd / "link.md").symlink_to(tmp_path / "secret.md")
    (tmp_path / "secret.md").write_text("SECRET")
    trace = root / "out" / "trace.jsonl"
    trace.parent.mkdir(parents=True)
    trace.write_text("")
    assert artifacts.run_folder(str(cwd), str(trace)) == cwd
    assert artifacts.run_folder(".", str(trace)) is None  # never the machine's own folder
    assert artifacts.run_folder(str(tmp_path), str(trace)) is None  # outside the eval folder
    assert artifacts.run_folder(str(cwd), str(tmp_path / "elsewhere" / "out" / "trace.jsonl")) is None
    dest = tmp_path / "out" / "1.files"
    entries = {e["path"]: e for e in artifacts.collect(cwd, dest)}
    assert ".claude/state.json" not in entries
    assert entries["link.md"].get("error") and not entries["link.md"]["judged"]  # a link is never followed
    assert entries["big.md"].get("reason") == "too large" and entries["chart.bin"]["reason"] == "not text"
    assert not entries["calc.py"]["judged"] and entries["docs/prd-template.md"]["judged"]
    assert json.loads((dest / "manifest.json").read_text())  # the harness manifest, apart from the files
    text = artifacts.deliverable("My reply.", dest)
    assert text.startswith("My reply.") and "The plan." in text and '{"agent": "file"}' in text
    assert "prd-template" not in text and "SECRET" not in text and "print(1)" not in text
    assert artifacts.deliverable("My reply.", tmp_path / "none") == "My reply."


def test_tools_profile_keeps_the_ranking_fingerprint_and_grants_tools(tmp_path):
    from harness import data, run

    base = {"model": "m", "max_turns": 15, "timeout_seconds": 600, "allowed_tools": ["Read"], "env": {"A": "1"}}
    legacy = hashlib.sha256(
        json.dumps({k: base.get(k) for k in run.EXECUTOR_KEYS}, sort_keys=True).encode()
    ).hexdigest()
    assert run.executor_fingerprint(base) == legacy  # runs made before profiles existed stay valid
    config = {"executor": base, "executor_profiles": {"tools": {"allow_tools": ["Bash", "Write"], "max_turns": 30}}}
    c = Contestant(id="x--tools", repo="r", url="", commit="", mode="baseline", raw={"executor": "tools"})
    ex = data.executor_for(c, config)
    assert ex["max_turns"] == 30 and ex["model"] == "m" and run.executor_fingerprint(ex) != legacy
    cmd = run.command(tmp_path, "t01", 3, tmp_path / "raw.json", ex)
    assert cmd[cmd.index("--allow-tools") + 1 :][:2] == ["Bash", "Write"]
    assert "--allow-tools" not in run.command(tmp_path, "t01", 3, tmp_path / "raw.json", base)
    with pytest.raises(data.DataError, match=r"not in config\.yaml"):
        data.executor_for(dataclasses.replace(c, raw={"executor": "nope"}), config)


def test_tools_change_is_a_difference_of_gains():
    from harness import controls

    off_repo = {f"T{i:02d}": [5.0] for i in range(1, 13)}
    off_base = {t: [4.0] for t in off_repo}
    on_repo = {t: [7.0 + (0.1 if i % 2 else -0.1)] for i, t in enumerate(off_repo)}
    on_base = {t: [4.0] for t in off_repo}
    d = controls.tools_change(off_repo, off_base, on_repo, on_base)
    assert d["tasks"] == 12 and abs(d["change"] - 2.0) < 1e-9 and d["verdict"] == "yes"


def test_tools_runs_never_inherit_files_and_names_are_masked(workspace, tmp_path, monkeypatch):
    from harness import artifacts, run

    root, _c = workspace
    task = load_tasks(FIXTURE_TASKS, ids=["T01"])[0]
    out_d = root / "outputs" / "p" / "baseline--tools" / "T01"
    d = root / "runs" / "p" / "baseline--tools" / "T01"
    d.mkdir(parents=True)
    out_d.mkdir(parents=True)
    (d / "1.json").write_text(json.dumps({"task_hash": "old"}))
    (out_d / "1.md").write_text("old reply")
    (out_d / "1.files" / "files").mkdir(parents=True)
    (out_d / "1.files" / "manifest.json").write_text("[]")
    assert run.set_aside_stale("p", "baseline--tools", task, {"task_hash": "new"}, root) == 1
    assert not (out_d / "1.files").exists()  # moved with the run it belongs to
    assert any(p.name == "1.answer.files" for p in (d / "stale").rglob("*"))
    text, n = artifacts.mask("See github.com/acme/pm or acme-pm docs; acmeville stays.", ["acme/pm", "acme-pm"])
    assert n == 2 and "acme/pm" not in text and "acmeville" in text


def test_sandbox_ready_refuses_without_bubblewrap(monkeypatch):
    from harness import run

    monkeypatch.setattr(run.sys, "platform", "linux")
    monkeypatch.setattr(run.shutil, "which", lambda name: None)
    assert run.sandbox_ready() is False
    monkeypatch.setattr(run.sys, "platform", "win32")
    assert run.sandbox_ready() is False
    monkeypatch.setattr(run.sys, "platform", "darwin")
    assert run.sandbox_ready() is True


def test_controls_report_reads_every_tools_off_term(monkeypatch):
    from harness import controls
    from harness.data import load_config
    from harness.data import load_tasks as load_all

    seen = []
    real = controls.tools_change

    def spy(repo_off, base_off, repo_on, base_on, level=0.95):
        seen.append((len(repo_off), len(base_off)))
        return real(repo_off, base_off, repo_on, base_on, level)

    monkeypatch.setattr(controls, "tools_change", spy)
    monkeypatch.setattr(controls, "write_csv", lambda *a, **k: None)
    monkeypatch.setattr(controls.Path, "write_text", lambda *a, **k: None)
    monkeypatch.setattr(controls.Path, "mkdir", lambda *a, **k: None)
    controls.report("2026-12", load_config(), load_all())
    # alirezarezvani and phuryn (Table 1 runs) and mohitagw's sensitivity row read 12 tasks of
    # tools-off scores; mohitagw's primary term waits for its second set (not run yet).
    assert sorted(seen)[-6:] == [(12, 12)] * 6


def test_tools_answers_count_word_limits_per_piece_and_never_block(tmp_path):
    from harness import artifacts
    from harness.data import machine_met

    cwd = tmp_path / "claude-eval-x" / "home" / "cwd"
    cwd.mkdir(parents=True)
    os.mkfifo(cwd / "pipe.md")  # a named pipe must not hang the collection
    (cwd / "update.md").write_text("word " * 200)
    entries = {e["path"]: e for e in artifacts.collect(cwd, tmp_path / "1.files")}
    assert entries["pipe.md"].get("error") and entries["update.md"]["judged"]
    text = artifacts.deliverable("Saved the update to a file.", tmp_path / "1.files")
    parts = artifacts.pieces(text)
    assert len(parts) == 2 and parts[0] == "Saved the update to a file."
    checks = {8: ("max_words", 330)}
    assert machine_met(checks, text, parts) == {8: True}  # 200 words in the file, a short reply
    assert machine_met(checks, text) == {8: True}  # 205 words in all also fit here
    long_text = artifacts.deliverable("word " * 300, tmp_path / "1.files")
    assert machine_met(checks, long_text, artifacts.pieces(long_text)) == {8: True}  # each piece fits
    assert machine_met(checks, long_text) == {8: False}  # counted together, it would not
    assert artifacts.pieces("A plain reply.") == ["A plain reply."]

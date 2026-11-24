# pm-skills-benchmark

Does installing a popular product-management skills repo make Claude better at PM work than Claude with no skills at all?

> **Status: in development.** The method is written ([PRD](PRD.md)), the harness is being built ([plan](PLAN.md)). No results yet.

## 1. The result in one line

<!-- results:start -->
No results yet.
<!-- results:end -->

## 2. The question we ask

Popular PM skill repos collect tens of thousands of GitHub stars. Stars measure attention, not effect. This benchmark gives the same 12 realistic PM tasks to Claude with each repo installed, and to Claude with nothing installed, then compares the answers blind.

## 3. What we tested

The 10 most-starred public repos whose purpose includes PM skills for AI agents, each installed as its README says, at a pinned commit: see [`contestants.yaml`](contestants.yaml). The baseline is Claude Code with no skills installed.

## 4. Models used

To be filled for each edition: the Claude executor model and the judge model from another vendor, with exact IDs, dates and how each is paid for.

## 5. The 12 tasks

One realistic brief per task in [`tasks/`](tasks/). No brief names a skill, a framework or a repo: the agent decides on its own whether to use a skill.

## 6. How outputs are graded

- **Blind comparison (headline):** a judge from another vendor sees the brief, the criteria and two answers, A and B, without knowing which had a skill. Each pair is judged twice with the order swapped; the repo wins only if both orders agree.
- **Rubric score (0 to 8):** each answer alone against the task's 8 criteria, written before any run.
- **Human calibration:** the author labels 30 pairs by hand; the judge must agree on at least 80%.

## 7. Quality first

Quality leads. Cost and latency are measured for every repo and flagged only when a repo goes above 3× the baseline.

## 8. What this does not measure

Real team usage, other agents, other models, other languages. Slash commands (`/name`) are not tested: the agent never types them. MCP servers are off unless stated in `contestants.yaml`.

## 9. Reproduce it

```bash
pip install -r requirements-dev.txt
make ci          # offline: lint, tests, protocol data
make pilot       # 2 tasks × 3 arms × 3 runs (Claude Code ≥ 2.1.269, signed in)
make bench       # the full edition: runs, judging, summary, figures
```

Other judges grade the same answers into their own folder:

```bash
python -m harness judge --model openai/gpt-6.1-sol     # OpenRouter (OPENROUTER_API_KEY), billed
python -m harness judge --model typesafe/jev-1.14      # TypeSafe's Jev decision model, via OpenRouter
python -m harness summarize --model openai/gpt-6.1-sol
```

Diagnostics: `python -m harness run --skills-only` (each repo's skills without hooks, agents or commands), `python -m harness proxy-check --arm <id> --task T01` (does the generated proxy plugin change triggering?), `python -m harness calibrate sample` then `score` (judge vs human labels), `python -m harness run --baseline-from <edition>` (reuse matching baseline runs).

Every task is also a valid `claude plugin eval` case, so a maintainer can rerun one with the official command.

## 10. Editions and right of reply

None yet. Maintainers are notified before publication and their replies are linked here.

## 11. Disclosure

The author maintains a PM skills repo, [`ai-pm-skills`](https://github.com/alexandre-darmon/ai-pm-skills), which is not tested here. The harness in [`harness/`](harness/) is derived from that repo's evaluation scripts.

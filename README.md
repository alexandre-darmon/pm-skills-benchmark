<p align="center"><img src="docs/assets/banner.svg" alt="PM Skills Benchmark: does a PM skills repo make Claude better than Claude alone?" width="100%"></p>

# pm-skills-benchmark

Does installing a popular product-management skills repo make Claude better at PM work than Claude with no skills at all? The answer is one number per repo, the **PM Index** (0 to 100): the mean score of its answers on 12 PM tasks against strict criteria, next to Claude alone's.

> **Status: in development.** The method is written ([PRD](PRD.md)), the harness is being built ([plan](PLAN.md)). No results yet.

## 1. The result in one line

<!-- results:start -->
No results yet.
<!-- results:end -->

## 2. The question we ask

Popular PM skill repos collect tens of thousands of GitHub stars. Stars measure attention, not effect. This benchmark gives the same 12 realistic PM tasks to Claude with each repo installed, and to Claude with nothing installed, then scores every answer blind against strict criteria.

## 3. What we tested

The 10 most-starred public repos whose purpose includes PM skills for AI agents, each installed as its README says, at a pinned commit: see [`contestants.yaml`](contestants.yaml). The baseline is Claude Code with no skills installed: no plugin, Claude Code's bundled skills switched off, and an environment stripped of the machine's own settings and secrets, so it is the same everywhere.

## 4. Models used

To be filled for each edition: the Claude executor model and the judge model from another vendor, with exact IDs, dates and how each is paid for.

## 5. The 12 tasks

One realistic brief per task in [`tasks/`](tasks/). No brief names a skill, a framework or a repo: the agent decides on its own whether to use a skill.

## 6. How outputs are graded

- **Strict rubric, scored out of 10:** each answer is judged alone, blind, against the task's 10 criteria, written before any run. A criterion counts only if the judge quotes the passage that proves it, and the harness checks the quote is really in the answer. Doubtful or partial is not met. One criterion in every rubric checks that nothing is invented.
- **Gain over Claude alone (headline):** on each task, the repo's mean score minus the baseline's, averaged over the 12 tasks, with an interval over tasks and runs. A repo "beats Claude alone" only when the whole interval is above zero; repos whose intervals overlap share a rank.
- **Several judges:** a Claude judge first, then judges from other vendors on the same answers, each in its own folder, read side by side.
- **Human calibration:** the author labels 20 answers criterion by criterion, blind; the judge must agree on at least 80% of the calls.

Why no head-to-head "which answer is better" judging: it is more swayed by length, tone and position than checking criteria one by one, and costs more calls. The harness keeps it as an off-by-default diagnostic ([PRD §5.4](PRD.md#54-grading-quality)).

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

Diagnostics: `python -m harness run --skills-only` (each repo's skills without hooks, agents or commands), `python -m harness proxy-check --arm <id> --task T01` (does the generated proxy plugin change triggering?), `python -m harness calibrate sample` then `score` (judge vs human labels), `python -m harness judge --retest 2 --first-runs 1` then `python -m harness retest` (does the judge agree with itself?), `python -m harness run --baseline-from <edition>` (reuse matching baseline runs).

Every task is also a valid `claude plugin eval` case, so a maintainer can rerun one with the official command.

**Adding a repo to an edition.** Add it to [`contestants.yaml`](contestants.yaml) at a pinned commit, then `make add-repo ID=<its id>`. Only its own runs execute and only its answers are judged: every earlier run stays valid (each run is keyed by the brief, the executor settings and the repo's files) and every earlier verdict comes from the judge's cache. The edition's Claude Code version is pinned; a different version is refused rather than mixed.

**Figures** follow the author's visual identity (Geist, outlined so GitHub renders them the same): `make fonts` once, then `make banner` and `python -m harness summarize`.

## 10. Editions and right of reply

None yet. Maintainers are notified before publication and their replies are linked here.

## 11. Disclosure

The author maintains a PM skills repo, [`ai-pm-skills`](https://github.com/alexandre-darmon/ai-pm-skills), which is not tested here. The harness in [`harness/`](harness/) is derived from that repo's evaluation scripts.

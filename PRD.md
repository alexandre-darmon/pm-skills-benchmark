# pm-skills-benchmark: Product Requirements Document

**Version:** 1.2 · **Date:** 2026-11-24 · **Owner:** Alex Darmon · **Status:** edition 2026-12 published (2026-11-25), skills-forced diagnostic added (2026-11-26); judges from other vendors and PM-quality sub-score added (2026-11-26/27); repo public 2026-11-28. Where edition 2026-12 departed from this document, the README's section 11 lists it

---

## 1. Summary

**pm-skills-benchmark answers one question: does installing a popular PM skills repo make Claude better at product management work than Claude with no skills at all?**

The benchmark runs the 10 most-starred product management skill repos on 12 realistic PM tasks, scores every output blind against a strict 10-criterion rubric next to a no-skill baseline, and measures three axes for each repo: quality, cost and latency. Quality leads the reading. Cost and latency act as guardrails: they are always published, and they enter the verdict only when a repo exceeds 3× the baseline. Every run is logged, every log is published, and the whole thing reruns with one command.

Headline format: **"X of 10 repos beat Claude alone."**

| Item | Value |
| --- | --- |
| Contestants | 10 public repos + 1 baseline (Claude Code with no skills, no plugins, bundled skills off) |
| Tasks | 12 PM tasks, one realistic brief each |
| Runs | 11 arms × 12 tasks × 3 runs = 396 agent runs |
| Axes | Quality first · Cost and latency as guardrails (flag above 3× baseline) · no composite score |
| Harness | `claude plugin eval` (isolated `claude -p` sessions), driven by a small generic harness derived from the author's `ai-pm-skills` eval scripts |
| Inference | All task runs on Claude, through the author's Claude subscription |
| Grading | Planned: a judge model from another provider. Edition 2026-12: a Claude judge on the author's account (same family as the executor), checked by judges from TypeSafe and Google through OpenRouter, paid per call |
| Cost tracking | Per repo (run cost) and per task (total evaluation cost, judge included) |
| Outputs | Tables first (CSV + Markdown), visuals second |
| Author's own repo | Excluded from the benchmark (conflict of interest) |

---

## 2. Problem

PM skill repos collect tens of thousands of GitHub stars. Stars measure attention, not effect. Nobody has published a controlled test of whether these skills change the quality of the work an agent produces, what they cost in tokens, or whether they even trigger.

A PM choosing a repo today has three signals: star count, README promises and listicles. None of them says whether the output improves.

Three things can go wrong with a skill repo, and stars hide all three:

1. **The skills do not trigger.** The agent never loads them for the task at hand.
2. **The skills trigger but do not help.** The output is no better than the bare model's.
3. **The skills help but cost too much.** Loaded context multiplies tokens and latency for a marginal gain.

---

## 3. Goals and non-goals

### Goals

1. Measure each repo against the no-skill baseline on quality, cost and latency, with quality as the primary axis.
2. Log which skills were invoked for every task, per repo, per run.
3. Publish results as tables first, then as visuals generated from the same data.
4. Explain the methodology in the README in plain language, so a non-technical PM can follow it.
5. Make every result reproducible: pinned versions, published briefs, raw logs, one command.
6. Rerun on each major model release or once per quarter.

### Non-goals

- No single composite score. Weightings are arbitrary and contestable.
- No per-skill grading of every skill in every repo. The unit is the task, not the skill.
- No test of the author's own repo (`ai-pm-skills`) on these tasks. If it is ever scored with this harness, it will be on new held-out briefs, judged by a judge from another vendor, and published as such.
- No redistribution of the tested repos. They are referenced by URL and commit only.
- No claim about real team usage, other agents, other models or other languages in v1.

### Success metrics

| Metric | Target |
| --- | --- |
| Pilot completed (2 tasks × 3 repos) with real cost per run known | Week 1 |
| Full v1 results published | Week 4 |
| Judge agreement with judges from other vendors, criterion by criterion (human labels until 2026-11-27, dropped) | ≥ 80% (2026-12: Gemini 88%, met; Jev 77%, missed) |
| A maintainer of a tested repo responds publicly | ≥ 1 within a month of publication |
| Launch post impressions vs author's median | ≥ 3× |
| GitHub stars | 200 at 3 months |

---

## 4. Contestants

Selection rule: the 10 most-starred public repos whose stated purpose includes product management skills for AI agents, as of the snapshot date. Guides, prompt lists and curated lists without installable skills are excluded.

Star counts below were read on 2026-11-24 and are frozen in `contestants.yaml` together with the tested commit.

| # | Repo | Stars | PM scope tested | Note |
| --- | --- | --- | --- | --- |
| 1 | `anthropics/knowledge-work-plugins` | 36.7k | `product-management` plugin only | Stars belong to the whole repo |
| 2 | `alirezarezvani/claude-skills` | 28.7k | `product-team` folder only | Generalist repo, ~400 skills |
| 3 | `phuryn/pm-skills` | 27.5k | whole repo | |
| 4 | `deanpeters/Product-Manager-Skills` | 7.7k | whole repo | |
| 5 | `refoundai/lenny-skills` | 1.4k | whole repo | |
| 6 | `mohitagw15856/pm-claude-skills` | 1.3k | PM subset (to define in `contestants.yaml`) | "PM" means "Professional" in this repo |
| 7 | `product-on-purpose/pm-skills` | 760 | whole repo | |
| 8 | `Digidai/product-manager-skills` | 157 | whole repo | Single skill, 7 modules |
| 9 | `aakashg/pm-claude-skills` | 104 | whole repo | 5 skills |
| 10 | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 80 | whole repo | Skills + sub-agents |
| B | **Baseline** | n/a | Claude Code, no skills installed | The reference every repo is compared to |

Rules:

- **The unit tested is the repo as distributed**, installed following its own README, limited to its PM scope. If several install paths exist, the Claude Code one is used. Hooks and sub-agents shipped with it are part of what is tested.
- For generalist repos (1, 2, 6), only the PM subset is installed. The subset is listed file by file in `contestants.yaml` so anyone can contest it.
- A repo with several plugins (e.g. #3) is installed with all the plugins in its PM scope, as its README suggests.
- **Proxy plugin.** The harness runs on `claude plugin eval`, which needs a plugin. A repo that ships bare skills is wrapped in a generated plugin: only a `plugin.json` manifest is added, every file stays byte-identical to the pinned commit. The script and the generated manifests are published. The pilot checks that triggering is the same installed bare and through the proxy.
- **What cannot be tested the same way.** Slash commands only run when a user types them, and no brief names one: they are not tested, and this is stated in the limits and in the coverage column. MCP servers are off by default (they may need network or keys); the decision is recorded per repo in `contestants.yaml`.
- **Optional diagnostic arm, appendix only:** for repos that ship more than skills (hooks, sub-agents, MCP), a "skills only" arm shows whether the gain comes from the skills or from the rest.
- **Skills-forced diagnostic arm** (`run --forced`, agreed 2026-11-25): each repo installed as in its arm (the same files, same fingerprint), with one sentence before the brief asking Claude to load the skills `contestants.yaml` maps to the task (map fixed before any run), on those tasks only. The judge reads the unchanged brief. Reported beside Table 1, never ranked with it: gain over Claude alone, gain as installed on the same tasks, their difference, and how often the forced skill actually ran. It separates "the skills do not trigger" from "the skills do not help" (§2).
- The list is re-ranked at each rerun. A repo that leaves the top 10 stays in the archive of past editions.

---

## 5. Methodology

### 5.1 Tasks

Twelve tasks covering the common PM job. Each task is one self-contained brief (450 to 900 words of realistic context: company, numbers, constraints; longer when the brief embeds material such as interview transcripts or a PRD to critique) and one instruction. No brief mentions a skill, a framework or a repo.

**Complex cases, on purpose.** A first run showed that on a simple brief Claude alone already meets every criterion, so nothing can be measured. Each brief therefore carries at least four interacting constraints, at least two planted traps (a number to compute correctly from the brief, a misleading or contradictory piece of data to catch), a constraint that rules out the obvious answer, and a missing fact that a good answer flags instead of inventing.

| # | Task | What a good output shows |
| --- | --- | --- |
| T01 | Write a PRD from a brief | Problem, users, non-goals, outcome metric, open questions |
| T02 | Synthesize 6 user interview transcripts | Themes backed by verbatims, contradictions kept, no invented quotes |
| T03 | Prioritize a 15-item backlog | Explicit criteria, trade-offs named, what is cut and why |
| T04 | Diagnose a metric drop | Hypotheses ranked, segmentation plan, what data would settle it |
| T05 | Plan discovery for a new opportunity | Assumptions listed, cheapest tests first, decision criteria |
| T06 | Design an experiment | Hypothesis, metric, sample-size reasoning, stopping rule |
| T07 | Competitive analysis | Comparable criteria, sourced claims, implications for the product |
| T08 | Build a two-quarter roadmap | Outcomes over features, dependencies, what is not on it |
| T09 | Write a stakeholder update | Status first, risks, decisions needed, one screen long |
| T10 | Plan a launch | Audience, sequencing, success metric, rollback |
| T11 | Critique an existing PRD | Specific gaps found, severity ranked, fixes proposed |
| T12 | Specify a GenAI feature | Outcome metric, failure modes, evaluation plan, autonomy level, data handling, rollout |

The briefs and rubrics as run are in `tasks/<id>/` (`prompt.md`, `rubric.md`, `quality.md`); an early sketch of T12 written here before the tasks were drafted has been removed.

Every task has a rubric of the same shape: 10 criteria, each checkable as met or not met. Rubrics are written before any run and published in `tasks/<id>/rubric.md`. Edition 2026-12 deviation: the rubrics were frozen after the first answers of the published edition had been committed (57 of them), and the audit below let its reviewers read this edition's answers; the criteria were tightened on the calibration answers.

**Strict rubrics.** Each criterion states a precise pass condition (what the answer must contain or decide, the correct value and its tolerance, and where useful the tempting wrong answer that fails it). At least five criteria test what a strong generic answer would miss; at most two are hygiene. One criterion in every rubric checks integrity: no fact, figure or quote that the brief does not support. Criteria judge substance only, never a template or a named framework. Calibration target: a strong generic answer meets about 4 to 6 of 10, and an excellent one can meet all 10, so the scale has room on both sides to separate repos. Rubrics are hardened on Claude-alone answers from a separate calibration edition (for 2026-12: 2026-12-cal, 36 answers), never on the answers that are published: every arm of the published edition, Claude alone included, is run fresh. Criteria test the facts and traps of the brief, so a repo gains by catching what Claude alone misses, not by matching a template. Edition 2026-12 after calibration: Claude alone 4.3/10 on the calibration answers (3.3 to 5.0 by task), against 6.9 before. Each rubric was then audited independently before judging: every figure recomputed, each finding checked by two skeptics (a third vote on splits); 16 of 34 findings were applied as clarifications or corrected figures, all listed with their old and new text in `docs/rubric-audit-2026-12.md`.

Task set rules:

- Tasks are generic PM work. No task targets a topic only one repo covers.
- Planned: 10 of 12 briefs public, 2 held out in a private repo with only their aggregate results published. Edition 2026-12: none held out, all 12 public (a deviation; held-out briefs are planned for the next edition).
- Briefs use invented companies and synthetic data. No client material.

### 5.2 Arms and harness

- **Agent:** Claude Code's built-in `claude plugin eval` (v2.1.269 or later). Each run is a fresh, isolated `claude -p` session with only the arm's plugin loaded: temp home, working directory and config; no user settings, hooks, CLAUDE.md, memory, other plugins or skills. Every task is also a valid `claude plugin eval` case (`prompt.md`), so a maintainer can rerun it with the official command.
- **One arm per call.** The harness runs each repo with `--ablation none` (the plugin arm only) and keeps the run traces (`--keep-temp`). The baseline is run once per task and run, cached, and reused for every repo while the executor model, the Claude Code version and the tasks are unchanged.
- **Answers in the conversation.** Write and Bash are not granted, so each brief asks for the answer in the reply. This keeps a skill that would write a file from leaving a trace in its answer.
- **Model:** one Claude executor model for all arms, identified by its exact model ID. Same settings for all arms.
- **Billing:** all task runs use the author's Claude subscription login, not an API key. Two consequences:
  - The USD figure Claude Code reports per run is a client-side estimate at API prices, not money actually billed. Results label it "API-equivalent cost". Tokens are the primary cost measure.
  - Subscription usage limits apply. The runner is resumable: it detects rate-limit events in the stream, pauses, and resumes where it stopped. A run interrupted by a usage limit is rerun, never counted as a failure. The full run is expected to spread over several days.
- **Skill selection:** the agent chooses. The brief never names a skill. This tests triggering and content together, as a real user would experience them.
- **Runs:** 3 per task per arm, to measure variance.
- **Guardrails:** a wall-clock timeout and a turn cap per run, plus a spend cap (`--max-budget-usd`) if it is enforced under subscription login (to verify in the pilot). A run that fails, times out or hits the cap is recorded as a loss and flagged in the results.
- **Pinned and recorded per edition:** commit SHA of each repo, Claude Code version, executor model ID, judge model ID, run date.

**Isolation.** Every `claude` process (executor and Claude judge) starts from an allowlisted environment (system basics, proxy, Anthropic auth) and its own configuration folder: no secret of the machine reaches a contestant's hooks, no inherited setting changes how the model works, and the bundled skills of the local Claude Code build are switched off. The builtin plugins of the build that runs an edition cannot be switched off inside `claude plugin eval`: they are listed in `config.yaml` (`environment_plugins`), identical in every arm, published with the results, and never counted as a repo's skills. A run whose session lists a plugin the arm did not install, or that ran on another Claude Code version than the edition's, is refused and rerun.

### 5.3 Logging

Each run's trace (kept by `--keep-temp`) is copied to `runs/<edition>/<arm>/<task>/<n>.jsonl`, and `claude plugin eval`'s own result JSON is kept next to it. From the trace the parser extracts:

| Field | Source in the stream |
| --- | --- |
| Plugins and skills actually loaded | first `system/init` event (proof the repo was installed) |
| Skills invoked, in order | `tool_use` blocks of the `Skill` tool, plus `Read` calls on any `SKILL.md` file |
| Number of skill invocations | count of the above |
| Input and output tokens | final `result` message |
| API-equivalent cost in USD | `total_cost_usd` in the final `result` message (estimate, see 5.2) |
| Latency | wall-clock measured by the runner, cross-checked with the duration reported in the `result` message |
| Turns | final `result` message |
| Failure flag and reason | exit code, timeout, budget cap, permission denials |

A run whose `system/init` does not list the expected repo is invalid and rerun, not counted.

Raw `.jsonl` files are published with the results.

### 5.4 Grading quality

One measure: a strict rubric score out of 10, compared with Claude alone.

**A. Rubric score (0 to 10).**

- Each output is scored alone against its task rubric: one point per criterion met.
- The judge sees the brief, the criteria and one output, with no indication of which arm produced it. Before judging, every mention of a skill, a plugin or a skill file path is removed from the output (and the same rules run on the baseline, to measure how much ordinary text they remove).
- Strict grading: a criterion is met only if it is fully and correctly done, and the judge must quote the passage of the answer that proves it (5 to 25 words). The harness checks that the quote is in the answer, fragments in order. Partial, doubtful, unquoted or misquoted is not met.
- An absence criterion ("invents no fact or figure", criterion 10 of every task) cannot be proven by a quote: it is met unless the judge quotes the passage that violates it, and that quote is checked the same way.
- A run that failed (the agent's own timeout or turn cap) scores 0 without a judge call.
- A length limit (for example "within 300 words") cannot be proven by a quote: the harness counts the words itself (`[check: words <= N]` in the rubric) and overrides the judge on that criterion.

**B. Rubric gain over Claude alone (the headline).**

- On each task, the repo's mean score minus the baseline's mean score. The gain is the mean over tasks, each task counting once.
- Runs are independent samples, so a repo's runs are not paired with the baseline's. The interval resamples the per-task gains (tasks only, with the Rao-Wu correction for few tasks): each task's gain is a mean over its runs and already carries their noise, so the runs are not resampled a second time. Its coverage is checked by simulation in the test suite.
- Also reported: the criteria Claude alone misses in most runs and which repos meet them. This shows *where* an output is better, not only whether it is.

**Why not a pairwise comparison.** Asking a judge which of two answers is better is more swayed by length, tone and position than checking criteria one at a time: in Tripathi et al. (2025), pairwise verdicts flipped under such distractors in about 35% of cases against about 9% for absolute scores, and in our pilot the judge picked the same slot in both orders on 2 of 6 pairs. Binary, instance-specific checklists agree well with human raters (CheckEval, TICK, HealthBench), and they cost one call per answer instead of two per pair on top of it. The harness keeps a two-order pairwise comparison as an optional diagnostic (`judge.pairwise`, off by default); it never sets the ranking.

**Judge rules.**

- The headline judge is named per edition. For the first passes it is a Claude model on the author's account, the same family as the executor: a self-preference risk, stated next to the results. After publication (2026-11-26/27, a deviation from the plan to do it before) the answers were graded again by judges from other vendors (through OpenRouter), each in its own folder, and the results are read side by side.
- Checking the judge (decided 2026-11-27, replacing the human calibration first planned): judges from other vendors score the same answers on the same criteria (TypeSafe's Jev on all of them, through OpenRouter; Google's Gemini on Claude alone and the top repo, 72 answers), and Gemini also re-checks a blind sample: 30 criteria the main judge marked met, given the whole answer, and the PM-quality criteria of 10 answers. Agreement rates, Cohen's kappa and the direction of the disagreements (too lenient or too strict) are published.
- Judge consistency is measured before the full run: the same judge scores one run per arm and task again, with its own cache key, and its agreement with itself (per criterion, kappa, score gap) is published next to the results. Each answer is judged once, so this noise is already inside the run-to-run spread that the gain intervals cover.
- The judge prompt is published. Temperature 0 where the API takes it; `claude -p` has no temperature setting, so each answer is judged once and the reply is cached.
- Every judge call is logged with its tokens and cost (billed USD for OpenRouter, API-equivalent for the Claude account) in an append-only ledger.
- Judge cost is never added to a repo's cost (it pays for the measurement, not for the repo). It is added to the cost of the evaluation itself (see 5.9).

### 5.5 The three axes

| Axis | Metrics reported per repo |
| --- | --- |
| **Quality** | Rubric gain vs baseline (PM Index points, 0-100) with uncertainty interval · PM Index (mean score × 10) · tasks better and worse than the baseline (of 12) |
| **Cost** | Median input tokens, output tokens and API-equivalent USD per run · token overhead vs baseline (×) |
| **Latency** | Median and 90th-percentile seconds per run · overhead vs baseline (×) |

Plus two diagnostic metrics:

- **Trigger rate:** share of runs where at least one skill of the repo was invoked.
- **Coverage:** share of the 12 tasks where a relevant skill exists in the repo (judged from the repo's own skill descriptions, listed in `contestants.yaml`).

### 5.6 Quality first, cost and latency as guardrails

In a company, output quality is what matters most. A team will wait longer and pay somewhat more for a better PRD. The reading order reflects that.

- **Quality is the primary axis.** The headline, the ranking and the main figure are based on the rubric gain over the baseline.
- **Cost and latency are guardrails.** They are measured and published for every repo, but they change the reading only above a threshold fixed before any run:

| Guardrail | Threshold | Consequence when exceeded |
| --- | --- | --- |
| Cost | median fresh tokens per run (input + cache writes + output; cache reads re-count the same context every turn and are reported apart) > 3× baseline | Visible flag next to the repo's result, e.g. "+1.5 points, at 4× the cost" |
| Latency | median seconds per run > 3× baseline | Visible flag, e.g. "+1.5 points, 3.5× slower" |

- **Below the thresholds, cost and latency are not discussed in the headline or the verdict.** If no repo exceeds them, the README says so in one sentence ("costs and latencies are comparable; the difference is in quality") and the quality-vs-cost figure moves to the appendix.
- **The thresholds are part of the protocol.** They are committed before the full run and are not adjusted after seeing results. A change applies to the next edition only.
- **Why cost keeps a guardrail at all:** heavy skills fill the agent's working context, which can degrade the rest of a session, not only the bill. Token overhead is therefore reported even when it stays under the threshold.

### 5.7 Reading the results honestly

- **No ranking on noise.** Uncertainty intervals come from resampling the tasks; each task's gain is a mean over runs, so it already carries their noise. When two repos' intervals overlap, directly or through a chain of overlapping repos, they are reported as tied. Since 2026-11-26 (presentation only, no verdict changes) the tables and figures show this by grouping the repos by verdict against Claude alone (better / can't be told apart / worse), in gain order inside a group, instead of a rank column where every repo would read "1=".
- **"Beats Claude alone"** means the lower bound of the gain interval is above 0, with at least 3 tasks. With fewer tasks (the pilot) there is no verdict. Because every repo is compared with the same baseline, the summary also says whether each win holds when all repos are held together (Bonferroni: the level divided by the number of repos).
- **No composite score.** The verdict per repo is its quality result, plus a guardrail flag if one applies (5.6). One named pick: best quality. It can be "none" if no repo beats the baseline. Two secondary picks, best quality for the cost and fastest at equal quality, are given only if at least one repo exceeds a guardrail.
- **Trigger analysis:** the gain is also reported for triggered runs only, to separate "skills are weak" from "skills do not fire".

### 5.8 Fairness protocol

1. The methodology, tasks (public ones) and rubrics are committed to this repo **before** the full run.
2. Maintainers of the 10 repos are notified with a link when the methodology is published, and again with their own results one week before publication. Edition 2026-12 deviation: the repo was private until 2026-11-28, so maintainers are notified after publication, with their results and a right of reply that reruns their arm on a factual correction.
3. Any factual correction (wrong install path, wrong PM subset) leads to a rerun of that arm. Disagreement with the method is linked from the README, not suppressed.
4. The author's own skills repo is not tested. This is stated in the README.
5. All raw logs and judge scores (with the quotes behind each criterion) are public. No human labels exist for edition 2026-12: the human calibration was dropped on 2026-11-27.

---

### 5.9 Cost of the evaluation itself

The benchmark tracks what it costs to run, per task and in total, everything included.

For each task, across the 11 arms of Table 1 and all their runs (the diagnostic arms, such as skills forced, are added up in a row apart, then in a total for all arms):

| Component | Measure | Nature |
| --- | --- | --- |
| Executor runs | input tokens, output tokens, API-equivalent USD | Estimate (covered by the subscription) |
| Rubric scoring | tokens, USD | Billed (OpenRouter) or API-equivalent (Claude account) |
| Pairwise judging (optional, off by default) | tokens, USD | Same |
| Reruns (invalid or interrupted runs) | same as above, flagged | Counted, shown separately |
| **Total per task** | tokens, API-equivalent USD + billed USD | Both figures shown, never merged silently |

Also reported: total for the edition, cost of the calibration step, and cost per valid run. This table is published (Table 4) so that anyone can judge what a rerun costs.

---

## 6. Outputs

### 6.1 Phase 1: tables

- `results/<edition>/runs.csv`: one row per run (arm, task, run, skills invoked, tokens in, tokens out, USD, seconds, turns, failed).
- `results/<edition>/judges/<judge>/rubric.csv`: one row per answer (arm, task, run, score out of 10, criteria met, judged or failed run). `criteria.csv`: share of runs meeting each criterion, per arm and task. `task_gains.csv`: score and gain per repo and task.
- `results/<edition>/judges/<judge>/judge_calls.csv` and `judge_ledger.jsonl`: one row per judge call (task, arm, type, tokens in, tokens out, USD).
- `results/<edition>/judges/<judge>/eval_cost.csv`: one row per task, then TOTAL (the task rows and TOTAL cover Table 1's arms, the repos and Claude alone, test-retest judge calls included), "Diagnostic arms" (the arms never ranked) and "TOTAL, all arms". Columns: executor runs, fresh tokens and API-equivalent USD, reruns and their USD, judge calls, judge tokens and judge USD (billed for OpenRouter, API-equivalent for the Claude account).
- `results/<edition>/summary.md`: generated Markdown.
- **PM-quality sub-score** (added 2026-11-26, after edition 2026-12 was published): three criteria per task in `tasks/<task>/quality.md` (decision up front, a success measure with a number and a checkpoint, next steps with an owner and a date or a stop rule), written from the briefs alone and frozen before judging. `harness judge --rubric quality` and `harness summarize --rubric quality` write `judges/<judge>--quality/`. Reported beside the ranking in the README, never in it.
  - **Table 1, per repo, grouped by verdict** (better than Claude alone / can't be told apart / worse, gain order inside a group, never a rank: §5.7), with Claude alone as an unranked reference row where its index falls: repo · GitHub stars · PM Index (0-100: mean score × 10, each task counting once) · gain in index points ± interval · beats baseline (yes / no / tie) · tasks better and worse · share of runs where a skill fired on its own · guardrail flag (only when one fires).
  - **Table 1b, cost, latency and runs per repo** (after Table 2, out of the headline while no repo passes a guardrail, §5.6): gain when triggered · failed runs · median USD · token overhead · median seconds · p90 seconds · latency overhead · coverage · guardrail flag.
  - **Table 2, per task:** one row per repo (and one for Claude alone), one column per task, cell = PM Index (0-100) and gain over Claude alone.
  - **Table 3, skills invoked:** per repo and task, the skills called and how often.
  - **Table 4, cost of the evaluation:** per task and total, executor and judge, as defined in 5.9.
  - **Table 5, the criteria Claude alone misses:** criteria the baseline meets in under half its runs, and the repos that meet them most often.
  - **Table 6, criteria that do not separate:** met in 90% of the runs of every arm of Table 1, or by none.
  - **Skills forced (diagnostic, after Table 1, never ranked with it):** per repo, tasks mapped · share of forced runs that loaded a mapped skill · gain with the skills forced ± interval · beats Claude alone · gain as installed on the same tasks · forced minus installed ± interval · fresh-token overhead · failed runs, each verdict also held together (Bonferroni). Also written to `judges/<judge>/forced.csv`.
- The headline, Table 1, the skills-forced section and the figures are copied into the README by the build script.

### 6.2 Phase 2: visuals

Generated from the CSVs by `harness/plots.py` (called by `harness summarize`), saved as self-contained SVG in `results/<edition>/figures/`, in the author's design system. Each figure has a table twin in summary.md.

0. **Verdict card, `0-verdict.svg`** (portrait, 1080 × 1350, to share): how many repos made Claude measurably better; every repo's gain with its likely range on one axis, Claude alone as the line at 0; boxes for better than Claude alone / can't be told apart / the skills-forced test (titled "Skills rarely fire on their own, so we forced them" when they fired in under a quarter of the runs), each from the data; the conditions of the test (tasks, runs, executor, judge, same model family, the judges from other vendors and their verdict on the winner). Never a podium: repos that can't be told apart from Claude alone are not ranked among themselves.
1. **PM Index, `1-pm-index.svg`.** The gain over Claude alone per repo in PM Index points with its likely range (95%), Claude alone as the line at 0, the repos grouped by verdict as in Table 1, and columns for the index and the gain [range]. Violet: better than Claude alone; gray: can't be told apart; red: worse. A repo that exceeds a guardrail carries its flag next to its gain.
2. **Task heatmap, `2-task-heatmap.svg`:** repos × tasks, cell = gain on that task in PM Index points, green above Claude alone, red below, gray within one criterion in one run (±3.4 points), value written in every cell. Claude alone's index per task on top, the mean over the repos and the count above / below at the bottom, columns sorted by that mean, a dot on the cells where a skill of the repo fired on its own.
3. **Quality vs cost, `3-quality-vs-cost.svg`.** Y = gain in PM Index points, X = median fresh tokens per run as a multiple of Claude alone, one dot per repo (all the same size), a dashed vertical line at the 3× guardrail. In the README's main body if any repo exceeds a guardrail, linked as an appendix otherwise (§5.6).
4. **Trigger rate vs gain, `4-trigger-vs-gain.svg`**, to show whether firing skills pays off: each repo's gain against the share of its runs where a skill fired on its own.
5. **Skills forced, `5-skills-forced.svg`:** per repo, on the tasks it maps a skill to, rows in Table 1's order. The gain over Claude alone when Claude decides (the repo as installed, gray) and when told to use its skills (violet), an arrow between them; in columns, the forced gain and what forcing changed, each with its likely range. A repo with fewer than 3 mapped tasks sits below a rule with no range and no verdict. Drawn only when forced runs exist.
6. **Stars vs gain, `6-stars-vs-gain.svg`:** GitHub stars (log scale) against the gain, and the rank correlation between them.
7. **Gain by task, `7-gain-by-task.svg`:** per task, the mean gain of the repos as installed and, over the repos that map a skill to the task, their mean as installed (ring) and with those skills forced (dot), so the bar compares the same repos; rows sorted by the installed mean.

Every figure carries the author's wordmark, small, bottom right, so a figure shared on its own still says whose it is. "Likely range" is the figures' plain-words name for the 95% interval.

Figures 0, 1, 2, 4, 5, 6 and 7 are copied into README section 1 (figure 3 too when a repo exceeds a guardrail).

### 6.3 README

Plain-language structure, fixed headings:

1. **The result in one line** ("X of 10 repos beat Claude alone"), Table 1, the figures and the skills-forced results, copied from the summary by the build script, each with a short hand-written "Reading ..." list
2. **The question we ask**
3. **How a repo is evaluated** (the method diagram: the eleven setups, 12 tasks × 3 runs, blind strict grading, PM Index and gain with its interval), and the skills-forced test (diagnostic, reported beside the ranking, never in it)
4. **What we tested** (10 repos with commit, the baseline)
5. **The 12 tasks** (one line each, link to the brief)
6. **How outputs are graded** (blind strict rubric with quoted evidence, gain over Claude alone, checks on the method, judges from other vendors), with one worked example
7. **Models used** (Claude executor and judge, exact IDs, date, and how each is paid for; judges from other vendors optional, side by side)
8. **Quality first:** why quality leads, how cost and latency are measured, and the 3× guardrail rule
9. **What this does not measure**
10. **Reproduce it** (one command)
11. **Editions** (history of reruns) and **right of reply** (maintainer responses)
12. **Disclosure:** the author maintains a PM skills repo that is not tested here

No jargon without a one-line definition. No hype words.

---

## 7. Repository architecture

```
pm-skills-benchmark/
├── README.md                  # result, methodology in plain language
├── PRD.md
├── LICENSE
├── contestants.yaml           # repo, URL, commit SHA, stars at snapshot, install path, PM subset, coverage map
├── config.yaml                # executor model ID, judge model ID, runs per task, budget cap, timeout
├── tasks/
│   └── T01-prd-from-brief/
│       ├── prompt.md          # the brief, also a claude plugin eval case
│       ├── rubric.md          # 10 checkable criteria
│       └── quality.md         # 3 PM-quality criteria (added 2026-11-26)
├── judge/
│   ├── rubric_prompt.md
│   └── pairwise_prompt.md     # optional diagnostic, off by default
├── harness/                   # generic: nothing PM- or repo-specific (MIT)
│   ├── arms.py                # fetch a repo at its pinned commit, apply the PM subset, build its plugin or proxy
│   ├── suites.py              # tasks → a claude plugin eval suite for one arm
│   ├── run.py                 # runs arms × tasks × n through claude plugin eval, resumes, reruns usage-limit hits
│   ├── traces.py              # trace → final answer, skills and sub-agents invoked, tokens, turns, duration
│   ├── blind.py               # strips skill, plugin and file mentions before judging
│   ├── judge.py               # blind rubric grading (Claude account, OpenRouter or Jev), quotes checked → rubric.csv, ledger
│   ├── calibrate.py           # blind sheet for a person (unused since the human calibration was dropped)
│   ├── quickcal.py            # blind spot check of the judge by a judge from another vendor
│   ├── proxycheck.py          # bare install vs generated plugin wrapper, on triggering (not run for 2026-12)
│   ├── stats.py               # rubric gain, bootstrap intervals over tasks, tie rule
│   ├── summarize.py           # CSVs → summary.md + README table, eval_cost.csv, guardrail flags
│   └── plots.py               # CSVs → visuals
├── runs/<edition>/<arm>/<task>/<n>.jsonl      # raw logs, published
├── outputs/<edition>/<arm>/<task>/<n>.md      # final answer of each run
└── results/<edition>/{runs.csv,summary.md,figures/,judges/<judge>/{rubric.csv,criteria.csv,repos.csv,forced.csv,eval_cost.csv,summary.md}, judges/<judge>--quality/, judges/<judge>--check/}
```

The harness is derived from the evaluation scripts of the author's `ai-pm-skills` repo (which is not tested here), made generic. It lives in `harness/` and could become its own repo if other projects use it; until then it stays here.

Entry point: `make bench EDITION=2026-12` runs setup, runs, parsing, judging, summary and plots. `make pilot` runs the reduced set.

---

## 8. Plan

| Step | Scope | Exit criterion |
| --- | --- | --- |
| **0. Protocol** | `contestants.yaml`, 12 briefs, 12 rubrics, judge prompts committed | Methodology public; maintainers notified |
| **1. Pilot** | 2 tasks (T01, T12) × 3 arms (baseline, #3, #4) × 3 runs = 18 runs | Real cost and time per run known; logs parse; skills detected in logs |
| **2. Judge check** | Judges from other vendors on the same answers and criteria; agreement measured | ≥ 80% agreement, or rubric revised and re-measured. 2026-12: done after publication; Gemini 88% (met), Jev 77% (missed, kept as supporting evidence) |
| **3. Full run** | 396 runs + grading | `runs.csv`, `rubric.csv`, `summary.md` generated; invalid runs rerun |
| **4. Tables** | README with Table 1 to 3 and methodology | Results sent to maintainers; one-week reply window (2026-12: sent after publication, 2026-11-28) |
| **5. Visuals and launch** | Eight figures (6.2), LinkedIn post, article | Published with raw logs |
| **6. Rerun** | New edition on each major model release or quarterly | New `results/<edition>/`, past editions kept |

Budget: unknown until the pilot. Two separate constraints:

- **Subscription usage (executor):** the pilot shows how many runs fit in one usage window. That number × 396 gives the calendar duration of the full run.
- **Judge spend:** about 396 rubric calls per judge (one per answer), plus calibration. The pilot gives the real price per call.

If either is too high, reduce to 2 runs per task before reducing tasks or repos.

---

## 9. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Perceived conflict of interest (author has his own PM skills repo) | Own repo excluded; disclosure in README; protocol published before runs |
| Judge bias or unreliability | Strict criteria with checked quotes; blind answers; judges from several vendors read side by side and checked against each other; all scores public |
| Results are noise | 3 runs; intervals resample the tasks (each task's gain already averages its runs); no verdict under 3 tasks; no ranking inside overlapping intervals |
| A repo is installed wrongly | `system/init` check per run; install per repo's README; maintainer review window |
| The proxy plugin changes behaviour | Manifest only, content byte-identical; manifests published; the bare-install comparison (`proxycheck.py`) was not run for 2026-12 |
| A repo built on slash commands is disadvantaged | Stated in the limits and in the coverage column; the question is what the agent does on its own |
| PM subset of generalist repos is contested | Subset listed file by file; corrections trigger a rerun of that arm |
| Repos change after the run | Commit SHA pinned; editions dated; reruns scheduled |
| Tasks favour one style of repo | Generic tasks; rubrics written before the published runs were judged; held-out briefs planned (none in 2026-12) |
| Skills read via file access are missed in logs | Count `Read` calls on `SKILL.md` in addition to `Skill` tool calls |
| Cost overrun | Pilot first; per-run caps; reduce runs before scope; evaluation cost tracked per task (5.9) |
| Subscription usage limits stall the run | Resumable runner; runs spread over days; interrupted runs rerun, not failed |
| Reported USD mistaken for real spend | Labelled "API-equivalent" everywhere; tokens shown first; billed judge spend shown separately |
| Maintainers react badly | Notice with their results (after publication in 2026-12); right of reply linked in README; factual tone, no mockery |
| Model update changes results | Model ID pinned per edition; rerun on release is the product, not a bug |

---

## 10. Decisions

| Decision | Options | Leaning | Decide by |
| --- | --- | --- | --- |
| Executor model | A Claude model available on the subscription: the default one · a cheaper tier | Default model for v1; cheaper tier as edition 2 ("do skills help small models more?") | Step 0 |
| Judge model | A frontier non-Claude model, via OpenRouter · a Claude model on the account | Claude judge for 2026-12, checked by TypeSafe's Jev and Google's Gemini (2026-11-27) | Decided |
| PM subset of `mohitagw15856/pm-claude-skills` | Repo's own PM category · manual list | Manual list, frozen 2026-11-24 in `contestants.yaml`; not reviewed by the maintainer, who can correct it (rerun) | Decided |
| Held-out briefs | 2 of 12 · none | None in 2026-12; 2 of 12 for the next edition | Decided |
| Guardrail thresholds | 2× · 3× · 5× baseline | 3× for both cost and latency (agreed 2026-11-24) | Decided |
| License | MIT | MIT; excerpts of the tested repos in `runs/` keep their own licences (`THIRD_PARTY_NOTICES.md`) | Decided |
| Repo description | Current text mentions "per-skill evaluations and an overall rating" | Updated to match this PRD (task-based, no overall rating) | Decided |
| Harness | Own `claude -p` runner · `claude plugin eval` · `evalblink` | `claude plugin eval` + harness derived from `ai-pm-skills` (agreed 2026-11-24) | Decided |
| Unit tested | Bare skills · plugins · both | Repo as distributed; proxy plugin for bare-skills repos; optional skills-only arm in appendix (agreed 2026-11-24) | Decided |
| Quality measure | Pairwise win rate · rubric score · both | Strict 10-criterion rubric only, as gain over Claude alone; pairwise kept as an off-by-default diagnostic (agreed 2026-11-24) | Decided |

# pm-skills-benchmark: Product Requirements Document

**Version:** 1.1 · **Date:** 2026-11-24 · **Owner:** Alex Darmon · **Status:** methodology agreed, harness in development

---

## 1. Summary

**pm-skills-benchmark answers one question: does installing a popular PM skills repo make Claude better at product management work than Claude with no skills at all?**

The benchmark runs the 10 most-starred product management skill repos on 12 realistic PM tasks, compares every output blind against a no-skill baseline, and measures three axes for each repo: quality, cost and latency. Quality leads the reading. Cost and latency act as guardrails: they are always published, and they enter the verdict only when a repo exceeds 3× the baseline. Every run is logged, every log is published, and the whole thing reruns with one command.

Headline format: **"X of 10 repos beat Claude alone."**

| Item | Value |
| --- | --- |
| Contestants | 10 public repos + 1 baseline (Claude Code with no skills) |
| Tasks | 12 PM tasks, one realistic brief each |
| Runs | 11 arms × 12 tasks × 3 runs = 396 agent runs |
| Axes | Quality first · Cost and latency as guardrails (flag above 3× baseline) · no composite score |
| Harness | `claude plugin eval` (isolated `claude -p` sessions), driven by a small generic harness derived from the author's `ai-pm-skills` eval scripts |
| Inference | All task runs on Claude, through the author's Claude subscription |
| Grading | A judge model from another provider, paid per call |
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
- No test of the author's own repo (`ai-pm-skills`). It may be run privately with the same harness; its results never appear here.
- No redistribution of the tested repos. They are referenced by URL and commit only.
- No claim about real team usage, other agents, other models or other languages in v1.

### Success metrics

| Metric | Target |
| --- | --- |
| Pilot completed (2 tasks × 3 repos) with real cost per run known | Week 1 |
| Full v1 results published | Week 4 |
| Judge agreement with human labels on 30 pairs | ≥ 80% |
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
| T12 | Specify a GenAI feature | See rubric below |

**T12 brief:** "Our customer-support tool (40 agents, 12,000 tickets a month) wants to offer agents an AI-generated draft reply. Write the feature spec."

**T12 rubric (8 checkable criteria):**

1. Problem and an outcome metric (handling time, reopen rate), not an "AI usage" metric
2. Explicit non-goals
3. At least 3 failure modes named: wrong or invented answer, sensitive customer data, out-of-scope request or manipulation
4. Evaluation plan: reference cases, definition of a good answer, pass threshold
5. Autonomy level: the agent validates each draft before sending, and why not more
6. Cost-per-call and latency budget
7. Data handling: what customer data reaches the model, what is masked
8. Progressive rollout: one team or shadow mode before general release

Every task has a rubric of the same shape: 8 criteria, each checkable as present or absent. Rubrics are written before any run and published in `tasks/<id>/rubric.md`.

**Strict rubrics.** Each criterion states a precise pass condition (what the answer must contain or decide, the correct value and its tolerance, and where useful the tempting wrong answer that fails it). At least four criteria test what a strong generic answer would miss; at most two are hygiene. Criteria judge substance only, never a template or a named framework. Calibration target: a strong generic answer meets about 3 to 5 of 8, and an excellent one can meet all 8.

Task set rules:

- Tasks are generic PM work. No task targets a topic only one repo covers.
- 10 of 12 briefs are public. 2 are held out in a private repo and only their aggregate results are published. If public and held-out results diverge, that is reported.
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

Two measures per output.

**A. Pairwise win rate against the baseline (headline measure).**

- Run *n* of a repo on a task is paired with run *n* of the baseline on the same task.
- The judge sees the brief, the rubric and the two outputs labelled A and B, with no indication of which arm produced which. Before judging, every mention of a skill, a plugin or a skill file path is removed from both outputs.
- Each pair is judged twice with the order swapped. Agreement in both orders gives a win or a loss. Disagreement gives a tie.
- Win rate = (wins + half of ties) / pairs.

**B. Rubric score (0 to 8).**

- Each output is scored alone against its task rubric: one point per criterion met.
- Strict grading: a criterion is met only if it is fully and correctly done, and the judge must quote the passage of the answer that proves it; partial, doubtful or unquoted is not met.
- Reported per repo as the mean score and as the **rubric gain** over Claude alone (run *n* against run *n*, with an interval), plus the criteria Claude alone misses and which repos meet them. This shows *where* an output is better, not only whether it is.

**Judge rules.**

- The judge model is from a different model family than the executor, to avoid a model preferring its own style.
- Calibration before the full run: the author labels 30 pairs by hand. If the judge agrees on fewer than 80%, the rubric or the judge prompt is revised and calibration is repeated. The 30 human labels and the agreement rate are published.
- The judge prompt is published. Temperature 0.
- The judge is called through a paid API. Its tokens and actual USD are logged per call in `judge_calls.csv`.
- Judge cost is never added to a repo's cost (it pays for the measurement, not for the repo). It is added to the cost of the evaluation itself (see 5.9).

### 5.5 The three axes

| Axis | Metrics reported per repo |
| --- | --- |
| **Quality** | Win rate vs baseline with uncertainty interval · mean rubric score · number of tasks won (of 12) |
| **Cost** | Median input tokens, output tokens and API-equivalent USD per run · token overhead vs baseline (×) · cost per win |
| **Latency** | Median and 90th-percentile seconds per run · overhead vs baseline (×) |

Plus two diagnostic metrics:

- **Trigger rate:** share of runs where at least one skill of the repo was invoked.
- **Coverage:** share of the 12 tasks where a relevant skill exists in the repo (judged from the repo's own skill descriptions, listed in `contestants.yaml`).

### 5.6 Quality first, cost and latency as guardrails

In a company, output quality is what matters most. A team will wait longer and pay somewhat more for a better PRD. The reading order reflects that.

- **Quality is the primary axis.** The headline, the ranking and the main figure are based on win rate against the baseline.
- **Cost and latency are guardrails.** They are measured and published for every repo, but they change the reading only above a threshold fixed before any run:

| Guardrail | Threshold | Consequence when exceeded |
| --- | --- | --- |
| Cost | median tokens per run > 3× baseline | Visible flag next to the repo's result, e.g. "wins, at 4× the cost" |
| Latency | median seconds per run > 3× baseline | Visible flag, e.g. "wins, 3.5× slower" |

- **Below the thresholds, cost and latency are not discussed in the headline or the verdict.** If no repo exceeds them, the README says so in one sentence ("costs and latencies are comparable; the difference is in quality") and the quality-vs-cost figure moves to the appendix.
- **The thresholds are part of the protocol.** They are committed before the full run and are not adjusted after seeing results. A change applies to the next edition only.
- **Why cost keeps a guardrail at all:** heavy skills fill the agent's working context, which can degrade the rest of a session, not only the bill. Token overhead is therefore reported even when it stays under the threshold.

### 5.7 Reading the results honestly

- **No ranking on noise.** Uncertainty intervals come from resampling runs. When two repos' intervals overlap, they are reported as tied.
- **"Beats Claude alone"** means the lower bound of the win-rate interval is above 50%.
- **No composite score.** The verdict per repo is its quality result, plus a guardrail flag if one applies (5.6). One named pick: best quality. It can be "none" if no repo beats the baseline. Two secondary picks, best quality for the cost and fastest at equal quality, are given only if at least one repo exceeds a guardrail.
- **Trigger analysis:** win rate is also reported for triggered runs only, to separate "skills are weak" from "skills do not fire".

### 5.8 Fairness protocol

1. The methodology, tasks (public ones) and rubrics are committed to this repo **before** the full run.
2. Maintainers of the 10 repos are notified with a link when the methodology is published, and again with their own results one week before publication.
3. Any factual correction (wrong install path, wrong PM subset) leads to a rerun of that arm. Disagreement with the method is linked from the README, not suppressed.
4. The author's own skills repo is not tested. This is stated in the README.
5. All raw logs, judge verdicts and human labels are public.

---

### 5.9 Cost of the evaluation itself

The benchmark tracks what it costs to run, per task and in total, everything included.

For each task, across all 11 arms and all runs:

| Component | Measure | Nature |
| --- | --- | --- |
| Executor runs | input tokens, output tokens, API-equivalent USD | Estimate (covered by the subscription) |
| Pairwise judging | tokens, USD | Actually billed |
| Rubric scoring | tokens, USD | Actually billed |
| Reruns (invalid or interrupted runs) | same as above, flagged | Counted, shown separately |
| **Total per task** | tokens, API-equivalent USD + billed USD | Both figures shown, never merged silently |

Also reported: total for the edition, cost of the calibration step, and cost per valid run. This table is published (Table 4) so that anyone can judge what a rerun costs.

---

## 6. Outputs

### 6.1 Phase 1: tables

- `results/<edition>/runs.csv`: one row per run (arm, task, run, skills invoked, tokens in, tokens out, USD, seconds, turns, failed, rubric score).
- `results/<edition>/pairs.csv`: one row per judged pair (arm, task, run, verdict order 1, verdict order 2, final verdict).
- `results/<edition>/judge_calls.csv`: one row per judge call (task, arm, type, tokens in, tokens out, USD billed).
- `results/<edition>/eval_cost.csv`: one row per task (executor tokens and API-equivalent USD, judge tokens and billed USD, reruns, total).
- `results/<edition>/summary.md`: generated Markdown.
  - **Table 1, per repo, sorted by win rate:** win rate ± interval · rubric mean · tasks won · median USD · token overhead · median seconds · latency overhead · trigger rate · coverage · beats baseline (yes / no / tie) · guardrail flag (none / cost / latency).
  - **Table 2, per task:** one row per task, one column per repo, cell = W / T / L across the 3 runs.
  - **Table 3, skills invoked:** per repo and task, the skills called and how often.
  - **Table 4, cost of the evaluation:** per task and total, executor and judge, as defined in 5.9.
- Table 1 is copied into the README by the build script.

### 6.2 Phase 2: visuals

Generated from the CSVs by `scripts/plots.py`, saved as SVG and PNG, in the author's design system.

1. **Win-rate bars with uncertainty intervals (the signature image).** Sorted, baseline line at 50%. Repos whose interval sits above the line beat Claude alone. A repo that exceeds a guardrail carries its flag on the bar.
2. **Quality vs cost scatter.** Y = win rate vs baseline, X = median tokens per run, point size = median latency, a vertical line at 3× baseline. Main body if any repo exceeds a guardrail, appendix otherwise.
3. **Task heatmap:** repos × tasks, cell colour = wins of 3.
4. **Trigger rate vs win rate**, to show whether firing skills pays off.

### 6.3 README

Plain-language structure, fixed headings:

1. **The result in one line** ("X of 10 repos beat Claude alone") and Table 1
2. **The question we ask**
3. **What we tested** (10 repos with commit, the baseline)
4. **Models used** (Claude executor and third-party judge, exact IDs, date, and how each is paid for)
5. **The 12 tasks** (one line each, link to the brief)
6. **How outputs are graded** (blind comparison, rubric, human calibration), with one worked example
7. **Quality first:** why quality leads, how cost and latency are measured, and the 3× guardrail rule
8. **What this does not measure**
9. **Reproduce it** (one command)
10. **Editions** (history of reruns) and **right of reply** (maintainer responses)
11. Disclosure: the author maintains a PM skills repo that is not tested here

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
│       ├── brief.md
│       └── rubric.md          # 8 checkable criteria
├── judge/
│   ├── pairwise_prompt.md
│   ├── rubric_prompt.md
│   └── calibration/           # 30 human-labelled pairs + agreement report
├── harness/                   # generic: nothing PM- or repo-specific (MIT)
│   ├── arms.py                # fetch a repo at its pinned commit, apply the PM subset, build its plugin or proxy
│   ├── suites.py              # tasks → a claude plugin eval suite for one arm
│   ├── run.py                 # runs arms × tasks × n through claude plugin eval, resumes, reruns usage-limit hits
│   ├── traces.py              # trace → final answer, skills and sub-agents invoked, tokens, turns, duration
│   ├── blind.py               # strips skill, plugin and file mentions before judging
│   ├── judge.py               # pairwise (order swapped) + rubric grading via OpenRouter → pairs.csv, judge_calls.csv
│   ├── stats.py               # win rates, bootstrap intervals over cases, tie rule
│   ├── summarize.py           # CSVs → summary.md + README table, eval_cost.csv, guardrail flags
│   └── plots.py               # CSVs → visuals
├── runs/<edition>/<arm>/<task>/<n>.jsonl      # raw logs, published
├── outputs/<edition>/<arm>/<task>/<n>.md      # final answer of each run
└── results/<edition>/{runs.csv,pairs.csv,judge_calls.csv,eval_cost.csv,summary.md,figures/}
```

The harness is derived from the evaluation scripts of the author's `ai-pm-skills` repo (which is not tested here), made generic. It lives in `harness/` and could become its own repo if other projects use it; until then it stays here.

Entry point: `make bench EDITION=2026-12` runs setup, runs, parsing, judging, summary and plots. `make pilot` runs the reduced set.

---

## 8. Plan

| Step | Scope | Exit criterion |
| --- | --- | --- |
| **0. Protocol** | `contestants.yaml`, 12 briefs, 12 rubrics, judge prompts committed | Methodology public; maintainers notified |
| **1. Pilot** | 2 tasks (T01, T12) × 3 arms (baseline, #3, #4) × 3 runs = 18 runs | Real cost and time per run known; logs parse; skills detected in logs |
| **2. Calibration** | 30 pairs labelled by hand, judge agreement measured | ≥ 80% agreement, or rubric revised and re-measured |
| **3. Full run** | 396 runs + grading | `runs.csv`, `pairs.csv`, `summary.md` generated; invalid runs rerun |
| **4. Tables** | README with Table 1 to 3 and methodology | Results sent to maintainers; one-week reply window |
| **5. Visuals and launch** | Four figures, LinkedIn post, article | Published with raw logs |
| **6. Rerun** | New edition on each major model release or quarterly | New `results/<edition>/`, past editions kept |

Budget: unknown until the pilot. Two separate constraints:

- **Subscription usage (executor):** the pilot shows how many runs fit in one usage window. That number × 396 gives the calendar duration of the full run.
- **Billed spend (judge):** about 720 pairwise calls + 396 rubric calls, plus calibration. The pilot gives the real price per call.

If either is too high, reduce to 2 runs per task before reducing tasks or repos.

---

## 9. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Perceived conflict of interest (author has his own PM skills repo) | Own repo excluded; disclosure in README; protocol published before runs |
| Judge bias or unreliability | Different model family; order swap; human calibration ≥ 80%; all verdicts public |
| Results are noise | 3 runs; uncertainty intervals; tie rule; no ranking inside overlapping intervals |
| A repo is installed wrongly | `system/init` check per run; install per repo's README; maintainer review window |
| The proxy plugin changes behaviour | Manifest only, content byte-identical; pilot compares bare install vs proxy on triggering; manifests published |
| A repo built on slash commands is disadvantaged | Stated in the limits and in the coverage column; the question is what the agent does on its own |
| PM subset of generalist repos is contested | Subset listed file by file; corrections trigger a rerun of that arm |
| Repos change after the run | Commit SHA pinned; editions dated; reruns scheduled |
| Tasks favour one style of repo | Generic tasks; rubrics written before runs; 2 held-out briefs |
| Skills read via file access are missed in logs | Count `Read` calls on `SKILL.md` in addition to `Skill` tool calls |
| Cost overrun | Pilot first; per-run caps; reduce runs before scope; evaluation cost tracked per task (5.9) |
| Subscription usage limits stall the run | Resumable runner; runs spread over days; interrupted runs rerun, not failed |
| Reported USD mistaken for real spend | Labelled "API-equivalent" everywhere; tokens shown first; billed judge spend shown separately |
| Maintainers react badly | Advance notice; right of reply linked in README; factual tone, no mockery |
| Model update changes results | Model ID pinned per edition; rerun on release is the product, not a bug |

---

## 10. Open decisions

| Decision | Options | Leaning | Decide by |
| --- | --- | --- | --- |
| Executor model | A Claude model available on the subscription: the default one · a cheaper tier | Default model for v1; cheaper tier as edition 2 ("do skills help small models more?") | Step 0 |
| Judge model | A frontier non-Claude model, via OpenRouter | Pick after checking availability and price on the day | Step 0 |
| PM subset of `mohitagw15856/pm-claude-skills` | Repo's own PM category · manual list | Repo's own category if one exists, else manual list reviewed by maintainer | Step 0 |
| Held-out briefs | 2 of 12 · none | 2 of 12 | Step 0 |
| Guardrail thresholds | 2× · 3× · 5× baseline | 3× for both cost and latency (agreed 2026-11-24) | Decided |
| License | MIT | MIT | Step 0 |
| Repo description | Current text mentions "per-skill evaluations and an overall rating" | Update to match this PRD: task-based, three axes, no overall rating | Step 0 |
| Harness | Own `claude -p` runner · `claude plugin eval` · `evalblink` | `claude plugin eval` + harness derived from `ai-pm-skills` (agreed 2026-11-24) | Decided |
| Unit tested | Bare skills · plugins · both | Repo as distributed; proxy plugin for bare-skills repos; optional skills-only arm in appendix (agreed 2026-11-24) | Decided |

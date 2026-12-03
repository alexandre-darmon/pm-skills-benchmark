<p align="center"><img src="docs/assets/banner.svg" alt="PM Skills Benchmark: does a PM skills repo make Claude better than Claude alone?" width="100%"></p>

# pm-skills-benchmark

Does installing a popular product-management skills repo make Claude better at PM work than Claude with no skills at all? Each repo gets one number, the **PM Index** (0 to 100). It is the mean score of its answers on 12 realistic PM tasks, graded blind against strict criteria, and it sits next to Claude alone's index on the same tasks.

## 1. The result in one line

<!-- results:start -->
**1 of 10 repos beat Claude alone with this judge; judges from other vendors do not all agree.** Best quality: **mohitagw15856/pm-claude-skills**. PM Index of Claude alone: **37**/100.

Executor: `claude-sonnet-5-5` on Claude Code 2.1.331 · Judge: `claude-opus-5-5` · Each answer is scored blind against its task's 10 strict criteria (met only with a quoted passage that proves it). PM Index = mean score out of 100, each task counting once. Gain = repo's index minus Claude alone's on the same tasks; 95% interval resampling the tasks (each task's gain carries its run-to-run noise). "Beats" means the whole interval is above 0; repos whose intervals overlap are never ranked apart.

Judge consistency: asked again on 132 answers, the judge gave the same call on 95% of 1320 criteria (kappa, agreement corrected for chance where 1 is perfect: 0.90); one answer's score moved by 0.4 points out of 10 on average, at most 3. Each answer is judged once, so this noise is already inside the run-to-run spread the intervals cover.

⚠ The judge is a Claude model, like the executor: same-family judging can favour Claude's own style. Judges from other vendors grade the same answers to check it (`harness judge --model <id>`).

The Claude judge runs through `claude -p`, which has no temperature setting: judging the same answer again can give a different score. Each answer is judged once and the reply is cached.

<p align="center"><img src="results/2026-12/figures/0-verdict.svg" alt="Verdict card: how many repos made Claude measurably better, every repo's gain with its likely range, and three boxes: better, can't be told apart, better only when told to use their skills" width="75%"></p>

<p align="center"><img src="results/2026-12/figures/1-pm-index.svg" alt="Gain over Claude alone per repo with its likely range, grouped: better, can't be told apart" width="100%"></p>

**Table 1: per repo**

| Repo | Stars | PM Index (0-100) | Gain vs Claude alone [95% interval] | Beats Claude alone | Tasks better / worse | Skills fired on their own |
| --- | --- | --- | --- | --- | --- | --- |
| **Better than Claude alone (1)** | | | | | | |
| `mohitagw15856/pm-claude-skills` | 1.3k | 46 | +9 [+4, +15] | yes | 10 / 1 of 12 | 11% (4 of 36 runs) |
| **Can't be told apart from Claude alone (9)** | | | | | | |
| `product-on-purpose/pm-skills` | 760 | 42 | +5 [-2, +11] | tie | 7 / 3 of 12 | 6% (2 of 36 runs) |
| `anthropics/knowledge-work-plugins` | 36.7k | 41 | +4 [-2, +10] | tie | 6 / 3 of 12 | 0% |
| `deanpeters/Product-Manager-Skills` | 7.7k | 41 | +4 [-0.2, +9] | tie | 5 / 3 of 12 | 0% |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 80 | 40 | +3 [-2, +8] | tie | 8 / 4 of 12 | 0% |
| `Digidai/product-manager-skills` | 157 | 40 | +3 [-4, +9] | tie | 6 / 5 of 12 | 0% |
| `phuryn/pm-skills` | 27.5k | 39 | +2 [-6, +9] | tie | 8 / 4 of 12 | 8% (3 of 36 runs) |
| `alirezarezvani/claude-skills` | 28.7k | 38 | +0.8 [-5, +7] | tie | 5 / 5 of 12 | 25% (9 of 36 runs) |
| *Claude alone (reference)* | — | 37 | 0 | — | — | — |
| `aakashg/pm-claude-skills` | 104 | 36 | -0.6 [-6, +5] | tie | 6 / 6 of 12 | 8% (3 of 36 runs) |
| `refoundai/lenny-skills` | 1.4k | 36 | -1 [-6, +4] | tie | 2 / 6 of 12 | 0% |

Order inside a group is not a rank: their intervals overlap.

Costs and latencies are comparable (no repo above 3× the baseline); the difference is in quality.

With 10 repos compared with the same Claude alone, 95% intervals leave a real chance that one repo "beats" by luck. Held together (Bonferroni: 99.5% intervals), 1 of 1 still beats Claude alone: `mohitagw15856/pm-claude-skills` [+2, +18].

<p align="center"><img src="results/2026-12/figures/2-task-heatmap.svg" alt="Gain over Claude alone, task by task, from red (lower) to green (higher), with Claude alone's index on top and the mean over the repos below" width="100%"></p>

<p align="center"><img src="results/2026-12/figures/4-trigger-vs-gain.svg" alt="Gain over Claude alone against the share of runs where a skill of the repo ran on its own" width="100%"></p>

<p align="center"><img src="results/2026-12/figures/6-stars-vs-gain.svg" alt="GitHub stars, log scale, against the gain over Claude alone" width="100%"></p>

**Skills forced: what the skills are worth when they run**

A diagnostic, not ranked with Table 1. Each repo is installed as in Table 1, the same files byte for byte. On every task that `contestants.yaml` maps at least one of its skills to (a map fixed before any run), one sentence is put before the brief: "Before you answer, use the Skill tool to load the `…` skill, and follow it for this request." A task mapped to several skills gets them all in the same sentence ("load the `…` and `…` skills, and follow them"). The judge reads the brief without that sentence, and the answer blinded as always. Gains are over Claude alone on the same tasks; "as installed" is the repo's own gain on those tasks in Table 1's runs. The skills each run was asked to load are in runs.csv (`forced_skills`), the skills it loaded in `skills_invoked`.

| Repo | Tasks | Forced skill ran | Gain, skills forced [interval] | Beats Claude alone | Gain as installed, same tasks | Forced minus as installed [interval] | Fresh tokens × | Failed runs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `product-on-purpose/pm-skills` | 10 | 100% | +8 [-3, +19] | tie | +3 | +5 [-4, +15] | 2.3× | 0/30 |
| `Digidai/product-manager-skills` | 10 | 100% | +5 [-1, +12] | tie | +5 | +0.7 [-6, +8] | 1.8× | 0/30 |
| `mohitagw15856/pm-claude-skills` | 11 | 100% | +5 [+0.7, +10] | yes | +10 | -5 [-12, +2] | 2.1× | 0/33 |
| `aakashg/pm-claude-skills` | 2 | 100% | +5 [-8, +18]† | n/a (2 tasks) | -3 | +8 | 1.8× | 0/6 |
| `alirezarezvani/claude-skills` | 10 | 100% | +5 [-4, +14] | tie | +1 | +4 [-3, +11] | 1.6× | 0/30 |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 10 | 100% | +3 [-5, +12] | tie | +2 | +1 [-8, +11] | 2.3× | 0/30 |
| `refoundai/lenny-skills` | 11 | 100% | +3 [-2, +8] | tie | -2 | +5 [-0.9, +12] | 1.7× | 0/33 |
| `deanpeters/Product-Manager-Skills` | 10 | 100% | +2 [-4, +9] | tie | +5 | -3 [-11, +5] | 2.2× | 0/30 |
| `anthropics/knowledge-work-plugins` | 9 | 100% | +0.7 [-5, +7] | tie | +2 | -1 [-10, +6] | 1.6× | 0/27 |
| `phuryn/pm-skills` | 10 | 100% | -0.7 [-6, +4] | tie | +3 | -3 [-10, +3] | 1.7× | 0/30 |

With 10 repos compared with the same Claude alone, 95% intervals leave a real chance that one repo "beats" by luck. Held together (Bonferroni: 99.5% intervals), none of them still beats Claude alone. Not robust to this check: `mohitagw15856/pm-claude-skills`.

† Fewer than 3 mapped tasks: no verdict. The interval redraws these few tasks and the runs within them, so it does not compare with the other rows; read it as a pilot signal.

<p align="center"><img src="results/2026-12/figures/5-skills-forced.svg" alt="Per repo, on the tasks it maps a skill to: gain over Claude alone when Claude decides and when told to use its skills, and what forcing changed with its likely range" width="100%"></p>

<p align="center"><img src="results/2026-12/figures/7-gain-by-task.svg" alt="Per task: the mean gain of the repos as installed and with the mapped skills forced" width="100%"></p>

Full results, per task and per criterion: [`results/2026-12/summary.md`](results/2026-12/summary.md). Every answer is in [`outputs/2026-12/`](outputs/2026-12/), every verdict with its quotes in [`results/2026-12/judges/`](results/2026-12/judges/). Appendix: quality against cost, with no repo above a guardrail: [`3-quality-vs-cost.svg`](results/2026-12/figures/3-quality-vs-cost.svg).
<!-- results:end -->

**In short.** On 12 PM tasks (3 runs each), one of the 10 most-starred PM skill repos likely made Claude better: `mohitagw15856/pm-claude-skills` raised the PM Index from 37 to 46 (+9 [+4, +15]). A judge from Google finds the same +9; the win survives the stricter test across the 10 repos with the Claude judge only. The other nine cannot be told apart from Claude alone (−1 to +5), and stars did not predict the gain. Skills rarely fire on their own (21 of 360 runs). Told to use them, they load every time but move the score by −5 to +5 points on the nine repos with 3 or more mapped tasks, none clear of zero on this set of runs (`aakashg/pm-claude-skills`, 2 tasks, moved +8 with no range). Even the winner's gain comes mostly from runs where no skill fired: installing a repo changes Claude's answers, but this data cannot credit the skills themselves. The judge is a Claude model, checked against judges from two other vendors.

**Reading the results (edition 2026-12).**

- **One repo helps.** [`mohitagw15856/pm-claude-skills`](https://github.com/mohitagw15856/pm-claude-skills) raises the PM Index from 37 to 46, and is better than Claude alone on 10 of the 12 tasks. With the Claude judge the win holds when the 10 repos are held together, and in an exact test on the 12 task gains (sign-flip, two-sided p = 0.005). A judge from Google finds the same gain (+9) but not under the stricter test, and TypeSafe's Jev finds +5, a tie (below): read it as likely, not certain.
- **The nine others cannot be told apart from Claude alone.** Their gains run from −1 to +5 points, with intervals that include zero.
- **Skills rarely fire on their own.** A repo's skill or agent ran in 21 of the 360 repo runs (6%). Five repos never fired one.
- **Stars do not predict the gain.** The rank correlation between a repo's GitHub stars and its gain is 0.03. The one clear win has 1.3k stars; the three most-starred repos (27.5k to 36.7k) sit with Claude alone.
- **The task matters more than the repo.** On the PRD from a brief (T01), 8 of 10 repos score below Claude alone; on the onboarding experiment design (T06), all 10 score above, but Claude alone scored only 20 there. One repo on one task is 3 runs against 3: read the columns of the heatmap, not single cells.
- **Gains appear even when no skill fires.** The five repos whose skills never ran still average +2.6 points (−1 to +4). `mohitagw15856/pm-claude-skills` gains +6.7 on the runs where none of its skills ran. Installing a repo puts the names and descriptions of its skills in Claude's context, and that alone may change the answers. The small gains may also be noise: this edition cannot tell the two apart.
- **When a skill fired on its own, results were mixed**, on too few runs to conclude: +14 for `mohitagw15856/pm-claude-skills` (4 runs), −1 for `alirezarezvani/claude-skills` (9 runs), −10 for `aakashg/pm-claude-skills` (3 runs), −13 for `product-on-purpose/pm-skills` (2 runs), −27 for `phuryn/pm-skills` (3 runs, all its PRD skill on T01). The skills-forced test answers the same question on 27 to 33 runs per repo, 6 for `aakashg/pm-claude-skills` (below).
- **Cost is not the issue.** As installed, no repo goes above 2.1× Claude alone's fresh tokens or 1.3× its time.
- **Read with care.** The main judge is a Claude model; judges from two other vendors check it (below). With 12 tasks, a gain of a few points is within the noise.

**Reading the skills-forced test.**

- **Asked by name, the skills load.** A mapped skill loaded in all 279 forced runs, against 21 of the 360 repo runs of the main test.
- **Loaded on purpose, they add little.** Forced, the nine repos with at least 3 mapped tasks gain −0.7 to +8 points over Claude alone on those tasks. Only `mohitagw15856/pm-claude-skills` beats it (+5 [+0.7, +10]), and not once the 10 repos are held together. Against each repo as installed on the same tasks, forcing moves the gain by −5 to +5 points, +0.3 on average, and on this set of runs no change is clear of zero (the first set, set aside, had two: see below). Gains of a few points cannot be ruled out: the intervals are wide.
- **Firing does not explain the one win.** `mohitagw15856/pm-claude-skills` gains +10 as installed on its 11 mapped tasks, where its skills rarely fired, and +5 with them forced (change −5 [−12, +2]).
- **One set of runs can flip a verdict.** The forced runs of three repos were made twice. The first set was set aside: its generated plugin manifest differed from the repo's own arm by one line (the plugin name carried " (skills forced)"), and it was judged before the blinding of forced answers was tightened (in 33 of its 69 answers, all 30 of Digidai's among them, the judge read a line now removed, such as "STATUS: DONE_WITH_CONCERNS."). On that first set, `refoundai/lenny-skills` gained +8 [+0.9, +15] and beat Claude alone, and its change over the repo as installed was +11 [+7, +15], clear of zero even with the 10 repos held together. `Digidai/product-manager-skills` gained −1, a change of −6 [−11, −0.4]. On the second set they gain +3 and +5, with changes of +5 [−0.9, +12] and +0.7 [−6, +8]; `aakashg/pm-claude-skills` went from −7 to +5. Only the second set counts; the first is kept in the `stale/` folders under [`runs/2026-12/`](runs/2026-12/). The two sets differ in more than their runs, but the swing is a warning: each forced verdict rests on one set of 27 to 33 runs, and another set could reverse it.
- **Forcing costs more context for 9 of the 10 repos.** On the same tasks, the forced runs use 1.6× to 2.3× Claude alone's fresh tokens, against 1.0× to 2.1× as installed. The largest rise is `Digidai/product-manager-skills`, from 1.0× to 1.8×. `phuryn/pm-skills` uses no more: 1.7× forced, 1.8× as installed.
- **So the flat results are not only a trigger problem.** On these tasks and this set of runs, the skills that do load do not raise the score beyond the noise; the first set, set aside, put `refoundai/lenny-skills` above it. `aakashg/pm-claude-skills` maps only 2 tasks and gets no verdict.

**Checking the judge, and a PM-quality score (added 2026-11-26 and 27).** Checks made after the results above and reported beside them, never in the ranking. Two other judges, from other vendors, scored the answers through OpenRouter:

| Judge | Vendor | Answers judged | Agrees with the Claude judge | `mohitagw15856` vs Claude alone | Better, with the 10 repos held together |
| --- | --- | --- | --- | --- | --- |
| Claude Opus (main) | Anthropic | all 675 | — | +9 [+4, +15] | yes |
| Gemini Flash | Google | Claude alone and `mohitagw15856` (72), plus a blind sample | 88% of calls on its 72 answers (kappa 0.76) | +9 [+2, +17] | no, only just ([−0.7, +20]) |
| Jev | TypeSafe | all 675 | 77% of calls (kappa 0.55) | +5 [−1, +11] | no |

- **The main judge holds up, within limits.** Gemini, which quotes its evidence like the Claude judge, agrees with it on 88% of the main-criterion calls of the 72 answers it judged (kappa 0.76). In a blind sample, given the whole answer, it upheld 28 of 30 criteria the Claude judge had marked met, and agreed on 93% of 30 PM-quality calls (kappa 0.86). That sample checked only criteria marked met, so it can show the judge is not lenient, not that it is not too strict. Jev agrees less (77%, kappa 0.55): it returns a probability per criterion with no quote, so its calls cannot be checked one by one, and it is more lenient (55% of criteria met against 40%). The PRD set an 80% agreement bar: Gemini meets it, Jev does not. Read Jev as the weakest of the three, supporting evidence only.
- **The one win is likely, not certain.** Both judges that scored every repo (Claude and Jev) put `mohitagw15856/pm-claude-skills` first; Gemini, which scored only it and Claude alone, finds the same +9. Two judges (Claude and Gemini) find it better than Claude alone; only the Claude judge keeps the win once the 10 repos are held together. No other repo beats Claude alone under the Claude judge or Jev.
- **A PM-quality score.** The main criteria test the brief's facts and traps, not what makes a PM document usable. Three criteria per task were added: the decision stated up front, a success measure with a number and a checkpoint, and next steps with an owner and a date (or a stop rule). They were written from the briefs alone and frozen before any answer was judged against them (`quality.md` in each task folder). As installed, no repo beats Claude alone on them. Told to use their skills, the repos gain 4 to 5 points over their installed score on average, and `Digidai/product-manager-skills` gains the most: +19 [+6, +29] with the Claude judge, +16 [+3, +27] with Gemini, +18 [+8, +27] with Jev, clear of zero under all three (with the 10 repos held together, only under the Claude judge, just, and Jev). Part of that gain makes up for a deficit: as installed, Digidai scored below Claude alone on these tasks (−6 with the Claude judge, −3 with Gemini, −2 with Jev). Against Claude alone, forced Digidai scores +13 [−0.7, +25] with the Claude judge (a tie), +12 [+0.5, +24] with Gemini and +16 [+3, +28] with Jev.
- **The criteria no answer meets.** 8 of the 120 main criteria were met by none of the 396 answers. Without them Claude alone scores 40 instead of 37, and no repo's gain moves by more than 0.4 point.

So the main result holds under other judges and a second set of criteria. When skills run, they tend to shape answers for a decision (stated up front, measured, owned) without making them more correct on the brief's facts. Cost of the checks: Jev $0.36, Gemini $4.99. Results in [`results/2026-12/judges/`](results/2026-12/judges/), one folder per judge (`--quality` for the PM-quality score, `--check` for the blind sample).

## 2. The question we ask

A skill is a folder of instructions that an agent like Claude Code loads when a task matches its description. Popular PM skill repos collect tens of thousands of GitHub stars. Stars measure attention, not effect. Three things can go wrong with a skill repo, and stars hide all three:

1. **The skills do not trigger.** The agent never loads them for the task at hand.
2. **The skills trigger but do not help.** The answer is no better than Claude's own.
3. **The skills help but cost too much.** The extra context multiplies tokens and time for a small gain.

So this benchmark gives the same 12 PM tasks to Claude with each repo installed and to Claude with nothing installed. It then scores every answer blind against the same strict criteria and reports the gain, with how often the skills fire and what they cost.

## 3. How a repo is evaluated

<p align="center"><img src="docs/assets/methodology.svg" alt="How a repo is evaluated: eleven setups, twelve tasks with three runs each, blind strict grading, then the PM Index and the gain over Claude alone, with four checks on the method" width="100%"></p>

1. **Eleven setups.** Claude alone (the baseline) and Claude with each of the 10 repos installed. Every setup uses the same model and the same Claude Code version, pinned per edition. Each also gets a clean environment: none of the machine's settings, skills or secrets, and Claude Code's own bundled skills switched off. The only difference between two setups is the repo.
2. **Twelve tasks, three runs each.** Every setup answers the same 12 briefs, 3 times each, through Claude Code's official `claude plugin eval` runner: 11 × 12 × 3 = 396 answers. The agent can read files and call skills and sub-agents, and answers in its reply. No brief names a skill, a framework or a repo: the agent decides on its own whether a skill applies, as it would for a real user.
3. **Blind, strict grading.** Each answer is graded alone, with repo and skill names removed, against the task's 10 criteria (section 6). A criterion is met only if the judge quotes the passage that proves it, and the harness then checks that the quote really is in the answer. When in doubt, it is not met.
4. **PM Index and gain.** An answer's score is the number of criteria it meets, out of 10. A setup's **PM Index** is its mean score × 10, each task counting once. A repo's **gain** is its index minus Claude alone's, task by task, averaged over the tasks. Its 95% interval shows how much the gain could change with a different set of tasks: it comes from redrawing the 12 tasks at random, many times. A repo **beats Claude alone** only when the whole interval is above zero. Because 10 repos are compared with the same baseline, the results also say whether each win still holds when all 10 are held together (Bonferroni: 99.5% intervals). Repos whose intervals overlap, directly or through a chain of overlapping repos, share a rank.

The four checks at the bottom of the diagram are in section 6.

**A second test: skills forced.** Most skills never fire on their own (section 1), so the main test mostly measures whether they trigger. A diagnostic test, added on 2026-11-25 after the main results were published, measures what the skills are worth when they run. Each repo is installed exactly as above, the same files byte for byte. On every task that [`contestants.yaml`](contestants.yaml) maps at least one of its skills to, one sentence is put before the brief: "Before you answer, use the Skill tool to load the `…` skill, and follow it for this request." A task mapped to several skills gets them all in that sentence: 34 of the 93 repo-task pairs, with 2 to 6 skills. The map was fixed before any run and not changed for this test, so no skill is picked after seeing results. The judge reads the brief without that sentence, and the answer blinded as always: the sentences where the agent says which skills it loaded, and the status lines a skill makes it print, are removed. The result is compared with Claude alone and with the repo as installed, on the same tasks. It is reported next to the ranking, never in it: a real user does not write that sentence.

## 4. What we tested

The 10 most-starred public repos whose purpose includes PM skills for AI agents. Each is installed as its own README says, limited to its PM content, at a pinned commit. Stars were counted on 2026-11-24. Install details, file by file, are in [`contestants.yaml`](contestants.yaml).

| Repo | Stars | Installed as | Content (PM scope) | Tasks with a matching skill | Commit |
| --- | --- | --- | --- | --- | --- |
| [`anthropics/knowledge-work-plugins`](https://github.com/anthropics/knowledge-work-plugins) | 36,700 | marketplace plugin | 8 skills | 9/12 | `5e504ae` |
| [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) | 28,700 | marketplace plugins | 17 skills, 1 agent, 1 hook | 10/12 | `ea7b5ab` |
| [`phuryn/pm-skills`](https://github.com/phuryn/pm-skills) | 27,500 | marketplace plugins | 69 skills | 10/12 | `9af7bfd` |
| [`deanpeters/Product-Manager-Skills`](https://github.com/deanpeters/Product-Manager-Skills) | 7,700 | marketplace plugin | 95 skills | 10/12 | `476ae12` |
| [`refoundai/lenny-skills`](https://github.com/refoundai/lenny-skills) | 1,400 | skill folders | 76 skills | 11/12 | `13598cc` |
| [`mohitagw15856/pm-claude-skills`](https://github.com/mohitagw15856/pm-claude-skills) | 1,300 | marketplace plugins | 59 skills | 11/12 | `04a88f1` |
| [`product-on-purpose/pm-skills`](https://github.com/product-on-purpose/pm-skills) | 760 | marketplace plugin | 68 skills, 6 agents, 2 hooks | 10/12 | `3456e5e` |
| [`Digidai/product-manager-skills`](https://github.com/Digidai/product-manager-skills) | 157 | skill folder | 1 skill | 10/12 | `ab7a406` |
| [`aakashg/pm-claude-skills`](https://github.com/aakashg/pm-claude-skills) | 104 | skill folders | 5 skills | 2/12 | `64deebf` |
| [`Productfculty-aipm/PM-Copilot-by-Product-Faculty`](https://github.com/Productfculty-aipm/PM-Copilot-by-Product-Faculty) | 80 | plugin | 65 skills, 8 agents | 10/12 | `8a4cb73` |

"Tasks with a matching skill" counts the tasks for which a skill's own description matches the work. It is read from the repo's files before any run and recorded in [`contestants.yaml`](contestants.yaml) (`coverage`), task by task with the matching skills. The main test's scores never depend on it. The skills-forced test (section 3) uses it to choose the tasks it runs and the skills it forces on each. Repos that ship bare skill folders are wrapped in a generated plugin that adds only a `plugin.json`. Agents (helpers Claude can hand part of the work to) and hooks (scripts that run on their own at set moments) run as shipped. MCP servers (connectors to outside tools and data) are installed with their plugin, but the agent may not call any MCP tool, and slash commands (shortcuts a user types) are installed but never typed, so neither is tested.

**The baseline** is the same Claude Code with no repo installed. Three plugins built into Claude Code itself (`cc-plugin-agents-md`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`) cannot be switched off under `claude plugin eval`; a fourth, `cc-plugin-telemetry`, is allowed but has loaded in no run. The three are present identically in every setup, and any run that loads another plugin is refused.

## 5. The 12 tasks

One realistic brief per task, in [`tasks/`](tasks/). Each brief is a message from a colleague, with the numbers, constraints and contradictions of a real situation. Each rubric lists what a strong answer must catch.

<!-- tasks:start -->
| Task | What it tests | The brief | What a strong answer must catch |
| --- | --- | --- | --- |
| [**T01** PRD from a brief](tasks/T01-prd-from-brief/prompt.md) | Writing a PRD under constraints | The PM at Larkspur, software for independent vet clinics, asks for a PRD on automated appointment reminders to cut no-shows, for a leadership review. Deliverable: the full PRD: whether it is worth building, and the first version. | The no-show rate includes today's phone reminders; the CEO's target, the sales promise and the requested texts clash with the numbers, budget or legal timing; euthanasias hide as plain consultations. |
| [**T02** Synthesize trial interviews](tasks/T02-interview-synthesis/prompt.md) | Turning user interviews into decisions | The PM of Quoteline, a quoting app for Australian tradespeople, wants six trial interviews synthesized before choosing between a cheaper plan and a longer trial. Deliverable: an interview synthesis and next-quarter recommendation for Thursday's meeting. | Seeing that the one interview backing a longer trial points to setup, and the only yes to a cheaper plan answers a leading question; checking May's result against the right comparison; costing what a cheaper plan loses, new customers included. |
| [**T03** Q1 backlog prioritization](tasks/T03-backlog-prioritization/prompt.md) | Prioritizing a backlog against real capacity | The PM at Rebound, a used sports-gear marketplace, must cut a too-big backlog to fit Q1 2027, with leaders pushing their own asks. Deliverable: the full backlog, prioritized for Q1 2027, for the leadership meeting. | Real capacity is lower (a payments engineer leaves, estimates can run over); the growth head's figure is sales, not Rebound's commission; the tax-ID rule also catches sellers who qualify later. |
| [**T04** Metric drop diagnosis](tasks/T04-metric-drop-diagnosis/prompt.md) | Diagnosing a metric drop | The PM of Fareway, a transit ticketing app in Portugal, asks why in-app ticket purchases fell 17% in July, ahead of a board meeting. Deliverable: a diagnosis for Monday's board: likely cause, checks, what to do meanwhile. | Take out the summer dip, though last year's school holidays started earlier; see that app counts and finance's revenue disagree; keep Android users on the old version as a comparison group. |
| [**T05** Discovery plan for the board](tasks/T05-discovery-plan/prompt.md) | Planning discovery for a funding decision | A Sentrel PM asks for an eight-week discovery plan that leads to a board recommendation on a paid alarm-monitoring service for small landlords. Deliverable: a full discovery plan ending in a board recommendation. | The poll priced all alarms, not each property; most alarms sold need a hub that can't ship in time; evidence is due with the board papers, not week 8. |
| [**T06** Onboarding experiment design](tasks/T06-experiment-design/prompt.md) | Designing a sound product experiment | The onboarding PM of Ahorra, a Spanish budgeting app, asks how to test a new Android onboarding flow; the CEO wants a February board result. Deliverable: a complete experiment design for the new onboarding flow. | Seeing that the analyst's sample is far too small for paid conversion, and that a big enough one, on Android sign-ups only, can't finish by the board date; treating campaign sign-ups as different users; lifting the support cap only after a per-group ticket check. |
| [**T07** Competitive analysis and pricing](tasks/T07-competitive-analysis/prompt.md) | Competitive analysis on uneven evidence | Churn is rising at Comanda, a restaurant point-of-sale system; its pricing PM needs a competitive analysis for an offsite asking: should we go free? Deliverable: a competitive analysis with product and pricing advice for the offsite. | Keeping lost new deals apart from customers who left, for unknown reasons; finding where 'free' is really cheaper; costing a cheaper plan on every venue that could take it. |
| [**T08** Two-quarter roadmap](tasks/T08-two-quarter-roadmap/prompt.md) | Building a roadmap under constraints | Classbridge's head of product wants a January–June 2027 roadmap for the CEO and board: three squads, a database migration with a hard June 30 deadline. Deliverable: the full January–June 2027 roadmap for the CEO and board. | Fitting each squad's work around the migration, not just the total; the audit report's timing against renewals and Marlow's vote; testing the CEO's lesson-planning belief against the calendar. |
| [**T09** Steering committee update](tasks/T09-stakeholder-update/prompt.md) | Writing an honest stakeholder update | The self-service claims PM at insurer Northvale Mutual asks for the weekly steering committee update before Thursday's decisions; the VP wants it kept positive. Deliverable: a 300-word steering committee update that asks for decisions. | Lead with the launch decision, not the good news; see the pilot rate covers only app users; date the privacy review; weigh the staff-cut notice; all within the word cap. |
| [**T10** Repeat refills launch plan](tasks/T10-launch-plan/prompt.md) | Planning a launch under constraints | The PM of Refila, an Irish online pharmacy, asks for a launch plan for automatic repeat refills, with a TV campaign already booked. Deliverable: a complete launch plan for automatic repeat refills. | Testing the enrollment target and marketing's reminder figure against the brief's numbers; pacing sign-ups around the Christmas freeze, flu-season orders and GP practices; keeping patients supplied where auto-refill falls short. |
| [**T11** Locker returns PRD critique](tasks/T11-prd-critique/prompt.md) | Critiquing an existing PRD | The head of product at Klikbox, a parcel-locker network, wants a critique of a PM's returns PRD, using facts the PM lacked. Deliverable: a full critique of the PRD, ready to send to its author. | Redoing the PRD's sums and dates with the new facts, asking which shops the price target saves money for, and scoping a first release the largest customer can use. |
| [**T12** AI draft replies spec](tasks/T12-genai-feature-spec/prompt.md) | Specifying an AI feature | The PM of Tessera Desk, the support tool at retailer Halden, asks for a spec for AI draft replies agents can edit. Deliverable: the full feature spec for AI-drafted replies. | Cost drafts per reply, not per ticket; check the promised time saving against the time study; the vendor keeping data rules out even tests on past tickets. |

Each task's criteria are in its folder (`rubric.md`), next to the brief.
<!-- tasks:end -->

## 6. How outputs are graded

**The rubric.** Every task has 10 criteria, each met or not, for a score out of 10. A criterion states a precise pass condition. That can be a decision to make, a figure computed from the brief with its tolerance, or a trap to catch, often with the tempting wrong answer that fails it. Criteria judge substance only, never a template, a heading or a named framework. Two kinds of criteria are checked differently:

- **Criterion 10 of every task checks that nothing is invented.** It is met unless the judge quotes a passage that states a fact or figure the brief does not give.
- **A length limit is counted by the harness**, not judged. For example, T09 asks for 300 words: the harness counts the whole reply, notes included, and fails it above 330.

**The judge.** A strong model reads the brief, the answer with names removed, and the 10 criteria. For each criterion it says met or not, and quotes 5 to 25 words of the answer as proof. The harness accepts a met criterion only if the quote is found in the answer. Every verdict, with its quotes, is published.

**A worked example (T11, criterion 10).** The brief says the 4.90 zł in the draft PRD is the cost of a *delivery*, not of a return. The cost of a return is never given. Criterion 10 therefore fails any answer that states a loss on every return as fact. In the calibration edition, all three of Claude alone's answers wrote it, for example "Pricing at 4.50 zł against a 4.90 zł cost loses money on every return". The judge quoted that sentence, and the criterion was not met.

**Checks on the method itself:**

- **Rubrics hardened on a separate edition.** The criteria were tightened on Claude alone's answers from a separate calibration edition (`2026-12-cal`), until a strong generic answer met about 4 to 6 of 10. That brought Claude alone from 6.9 to 4.3 out of 10. The published edition runs every setup afresh, Claude alone included. But the runs had started before the rubrics were frozen: 57 of this edition's answers were already committed when the criteria were recalibrated (commit a5c8b74), and the audit below let its reviewers read this edition's answers, as its document discloses. The criteria were tightened on the calibration answers, not on these, but that cannot be shown beyond doubt (see the deviations in section 11).
- **Independent audit before grading.** One auditor per task recomputed every figure in its rubric (314 in all) and looked for ambiguity or demands beyond the brief. Two skeptics then tried to refute each finding, with a third vote when they split. 16 of 34 findings were applied, each listed with its old and new text in [`docs/rubric-audit-2026-12.md`](docs/rubric-audit-2026-12.md).
- **Judges from other vendors.** TypeSafe's Jev scored all the answers, and Google's Gemini re-checked a blind sample of the Claude judge's calls and the headline result (section 1). On the 72 answers it scored, Gemini agrees with the Claude judge on 88% of the criteria (kappa 0.76), and in the blind sample it upheld 28 of 30 criteria the Claude judge had marked met.
- **Judge consistency.** A sample of answers, one run per setup and task, was judged a second time. On the calibration edition, 98.6% of the 140 criterion verdicts (14 answers × 10 criteria) were identical (Cohen's kappa 0.97: agreement corrected for chance, where 1 is perfect) and no score moved. On the published edition, 132 answers (one run per setup and task) were judged a second time: 95% of 1,320 criterion verdicts were identical (kappa 0.90), and an answer's score moved by 0.4 points out of 10 on average.

**Robustness checks (added 2026-12-01, after the results; not pre-registered).** No new benchmark run and no OpenRouter call: every check reuses the runs and verdicts above, and only the strictness check made new model calls (Claude). Each addresses one objection; the full report, with every repo, is [`results/2026-12/robustness/summary.md`](results/2026-12/robustness/summary.md) (`python -m harness robustness`).

- **Longer answers have more to quote.** Within a task, a run twice as long scores about 14 points more, an association that also reflects quality. But no repo writes much longer than Claude alone (medians 1,450 to 1,651 words against 1,556; the winning repo is the longest, 6% longer, worth about 1 point). Corrected for length, no verdict changes at 95%: the winning repo is still +8 [+2, +15].
- **The rubric audit could have tilted the result.** Without the 14 criteria its 16 applied findings changed, no verdict changes at 95%: the winning repo is +9 [+3, +15]. This does not cover the earlier tightening of the rubrics, done while 57 of this edition's answers existed (section 11).
- **One task carries the win.** The winning repo stays better than Claude alone whichever task is left out. Three other repos would become better if one particular task were left out (`deanpeters/Product-Manager-Skills` without any of T05, T09 or T11; `anthropics/knowledge-work-plugins` without T01; `product-on-purpose/pm-skills` without T05), so the nine ties are the cautious reading.
- **Every repo shares the same Claude-alone runs.** Their gains are correlated (0.47 on average). Allowing for that, with simultaneous intervals from a joint task bootstrap and exact sign-flip tests with Holm's correction over the 10 repos, the win holds, only just: [+2, +17], Holm-adjusted p = 0.049. That familywise result holds only with all criteria and no length correction: with the length correction, or without the audited criteria or criterion 10, the Holm-adjusted p rises to 0.09 to 0.30. Hence "likely, not certain".
- **The Claude judge favours some styles.** Against Gemini, the gap between the two judges is the same for Claude alone and for the winning repo (-4.7 and -5.0 points). Against Jev, the only judge from another vendor that scored all 675 answers, it is 4 points smaller for the winning repo than for Claude alone, the smallest of the 11 setups (-17.5 to -11.4): relative to Jev, the Claude judge favours the winning repo's answers, and under Jev the win is a tie. Not settled.
- **The judge is too strict, or strict differently for some repos.** 72 answers (Claude alone, the winning repo, other repos), blinded and shuffled, were graded again by a blind reader; each of the 61 disagreements was settled by a third reader shown both verdicts with no evidence for either ([method](docs/robustness/strictness-check.md)). The reader agreed with the judge on 92% of 720 decisions; the third reader overruled the judge 12 times towards leniency and 22 towards strictness. Against Claude alone, these corrections do not favour the winning repo (its sample gain goes from +4.2 to +6.7). On the other repos they lean towards strictness: 16 of 19 (in both batches), against 2 of 8 for Claude alone (p = 0.01); their sample gain goes from -3.9 to +1.4. Jev does not show this lean, the readers are Claude models, and the second batch was added after the first showed it. If it holds, the nine other repos' gains are understated by a few points and the winning repo's lead over them is smaller than Table 1 shows. Only a re-grading of every answer would settle it.
- **Runs were cut short.** None was: all 675 ended normally, using at most 13 of 15 turns and 263 of 600 seconds, and no tool call was refused. But Bash and Write were never offered, so a skill that needs them ran without them; that handicap is not measured.
- **Everything hangs on analysis choices.** Under 18 combinations of judge, criteria and length correction, the winning repo is better than Claude alone at 95% in 13; the 5 others are all under Jev. Gemini's 6 rest on 72 answers. None varies the rubric's calibration, the tools or the executor.

**Not yet settled.** Whether any plugin of that size would do as well (a placebo test, pre-registered in [`docs/controls-2026-12.md`](docs/controls-2026-12.md), waiting for its runs); whether the Claude judge is stricter on some repos' answers (a re-grading of every answer); Gemini on the nine other repos; the tightening of the rubrics while some answers existed; how a PM would grade the same answers (no human labels); an outside review of the briefs and criteria; and the cost of withholding Bash and Write (a tools-enabled test, pre-registered in [`docs/tools-2026-12.md`](docs/tools-2026-12.md), waiting for its runs).

**Why no head-to-head judging.** Asking a judge "which of these two answers is better" is more swayed by length, tone and position than checking criteria one by one, and it costs more calls. The harness keeps it as an off-by-default diagnostic ([PRD §5.4](PRD.md#54-grading-quality)).

## 7. Models used

| Role | Model | How it runs | Paid by |
| --- | --- | --- | --- |
| Executor (every setup) | `claude-sonnet-5-5` | Claude Code 2.1.331, `claude plugin eval`. Up to 15 turns and 600 s per run. Tools: Read, Glob, Grep, Skill and Task (no Write, no Bash). | The author's Claude subscription |
| Judge (ranking) | `claude-opus-5-5` | `claude -p`, in a clean configuration, one call per answer, each reply cached | The author's Claude subscription |
| Second judge | `typesafe/jev-1.14` (TypeSafe) | OpenRouter, all 675 answers, main and PM-quality criteria; a probability per criterion, no quote | OpenRouter, $0.36 |
| Third judge | `google/gemini-3.8-flash` (Google) | OpenRouter, with quotes: Claude alone and `mohitagw15856/pm-claude-skills` (72 answers), a 60-call blind check of the Claude judge, and the PM-quality score of Claude alone and `Digidai/product-manager-skills` | OpenRouter, $4.99 |

All four models are pinned for edition 2026-12, run in November 2026. Costs in the results are API-equivalent estimates reported by Claude Code: what the runs would cost at API prices, since the subscription is not billed per call. A judge from the same family as the executor can favour Claude's own style. Judges from other vendors, through OpenRouter, grade the same answers into their own folder, to be read side by side (section 1 gives what they found, section 10 how to run them).

## 8. Quality first

Quality leads the ranking: a better answer is what a PM installs a repo for, and cost and time matter only when they get out of hand. Cost (fresh tokens per run: what the model reads for the first time and writes, not the context it re-reads at every turn) and latency (seconds per run) are measured for every repo. They enter the verdict only as a flag when a repo's median goes above 3× Claude alone's. There is no composite score.

## 9. What this does not measure

- **Natural triggering for the ranking.** In the main test, each skill must be picked by the agent on its own, as for a real user. A repo whose skills rarely fire can help little there, however good they are. The trigger rate is reported for every repo. The skills-forced test loads the mapped skills with an explicit sentence instead: it is a diagnostic, reported beside the ranking and never in it.
- **Not measured:** real team usage, other agents, other models, other languages, and slash commands (the agent never types them). No MCP tool, web search or Bash was available to the agent.
- **Model judges only.** The grading is done by models from three vendors, which check one another; no person labelled the answers. Agreement between judges shows the scores are consistent, not that they match a PM's judgment.
- **What the PM Index measures.** Its criteria test whether an answer catches the facts, figures and traps of each brief; they were tightened until a strong Claude-alone answer met 4 to 6 of 10. They do not reward structure, templates or frameworks, which is much of what skills offer: the PM-quality score (section 1) covers part of that. Read the index as a gain over Claude alone on these briefs, not as an absolute PM grade.
- **The setup every repo ran in.** One-shot briefs that hold all the information, no follow-up questions answered. The agent had Read, Glob, Grep, Skill and Task, and worked in an empty temporary folder. With no Bash, skills that run scripts (9 of the 10 mapped skills of `alirezarezvani/claude-skills`, two of `mohitagw15856/pm-claude-skills`) could not; with no Write, none could save a file; with no web search, steps that search the web (several `phuryn/pm-skills` skills) could not run. Plugins were installed with their MCP servers, but no MCP tool was allowed, so connector steps (`anthropics/knowledge-work-plugins`, `Productfculty-aipm/PM-Copilot-by-Product-Faculty`) ran without connectors. Plugin hooks were installed: `product-on-purpose/pm-skills`'s session hook ran in every run and printed nothing, as the folder held no project state; the traces do not show whether `alirezarezvani/claude-skills`'s prompt-routing hook ran. Skills that read project files found none: `Productfculty-aipm/PM-Copilot-by-Product-Faculty`'s profile and templates (read by relative path), and the project `CLAUDE.md` that `aakashg/pm-claude-skills`'s skills read first; a plugin's own `CLAUDE.md` is not loaded by Claude Code. Three skill-folder repos ran through a generated plugin wrapper whose triggering was not compared with a plain install.
- **What a tie means.** With 12 tasks and 3 runs, a repo's gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together). "Can't be told apart" means no effect of that size was found, not that there is none. All 10 repos are compared with the same 36 Claude-alone answers, so a low draw there would lift every gain together.
- **A sample of 12 tasks and 3 runs per task.** The intervals show how much the ranking can move. Gains of a few points are within them. The skills-forced test uses only the tasks a repo maps a skill to: 9 to 11 per repo, and 2 for `aakashg/pm-claude-skills`, too few for a verdict.

## 10. Reproduce it

```bash
pip install -r requirements-dev.txt
make ci          # offline: lint, tests, protocol data
make pilot       # 2 tasks × 3 setups × 3 runs (Claude Code ≥ 2.1.269, signed in)
make bench       # the full edition: runs, judging, summary, figures
```

The edition's Claude Code version is pinned. If the machine updates, `make claude-pinned` installs the edition's version into `.cache/`, and `run` and `judge` use it.

Other judges grade the same answers into their own folder:

```bash
python -m harness judge --model typesafe/jev-1.14      # TypeSafe's Jev decision model, via OpenRouter: it returns levels, not quotes, so no quote is checked
python -m harness judge --model google/gemini-3.8-flash --arms baseline mohitagw15856-pm-claude-skills   # a chat judge with quotes, on some arms only
python -m harness judge --rubric quality --model typesafe/jev-1.14    # the PM-quality sub-score (quality.md), into <judge>--quality/
python -m harness summarize --model typesafe/jev-1.14
```

Diagnostics:

| Command | What it checks |
| --- | --- |
| `python -m harness run --skills-only` | Each repo's skills without its hooks, agents or commands |
| `python -m harness run --forced`, then `judge` and `summarize --readme` | What each repo's skills are worth when they run: its mapped skills forced, on the tasks `contestants.yaml` maps a skill to (section 3) |
| `python -m harness proxy-check --arm <id> --task T01` | Whether the generated proxy plugin changes triggering |
| `python -m harness judge --retest 2 --first-runs 1`, then `python -m harness retest` | Whether the judge agrees with itself |
| `python -m harness robustness` | The robustness checks of section 6, on existing runs and verdicts |
| `python -m harness run --controls`, then `judge --arms …` and `python -m harness controls` | The pre-registered control arms: placebos, repeats, and the tools-enabled arms (Bash, Write and Edit in Claude Code's sandbox; the files each run writes are judged with its reply) |
| `python -m harness run --baseline-from <edition>` | Reuses matching baseline runs from another edition |

Every task is also a valid `claude plugin eval` case, so a maintainer can rerun one with the official command.

**Adding a repo to an edition.** Add it to [`contestants.yaml`](contestants.yaml) at a pinned commit, then run `make add-repo ID=<its id>`. Only its own runs execute and only its answers are judged. Every earlier run stays valid, because each run is keyed by the brief, the executor settings and the repo's files. Every earlier verdict comes from the judge's cache.

**Figures** follow the author's visual identity: Geist, outlined so GitHub renders them the same everywhere. Run `make fonts` once, then `make banner` for the banner and the method diagram (section 3), and `python -m harness summarize` for the result figures.

## 11. Editions and right of reply

| Edition | Setups | Status |
| --- | --- | --- |
| 2026-12 | 10 repos + Claude alone, 12 tasks, 3 runs: 396 answers. Skills-forced diagnostic: each repo on the tasks it maps a skill to (93 repo-task pairs), 3 runs: 279 answers | Results 2026-11-25; skills-forced results 2026-11-26; judges from other vendors and PM-quality score 2026-11-26/27; repo public 2026-11-28 |

Maintainers of the 10 repos are told about this edition through an issue on their repo now that it is public (2026-11-28), with a fact sheet per repo in [`docs/right-of-reply/2026-12/`](docs/right-of-reply/2026-12/) (setup, results, caveats); their replies will be linked here. A factual correction to a repo's install or skill map reruns that repo, and disagreement with the method is linked here too.

**Deviations from the protocol (PRD), edition 2026-12:**
- No held-out briefs: the PRD planned 2 of 12 kept private; all 12 are public.
- No one-week review by maintainers before publication: results were committed on 2026-11-25 and the repo went public on 2026-11-28; maintainers are notified now. The scope chosen for `mohitagw15856/pm-claude-skills` was not reviewed by its maintainer.
- Rubrics were frozen after part of this edition's answers existed (section 6).
- The human calibration was dropped on 2026-11-27; judges from two other vendors check the main judge instead.
- Added after the main results were published, and labelled as such: the skills-forced test (2026-11-25/26), the PM-quality score, and the judges from other vendors (2026-11-26/27). None changes Table 1.
- Also added afterwards: the robustness checks (2026-12-01, section 6), on the existing data, and the control arms, pre-registered before any of their runs and not yet run: placebos and repeats (2026-11-28), tools enabled (2026-12-03).
- The check that the generated plugin wrapper triggers like a plain install (PRD §5.2) was not run.

## 12. Disclosure

The author maintains a PM skills repo, [`ai-pm-skills`](https://github.com/alexandre-darmon/ai-pm-skills), which is not tested here. The author also wrote the 12 briefs, all 120 criteria, the PM-quality criteria and the skill-to-task map, and chose the setups above; the method was fixed in the [PRD](PRD.md) before the runs, but no outside PM reviewed the tasks or criteria. The author's wordmark is on the figures. If `ai-pm-skills` is ever scored with this harness, it will be on new held-out briefs, judged by a judge from another vendor, and published as such. The harness in [`harness/`](harness/) is derived from that repo's evaluation scripts.

**Licence.** The harness, briefs, rubrics, answers and results are MIT ([`LICENSE`](LICENSE)). The run traces in `runs/` contain, verbatim, files from the 10 tested repos (their skills as loaded during the runs); those excerpts stay under their own licences and are listed in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). A maintainer who wants them removed can ask in an issue.

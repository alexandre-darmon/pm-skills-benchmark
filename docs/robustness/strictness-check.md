# Is the judge too strict, or strict differently for some repos?

A check of the Claude judge's calls, run on 2026-12-01 with no new benchmark run and no OpenRouter call. Data: [`results/2026-12/robustness/strictness.json`](../../results/2026-12/robustness/strictness.json). Summary: section 9 of [`results/2026-12/robustness/summary.md`](../../results/2026-12/robustness/summary.md).

**Why.** Earlier checks of the judge only re-examined criteria it had marked met: 30 calls, of which Gemini upheld 28. Those checks can show the judge is not too lenient. They cannot show it is not too strict. Nor do they show whether it is equally strict for every repo.

**Sample.** 72 answers, in two batches: batch 1 (seed 20261201) takes one run per task from each of three groups, and batch 2 (seed 20261202, runs not already drawn) one more run of Claude alone and two more runs of other repos per task:
- Claude alone;
- the winning repo, `mohitagw15856/pm-claude-skills`;
- the other repos, in rotation (one a task in batch 1, two in batch 2).

Each answer was blinded exactly as for the judge (`harness.blind`) and shuffled under a neutral id (A01 to A36, B01 to B36). The readers saw only the brief, the 10 criteria and the answer, never the group, the repo or the judge's verdicts.

**Procedure** ([`strictness-workflow.js`](strictness-workflow.js)):
1. **Blind re-grading.** One reader per answer graded all 10 criteria, strictly. A criterion counted as met only with a verbatim quote; criterion 10 is the absence check.
2. **Adjudication.** For each criterion where the reader and the judge disagreed, a third reader decided. It saw both positions, labelled "Grader 1" and "Grader 2" in an order set by the answer and criterion (not by who held which position), and was told neither grader is more reliable.

**Limits.** The readers are Claude models, like the judge, so this checks the procedure (strictness, consistency, errors in reading), not a family bias. The judge from another vendor (Gemini) covers that point. The groups hold 120 to 360 decisions: enough to see a large bias, not a small one.

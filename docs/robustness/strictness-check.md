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
1b. The first workflow, [`strictness-workflow.js`](strictness-workflow.js), also ran a first adjudication (superseded, see below).
2. **Adjudication.** For each of the 61 criteria where the reader and the judge disagreed, a third reader decided ([`strictness-readjudicate.js`](strictness-readjudicate.js)). It was shown the two positions as bare verdicts ("Grader 1 says met, Grader 2 says not met"), with no evidence for either side. Which side was Grader 1 alternated with the item's position, not with who held which verdict. A first adjudication showed the blind reader's evidence but only the judge's bare verdict, which tilts it towards the reader. It is kept in the data as `first_adjudication`, and superseded: the two agree on 43 of the 61 decisions.

**Limits.** The readers are Claude models, like the judge (the same family, possibly the same model), so this checks the procedure (strictness, consistency, errors in reading), not a family bias: Gemini covers that for Claude alone and the winning repo, and Jev for every repo. "The judge erred" means the third reader overruled it; that reader can be wrong too. The second batch was drawn after the first showed a lean on the other repos, so the result on that point is exploratory. The groups hold 120 to 360 decisions: enough to see a large bias, not a small one.

# Control arms for edition 2026-12: pre-registration

**Written 2026-11-28, before any run of these arms.** This file is committed first. The runs come after, and the git history shows the order. These arms check the one result the README calls likely: `mohitagw15856/pm-claude-skills` raises the PM Index by +9 [+4, +15] over Claude alone. They never enter Table 1. Their report is `results/2026-12/controls/<judge>/summary.md`.

## Why

Two findings of the main run leave the win open to another reading:

1. **The gain comes mostly from runs where none of the repo's skills fired.** It was +6.7 on 32 of 36 runs, and +14 on the 4 runs where a skill did fire. When no skill fires, the only difference from Claude alone is what the agent sees before answering: the list of the 59 installed skills, with their names and descriptions. So any plugin of that size might shift the answers, or the skill list alone might.
2. **All 10 repos are compared with the same 36 Claude-alone answers, and the main table was run once.** A low draw of Claude alone would lift every gain. A second set of the forced runs moved some gains by up to 8 points.

## The four arms

All four use the same 12 briefs and 3 runs per task, so 36 runs each and 144 in all. The executor (Claude Sonnet 5.5), the Claude Code client pinned for the edition (2.1.331), the tools, the timeout and the isolation are the same as in the main run. Each arm is built under a neutral folder name, so a loaded skill's path does not tell the agent it is a control. Each answer is blinded and graded as in the main run, with the same rubric, judge prompt and judge.

| Arm | What it is | What it tests |
| --- | --- | --- |
| `baseline-repeat` | Claude alone again (the host plugin only) | How far two sets of the same setup differ: the noise floor of every gain |
| `mohitagw15856-pm-claude-skills--repeat` | The winning repo, installed exactly as in its own arm (same files, same fingerprint) | Whether the win comes back on a second set of runs |
| `placebo-offtopic` | 7 plugins, 59 skills on cooking, gardening, bicycles, home repair, astronomy, music and pets. Written for this test, with no product-management content. Each plugin description and skill description is matched in length to the winning repo's (±8%). | Whether installing any plugin of that size changes the score |
| `placebo-pm-listing` | The winning repo's 7 plugin manifests and 59 skill names and descriptions, byte for byte. Every skill body is replaced by one inert sentence ("This skill holds no instructions. Answer the request directly, as you would without it."), and the references, templates and scripts are left out. Built by [`controls/make_placebo_listing.py`](../controls/make_placebo_listing.py) from commit `04a88f1`. | Whether the skill list alone, as Claude sees it before any skill runs, explains the gain |

## Analysis, fixed now

The statistics are those of Table 1 (`stats.gain`): per-task mean gains, then the mean over the 12 tasks, with a 95% interval that resamples the tasks. The reference is the main run's 36 Claude-alone answers unless stated otherwise.

| # | Comparison | Question |
| --- | --- | --- |
| C1 | `baseline-repeat` vs Claude alone | Do two sets of Claude alone differ? |
| C2 | `…--repeat` vs Claude alone | Does the win come back? |
| C3 | `placebo-offtopic` vs Claude alone | Does any plugin of that size change the score? |
| C4 | `placebo-pm-listing` vs Claude alone | Does the skill list alone change the score? |
| C5 | the repo (main run) vs `placebo-offtopic` | Does the repo beat the off-topic placebo? |
| C6 | the repo (main run) vs `placebo-pm-listing` | Does the repo beat its own skill list with empty skills? |
| S1 | the repo, both sets (6 runs a task) vs Claude alone, both sets | Sensitivity: the win with twice the runs on each side |

The judges, also fixed now:
- **Primary:** the edition's Claude judge, which gives every verdict below.
- **Secondary:** TypeSafe's Jev on all 144 answers, and Google's Gemini on all 144, both reported beside the Claude judge.

## Decision rules, fixed now

- **Noise floor (C1).** If C1's interval excludes 0, two sets of the same setup differ beyond the stated intervals. The README then says that every gain carries extra, unmeasured noise from the shared Claude-alone draw.
- **Replication (C2, S1).** C2 "replicates" if its verdict is above Claude alone. It "partly replicates" if it is a tie with a point gain of at least +4.5 (half the original). Otherwise it "does not replicate".
- **Specificity (C3, C5).** The win is "not specific to the repo's skills" if C3 is above Claude alone, or if C5 is a tie while C3's point gain is at least +4.5. It is "specific" if C3 is a tie or below and C5 is above.
- **The skill list (C4, C6).** "The skill list alone accounts for the gain" if C4's point gain is at least +4.5 and C6 is a tie. "The skills' instructions add to the list" if C6 is above. Otherwise this is "undecided".
- **What changes in the README, and only this:**
  - **Headline.** If C2 does not replicate and S1 is a tie, the headline becomes "0 of 10 repos beat Claude alone once the result is replicated". If C2 does not replicate but S1 is still above, the headline keeps the win and says it did not come back on a second set of runs. If the win is not specific (C3, C5), the headline adds that a plugin of the same size with off-topic skills does about as well.
  - **Table 1 and every other repo's verdict** stay as they are. The control results go in a section of their own, next to the ranking.
- **Limits stated in advance.** Each comparison has the same power as Table 1: a gap must be about 8 to 9 points to be told apart. A tie does not show that two arms are equal. Runs that fail count 0, as in Table 1. If a placebo skill fires, the run is kept and the firing is reported.

## What is not changed by these arms

- The 10 repos' arms, their runs and verdicts.
- The rubric, the judge prompt and the executor settings. The run keys depend on them, so a change would make the main runs stale. None is made.

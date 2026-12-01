# Robustness checks, edition 2026-12

Computed by `python -m harness robustness` from the runs and verdicts already published: no new run and no new judge call. Points are PM Index points (0 to 100); intervals are 95%, over tasks, as in Table 1. The Claude judge unless stated.

## 1. Answer length

Within a task, a run twice as long scores +14 points on average (all arms pooled). Each score is corrected to its task's mean length, and the gains recomputed:

| Repo | Median words (Claude alone: 1556) | Gain | Length-corrected gain |
| --- | --- | --- | --- |
| `aakashg-pm-claude-skills` | 1647 | -0.6 [-6, +5], tie | -0.3 [-5, +5], tie |
| `alirezarezvani-claude-skills` | 1591 | +0.8 [-5, +7], tie | +1 [-5, +7], tie |
| `anthropics-knowledge-work-plugins` | 1569 | +4 [-2, +10], tie | +4 [-1, +10], tie |
| `deanpeters-product-manager-skills` | 1450 | +4 [-0.2, +9], tie | +4 [-0.6, +9], tie |
| `digidai-product-manager-skills` | 1463 | +3 [-4, +9], tie | +3 [-3, +10], tie |
| `mohitagw15856-pm-claude-skills` | 1651 | +9 [+4, +15], better | +8 [+2, +15], better |
| `phuryn-pm-skills` | 1467 | +2 [-6, +9], tie | +3 [-5, +9], tie |
| `product-on-purpose-pm-skills` | 1518 | +5 [-2, +11], tie | +4 [-3, +11], tie |
| `productfculty-aipm-pm-copilot-by-product-faculty` | 1506 | +3 [-2, +8], tie | +3 [-2, +9], tie |
| `refoundai-lenny-skills` | 1564 | -1 [-6, +4], tie | -1 [-6, +4], tie |

## 2. Criteria the rubric audit changed, and the absence check

| Repo | all criteria | without the 14 criteria the audit changed | without criterion 10 (absence check) |
| --- | --- | --- | --- |
| `aakashg-pm-claude-skills` | -0.6 [-6, +5], tie | -0.6 [-6, +5], tie | +0.9 [-6, +7], tie |
| `alirezarezvani-claude-skills` | +0.8 [-5, +7], tie | -0.3 [-7, +6], tie | +0.6 [-5, +6], tie |
| `anthropics-knowledge-work-plugins` | +4 [-2, +10], tie | +4 [-3, +10], tie | +4 [-2, +9], tie |
| `deanpeters-product-manager-skills` | +4 [-0.2, +9], tie | +2 [-2, +7], tie | +5 [-0.2, +11], tie |
| `digidai-product-manager-skills` | +3 [-4, +9], tie | +2 [-5, +9], tie | +3 [-4, +10], tie |
| `mohitagw15856-pm-claude-skills` | +9 [+4, +15], better | +9 [+3, +15], better | +9 [+3, +15], better |
| `phuryn-pm-skills` | +2 [-6, +9], tie | 0 [-9, +7], tie | +3 [-6, +11], tie |
| `product-on-purpose-pm-skills` | +5 [-2, +11], tie | +6 [-1, +12], tie | +5 [-3, +12], tie |
| `productfculty-aipm-pm-copilot-by-product-faculty` | +3 [-2, +8], tie | +4 [-2, +10], tie | +4 [-1, +8], tie |
| `refoundai-lenny-skills` | -1 [-6, +4], tie | -2 [-9, +4], tie | +0.6 [-6, +7], tie |

## 3. Leave one task out

- `anthropics-knowledge-work-plugins` without T01: +6 [+0.4, +11], better.
- `deanpeters-product-manager-skills` without T05: +5 [+0.1, +10], better.
- `deanpeters-product-manager-skills` without T09: +5 [+0.1, +9], better.
- `deanpeters-product-manager-skills` without T11: +5 [+0.1, +9], better.
- `product-on-purpose-pm-skills` without T05: +6 [0, +13], better.
- No other verdict changes. 7 of 10 repos keep theirs whichever task is left out.

## 4. The shared Claude-alone runs: simultaneous inference

Every repo is compared with the same 36 Claude-alone answers, so their per-task gains are correlated (mean correlation across repos 0.47). Two tests that allow for it: simultaneous intervals from a joint task bootstrap (max-|t|, critical value 2.65), and exact sign-flip tests (all 4,096 sign patterns of the 12 task gains) with Holm's correction.

| Repo | Simultaneous 95% interval | Sign-flip p | Holm-adjusted p |
| --- | --- | --- | --- |
| `aakashg-pm-claude-skills` | [-8, +7] | 0.919 | 1.000 |
| `alirezarezvani-claude-skills` | [-7, +8] | 0.857 | 1.000 |
| `anthropics-knowledge-work-plugins` | [-4, +12] | 0.207 | 1.000 |
| `deanpeters-product-manager-skills` | [-2, +10] | 0.164 | 1.000 |
| `digidai-product-manager-skills` | [-6, +12] | 0.484 | 1.000 |
| `mohitagw15856-pm-claude-skills` | [+2, +17] | 0.005 | 0.049 |
| `phuryn-pm-skills` | [-8, +11] | 0.712 | 1.000 |
| `product-on-purpose-pm-skills` | [-4, +14] | 0.227 | 1.000 |
| `productfculty-aipm-pm-copilot-by-product-faculty` | [-3, +10] | 0.250 | 1.000 |
| `refoundai-lenny-skills` | [-8, +6] | 0.781 | 1.000 |

## 5. Could a low draw of Claude alone explain the one win?

Claude alone's mean over the 12 tasks has a standard error of 2.4 points from its own run-to-run spread. For the winning repo's gain of +9.2 to come from a low draw of Claude alone, its mean would have to sit 3.8 standard errors below its true value (chance about 6e-05, one-sided). The repos' own intervals already include this noise; section 4 also allows for its being shared.

## 6. Judges

**Claude judge vs jev.** Rank correlation of the repos' gains: 0.61.

| Arm | Answers | Criterion agreement | Claude judge minus jev (points) |
| --- | --- | --- | --- |
| Claude alone | 36 | 81% | -15.3 |
| aakashg-pm-claude-skills | 36 | 80% | -15.8 |
| alirezarezvani-claude-skills | 36 | 75% | -16.7 |
| anthropics-knowledge-work-plugins | 36 | 76% | -12.2 |
| deanpeters-product-manager-skills | 36 | 79% | -15.0 |
| digidai-product-manager-skills | 36 | 75% | -13.9 |
| mohitagw15856-pm-claude-skills | 36 | 79% | -11.4 |
| phuryn-pm-skills | 36 | 77% | -13.3 |
| product-on-purpose-pm-skills | 36 | 77% | -13.1 |
| productfculty-aipm-pm-copilot-by-product-faculty | 36 | 76% | -13.9 |
| refoundai-lenny-skills | 36 | 76% | -17.5 |

**Claude judge vs gemini.**

| Arm | Answers | Criterion agreement | Claude judge minus gemini (points) |
| --- | --- | --- | --- |
| Claude alone | 36 | 88% | -4.7 |
| mohitagw15856-pm-claude-skills | 36 | 88% | -5.0 |

## 7. The setup

Across the 675 runs of the ranking and its skills-forced test: 675 ok, at most 13 of 15 turns and 263 of 600 seconds used, 0 denied tool calls. No run was cut short. But the agent was only offered Read, Glob, Grep, Skill, Task: Bash and Write were never available, so a skill that needs them ran without them, and that handicap is not measured here.

## 8. The winning repo under every analysis choice

| Judge | Criteria | Length | Gain [95%] | Verdict | Sign-flip p | Holm-adjusted p (10 repos) |
| --- | --- | --- | --- | --- | --- | --- |
| claude | all criteria | raw | +9 [+4, +15] | better | 0.005 | 0.049 |
| claude | all criteria | length-adjusted | +8 [+2, +15] | better | 0.015 | 0.151 |
| claude | without the 14 criteria the audit changed | raw | +9 [+3, +15] | better | 0.009 | 0.088 |
| claude | without the 14 criteria the audit changed | length-adjusted | +8 [+2, +15] | better | 0.030 | 0.303 |
| claude | without criterion 10 (absence check) | raw | +9 [+3, +15] | better | 0.012 | 0.117 |
| claude | without criterion 10 (absence check) | length-adjusted | +8 [+2, +15] | better | 0.026 | 0.259 |
| jev | all criteria | raw | +5 [-1, +11] | tie | 0.155 | 1.000 |
| jev | all criteria | length-adjusted | +4 [-2, +11] | tie | 0.228 | 1.000 |
| jev | without the 14 criteria the audit changed | raw | +5 [-2, +11] | tie | 0.169 | 1.000 |
| jev | without the 14 criteria the audit changed | length-adjusted | +4 [-3, +11] | tie | 0.288 | 1.000 |
| jev | without criterion 10 (absence check) | raw | +8 [+0.6, +14] | better | 0.072 | 0.723 |
| jev | without criterion 10 (absence check) | length-adjusted | +7 [-0.6, +14] | tie | 0.106 | 0.848 |
| gemini | all criteria | raw | +9 [+2, +17] | better | 0.034 | n/a (2 setups judged) |
| gemini | all criteria | length-adjusted | +9 [+2, +17] | better | 0.033 | n/a (2 setups judged) |
| gemini | without the 14 criteria the audit changed | raw | +9 [+1, +17] | better | 0.045 | n/a (2 setups judged) |
| gemini | without the 14 criteria the audit changed | length-adjusted | +9 [+1, +17] | better | 0.051 | n/a (2 setups judged) |
| gemini | without criterion 10 (absence check) | raw | +10 [+3, +18] | better | 0.026 | n/a (2 setups judged) |
| gemini | without criterion 10 (absence check) | length-adjusted | +10 [+3, +18] | better | 0.026 | n/a (2 setups judged) |

Better than Claude alone (95% interval above 0) in 13 of 18 specifications. Still significant once the 10 repos are corrected together (Holm, p < 0.05) in 1: claude, all criteria, raw.

## 9. Is the judge too strict, or strict differently for some repos?

72 answers, blinded and shuffled, were graded again by a blind reader on all 10 criteria, and each disagreement with the judge was settled by a third reader shown both verdicts with no evidence for either (method: `docs/robustness/strictness-check.md`). The reader agreed with the judge on 92% of the 720 decisions. After adjudication the judge was too lenient on 12 and too strict on 22.

| Group | Answers | Criteria met per answer: judge | Blind reader | After adjudication | Judge too lenient | Judge too strict |
| --- | --- | --- | --- | --- | --- | --- |
| Claude alone | 24 | 3.83 | 3.79 | 3.67 | 6 | 2 |
| `mohitagw15856-pm-claude-skills` | 12 | 4.25 | 4.50 | 4.33 | 3 | 4 |
| Other repos (3 answers a task) | 36 | 3.44 | 4.08 | 3.81 | 3 | 16 |

Against Claude alone, the judge's errors do not favour the winning repo: on this sample its gain is +4.2 points with the judge's calls and +6.7 after adjudication. On the other repos the judge's errors lean towards strictness: 16 of 19 (batch A: 8 of 8; batch B: 8 of 11), against 2 of 8 for Claude alone (Fisher's exact test, p = 0.01). Corrected, their sample gain over Claude alone moves from -3.9 to +1.4 points. The judge was blind to the repo, and its quote check is not the cause (it rejected 4 of 1,322 'met' calls on these arms), so the mechanism is unknown. This is exploratory (the second batch was added after the first showed the lean, and the readers are Claude models), and Jev, which scored every answer, does not show it: the gap between the Claude judge and Jev averages -14.6 points on the other repos against -15.3 on Claude alone. If it holds on all answers, the nine other repos' gains are understated by a few points, some of their ties could be small gains, and the winning repo's lead over them is smaller than Table 1 shows; only a re-grading of every answer would settle it.

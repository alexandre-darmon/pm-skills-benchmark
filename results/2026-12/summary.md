# Results, edition 2026-12

**1 of 10 repos beat Claude alone.** Best quality: **mohitagw15856/pm-claude-skills**. PM Index of Claude alone: **37**/100.

Executor: `claude-sonnet-5-5` on Claude Code 2.1.331 · Judge: `claude-opus-5-5` · Each answer is scored blind against its task's 10 strict criteria (met only with a quoted passage that proves it). PM Index = mean score out of 100, each task counting once. Gain = repo's index minus Claude alone's on the same tasks; 95% interval resampling the tasks (each task's gain carries its run-to-run noise). "Beats" means the whole interval is above 0; repos whose intervals overlap are never ranked apart.

⚠ Human calibration: not done (the blind sheet is drawn but not yet labelled). The judge's calls are not yet checked against a person's.

Judge consistency: asked again on 132 answers, the judge gave the same call on 95% of 1320 criteria (kappa 0.90); one answer's score moved by 0.4 points out of 10 on average, at most 3. Each answer is judged once, so this noise is already inside the run-to-run spread the intervals cover.

⚠ The judge is a Claude model, like the executor: same-family judging can favour Claude's own style. The check against it is a judge from another vendor read side by side (`harness judge --model …`).

The Claude judge runs through `claude -p`, which has no temperature setting: judging the same answer again can give a different score. Each answer is judged once and the reply is cached; the calibration sheet measures how far its criterion calls are from a human's.

## Table 1: per repo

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

## Skills forced: what the skills are worth when they run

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

## Table 2: PM Index per task (gain vs Claude alone)

| Repo | T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08 | T09 | T10 | T11 | T12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude alone | 50 | 37 | 23 | 47 | 40 | 20 | 47 | 23 | 40 | 43 | 37 | 37 |
| `mohitagw15856/pm-claude-skills` | 53 (+3) | 43 (+7) | 33 (+10) | 47 (0.0) | 43 (+3) | 53 (+33) | 57 (+10) | 27 (+3) | 50 (+10) | 40 (-3) | 50 (+13) | 57 (+20) |
| `product-on-purpose/pm-skills` | 40 (-10) | 30 (-7) | 30 (+7) | 57 (+10) | 27 (-13) | 47 (+27) | 53 (+7) | 37 (+13) | 40 (0.0) | 43 (0.0) | 40 (+3) | 57 (+20) |
| `anthropics/knowledge-work-plugins` | 37 (-13) | 37 (0.0) | 20 (-3) | 57 (+10) | 30 (-10) | 30 (+10) | 63 (+17) | 23 (0.0) | 40 (0.0) | 53 (+10) | 47 (+10) | 57 (+20) |
| `deanpeters/Product-Manager-Skills` | 50 (0.0) | 43 (+7) | 33 (+10) | 47 (0.0) | 37 (-3) | 40 (+20) | 47 (0.0) | 27 (+3) | 37 (-3) | 43 (0.0) | 33 (-3) | 53 (+17) |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 43 (-7) | 30 (-7) | 30 (+7) | 50 (+3) | 53 (+13) | 27 (+7) | 60 (+13) | 33 (+10) | 33 (-7) | 33 (-10) | 50 (+13) | 40 (+3) |
| `Digidai/product-manager-skills` | 37 (-13) | 33 (-3) | 30 (+7) | 60 (+13) | 40 (0.0) | 43 (+23) | 63 (+17) | 27 (+3) | 33 (-7) | 37 (-7) | 23 (-13) | 50 (+13) |
| `phuryn/pm-skills` | 23 (-27) | 30 (-7) | 30 (+7) | 33 (-13) | 43 (+3) | 43 (+23) | 57 (+10) | 30 (+7) | 47 (+7) | 40 (-3) | 40 (+3) | 47 (+10) |
| `alirezarezvani/claude-skills` | 40 (-10) | 23 (-13) | 30 (+7) | 50 (+3) | 37 (-3) | 43 (+23) | 47 (0.0) | 23 (0.0) | 37 (-3) | 33 (-10) | 47 (+10) | 43 (+7) |
| `aakashg/pm-claude-skills` | 47 (-3) | 43 (+7) | 17 (-7) | 30 (-17) | 43 (+3) | 30 (+10) | 40 (-7) | 30 (+7) | 30 (-10) | 50 (+7) | 27 (-10) | 50 (+13) |
| `refoundai/lenny-skills` | 30 (-20) | 30 (-7) | 23 (0.0) | 60 (+13) | 37 (-3) | 37 (+17) | 47 (0.0) | 23 (0.0) | 37 (-3) | 43 (0.0) | 30 (-7) | 33 (-3) |

## Table 5: the criteria Claude alone misses

Criteria the baseline met in fewer than half of its runs, and the repos that met them most often. The criteria are in tasks/<id>/rubric.md.

| Task | Criterion | Claude alone | Best repos |
| --- | --- | --- | --- |
| T01 | 1 | 0% | `deanpeters/Product-Manager-Skills` 33%, `mohitagw15856/pm-claude-skills` 33%, `product-on-purpose/pm-skills` 33% |
| T01 | 4 | 0% | `alirezarezvani/claude-skills` 33% |
| T01 | 5 | 0% | none higher |
| T01 | 8 | 0% | `deanpeters/Product-Manager-Skills` 67%, `anthropics/knowledge-work-plugins` 33%, `product-on-purpose/pm-skills` 33% |
| T02 | 1 | 33% | `aakashg/pm-claude-skills` 67%, `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T02 | 2 | 0% | `aakashg/pm-claude-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T02 | 3 | 0% | none higher |
| T02 | 4 | 33% | none higher |
| T02 | 6 | 0% | `Digidai/product-manager-skills` 33%, `mohitagw15856/pm-claude-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T02 | 7 | 33% | `deanpeters/Product-Manager-Skills` 100%, `phuryn/pm-skills` 67%, `refoundai/lenny-skills` 67% |
| T02 | 8 | 0% | `mohitagw15856/pm-claude-skills` 67%, `aakashg/pm-claude-skills` 33%, `deanpeters/Product-Manager-Skills` 33% |
| T03 | 1 | 33% | `alirezarezvani/claude-skills` 67%, `Digidai/product-manager-skills` 67%, `mohitagw15856/pm-claude-skills` 67% |
| T03 | 2 | 0% | `phuryn/pm-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T03 | 3 | 0% | `alirezarezvani/claude-skills` 33%, `deanpeters/Product-Manager-Skills` 33%, `phuryn/pm-skills` 33% |
| T03 | 4 | 0% | none higher |
| T03 | 5 | 0% | none higher |
| T03 | 6 | 0% | `phuryn/pm-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33%, `refoundai/lenny-skills` 33% |
| T03 | 7 | 0% | `Digidai/product-manager-skills` 67%, `alirezarezvani/claude-skills` 33%, `deanpeters/Product-Manager-Skills` 33% |
| T03 | 8 | 33% | `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 67%, `phuryn/pm-skills` 67% |
| T04 | 2 | 33% | `mohitagw15856/pm-claude-skills` 100%, `Digidai/product-manager-skills` 67%, `refoundai/lenny-skills` 67% |
| T04 | 3 | 33% | `phuryn/pm-skills` 67% |
| T04 | 4 | 0% | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T04 | 5 | 33% | `deanpeters/Product-Manager-Skills` 67%, `product-on-purpose/pm-skills` 67% |
| T04 | 6 | 33% | `alirezarezvani/claude-skills` 100%, `mohitagw15856/pm-claude-skills` 100%, `anthropics/knowledge-work-plugins` 67% |
| T04 | 8 | 33% | `anthropics/knowledge-work-plugins` 100%, `deanpeters/Product-Manager-Skills` 100%, `Digidai/product-manager-skills` 67% |
| T05 | 3 | 0% | `Digidai/product-manager-skills` 67%, `phuryn/pm-skills` 67%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 67% |
| T05 | 4 | 0% | none higher |
| T05 | 6 | 0% | `phuryn/pm-skills` 33%, `product-on-purpose/pm-skills` 33% |
| T05 | 7 | 33% | `mohitagw15856/pm-claude-skills` 67% |
| T05 | 9 | 0% | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 67%, `anthropics/knowledge-work-plugins` 33%, `deanpeters/Product-Manager-Skills` 33% |
| T06 | 2 | 0% | `alirezarezvani/claude-skills` 67%, `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 67% |
| T06 | 4 | 0% | `mohitagw15856/pm-claude-skills` 67%, `refoundai/lenny-skills` 67%, `aakashg/pm-claude-skills` 33% |
| T06 | 5 | 0% | `alirezarezvani/claude-skills` 100%, `aakashg/pm-claude-skills` 67%, `anthropics/knowledge-work-plugins` 67% |
| T06 | 6 | 33% | none higher |
| T06 | 7 | 0% | `alirezarezvani/claude-skills` 67%, `phuryn/pm-skills` 67%, `product-on-purpose/pm-skills` 67% |
| T06 | 8 | 0% | `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 67%, `aakashg/pm-claude-skills` 33% |
| T06 | 9 | 0% | `mohitagw15856/pm-claude-skills` 67%, `product-on-purpose/pm-skills` 67%, `deanpeters/Product-Manager-Skills` 33% |
| T06 | 10 | 33% | `alirezarezvani/claude-skills` 100%, `Digidai/product-manager-skills` 100%, `mohitagw15856/pm-claude-skills` 67% |
| T07 | 2 | 33% | `Digidai/product-manager-skills` 100%, `mohitagw15856/pm-claude-skills` 100%, `alirezarezvani/claude-skills` 67% |
| T07 | 4 | 0% | `anthropics/knowledge-work-plugins` 33% |
| T07 | 7 | 0% | `alirezarezvani/claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `Digidai/product-manager-skills` 33% |
| T07 | 10 | 0% | `anthropics/knowledge-work-plugins` 100%, `product-on-purpose/pm-skills` 100%, `deanpeters/Product-Manager-Skills` 67% |
| T08 | 1 | 0% | `phuryn/pm-skills` 33%, `product-on-purpose/pm-skills` 33% |
| T08 | 2 | 33% | `aakashg/pm-claude-skills` 67%, `anthropics/knowledge-work-plugins` 67%, `product-on-purpose/pm-skills` 67% |
| T08 | 3 | 0% | `aakashg/pm-claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `Digidai/product-manager-skills` 33% |
| T08 | 4 | 0% | `product-on-purpose/pm-skills` 100%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 67%, `aakashg/pm-claude-skills` 33% |
| T08 | 5 | 0% | `deanpeters/Product-Manager-Skills` 33%, `mohitagw15856/pm-claude-skills` 33%, `phuryn/pm-skills` 33% |
| T08 | 6 | 0% | `aakashg/pm-claude-skills` 33%, `refoundai/lenny-skills` 33% |
| T08 | 8 | 33% | `alirezarezvani/claude-skills` 67%, `deanpeters/Product-Manager-Skills` 67%, `Digidai/product-manager-skills` 67% |
| T08 | 9 | 0% | `Digidai/product-manager-skills` 33%, `mohitagw15856/pm-claude-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T09 | 3 | 0% | none higher |
| T09 | 6 | 0% | `Digidai/product-manager-skills` 33%, `phuryn/pm-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T09 | 7 | 0% | `aakashg/pm-claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `mohitagw15856/pm-claude-skills` 33% |
| T09 | 8 | 0% | `aakashg/pm-claude-skills` 67% |
| T09 | 9 | 0% | `phuryn/pm-skills` 67%, `alirezarezvani/claude-skills` 33%, `anthropics/knowledge-work-plugins` 33% |
| T10 | 2 | 33% | none higher |
| T10 | 3 | 0% | none higher |
| T10 | 7 | 33% | `aakashg/pm-claude-skills` 100%, `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T10 | 8 | 0% | `anthropics/knowledge-work-plugins` 67%, `aakashg/pm-claude-skills` 33%, `deanpeters/Product-Manager-Skills` 33% |
| T10 | 9 | 0% | none higher |
| T10 | 10 | 33% | `anthropics/knowledge-work-plugins` 100%, `phuryn/pm-skills` 67% |
| T11 | 2 | 33% | `alirezarezvani/claude-skills` 100%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 100%, `anthropics/knowledge-work-plugins` 67% |
| T11 | 4 | 33% | `mohitagw15856/pm-claude-skills` 100%, `anthropics/knowledge-work-plugins` 67%, `product-on-purpose/pm-skills` 67% |
| T11 | 7 | 0% | `aakashg/pm-claude-skills` 67%, `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T11 | 8 | 0% | `aakashg/pm-claude-skills` 33%, `alirezarezvani/claude-skills` 33%, `Digidai/product-manager-skills` 33% |
| T11 | 9 | 33% | `mohitagw15856/pm-claude-skills` 67%, `refoundai/lenny-skills` 67% |
| T11 | 10 | 0% | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33%, `refoundai/lenny-skills` 33% |
| T12 | 1 | 33% | none higher |
| T12 | 2 | 33% | `anthropics/knowledge-work-plugins` 100%, `phuryn/pm-skills` 100%, `deanpeters/Product-Manager-Skills` 67% |
| T12 | 4 | 0% | `aakashg/pm-claude-skills` 33% |
| T12 | 5 | 33% | `aakashg/pm-claude-skills` 100%, `deanpeters/Product-Manager-Skills` 100%, `Digidai/product-manager-skills` 100% |
| T12 | 6 | 33% | `mohitagw15856/pm-claude-skills` 100%, `product-on-purpose/pm-skills` 100%, `aakashg/pm-claude-skills` 67% |
| T12 | 7 | 33% | `aakashg/pm-claude-skills` 100%, `anthropics/knowledge-work-plugins` 100%, `Digidai/product-manager-skills` 100% |
| T12 | 8 | 0% | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 100%, `product-on-purpose/pm-skills` 67%, `anthropics/knowledge-work-plugins` 33% |
| T12 | 10 | 33% | `alirezarezvani/claude-skills` 100%, `mohitagw15856/pm-claude-skills` 100% |

## Table 6: criteria that do not separate

Met in 90% of the runs of every arm, or by no arm at all: they move no score apart and are the first to revise before the next edition.

| Task | Criterion | Kind | Claude alone | Arms |
| --- | --- | --- | --- | --- |
| T01 | 5 | never met | 0% | 11 |
| T02 | 3 | never met | 0% | 11 |
| T02 | 9 | always met | 100% | 11 |
| T03 | 4 | never met | 0% | 11 |
| T03 | 5 | never met | 0% | 11 |
| T05 | 4 | never met | 0% | 11 |
| T09 | 3 | never met | 0% | 11 |
| T10 | 3 | never met | 0% | 11 |
| T10 | 9 | never met | 0% | 11 |

## Table 3: skills invoked

| Repo | Task | Runs with a skill | Skills and sub-agents called |
| --- | --- | --- | --- |
| `aakashg-pm-claude-skills` | T01 | 0/3 | none |
| `aakashg-pm-claude-skills` | T02 | 0/3 | none |
| `aakashg-pm-claude-skills` | T03 | 0/3 | none |
| `aakashg-pm-claude-skills` | T04 | 0/3 | none |
| `aakashg-pm-claude-skills` | T05 | 0/3 | none |
| `aakashg-pm-claude-skills` | T06 | 0/3 | none |
| `aakashg-pm-claude-skills` | T07 | 0/3 | none |
| `aakashg-pm-claude-skills` | T08 | 0/3 | none |
| `aakashg-pm-claude-skills` | T09 | 3/3 | aakashg-pm-claude-skills:status-update-writer ×3 |
| `aakashg-pm-claude-skills` | T10 | 0/3 | none |
| `aakashg-pm-claude-skills` | T11 | 0/3 | none |
| `aakashg-pm-claude-skills` | T12 | 0/3 | none |
| `alirezarezvani-claude-skills` | T01 | 3/3 | product-skills:product-manager-toolkit ×3 |
| `alirezarezvani-claude-skills` | T02 | 0/3 | none |
| `alirezarezvani-claude-skills` | T03 | 3/3 | product-skills:product-manager-toolkit ×3 |
| `alirezarezvani-claude-skills` | T04 | 0/3 | none |
| `alirezarezvani-claude-skills` | T05 | 0/3 | none |
| `alirezarezvani-claude-skills` | T06 | 0/3 | none |
| `alirezarezvani-claude-skills` | T07 | 0/3 | none |
| `alirezarezvani-claude-skills` | T08 | 3/3 | product-skills:roadmap-communicator ×3 |
| `alirezarezvani-claude-skills` | T09 | 0/3 | none |
| `alirezarezvani-claude-skills` | T10 | 0/3 | none |
| `alirezarezvani-claude-skills` | T11 | 0/3 | none |
| `alirezarezvani-claude-skills` | T12 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T01 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T02 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T03 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T04 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T05 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T06 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T07 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T08 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T09 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T10 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T11 | 0/3 | none |
| `anthropics-knowledge-work-plugins` | T12 | 0/3 | none |
| `deanpeters-product-manager-skills` | T01 | 0/3 | none |
| `deanpeters-product-manager-skills` | T02 | 0/3 | none |
| `deanpeters-product-manager-skills` | T03 | 0/3 | none |
| `deanpeters-product-manager-skills` | T04 | 0/3 | none |
| `deanpeters-product-manager-skills` | T05 | 0/3 | none |
| `deanpeters-product-manager-skills` | T06 | 0/3 | none |
| `deanpeters-product-manager-skills` | T07 | 0/3 | none |
| `deanpeters-product-manager-skills` | T08 | 0/3 | none |
| `deanpeters-product-manager-skills` | T09 | 0/3 | none |
| `deanpeters-product-manager-skills` | T10 | 0/3 | none |
| `deanpeters-product-manager-skills` | T11 | 0/3 | none |
| `deanpeters-product-manager-skills` | T12 | 0/3 | none |
| `digidai-product-manager-skills` | T01 | 0/3 | none |
| `digidai-product-manager-skills` | T02 | 0/3 | none |
| `digidai-product-manager-skills` | T03 | 0/3 | none |
| `digidai-product-manager-skills` | T04 | 0/3 | none |
| `digidai-product-manager-skills` | T05 | 0/3 | none |
| `digidai-product-manager-skills` | T06 | 0/3 | none |
| `digidai-product-manager-skills` | T07 | 0/3 | none |
| `digidai-product-manager-skills` | T08 | 0/3 | none |
| `digidai-product-manager-skills` | T09 | 0/3 | none |
| `digidai-product-manager-skills` | T10 | 0/3 | none |
| `digidai-product-manager-skills` | T11 | 0/3 | none |
| `digidai-product-manager-skills` | T12 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T01 | 2/3 | pm-essentials:prd-template ×2 |
| `mohitagw15856-pm-claude-skills` | T02 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T03 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T04 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T05 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T06 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T07 | 2/3 | pm-essentials:competitive-analysis ×2 |
| `mohitagw15856-pm-claude-skills` | T08 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T09 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T10 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T11 | 0/3 | none |
| `mohitagw15856-pm-claude-skills` | T12 | 0/3 | none |
| `phuryn-pm-skills` | T01 | 3/3 | pm-execution:create-prd ×3 |
| `phuryn-pm-skills` | T02 | 0/3 | none |
| `phuryn-pm-skills` | T03 | 0/3 | none |
| `phuryn-pm-skills` | T04 | 0/3 | none |
| `phuryn-pm-skills` | T05 | 0/3 | none |
| `phuryn-pm-skills` | T06 | 0/3 | none |
| `phuryn-pm-skills` | T07 | 0/3 | none |
| `phuryn-pm-skills` | T08 | 0/3 | none |
| `phuryn-pm-skills` | T09 | 0/3 | none |
| `phuryn-pm-skills` | T10 | 0/3 | none |
| `phuryn-pm-skills` | T11 | 0/3 | none |
| `phuryn-pm-skills` | T12 | 0/3 | none |
| `product-on-purpose-pm-skills` | T01 | 1/3 | pm-skills:deliver-prd ×1 |
| `product-on-purpose-pm-skills` | T02 | 0/3 | none |
| `product-on-purpose-pm-skills` | T03 | 0/3 | none |
| `product-on-purpose-pm-skills` | T04 | 0/3 | none |
| `product-on-purpose-pm-skills` | T05 | 0/3 | none |
| `product-on-purpose-pm-skills` | T06 | 0/3 | none |
| `product-on-purpose-pm-skills` | T07 | 1/3 | pm-skills:discover-competitive-analysis ×1 |
| `product-on-purpose-pm-skills` | T08 | 0/3 | none |
| `product-on-purpose-pm-skills` | T09 | 0/3 | none |
| `product-on-purpose-pm-skills` | T10 | 0/3 | none |
| `product-on-purpose-pm-skills` | T11 | 0/3 | none |
| `product-on-purpose-pm-skills` | T12 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T01 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T02 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T03 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T04 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T05 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T06 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T07 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T08 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T09 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T10 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T11 | 0/3 | none |
| `productfculty-aipm-pm-copilot-by-product-faculty` | T12 | 0/3 | none |
| `refoundai-lenny-skills` | T01 | 0/3 | none |
| `refoundai-lenny-skills` | T02 | 0/3 | none |
| `refoundai-lenny-skills` | T03 | 0/3 | none |
| `refoundai-lenny-skills` | T04 | 0/3 | none |
| `refoundai-lenny-skills` | T05 | 0/3 | none |
| `refoundai-lenny-skills` | T06 | 0/3 | none |
| `refoundai-lenny-skills` | T07 | 0/3 | none |
| `refoundai-lenny-skills` | T08 | 0/3 | none |
| `refoundai-lenny-skills` | T09 | 0/3 | none |
| `refoundai-lenny-skills` | T10 | 0/3 | none |
| `refoundai-lenny-skills` | T11 | 0/3 | none |
| `refoundai-lenny-skills` | T12 | 0/3 | none |

## Table 1b: cost, latency and runs per repo

Gain when triggered rests on the few runs where a skill fired, with no interval: read it as anecdotal.

| Repo | Gain when triggered | Failed runs | Median USD (API-equiv.) | Fresh tokens × | Median s | p90 s | Latency × | Coverage | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `mohitagw15856/pm-claude-skills` | +14 (4 runs) | 0/36 | $0.184 | 1.7× | 116 | 166 | 1.2× | 92% | none |
| `product-on-purpose/pm-skills` | -13 (2 runs) | 0/36 | $0.203 | 1.9× | 121 | 150 | 1.2× | 83% | none |
| `anthropics/knowledge-work-plugins` | — | 0/36 | $0.146 | 1.1× | 107 | 139 | 1.1× | 75% | none |
| `deanpeters/Product-Manager-Skills` | — | 0/36 | $0.188 | 1.7× | 120 | 168 | 1.2× | 83% | none |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | — | 0/36 | $0.218 | 2.1× | 124 | 179 | 1.3× | 83% | none |
| `Digidai/product-manager-skills` | — | 0/36 | $0.124 | 1.0× | 90 | 147 | 0.9× | 83% | none |
| `phuryn/pm-skills` | -27 (3 runs) | 0/36 | $0.190 | 1.7× | 114 | 152 | 1.2× | 83% | none |
| `alirezarezvani/claude-skills` | -1 (9 runs) | 0/36 | $0.155 | 1.2× | 114 | 137 | 1.2× | 83% | none |
| `aakashg/pm-claude-skills` | -10 (3 runs) | 0/36 | $0.131 | 1.0× | 95 | 136 | 1.0× | 17% | none |
| `refoundai/lenny-skills` | — | 0/36 | $0.172 | 1.5× | 110 | 161 | 1.1× | 92% | none |

## Table 4: cost of the evaluation

Executor cost is Claude Code's API-equivalent estimate (runs are covered by a subscription). The judge also ran on the Claude subscription: its cost is the same kind of estimate, not money billed. Reruns are executor attempts that gave no result (infrastructure errors, stale runs). The task rows and TOTAL cover Table 1's arms (the repos and Claude alone, test-retest calls included): what reproducing the ranking costs. "Diagnostic arms" adds up the arms never ranked (skills forced); "TOTAL, all arms" counts everything.

| Task | Runs | Fresh tokens | Executor USD (API-equiv.) | Reruns | Reruns USD | Judge calls | Judge tokens | Judge USD (API-equiv.) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 33 | 914,970 | $7.13 | 3 | $0.00 | 44 | 515,347 | $4.84 |
| T02 | 33 | 614,501 | $4.10 | 0 | $0.00 | 44 | 392,872 | $3.86 |
| T03 | 33 | 555,322 | $3.62 | 0 | $0.00 | 44 | 317,945 | $2.95 |
| T04 | 33 | 755,617 | $5.76 | 0 | $0.00 | 44 | 381,531 | $3.81 |
| T05 | 33 | 766,078 | $5.88 | 3 | $0.00 | 44 | 416,273 | $3.96 |
| T06 | 33 | 780,608 | $6.04 | 0 | $0.00 | 44 | 374,774 | $3.85 |
| T07 | 33 | 802,032 | $6.12 | 0 | $0.00 | 44 | 436,913 | $4.35 |
| T08 | 33 | 994,892 | $8.15 | 0 | $0.00 | 44 | 376,684 | $3.91 |
| T09 | 33 | 411,956 | $2.24 | 0 | $0.00 | 44 | 273,172 | $2.90 |
| T10 | 33 | 767,394 | $5.89 | 0 | $0.00 | 44 | 423,260 | $4.10 |
| T11 | 33 | 600,359 | $4.07 | 0 | $0.00 | 44 | 410,719 | $3.94 |
| T12 | 33 | 713,834 | $5.31 | 0 | $0.00 | 44 | 512,610 | $4.88 |
| TOTAL | 396 | 8,677,563 | $64.32 | 6 | $0.00 | 528 | 4,832,100 | $47.33 |
| Diagnostic arms | 279 | 8,408,627 | $56.87 | 75 | $12.27 | 413 | 3,816,364 | $38.09 |
| TOTAL, all arms | 675 | 17,086,190 | $121.19 | 81 | $12.27 | 941 | 8,648,464 | $85.42 |

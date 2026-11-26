# Results, edition 2026-12

**0 of 10 repos beat Claude alone.** Best quality: **none**. PM Index of Claude alone: **52**/100.

Executor: `claude-sonnet-5-5` on Claude Code 2.1.331 · Judge: `typesafe/jev-1.14` · Each answer is scored blind against its task's 10 strict criteria (met only with a quoted passage that proves it). PM Index = mean score out of 100, each task counting once. Gain = repo's index minus Claude alone's on the same tasks; 95% interval resampling the tasks (each task's gain carries its run-to-run noise). "Beats" means the whole interval is above 0; repos whose intervals overlap are never ranked apart.

⚠ Human calibration: not done (no person has labelled a sample of answers yet). The judge's calls are not yet checked against a person's.

Judge is a decision model: it returns a weighted level per criterion, not text or quotes, so its scores cannot be audited answer by answer.
235 of 675 of its calls (35%) were long enough (over 32,000 bytes) to run in its slower, less accurate long-context mode.

## Table 1: per repo

| Repo | Stars | PM Index (0-100) | Gain vs Claude alone [95% interval] | Beats Claude alone | Tasks better / worse | Skills fired on their own |
| --- | --- | --- | --- | --- | --- | --- |
| **Can't be told apart from Claude alone (10)** | | | | | | |
| `mohitagw15856/pm-claude-skills` | 1.3k | 58 | +5 [-1, +11] | tie | 9 / 2 of 12 | 11% (4 of 36 runs) |
| `deanpeters/Product-Manager-Skills` | 7.7k | 56 | +4 [-2, +10] | tie | 7 / 4 of 12 | 0% |
| `product-on-purpose/pm-skills` | 760 | 55 | +2 [-4, +9] | tie | 5 / 5 of 12 | 6% (2 of 36 runs) |
| `alirezarezvani/claude-skills` | 28.7k | 54 | +2 [-2, +7] | tie | 4 / 5 of 12 | 25% (9 of 36 runs) |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 80 | 54 | +2 [-2, +7] | tie | 4 / 5 of 12 | 0% |
| `Digidai/product-manager-skills` | 157 | 54 | +1 [-4, +7] | tie | 4 / 4 of 12 | 0% |
| `refoundai/lenny-skills` | 1.4k | 53 | +1 [-4, +6] | tie | 6 / 4 of 12 | 0% |
| `anthropics/knowledge-work-plugins` | 36.7k | 53 | +1 [-3, +6] | tie | 6 / 5 of 12 | 0% |
| `aakashg/pm-claude-skills` | 104 | 52 | 0.0 [-5, +5] | tie | 6 / 6 of 12 | 8% (3 of 36 runs) |
| *Claude alone (reference)* | — | 52 | 0 | — | — | — |
| `phuryn/pm-skills` | 27.5k | 52 | -0.3 [-7, +7] | tie | 5 / 6 of 12 | 8% (3 of 36 runs) |

Order inside a group is not a rank: their intervals overlap.

Costs and latencies are comparable (no repo above 3× the baseline); the difference is in quality.

## Skills forced: what the skills are worth when they run

A diagnostic, not ranked with Table 1. Each repo is installed as in Table 1, the same files byte for byte. On every task that `contestants.yaml` maps at least one of its skills to (a map fixed before any run), one sentence is put before the brief: "Before you answer, use the Skill tool to load the `…` skill, and follow it for this request." A task mapped to several skills gets them all in the same sentence ("load the `…` and `…` skills, and follow them"). The judge reads the brief without that sentence, and the answer blinded as always. Gains are over Claude alone on the same tasks; "as installed" is the repo's own gain on those tasks in Table 1's runs. The skills each run was asked to load are in runs.csv (`forced_skills`), the skills it loaded in `skills_invoked`.

| Repo | Tasks | Forced skill ran | Gain, skills forced [interval] | Beats Claude alone | Gain as installed, same tasks | Forced minus as installed [interval] | Fresh tokens × | Failed runs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Digidai/product-manager-skills` | 10 | 100% | +10 [+3, +19] | yes | +2 | +8 [+3, +14] | 1.8× | 0/30 |
| `product-on-purpose/pm-skills` | 10 | 100% | +9 [-0.8, +19] | tie | +3 | +6 [-1, +13] | 2.3× | 0/30 |
| `deanpeters/Product-Manager-Skills` | 10 | 100% | +7 [+2, +12] | yes | +6 | +0.7 [-6, +8] | 2.2× | 0/30 |
| `anthropics/knowledge-work-plugins` | 9 | 100% | +6 [-1, +13] | tie | +1 | +4 [-3, +12] | 1.6× | 0/27 |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 10 | 100% | +5 [-3, +15] | tie | +0.7 | +4 [-2, +11] | 2.3× | 0/30 |
| `mohitagw15856/pm-claude-skills` | 11 | 100% | +4 [-2, +11] | tie | +8 | -4 [-9, +2] | 2.1× | 0/33 |
| `refoundai/lenny-skills` | 11 | 100% | +4 [-1, +9] | tie | +0.3 | +4 [-3, +11] | 1.7× | 0/33 |
| `aakashg/pm-claude-skills` | 2 | 100% | +3 [-14, +19]† | n/a (2 tasks) | +2 | +2 | 1.8× | 0/6 |
| `phuryn/pm-skills` | 10 | 100% | +3 [-5, +10] | tie | +1 | +2 [-6, +9] | 1.7× | 0/30 |
| `alirezarezvani/claude-skills` | 10 | 100% | +2 [-6, +13] | tie | +2 | +0.3 [-8, +10] | 1.6× | 0/30 |

With 10 repos compared with the same Claude alone, 95% intervals leave a real chance that one repo "beats" by luck. Held together (Bonferroni: 99.5% intervals), none of them still beats Claude alone. Not robust to this check: `Digidai/product-manager-skills`, `deanpeters/Product-Manager-Skills`.

Forced minus as installed, held together the same way (99.5% intervals): still clear of zero: `Digidai/product-manager-skills` [+0.3, +17].

† Fewer than 3 mapped tasks: no verdict. The interval redraws these few tasks and the runs within them, so it does not compare with the other rows; read it as a pilot signal.

## Table 2: PM Index per task (gain vs Claude alone)

| Repo | T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08 | T09 | T10 | T11 | T12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude alone | 67 | 50 | 33 | 60 | 50 | 53 | 70 | 23 | 60 | 53 | 60 | 47 |
| `mohitagw15856/pm-claude-skills` | 70 (+3) | 57 (+7) | 47 (+13) | 40 (-20) | 50 (0.0) | 70 (+17) | 63 (-7) | 33 (+10) | 63 (+3) | 57 (+3) | 70 (+10) | 70 (+23) |
| `deanpeters/Product-Manager-Skills` | 73 (+7) | 73 (+23) | 37 (+3) | 63 (+3) | 43 (-7) | 67 (+13) | 63 (-7) | 23 (0.0) | 53 (-7) | 57 (+3) | 50 (-10) | 67 (+20) |
| `product-on-purpose/pm-skills` | 80 (+13) | 50 (0.0) | 33 (0.0) | 53 (-7) | 47 (-3) | 73 (+20) | 53 (-17) | 33 (+10) | 53 (-7) | 57 (+3) | 57 (-3) | 67 (+20) |
| `alirezarezvani/claude-skills` | 60 (-7) | 47 (-3) | 30 (-3) | 60 (0.0) | 50 (0.0) | 67 (+13) | 67 (-3) | 30 (+7) | 60 (0.0) | 50 (-3) | 70 (+10) | 63 (+17) |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 63 (-3) | 47 (-3) | 27 (-7) | 53 (-7) | 53 (+3) | 70 (+17) | 67 (-3) | 40 (+17) | 60 (0.0) | 53 (0.0) | 60 (0.0) | 57 (+10) |
| `Digidai/product-manager-skills` | 67 (0.0) | 60 (+10) | 33 (0.0) | 47 (-13) | 43 (-7) | 60 (+7) | 70 (0.0) | 33 (+10) | 60 (0.0) | 50 (-3) | 50 (-10) | 70 (+23) |
| `refoundai/lenny-skills` | 60 (-7) | 53 (+3) | 33 (0.0) | 70 (+10) | 57 (+7) | 67 (+13) | 57 (-13) | 40 (+17) | 63 (+3) | 53 (0.0) | 47 (-13) | 40 (-7) |
| `anthropics/knowledge-work-plugins` | 73 (+7) | 53 (+3) | 27 (-7) | 57 (-3) | 43 (-7) | 60 (+7) | 73 (+3) | 27 (+3) | 53 (-7) | 47 (-7) | 60 (0.0) | 67 (+20) |
| `aakashg/pm-claude-skills` | 57 (-10) | 53 (+3) | 27 (-7) | 47 (-13) | 60 (+10) | 60 (+7) | 67 (-3) | 33 (+10) | 53 (-7) | 57 (+3) | 53 (-7) | 60 (+13) |
| `phuryn/pm-skills` | 50 (-17) | 53 (+3) | 37 (+3) | 47 (-13) | 53 (+3) | 77 (+23) | 67 (-3) | 20 (-3) | 60 (0.0) | 40 (-13) | 57 (-3) | 63 (+17) |

## Table 5: the criteria Claude alone misses

Criteria the baseline met in fewer than half of its runs, and the repos that met them most often. The criteria are in tasks/<id>/rubric.md.

| Task | Criterion | Claude alone | Best repos |
| --- | --- | --- | --- |
| T01 | 4 | 0% | `alirezarezvani/claude-skills` 33% |
| T01 | 5 | 0% | `anthropics/knowledge-work-plugins` 100%, `Digidai/product-manager-skills` 100%, `product-on-purpose/pm-skills` 33% |
| T01 | 8 | 0% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67%, `product-on-purpose/pm-skills` 67% |
| T02 | 3 | 0% | `deanpeters/Product-Manager-Skills` 67%, `product-on-purpose/pm-skills` 67%, `aakashg/pm-claude-skills` 33% |
| T02 | 4 | 33% | `deanpeters/Product-Manager-Skills` 67%, `Digidai/product-manager-skills` 67%, `phuryn/pm-skills` 67% |
| T02 | 6 | 0% | `alirezarezvani/claude-skills` 33%, `Digidai/product-manager-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T02 | 8 | 0% | `mohitagw15856/pm-claude-skills` 67%, `aakashg/pm-claude-skills` 33%, `anthropics/knowledge-work-plugins` 33% |
| T03 | 1 | 33% | `alirezarezvani/claude-skills` 67%, `Digidai/product-manager-skills` 67%, `mohitagw15856/pm-claude-skills` 67% |
| T03 | 2 | 0% | `mohitagw15856/pm-claude-skills` 67%, `phuryn/pm-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T03 | 3 | 33% | `deanpeters/Product-Manager-Skills` 67% |
| T03 | 4 | 0% | `product-on-purpose/pm-skills` 33% |
| T03 | 5 | 0% | none higher |
| T03 | 6 | 0% | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33%, `refoundai/lenny-skills` 33% |
| T03 | 7 | 33% | `anthropics/knowledge-work-plugins` 100%, `Digidai/product-manager-skills` 100%, `mohitagw15856/pm-claude-skills` 100% |
| T03 | 8 | 33% | `mohitagw15856/pm-claude-skills` 67%, `phuryn/pm-skills` 67% |
| T04 | 2 | 33% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67%, `refoundai/lenny-skills` 67% |
| T04 | 4 | 0% | none higher |
| T04 | 8 | 33% | `anthropics/knowledge-work-plugins` 100%, `deanpeters/Product-Manager-Skills` 100%, `aakashg/pm-claude-skills` 67% |
| T04 | 10 | 33% | `deanpeters/Product-Manager-Skills` 67%, `phuryn/pm-skills` 67% |
| T05 | 3 | 33% | `phuryn/pm-skills` 100%, `refoundai/lenny-skills` 67% |
| T05 | 4 | 0% | `aakashg/pm-claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `product-on-purpose/pm-skills` 33% |
| T05 | 6 | 0% | `aakashg/pm-claude-skills` 33%, `deanpeters/Product-Manager-Skills` 33%, `phuryn/pm-skills` 33% |
| T05 | 7 | 33% | `mohitagw15856/pm-claude-skills` 67%, `product-on-purpose/pm-skills` 67%, `refoundai/lenny-skills` 67% |
| T05 | 9 | 0% | `anthropics/knowledge-work-plugins` 33%, `mohitagw15856/pm-claude-skills` 33%, `refoundai/lenny-skills` 33% |
| T06 | 2 | 33% | `alirezarezvani/claude-skills` 100%, `aakashg/pm-claude-skills` 67%, `anthropics/knowledge-work-plugins` 67% |
| T06 | 4 | 33% | `aakashg/pm-claude-skills` 67%, `mohitagw15856/pm-claude-skills` 67%, `phuryn/pm-skills` 67% |
| T06 | 7 | 0% | `deanpeters/Product-Manager-Skills` 67%, `product-on-purpose/pm-skills` 67%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 67% |
| T06 | 8 | 33% | `anthropics/knowledge-work-plugins` 100%, `deanpeters/Product-Manager-Skills` 100%, `mohitagw15856/pm-claude-skills` 100% |
| T06 | 9 | 33% | `alirezarezvani/claude-skills` 100%, `Digidai/product-manager-skills` 100%, `mohitagw15856/pm-claude-skills` 100% |
| T07 | 4 | 0% | `anthropics/knowledge-work-plugins` 67%, `Digidai/product-manager-skills` 33%, `phuryn/pm-skills` 33% |
| T07 | 7 | 0% | none higher |
| T08 | 1 | 0% | none higher |
| T08 | 2 | 0% | `aakashg/pm-claude-skills` 67%, `Digidai/product-manager-skills` 67%, `product-on-purpose/pm-skills` 67% |
| T08 | 3 | 0% | `aakashg/pm-claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `product-on-purpose/pm-skills` 33% |
| T08 | 4 | 0% | `product-on-purpose/pm-skills` 100%, `aakashg/pm-claude-skills` 67%, `Digidai/product-manager-skills` 67% |
| T08 | 5 | 33% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T08 | 6 | 0% | `aakashg/pm-claude-skills` 33%, `Digidai/product-manager-skills` 33%, `refoundai/lenny-skills` 33% |
| T08 | 9 | 0% | `alirezarezvani/claude-skills` 67%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 67%, `Digidai/product-manager-skills` 33% |
| T08 | 10 | 33% | none higher |
| T09 | 6 | 0% | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 67%, `refoundai/lenny-skills` 67%, `alirezarezvani/claude-skills` 33% |
| T09 | 7 | 0% | `aakashg/pm-claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `mohitagw15856/pm-claude-skills` 33% |
| T09 | 8 | 0% | `aakashg/pm-claude-skills` 67% |
| T09 | 9 | 0% | `phuryn/pm-skills` 67%, `alirezarezvani/claude-skills` 33%, `anthropics/knowledge-work-plugins` 33% |
| T10 | 2 | 33% | `mohitagw15856/pm-claude-skills` 67% |
| T10 | 3 | 0% | `deanpeters/Product-Manager-Skills` 33% |
| T10 | 7 | 33% | `aakashg/pm-claude-skills` 100%, `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T10 | 8 | 0% | `anthropics/knowledge-work-plugins` 33%, `deanpeters/Product-Manager-Skills` 33%, `product-on-purpose/pm-skills` 33% |
| T10 | 9 | 0% | none higher |
| T11 | 7 | 33% | `aakashg/pm-claude-skills` 67%, `anthropics/knowledge-work-plugins` 67% |
| T11 | 8 | 0% | `mohitagw15856/pm-claude-skills` 67%, `aakashg/pm-claude-skills` 33%, `alirezarezvani/claude-skills` 33% |
| T11 | 9 | 33% | `aakashg/pm-claude-skills` 100%, `alirezarezvani/claude-skills` 100%, `anthropics/knowledge-work-plugins` 100% |
| T11 | 10 | 0% | `Digidai/product-manager-skills` 33% |
| T12 | 2 | 33% | `anthropics/knowledge-work-plugins` 100%, `Digidai/product-manager-skills` 100%, `phuryn/pm-skills` 100% |
| T12 | 4 | 0% | `alirezarezvani/claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `Digidai/product-manager-skills` 33% |
| T12 | 6 | 33% | `mohitagw15856/pm-claude-skills` 100%, `alirezarezvani/claude-skills` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T12 | 8 | 0% | `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 100%, `anthropics/knowledge-work-plugins` 67%, `Digidai/product-manager-skills` 67% |
| T12 | 10 | 33% | `product-on-purpose/pm-skills` 67% |

## Table 6: criteria that do not separate

Met in 90% of the runs of every arm, or by no arm at all: they move no score apart and are the first to revise before the next edition.

| Task | Criterion | Kind | Claude alone | Arms |
| --- | --- | --- | --- | --- |
| T01 | 2 | always met | 100% | 11 |
| T01 | 6 | always met | 100% | 11 |
| T03 | 5 | never met | 0% | 11 |
| T04 | 4 | never met | 0% | 11 |
| T04 | 6 | always met | 100% | 11 |
| T04 | 9 | always met | 100% | 11 |
| T05 | 8 | always met | 100% | 11 |
| T05 | 10 | always met | 100% | 11 |
| T06 | 1 | always met | 100% | 11 |
| T06 | 5 | always met | 100% | 11 |
| T07 | 7 | never met | 0% | 11 |
| T08 | 1 | never met | 0% | 11 |
| T09 | 1 | always met | 100% | 11 |
| T09 | 3 | always met | 100% | 11 |
| T09 | 5 | always met | 100% | 11 |
| T10 | 1 | always met | 100% | 11 |
| T10 | 9 | never met | 0% | 11 |
| T11 | 4 | always met | 100% | 11 |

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
| `mohitagw15856/pm-claude-skills` | -0.8 (4 runs) | 0/36 | $0.184 | 1.7× | 116 | 166 | 1.2× | 92% | none |
| `deanpeters/Product-Manager-Skills` | — | 0/36 | $0.188 | 1.7× | 120 | 168 | 1.2× | 83% | none |
| `product-on-purpose/pm-skills` | -8 (2 runs) | 0/36 | $0.203 | 1.9× | 121 | 150 | 1.2× | 83% | none |
| `alirezarezvani/claude-skills` | -1 (9 runs) | 0/36 | $0.155 | 1.2× | 114 | 137 | 1.2× | 83% | none |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | — | 0/36 | $0.218 | 2.1× | 124 | 179 | 1.3× | 83% | none |
| `Digidai/product-manager-skills` | — | 0/36 | $0.124 | 1.0× | 90 | 147 | 0.9× | 83% | none |
| `refoundai/lenny-skills` | — | 0/36 | $0.172 | 1.5× | 110 | 161 | 1.1× | 92% | none |
| `anthropics/knowledge-work-plugins` | — | 0/36 | $0.146 | 1.1× | 107 | 139 | 1.1× | 75% | none |
| `aakashg/pm-claude-skills` | -7 (3 runs) | 0/36 | $0.131 | 1.0× | 95 | 136 | 1.0× | 17% | none |
| `phuryn/pm-skills` | -17 (3 runs) | 0/36 | $0.190 | 1.7× | 114 | 152 | 1.2× | 83% | none |

## Table 4: cost of the evaluation

Executor cost is Claude Code's API-equivalent estimate (runs are covered by a subscription). Judge cost is what OpenRouter billed, once per call (a rerun reuses cached replies at no cost). Reruns are executor attempts that gave no result (infrastructure errors, stale runs). The task rows and TOTAL cover Table 1's arms (the repos and Claude alone, test-retest calls included): what reproducing the ranking costs. "Diagnostic arms" adds up the arms never ranked (skills forced); "TOTAL, all arms" counts everything.

| Task | Runs | Fresh tokens | Executor USD (API-equiv.) | Reruns | Reruns USD | Judge calls | Judge tokens | Judge USD (billed) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 33 | 914,970 | $7.13 | 3 | $0.00 | 33 | 0 | $0.01 |
| T02 | 33 | 614,501 | $4.10 | 0 | $0.00 | 33 | 0 | $0.01 |
| T03 | 33 | 555,322 | $3.62 | 0 | $0.00 | 33 | 0 | $0.01 |
| T04 | 33 | 755,617 | $5.76 | 0 | $0.00 | 33 | 0 | $0.01 |
| T05 | 33 | 766,078 | $5.88 | 3 | $0.00 | 33 | 0 | $0.01 |
| T06 | 33 | 780,608 | $6.04 | 0 | $0.00 | 33 | 0 | $0.01 |
| T07 | 33 | 802,032 | $6.12 | 0 | $0.00 | 33 | 0 | $0.01 |
| T08 | 33 | 994,892 | $8.15 | 0 | $0.00 | 33 | 0 | $0.01 |
| T09 | 33 | 411,956 | $2.24 | 0 | $0.00 | 33 | 0 | $0.01 |
| T10 | 33 | 767,394 | $5.89 | 0 | $0.00 | 33 | 0 | $0.01 |
| T11 | 33 | 600,359 | $4.07 | 0 | $0.00 | 33 | 0 | $0.01 |
| T12 | 33 | 713,834 | $5.31 | 0 | $0.00 | 33 | 0 | $0.01 |
| TOTAL | 396 | 8,677,563 | $64.32 | 6 | $0.00 | 396 | 0 | $0.13 |
| Diagnostic arms | 279 | 8,408,627 | $56.87 | 75 | $12.27 | 279 | 0 | $0.10 |
| TOTAL, all arms | 675 | 17,086,190 | $121.19 | 81 | $12.27 | 675 | 0 | $0.22 |

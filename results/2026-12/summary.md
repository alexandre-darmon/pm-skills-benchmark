# Results, edition 2026-12

**1 of 7 repos beat Claude alone.** Best quality: **mohitagw15856/pm-claude-skills**. PM Index of Claude alone: **37**/100.

Executor: `claude-sonnet-5-5` on Claude Code 2.1.331 · Judge: `claude-opus-5-5` · Each answer is scored blind against its task's 10 strict criteria (met only with a quoted passage that proves it). PM Index = mean score out of 100, each task counting once. Gain = repo's index minus Claude alone's on the same tasks; 95% interval resampling tasks, then each arm's runs. "Beats" means the whole interval is above 0; repos whose intervals overlap share a rank.

⚠ Kept runs with no usable score (mohitagw15856-pm-claude-skills 15, product-on-purpose-pm-skills 12) are left out of the means: run `harness judge --model claude-opus-5-5` again.

⚠ mohitagw15856-pm-claude-skills has no scored run on T08, T09, T10, T11, T12: its index and gain cover fewer tasks (finish harness run and judge).

⚠ product-on-purpose-pm-skills has no scored run on T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12: its index and gain cover fewer tasks (finish harness run and judge).

⚠ Human calibration: not done (no person has labelled a sample of answers yet). The judge's calls are not yet checked against a person's.

⚠ The judge is a Claude model, like the executor: same-family judging can favour Claude's own style. Read these scores next to a judge from another vendor.

The Claude judge runs through `claude -p`, which has no temperature setting: judging the same answer again can give a different score. Each answer is judged once and the reply is cached; the calibration sheet measures how far its criterion calls are from a human's.

## Table 1: per repo

| Rank | Repo | PM Index (0-100) | Gain vs Claude alone [interval] | Beats Claude alone | Tasks better / worse | Trigger rate | Gain when triggered | Failed runs | Median USD (API-equiv.) | Fresh tokens × | Median s | p90 s | Latency × | Coverage | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1= | `mohitagw15856/pm-claude-skills` | 47 | +10 [+3, +19] | yes | 6 / 0 of 7 | 11% | +14 | 0/36 | $0.184 | 1.7× | 116 | 166 | 1.2× | 92% | none |
| 1= | `anthropics/knowledge-work-plugins` | 41 | +4 [-2, +10] | tie | 6 / 3 of 12 | 0% | — | 0/36 | $0.146 | 1.1× | 107 | 139 | 1.1× | 75% | none |
| 1= | `deanpeters/Product-Manager-Skills` | 41 | +4 [-0.2, +9] | tie | 5 / 3 of 12 | 0% | — | 0/36 | $0.188 | 1.7× | 120 | 168 | 1.2× | 83% | none |
| 1= | `phuryn/pm-skills` | 39 | +2 [-6, +9] | tie | 8 / 4 of 12 | 8% | -27 | 0/36 | $0.190 | 1.7× | 114 | 152 | 1.2× | 83% | none |
| 1= | `alirezarezvani/claude-skills` | 38 | +0.8 [-5, +7] | tie | 5 / 5 of 12 | 25% | -1 | 0/36 | $0.155 | 1.2× | 114 | 137 | 1.2× | 83% | none |
| 1= | `refoundai/lenny-skills` | 36 | -1 [-6, +4] | tie | 2 / 6 of 12 | 0% | — | 0/36 | $0.172 | 1.5× | 110 | 161 | 1.1× | 92% | none |
| 7 | `product-on-purpose/pm-skills` | — | — | n/a | 0 / 0 of 0 | 8% | — | 0/12 | $0.184 | 1.8× | 99 | 150 | 1.0× | 83% | none |

Costs and latencies are comparable (no repo above 3× the baseline); the difference is in quality.

## Table 2: PM Index per task (gain vs Claude alone)

| Repo | T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08 | T09 | T10 | T11 | T12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude alone | 50 | 37 | 23 | 47 | 40 | 20 | 47 | 23 | 40 | 43 | 37 | 37 |
| `mohitagw15856/pm-claude-skills` | 53 (+3) | 43 (+7) | 33 (+10) | 47 (0.0) | 43 (+3) | 53 (+33) | 57 (+10) | — | — | — | — | — |
| `anthropics/knowledge-work-plugins` | 37 (-13) | 37 (0.0) | 20 (-3) | 57 (+10) | 30 (-10) | 30 (+10) | 63 (+17) | 23 (0.0) | 40 (0.0) | 53 (+10) | 47 (+10) | 57 (+20) |
| `deanpeters/Product-Manager-Skills` | 50 (0.0) | 43 (+7) | 33 (+10) | 47 (0.0) | 37 (-3) | 40 (+20) | 47 (0.0) | 27 (+3) | 37 (-3) | 43 (0.0) | 33 (-3) | 53 (+17) |
| `phuryn/pm-skills` | 23 (-27) | 30 (-7) | 30 (+7) | 33 (-13) | 43 (+3) | 43 (+23) | 57 (+10) | 30 (+7) | 47 (+7) | 40 (-3) | 40 (+3) | 47 (+10) |
| `alirezarezvani/claude-skills` | 40 (-10) | 23 (-13) | 30 (+7) | 50 (+3) | 37 (-3) | 43 (+23) | 47 (0.0) | 23 (0.0) | 37 (-3) | 33 (-10) | 47 (+10) | 43 (+7) |
| `refoundai/lenny-skills` | 30 (-20) | 30 (-7) | 23 (0.0) | 60 (+13) | 37 (-3) | 37 (+17) | 47 (0.0) | 23 (0.0) | 37 (-3) | 43 (0.0) | 30 (-7) | 33 (-3) |
| `product-on-purpose/pm-skills` | — | — | — | — | — | — | — | — | — | — | — | — |

## Table 5: the criteria Claude alone misses

Criteria the baseline met in fewer than half of its runs, and the repos that met them most often. The criteria are in tasks/<id>/rubric.md.

| Task | Criterion | Claude alone | Best repos |
| --- | --- | --- | --- |
| T01 | 1 | 0% | `deanpeters/Product-Manager-Skills` 33%, `mohitagw15856/pm-claude-skills` 33% |
| T01 | 4 | 0% | `alirezarezvani/claude-skills` 33% |
| T01 | 5 | 0% | none higher |
| T01 | 8 | 0% | `deanpeters/Product-Manager-Skills` 67%, `anthropics/knowledge-work-plugins` 33% |
| T02 | 1 | 33% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 67% |
| T02 | 2 | 0% | none higher |
| T02 | 3 | 0% | none higher |
| T02 | 4 | 33% | none higher |
| T02 | 6 | 0% | `mohitagw15856/pm-claude-skills` 33% |
| T02 | 7 | 33% | `deanpeters/Product-Manager-Skills` 100%, `phuryn/pm-skills` 67%, `refoundai/lenny-skills` 67% |
| T02 | 8 | 0% | `mohitagw15856/pm-claude-skills` 67%, `deanpeters/Product-Manager-Skills` 33%, `phuryn/pm-skills` 33% |
| T03 | 1 | 33% | `alirezarezvani/claude-skills` 67%, `mohitagw15856/pm-claude-skills` 67% |
| T03 | 2 | 0% | `phuryn/pm-skills` 33% |
| T03 | 3 | 0% | `alirezarezvani/claude-skills` 33%, `deanpeters/Product-Manager-Skills` 33%, `phuryn/pm-skills` 33% |
| T03 | 4 | 0% | none higher |
| T03 | 5 | 0% | none higher |
| T03 | 6 | 0% | `phuryn/pm-skills` 33%, `refoundai/lenny-skills` 33% |
| T03 | 7 | 0% | `alirezarezvani/claude-skills` 33%, `deanpeters/Product-Manager-Skills` 33%, `phuryn/pm-skills` 33% |
| T03 | 8 | 33% | `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 67%, `phuryn/pm-skills` 67% |
| T04 | 2 | 33% | `mohitagw15856/pm-claude-skills` 100%, `refoundai/lenny-skills` 67% |
| T04 | 3 | 33% | `phuryn/pm-skills` 67% |
| T04 | 4 | 0% | none higher |
| T04 | 5 | 33% | `deanpeters/Product-Manager-Skills` 67% |
| T04 | 6 | 33% | `alirezarezvani/claude-skills` 100%, `mohitagw15856/pm-claude-skills` 100%, `anthropics/knowledge-work-plugins` 67% |
| T04 | 8 | 33% | `anthropics/knowledge-work-plugins` 100%, `deanpeters/Product-Manager-Skills` 100%, `refoundai/lenny-skills` 67% |
| T05 | 3 | 0% | `phuryn/pm-skills` 67%, `anthropics/knowledge-work-plugins` 33%, `mohitagw15856/pm-claude-skills` 33% |
| T05 | 4 | 0% | none higher |
| T05 | 6 | 0% | `phuryn/pm-skills` 33% |
| T05 | 7 | 33% | `mohitagw15856/pm-claude-skills` 67% |
| T05 | 9 | 0% | `anthropics/knowledge-work-plugins` 33%, `deanpeters/Product-Manager-Skills` 33%, `mohitagw15856/pm-claude-skills` 33% |
| T06 | 2 | 0% | `alirezarezvani/claude-skills` 67%, `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 67% |
| T06 | 4 | 0% | `mohitagw15856/pm-claude-skills` 67%, `refoundai/lenny-skills` 67%, `phuryn/pm-skills` 33% |
| T06 | 5 | 0% | `alirezarezvani/claude-skills` 100%, `anthropics/knowledge-work-plugins` 67%, `refoundai/lenny-skills` 67% |
| T06 | 6 | 33% | none higher |
| T06 | 7 | 0% | `alirezarezvani/claude-skills` 67%, `phuryn/pm-skills` 67%, `deanpeters/Product-Manager-Skills` 33% |
| T06 | 8 | 0% | `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 67%, `anthropics/knowledge-work-plugins` 33% |
| T06 | 9 | 0% | `mohitagw15856/pm-claude-skills` 67%, `deanpeters/Product-Manager-Skills` 33%, `phuryn/pm-skills` 33% |
| T06 | 10 | 33% | `alirezarezvani/claude-skills` 100%, `mohitagw15856/pm-claude-skills` 67% |
| T07 | 2 | 33% | `mohitagw15856/pm-claude-skills` 100%, `alirezarezvani/claude-skills` 67%, `phuryn/pm-skills` 67% |
| T07 | 4 | 0% | `anthropics/knowledge-work-plugins` 33% |
| T07 | 7 | 0% | `alirezarezvani/claude-skills` 33%, `anthropics/knowledge-work-plugins` 33%, `mohitagw15856/pm-claude-skills` 33% |
| T07 | 10 | 0% | `anthropics/knowledge-work-plugins` 100%, `deanpeters/Product-Manager-Skills` 67%, `mohitagw15856/pm-claude-skills` 33% |
| T08 | 1 | 0% | `phuryn/pm-skills` 33% |
| T08 | 2 | 33% | `anthropics/knowledge-work-plugins` 67%, `refoundai/lenny-skills` 67% |
| T08 | 3 | 0% | `anthropics/knowledge-work-plugins` 33% |
| T08 | 4 | 0% | `alirezarezvani/claude-skills` 33%, `phuryn/pm-skills` 33%, `refoundai/lenny-skills` 33% |
| T08 | 5 | 0% | `deanpeters/Product-Manager-Skills` 33%, `phuryn/pm-skills` 33%, `refoundai/lenny-skills` 33% |
| T08 | 6 | 0% | `refoundai/lenny-skills` 33% |
| T08 | 8 | 33% | `alirezarezvani/claude-skills` 67%, `deanpeters/Product-Manager-Skills` 67%, `phuryn/pm-skills` 67% |
| T08 | 9 | 0% | none higher |
| T09 | 3 | 0% | none higher |
| T09 | 6 | 0% | `phuryn/pm-skills` 33% |
| T09 | 7 | 0% | `anthropics/knowledge-work-plugins` 33% |
| T09 | 8 | 0% | none higher |
| T09 | 9 | 0% | `phuryn/pm-skills` 67%, `alirezarezvani/claude-skills` 33%, `anthropics/knowledge-work-plugins` 33% |
| T10 | 2 | 33% | none higher |
| T10 | 3 | 0% | none higher |
| T10 | 7 | 33% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67%, `phuryn/pm-skills` 67% |
| T10 | 8 | 0% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 33% |
| T10 | 9 | 0% | none higher |
| T10 | 10 | 33% | `anthropics/knowledge-work-plugins` 100%, `phuryn/pm-skills` 67% |
| T11 | 2 | 33% | `alirezarezvani/claude-skills` 100%, `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T11 | 4 | 33% | `anthropics/knowledge-work-plugins` 67%, `refoundai/lenny-skills` 67% |
| T11 | 7 | 0% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67%, `alirezarezvani/claude-skills` 33% |
| T11 | 8 | 0% | `alirezarezvani/claude-skills` 33% |
| T11 | 9 | 33% | `refoundai/lenny-skills` 67% |
| T11 | 10 | 0% | `refoundai/lenny-skills` 33% |
| T12 | 1 | 33% | none higher |
| T12 | 2 | 33% | `anthropics/knowledge-work-plugins` 100%, `phuryn/pm-skills` 100%, `deanpeters/Product-Manager-Skills` 67% |
| T12 | 4 | 0% | none higher |
| T12 | 5 | 33% | `deanpeters/Product-Manager-Skills` 100%, `alirezarezvani/claude-skills` 67%, `anthropics/knowledge-work-plugins` 67% |
| T12 | 6 | 33% | `alirezarezvani/claude-skills` 67%, `deanpeters/Product-Manager-Skills` 67%, `phuryn/pm-skills` 67% |
| T12 | 7 | 33% | `anthropics/knowledge-work-plugins` 100%, `alirezarezvani/claude-skills` 67%, `deanpeters/Product-Manager-Skills` 67% |
| T12 | 8 | 0% | `anthropics/knowledge-work-plugins` 33%, `phuryn/pm-skills` 33%, `refoundai/lenny-skills` 33% |
| T12 | 10 | 33% | `alirezarezvani/claude-skills` 100% |

## Table 6: criteria that do not separate

Met in 90% of the runs of every arm, or by no arm at all: they move no score apart and are the first to revise before the next edition.

| Task | Criterion | Kind | Claude alone | Arms |
| --- | --- | --- | --- | --- |
| T01 | 5 | never met | 0% | 7 |
| T02 | 2 | never met | 0% | 7 |
| T02 | 3 | never met | 0% | 7 |
| T02 | 9 | always met | 100% | 7 |
| T03 | 4 | never met | 0% | 7 |
| T03 | 5 | never met | 0% | 7 |
| T04 | 4 | never met | 0% | 7 |
| T05 | 4 | never met | 0% | 7 |
| T08 | 9 | never met | 0% | 6 |
| T09 | 3 | never met | 0% | 6 |
| T09 | 8 | never met | 0% | 6 |
| T10 | 3 | never met | 0% | 6 |
| T10 | 9 | never met | 0% | 6 |
| T12 | 4 | never met | 0% | 6 |

## Table 3: skills invoked

| Repo | Task | Runs with a skill | Skills and sub-agents called |
| --- | --- | --- | --- |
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

## Table 4: cost of the evaluation

Executor cost is Claude Code's API-equivalent estimate (runs are covered by a subscription). The judge also ran on the Claude subscription: its cost is the same kind of estimate, not money billed. Reruns are executor attempts that gave no result (infrastructure errors, stale runs).

| Task | Runs | Fresh tokens | Executor USD (API-equiv.) | Reruns | Reruns USD | Judge calls | Judge tokens | Judge USD (API-equiv.) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 24 | 680,126 | $5.26 | 3 | $0.00 | 21 | 246,917 | $2.40 |
| T02 | 24 | 453,265 | $3.02 | 0 | $0.00 | 21 | 186,058 | $1.88 |
| T03 | 24 | 414,915 | $2.70 | 0 | $0.00 | 21 | 152,010 | $1.45 |
| T04 | 24 | 566,656 | $4.34 | 0 | $0.00 | 21 | 183,898 | $1.89 |
| T05 | 21 | 474,976 | $3.71 | 0 | $0.00 | 21 | 197,284 | $1.93 |
| T06 | 21 | 485,220 | $3.82 | 0 | $0.00 | 21 | 180,329 | $1.94 |
| T07 | 21 | 491,811 | $3.79 | 0 | $0.00 | 21 | 211,076 | $2.20 |
| T08 | 21 | 604,926 | $4.99 | 0 | $0.00 | 18 | 154,251 | $1.66 |
| T09 | 21 | 234,179 | $1.28 | 0 | $0.00 | 18 | 113,019 | $1.26 |
| T10 | 21 | 472,038 | $3.68 | 0 | $0.00 | 18 | 169,657 | $1.70 |
| T11 | 21 | 367,942 | $2.54 | 0 | $0.00 | 18 | 167,278 | $1.67 |
| T12 | 21 | 445,767 | $3.39 | 0 | $0.00 | 18 | 211,408 | $2.09 |
| TOTAL | 264 | 5,691,821 | $42.51 | 3 | $0.00 | 237 | 2,173,185 | $22.05 |

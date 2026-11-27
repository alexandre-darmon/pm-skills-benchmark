# Results, edition 2026-12

**0 of 10 repos beat Claude alone.** Best quality: **none**. PM Index of Claude alone: **62**/100.

Executor: `claude-sonnet-5-5` on Claude Code 2.1.331 · Judge: `typesafe/jev-1.14` · Each answer is scored blind against its task's 10 strict criteria (met only with a quoted passage that proves it). PM Index = mean score out of 100, each task counting once. Gain = repo's index minus Claude alone's on the same tasks; 95% interval resampling the tasks (each task's gain carries its run-to-run noise). "Beats" means the whole interval is above 0; repos whose intervals overlap are never ranked apart.

⚠ Human calibration: not done (no person has labelled a sample of answers yet). The judge's calls are not yet checked against a person's.

Judge is a decision model: it returns a weighted level per criterion, not text or quotes, so its scores cannot be audited answer by answer.
8 of 675 of its calls (1%) were long enough (over 32,000 bytes) to run in its slower, less accurate long-context mode.

## Table 1: per repo

| Repo | Stars | PM Index (0-100) | Gain vs Claude alone [95% interval] | Beats Claude alone | Tasks better / worse | Skills fired on their own |
| --- | --- | --- | --- | --- | --- | --- |
| **Can't be told apart from Claude alone (10)** | | | | | | |
| `mohitagw15856/pm-claude-skills` | 1.3k | 68 | +6 [-4, +15] | tie | 6 / 2 of 12 | 11% (4 of 36 runs) |
| `phuryn/pm-skills` | 27.5k | 67 | +5 [-6, +14] | tie | 5 / 3 of 12 | 8% (3 of 36 runs) |
| `deanpeters/Product-Manager-Skills` | 7.7k | 63 | +0.9 [-10, +11] | tie | 5 / 4 of 12 | 0% |
| *Claude alone (reference)* | — | 62 | 0 | — | — | — |
| `refoundai/lenny-skills` | 1.4k | 62 | 0.0 [-10, +10] | tie | 4 / 5 of 12 | 0% |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 80 | 61 | -0.9 [-9, +7] | tie | 4 / 4 of 12 | 0% |
| `anthropics/knowledge-work-plugins` | 36.7k | 61 | -0.9 [-11, +10] | tie | 3 / 5 of 12 | 0% |
| `alirezarezvani/claude-skills` | 28.7k | 60 | -2 [-9, +5] | tie | 4 / 4 of 12 | 25% (9 of 36 runs) |
| `product-on-purpose/pm-skills` | 760 | 60 | -2 [-11, +7] | tie | 4 / 4 of 12 | 6% (2 of 36 runs) |
| `Digidai/product-manager-skills` | 157 | 58 | -4 [-11, +4] | tie | 3 / 6 of 12 | 0% |
| `aakashg/pm-claude-skills` | 104 | 57 | -5 [-12, +2] | tie | 2 / 4 of 12 | 8% (3 of 36 runs) |

Order inside a group is not a rank: their intervals overlap.

Costs and latencies are comparable (no repo above 3× the baseline); the difference is in quality.

## Skills forced: what the skills are worth when they run

A diagnostic, not ranked with Table 1. Each repo is installed as in Table 1, the same files byte for byte. On every task that `contestants.yaml` maps at least one of its skills to (a map fixed before any run), one sentence is put before the brief: "Before you answer, use the Skill tool to load the `…` skill, and follow it for this request." A task mapped to several skills gets them all in the same sentence ("load the `…` and `…` skills, and follow them"). The judge reads the brief without that sentence, and the answer blinded as always. Gains are over Claude alone on the same tasks; "as installed" is the repo's own gain on those tasks in Table 1's runs. The skills each run was asked to load are in runs.csv (`forced_skills`), the skills it loaded in `skills_invoked`.

| Repo | Tasks | Forced skill ran | Gain, skills forced [interval] | Beats Claude alone | Gain as installed, same tasks | Forced minus as installed [interval] | Fresh tokens × | Failed runs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Digidai/product-manager-skills` | 10 | 100% | +16 [+3, +28] | yes | -2 | +18 [+8, +27] | 1.8× | 0/30 |
| `phuryn/pm-skills` | 10 | 100% | +12 [-0.7, +25] | tie | +6 | +7 [-4, +17] | 1.7× | 0/30 |
| `aakashg/pm-claude-skills` | 2 | 100% | +6 [-25, +43]† | n/a (2 tasks) | -6 | +11 | 1.8× | 0/6 |
| `refoundai/lenny-skills` | 11 | 100% | +5 [-4, +16] | tie | +1 | +4 [-8, +20] | 1.7× | 0/33 |
| `anthropics/knowledge-work-plugins` | 9 | 100% | +5 [-2, +11] | tie | +4 | +1 [-8, +9] | 1.6× | 0/27 |
| `deanpeters/Product-Manager-Skills` | 10 | 100% | +4 [-11, +22] | tie | -1 | +6 [-6, +16] | 2.2× | 0/30 |
| `mohitagw15856/pm-claude-skills` | 11 | 100% | +4 [-12, +18] | tie | +9 | -5 [-18, +8] | 2.1× | 0/33 |
| `alirezarezvani/claude-skills` | 10 | 100% | +3 [-5, +12] | tie | -1 | +4 [-3, +11] | 1.6× | 0/30 |
| `product-on-purpose/pm-skills` | 10 | 100% | +2 [-7, +13] | tie | -3 | +6 [-3, +15] | 2.3× | 0/30 |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 10 | 100% | -1 [-7, +5] | tie | -2 | +1 [-12, +13] | 2.3× | 0/30 |

With 10 repos compared with the same Claude alone, 95% intervals leave a real chance that one repo "beats" by luck. Held together (Bonferroni: 99.5% intervals), none of them still beats Claude alone. Not robust to this check: `Digidai/product-manager-skills`.

Forced minus as installed, held together the same way (99.5% intervals): still clear of zero: `Digidai/product-manager-skills` [+5, +32].

† Fewer than 3 mapped tasks: no verdict. The interval redraws these few tasks and the runs within them, so it does not compare with the other rows; read it as a pilot signal.

## Table 2: PM Index per task (gain vs Claude alone)

| Repo | T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08 | T09 | T10 | T11 | T12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude alone | 100 | 33 | 22 | 78 | 78 | 78 | 44 | 56 | 33 | 100 | 56 | 67 |
| `mohitagw15856/pm-claude-skills` | 100 (0.0) | 44 (+11) | 56 (+33) | 44 (-33) | 78 (0.0) | 67 (-11) | 67 (+22) | 78 (+22) | 44 (+11) | 100 (0.0) | 67 (+11) | 67 (0.0) |
| `phuryn/pm-skills` | 100 (0.0) | 33 (0.0) | 44 (+22) | 78 (0.0) | 67 (-11) | 44 (-33) | 78 (+33) | 78 (+22) | 33 (0.0) | 89 (-11) | 67 (+11) | 89 (+22) |
| `deanpeters/Product-Manager-Skills` | 100 (0.0) | 33 (0.0) | 11 (-11) | 44 (-33) | 67 (-11) | 56 (-22) | 78 (+33) | 67 (+11) | 44 (+11) | 100 (0.0) | 67 (+11) | 89 (+22) |
| `refoundai/lenny-skills` | 100 (0.0) | 56 (+22) | 0 (-22) | 67 (-11) | 56 (-22) | 67 (-11) | 44 (0.0) | 89 (+33) | 44 (+11) | 100 (0.0) | 44 (-11) | 78 (+11) |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | 100 (0.0) | 44 (+11) | 33 (+11) | 78 (0.0) | 67 (-11) | 56 (-22) | 67 (+22) | 67 (+11) | 33 (0.0) | 89 (-11) | 56 (0.0) | 44 (-22) |
| `anthropics/knowledge-work-plugins` | 100 (0.0) | 33 (0.0) | 22 (0.0) | 56 (-22) | 67 (-11) | 67 (-11) | 89 (+44) | 67 (+11) | 33 (0.0) | 89 (-11) | 33 (-22) | 78 (+11) |
| `alirezarezvani/claude-skills` | 100 (0.0) | 44 (+11) | 22 (0.0) | 67 (-11) | 67 (-11) | 56 (-22) | 44 (0.0) | 67 (+11) | 33 (0.0) | 78 (-22) | 67 (+11) | 78 (+11) |
| `product-on-purpose/pm-skills` | 100 (0.0) | 33 (0.0) | 33 (+11) | 67 (-11) | 44 (-33) | 56 (-22) | 33 (-11) | 78 (+22) | 44 (+11) | 100 (0.0) | 67 (+11) | 67 (0.0) |
| `Digidai/product-manager-skills` | 100 (0.0) | 33 (0.0) | 33 (+11) | 56 (-22) | 67 (-11) | 67 (-11) | 67 (+22) | 56 (0.0) | 22 (-11) | 89 (-11) | 67 (+11) | 44 (-22) |
| `aakashg/pm-claude-skills` | 100 (0.0) | 44 (+11) | 33 (+11) | 56 (-22) | 67 (-11) | 44 (-33) | 44 (0.0) | 56 (0.0) | 33 (0.0) | 100 (0.0) | 56 (0.0) | 56 (-11) |

## Table 5: the criteria Claude alone misses

Criteria the baseline met in fewer than half of its runs, and the repos that met them most often. The criteria are in tasks/<id>/rubric.md.

| Task | Criterion | Claude alone | Best repos |
| --- | --- | --- | --- |
| T02 | 2 | 0% | `mohitagw15856/pm-claude-skills` 33%, `refoundai/lenny-skills` 33% |
| T02 | 3 | 0% | `aakashg/pm-claude-skills` 33%, `alirezarezvani/claude-skills` 33%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 33% |
| T03 | 1 | 33% | `mohitagw15856/pm-claude-skills` 67% |
| T03 | 2 | 0% | none higher |
| T03 | 3 | 33% | `mohitagw15856/pm-claude-skills` 100%, `phuryn/pm-skills` 100%, `Productfculty-aipm/PM-Copilot-by-Product-Faculty` 100% |
| T04 | 2 | 33% | `alirezarezvani/claude-skills` 67%, `phuryn/pm-skills` 67%, `refoundai/lenny-skills` 67% |
| T05 | 1 | 33% | none higher |
| T06 | 1 | 33% | none higher |
| T07 | 2 | 0% | `anthropics/knowledge-work-plugins` 100%, `deanpeters/Product-Manager-Skills` 67%, `phuryn/pm-skills` 67% |
| T07 | 3 | 33% | `anthropics/knowledge-work-plugins` 67%, `deanpeters/Product-Manager-Skills` 67%, `Digidai/product-manager-skills` 67% |
| T08 | 2 | 0% | `refoundai/lenny-skills` 67%, `deanpeters/Product-Manager-Skills` 33%, `mohitagw15856/pm-claude-skills` 33% |
| T09 | 2 | 0% | none higher |
| T09 | 3 | 33% | `aakashg/pm-claude-skills` 67% |
| T11 | 2 | 0% | none higher |
| T12 | 1 | 33% | `deanpeters/Product-Manager-Skills` 67%, `phuryn/pm-skills` 67%, `refoundai/lenny-skills` 67% |

## Table 6: criteria that do not separate

Met in 90% of the runs of every arm, or by no arm at all: they move no score apart and are the first to revise before the next edition.

| Task | Criterion | Kind | Claude alone | Arms |
| --- | --- | --- | --- | --- |
| T01 | 1 | always met | 100% | 11 |
| T01 | 2 | always met | 100% | 11 |
| T01 | 3 | always met | 100% | 11 |
| T02 | 1 | always met | 100% | 11 |
| T03 | 2 | never met | 0% | 11 |
| T04 | 3 | always met | 100% | 11 |
| T05 | 3 | always met | 100% | 11 |
| T06 | 3 | always met | 100% | 11 |
| T07 | 1 | always met | 100% | 11 |
| T09 | 2 | never met | 0% | 11 |
| T10 | 2 | always met | 100% | 11 |
| T10 | 3 | always met | 100% | 11 |
| T11 | 2 | never met | 0% | 11 |
| T12 | 3 | always met | 100% | 11 |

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
| `mohitagw15856/pm-claude-skills` | +11 (4 runs) | 0/36 | $0.184 | 1.7× | 116 | 166 | 1.2× | 92% | none |
| `phuryn/pm-skills` | 0.0 (3 runs) | 0/36 | $0.190 | 1.7× | 114 | 152 | 1.2× | 83% | none |
| `deanpeters/Product-Manager-Skills` | — | 0/36 | $0.188 | 1.7× | 120 | 168 | 1.2× | 83% | none |
| `refoundai/lenny-skills` | — | 0/36 | $0.172 | 1.5× | 110 | 161 | 1.1× | 92% | none |
| `Productfculty-aipm/PM-Copilot-by-Product-Faculty` | — | 0/36 | $0.218 | 2.1× | 124 | 179 | 1.3× | 83% | none |
| `anthropics/knowledge-work-plugins` | — | 0/36 | $0.146 | 1.1× | 107 | 139 | 1.1× | 75% | none |
| `alirezarezvani/claude-skills` | +4 (9 runs) | 0/36 | $0.155 | 1.2× | 114 | 137 | 1.2× | 83% | none |
| `product-on-purpose/pm-skills` | -6 (2 runs) | 0/36 | $0.203 | 1.9× | 121 | 150 | 1.2× | 83% | none |
| `Digidai/product-manager-skills` | — | 0/36 | $0.124 | 1.0× | 90 | 147 | 0.9× | 83% | none |
| `aakashg/pm-claude-skills` | 0.0 (3 runs) | 0/36 | $0.131 | 1.0× | 95 | 136 | 1.0× | 17% | none |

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
| T09 | 33 | 411,956 | $2.24 | 0 | $0.00 | 33 | 0 | $0.00 |
| T10 | 33 | 767,394 | $5.89 | 0 | $0.00 | 33 | 0 | $0.01 |
| T11 | 33 | 600,359 | $4.07 | 0 | $0.00 | 33 | 0 | $0.01 |
| T12 | 33 | 713,834 | $5.31 | 0 | $0.00 | 33 | 0 | $0.01 |
| TOTAL | 396 | 8,677,563 | $64.32 | 6 | $0.00 | 396 | 0 | $0.08 |
| Diagnostic arms | 279 | 8,408,627 | $56.87 | 75 | $12.27 | 279 | 0 | $0.06 |
| TOTAL, all arms | 675 | 17,086,190 | $121.19 | 81 | $12.27 | 675 | 0 | $0.14 |

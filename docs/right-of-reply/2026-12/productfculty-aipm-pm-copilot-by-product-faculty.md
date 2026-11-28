# Productfculty-aipm/PM-Copilot-by-Product-Faculty: fact sheet for the right of reply (edition 2026-12)

Commit tested: [`8a4cb73`](https://github.com/Productfculty-aipm/PM-Copilot-by-Product-Faculty/tree/8a4cb73aa6ceab1128c59b6267e68bb7104c4426). Shared with the maintainer in an issue on their repo before the 5 December 2026 post; their reply, if any, is linked from the README, section 11. Figures from `results/2026-12/`.

**Setup.** 12 realistic PM tasks × 3 runs, Claude Sonnet 5.5 in Claude Code 2.1.331 (`claude plugin eval`), with and without your repo, graded blind against 10 strict criteria per task by Claude Opus 5.5 (the same family as the executor; most criteria count only with a quoted passage). TypeSafe's Jev re-graded every answer (supporting evidence only: no quotes, lower agreement); Google's Gemini re-graded Claude alone and the top repo, plus a blind sample of the main judge's calls. A gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together): a tie means no effect of that size was found, not that there is none. The post names every repo and links the README; it will say that 1 of the 10 likely made Claude better and the other nine can't be told apart from Claude alone.

**Your results** (PM Index points; [95% interval]; an interval that contains 0 is a tie)
- As installed: PM Index 40 vs 37 for Claude alone, a gain of +3 [-2, +8], tie. Jev: +2 [-2, +7], tie.
- Your skills fired on their own in 0 of 36 runs (across the 10 repos: 21 of 360 runs).
- Told to use your mapped skills (10 tasks): +3 [-5, +12], tie, against +2 as installed on those same tasks: a change of +1 [-8, +11].
- Separate PM-quality score (3 extra criteria: decision up front, measurable success, owner and date): +0.9 [-9, +10] as installed, a tie, like every repo.

**Setup choices to check**
1. *Install.* I couldn't get your README's commands to work as written (`claude plugin install .` finds no marketplace.json, and `yourorg/pm-aios` doesn't resolve), so I loaded the repo root at `8a4cb73` (plugin `pm-copilot`, 65 skills) directly as a local plugin.

   For every repo, the agent had Read, Glob, Grep, Skill and Task only (no Bash, Write, web search or MCP tools), in an empty working folder, one message per task; slash commands were installed but never typed, and hooks and agents were installed as shipped. 63 of your 65 skills read `memory/user-profile.md` (and some `context/templates/...`) by relative path, so they found nothing, and your CLAUDE.md (session protocol) was not loaded: Claude Code does not read a plugin's CLAUDE.md. Your 17 slash commands (`/write-prd`, `/discover`, `/roadmap`...), which your Quick Start is built on, were never typed, and no MCP tool was allowed, so your 5 connectors in `.mcp.json` were not used. Would runs that start in a copy of your repo, so the relative paths and CLAUDE.md resolve, be the fair setup?
2. *Task mapping.* Before any run, I mapped 19 of your skills to 10 of the 12 tasks: `ab-test-design`, `assumption-mapping`, `audience-tailoring`, `cohort-analysis`, `competitive-positioning`, `competitor-battlecards` and 13 more (full list in contestants.yaml). The map only drives the skills-forced test, not your PM Index. Anything you'd map differently? A map you suggest would be run and reported next to the original, labelled as yours.


**Links.** [Results and method](https://github.com/alexandre-darmon/pm-skills-benchmark#readme) · [per-task results](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/results/2026-12/summary.md) · [every verdict with its quotes](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/results/2026-12/judges) · [your answers](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/outputs/2026-12/productfculty-aipm-pm-copilot-by-product-faculty) · [your entry in contestants.yaml](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/contestants.yaml) · [limits](https://github.com/alexandre-darmon/pm-skills-benchmark#9-what-this-does-not-measure) · [deviations](https://github.com/alexandre-darmon/pm-skills-benchmark#11-editions-and-right-of-reply). Every task is also a valid `claude plugin eval` case, so you can rerun one yourself.

**Deviations from my protocol**, all in README section 11: no one-week maintainer review before the repo went public, no held-out briefs, rubrics frozen after part of this edition's answers existed, human calibration dropped, and the forced test, the PM-quality score and the other judges added after the main results.

**Disclosure.** I maintain a PM skills repo, `ai-pm-skills`, which isn't tested here, and the harness is derived from its evaluation scripts. I wrote the tasks, the criteria and the skill map and chose each install; no outside PM reviewed them.

**Your files.** The run logs in `runs/` include the skill files Claude loaded, verbatim, under your licence (Apache-2.0), credited in THIRD_PARTY_NOTICES.md; ask and I'll remove them from the current tree.

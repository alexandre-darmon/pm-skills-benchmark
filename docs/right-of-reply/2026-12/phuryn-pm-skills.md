# phuryn/pm-skills: fact sheet for the right of reply (edition 2026-12)

Commit tested: [`9af7bfd`](https://github.com/phuryn/pm-skills/tree/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef). Shared with the maintainer in an issue on their repo before the 5 December 2026 post; their reply, if any, is linked from the README, section 11. Figures from `results/2026-12/`.

**Setup.** 12 realistic PM tasks × 3 runs, Claude Sonnet 5.5 in Claude Code 2.1.331 (`claude plugin eval`), with and without your repo, graded blind against 10 strict criteria per task by Claude Opus 5.5 (the same family as the executor; most criteria count only with a quoted passage). TypeSafe's Jev re-graded every answer (supporting evidence only: no quotes, lower agreement); Google's Gemini re-graded Claude alone and the top repo, plus a blind sample of the main judge's calls. A gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together): a tie means no effect of that size was found, not that there is none. The post names every repo and links the README; it will say that 1 of the 10 likely made Claude better and the other nine can't be told apart from Claude alone.

**Your results** (PM Index points; [95% interval]; an interval that contains 0 is a tie)
- As installed: PM Index 39 vs 37 for Claude alone, a gain of +2 [-6, +9], tie. Jev: -0.3 [-7, +7], tie.
- Your skills fired on their own in 3 of 36 runs, all `create-prd` on the PRD task (T01); those 3 runs scored 27 points below Claude alone on that task (8 of the 10 repos scored below Claude alone on T01). Too few runs to conclude.
- Told to use your mapped skills (10 tasks): -0.7 [-6, +4], tie, against +3 as installed on those same tasks: a change of -3 [-10, +3].
- Separate PM-quality score (3 extra criteria: decision up front, measurable success, owner and date): +6 [-7, +18] as installed, the second highest of the ten, but a tie like every repo.

**Setup choices to check**
1. *Install.* I installed the 8 plugins your README's Claude Code CLI block lists (`pm-ai-shipping` is not in it), copied unchanged from `9af7bfd` and loaded through `claude plugin eval`, the equivalent of:

```
claude plugin marketplace add phuryn/pm-skills
claude plugin install pm-toolkit@pm-skills
claude plugin install pm-product-strategy@pm-skills
claude plugin install pm-product-discovery@pm-skills
claude plugin install pm-market-research@pm-skills
claude plugin install pm-data-analytics@pm-skills
claude plugin install pm-marketing-growth@pm-skills
claude plugin install pm-go-to-market@pm-skills
claude plugin install pm-execution@pm-skills
```

   For every repo, the agent had Read, Glob, Grep, Skill and Task only (no Bash, Write, web search or MCP tools), in an empty working folder, one message per task; slash commands were installed but never typed, and hooks and agents were installed as shipped. So the web-search steps (required in `competitor-analysis` and `competitive-battlecard`, optional in `create-prd`, `brainstorm-ideas-new`, `outcome-roadmap` and `pre-mortem`) could not run, nor the "save as markdown" step that 14 of the 19 mapped skills end with: the agent answered in its reply instead. Is that a fair way to run your repo?
2. *Task mapping.* Before any run, I mapped 19 of your skills to 10 of the 12 tasks: `analyze-feature-requests`, `brainstorm-experiments-existing`, `brainstorm-experiments-new`, `brainstorm-ideas-new`, `competitive-battlecard`, `competitor-analysis` and 13 more (full list in contestants.yaml). The map only drives the skills-forced test, not your PM Index. Anything you'd map differently? A map you suggest would be run and reported next to the original, labelled as yours.


**Links.** [Results and method](https://github.com/alexandre-darmon/pm-skills-benchmark#readme) · [per-task results](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/results/2026-12/summary.md) · [every verdict with its quotes](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/results/2026-12/judges) · [your answers](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/outputs/2026-12/phuryn-pm-skills) · [your entry in contestants.yaml](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/contestants.yaml) · [limits](https://github.com/alexandre-darmon/pm-skills-benchmark#9-what-this-does-not-measure) · [deviations](https://github.com/alexandre-darmon/pm-skills-benchmark#11-editions-and-right-of-reply). Every task is also a valid `claude plugin eval` case, so you can rerun one yourself.

**Deviations from my protocol**, all in README section 11: no one-week maintainer review before the repo went public, no held-out briefs, rubrics frozen after part of this edition's answers existed, human calibration dropped, and the forced test, the PM-quality score and the other judges added after the main results.

**Disclosure.** I maintain a PM skills repo, `ai-pm-skills`, which isn't tested here, and the harness is derived from its evaluation scripts. I wrote the tasks, the criteria and the skill map and chose each install; no outside PM reviewed them.

**Your files.** The run logs in `runs/` include the skill files Claude loaded, verbatim, under your licence (MIT), credited in THIRD_PARTY_NOTICES.md; ask and I'll remove them from the current tree.

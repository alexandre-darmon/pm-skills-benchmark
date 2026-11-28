# alirezarezvani/claude-skills: fact sheet for the right of reply (edition 2026-12)

Commit tested: [`ea7b5ab`](https://github.com/alirezarezvani/claude-skills/tree/ea7b5ab8da93bbba8880152d9ccb8c9979f12252). Shared with the maintainer in an issue on their repo before the 5 December 2026 post; their reply, if any, is linked from the README, section 11. Figures from `results/2026-12/`.

**Setup.** 12 realistic PM tasks × 3 runs, Claude Sonnet 5.5 in Claude Code 2.1.331 (`claude plugin eval`), with and without your repo, graded blind against 10 strict criteria per task by Claude Opus 5.5 (the same family as the executor; most criteria count only with a quoted passage). TypeSafe's Jev re-graded every answer (supporting evidence only: no quotes, lower agreement); Google's Gemini re-graded Claude alone and the top repo, plus a blind sample of the main judge's calls. A gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together): a tie means no effect of that size was found, not that there is none. The post names every repo and links the README; it will say that 1 of the 10 likely made Claude better and the other nine can't be told apart from Claude alone.

**Your results** (PM Index points; [95% interval]; an interval that contains 0 is a tie)
- As installed: PM Index 38 vs 37 for Claude alone, a gain of +0.8 [-5, +7], tie. Jev: +2 [-2, +7], tie.
- Your skills fired on their own in 9 of 36 runs; those 9 runs scored -1 vs Claude alone, too few to conclude (across the 10 repos: 21 of 360 runs).
- Told to use your mapped skills (10 tasks): +5 [-4, +14], tie, against +1 as installed on those same tasks: a change of +4 [-3, +11].
- Separate PM-quality score (3 extra criteria: decision up front, measurable success, owner and date): +3 [-7, +12] as installed, a tie, like every repo.

**Setup choices to check**
1. *Install.* Your README suggests `product-skills` for PMs; I also installed the three other plugins your marketplace lists under the product category. I loaded those 4 plugin folders at `ea7b5ab` unchanged, the equivalent of:

```
/plugin marketplace add alirezarezvani/claude-skills
/plugin install product-skills@claude-code-skills
/plugin install agile-product-owner@claude-code-skills
/plugin install research-summarizer@claude-code-skills
/plugin install code-to-prd@claude-code-skills
```

   For every repo, the agent had Read, Glob, Grep, Skill and Task only (no Bash, Write, web search or MCP tools), in an empty working folder, one message per task; slash commands were installed but never typed, and hooks and agents were installed as shipped. 9 of the 10 mapped skills call a Python script (e.g. `rice_prioritizer.py`), which could not run without Bash; the agent never tried. Your UserPromptSubmit hook was installed, but the logs don't show whether it fired. Is that a fair way to run your repo?
2. *Task mapping.* Before any run, I mapped 10 of your skills to 10 of the 12 tasks: `agile-product-owner`, `competitive-teardown`, `experiment-designer`, `product-analytics`, `product-discovery`, `product-manager-toolkit` and 4 more (full list in contestants.yaml). The map only drives the skills-forced test, not your PM Index. Anything you'd map differently? A map you suggest would be run and reported next to the original, labelled as yours.


**Links.** [Results and method](https://github.com/alexandre-darmon/pm-skills-benchmark#readme) · [per-task results](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/results/2026-12/summary.md) · [every verdict with its quotes](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/results/2026-12/judges) · [your answers](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/outputs/2026-12/alirezarezvani-claude-skills) · [your entry in contestants.yaml](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/contestants.yaml) · [limits](https://github.com/alexandre-darmon/pm-skills-benchmark#9-what-this-does-not-measure) · [deviations](https://github.com/alexandre-darmon/pm-skills-benchmark#11-editions-and-right-of-reply). Every task is also a valid `claude plugin eval` case, so you can rerun one yourself.

**Deviations from my protocol**, all in README section 11: no one-week maintainer review before the repo went public, no held-out briefs, rubrics frozen after part of this edition's answers existed, human calibration dropped, and the forced test, the PM-quality score and the other judges added after the main results.

**Disclosure.** I maintain a PM skills repo, `ai-pm-skills`, which isn't tested here, and the harness is derived from its evaluation scripts. I wrote the tasks, the criteria and the skill map and chose each install; no outside PM reviewed them.

**Your files.** The run logs in `runs/` include the skill files Claude loaded, verbatim, under your licence (MIT), credited in THIRD_PARTY_NOTICES.md; ask and I'll remove them from the current tree.

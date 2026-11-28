# mohitagw15856/pm-claude-skills: fact sheet for the right of reply (edition 2026-12)

Commit tested: [`04a88f1`](https://github.com/mohitagw15856/pm-claude-skills/tree/04a88f1dd531f5afb152eddc67e0370eede6f288). Shared with the maintainer in an issue on their repo before the 5 December 2026 post; their reply, if any, is linked from the README, section 11. Figures from `results/2026-12/`.

**Setup.** 12 realistic PM tasks × 3 runs, Claude Sonnet 5.5 in Claude Code 2.1.331 (`claude plugin eval`), with and without your repo, graded blind against 10 strict criteria per task by Claude Opus 5.5 (the same family as the executor; most criteria count only with a quoted passage). TypeSafe's Jev re-graded every answer (supporting evidence only: no quotes, lower agreement); Google's Gemini re-graded Claude alone and the top repo, plus a blind sample of the main judge's calls. A gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together): a tie means no effect of that size was found, not that there is none. The post names every repo and links the README; it will say that 1 of the 10 likely made Claude better and the other nine can't be told apart from Claude alone.

**Your results** (PM Index points; [95% interval]; an interval that contains 0 is a tie)
- As installed: PM Index 46 vs 37 for Claude alone, a gain of +9 [+4, +15], better than Claude alone. It also holds with the 10 repos held together (Bonferroni, [+2, +18]). Jev: +5 [-1, +11], tie.
- Your skills fired on their own in 4 of 36 runs (across the 10 repos: 21 of 360 runs).
- Google's Gemini finds the same gain (+9 [+2, +17]), but not under the stricter test across the 10 repos, and Jev's +5 is a tie: so the post says *likely* better, not certain.
- Most of the gain came from the 32 runs where none of your skills fired; the 4 runs where one did (`prd-template`, `competitive-analysis`) gained +14, too few to conclude. The README says this data can't credit the skills themselves.
- Told to use your mapped skills (11 tasks): +5 [+0.7, +10], better than Claude alone, but not with the 10 repos held together, against +10 as installed on those same tasks: a change of -5 [-12, +2].
- Separate PM-quality score (3 extra criteria: decision up front, measurable success, owner and date): +6 [-1, +14] as installed, a tie, like every repo.

**Setup choices to check**
1. *Install.* Your README points Claude Code users to `/plugin` and the directory. I loaded 7 of your bundles (59 skills), the first rows of your README's "What you can do" table tagged `product-management`, from their plugin folders at `04a88f1`. That is equivalent to installing them from your marketplace (a command your docs give, not your README):

```
/plugin marketplace add mohitagw15856/pm-claude-skills
/plugin install pm-essentials@pm-claude-skills
/plugin install pm-discovery@pm-claude-skills
/plugin install pm-planning@pm-claude-skills
/plugin install pm-delivery@pm-claude-skills
/plugin install pm-data@pm-claude-skills
/plugin install pm-strategy@pm-claude-skills
/plugin install pm-gtm@pm-claude-skills
```

   I chose that scope myself and you never reviewed it: `pm-analytics` and `pm-ai`, which fit T04 and T12 more directly, were left out. As yours is the one win, if a correction changes your result the post will use the corrected numbers or wait.

   For every repo, the agent had Read, Glob, Grep, Skill and Task only (no Bash, Write, web search or MCP tools), in an empty working folder, one message per task; slash commands were installed but never typed, and hooks and agents were installed as shipped. Two skills mapped to T03 (`feature-prioritisation`, `rice-prioritisation`) ship Python calculators that could not run without Bash; the traces show no attempt. Several mapped skills read a `brain/` folder when one exists; there was none. Your optional hooks in `hooks/` (such as `suggest-skill.sh`) are a manual settings.json install, not part of any bundle, so they were not used. Is that a fair way to run your repo?
2. *Task mapping.* Before any run, I mapped 19 of your skills to 11 of the 12 tasks: `ab-test-planner`, `assumption-mapper`, `competitive-analysis`, `competitor-teardown`, `discovery-interview-guide`, `executive-update` and 13 more (full list in contestants.yaml). The map only drives the skills-forced test, not your PM Index. Anything you'd map differently? A map you suggest would be run and reported next to the original, labelled as yours.


**Links.** [Results and method](https://github.com/alexandre-darmon/pm-skills-benchmark#readme) · [per-task results](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/results/2026-12/summary.md) · [every verdict with its quotes](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/results/2026-12/judges) · [your answers](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/outputs/2026-12/mohitagw15856-pm-claude-skills) · [your entry in contestants.yaml](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/contestants.yaml) · [limits](https://github.com/alexandre-darmon/pm-skills-benchmark#9-what-this-does-not-measure) · [deviations](https://github.com/alexandre-darmon/pm-skills-benchmark#11-editions-and-right-of-reply). Every task is also a valid `claude plugin eval` case, so you can rerun one yourself.

**Deviations from my protocol**, all in README section 11: no one-week maintainer review before the repo went public, no held-out briefs, rubrics frozen after part of this edition's answers existed, human calibration dropped, and the forced test, the PM-quality score and the other judges added after the main results.

**Disclosure.** I maintain a PM skills repo, `ai-pm-skills`, which isn't tested here, and the harness is derived from its evaluation scripts. I wrote the tasks, the criteria and the skill map and chose each install; no outside PM reviewed them.

**Your files.** The run logs in `runs/` include the skill files Claude loaded, verbatim, under your licence (MIT), credited in THIRD_PARTY_NOTICES.md; ask and I'll remove them from the current tree.

# refoundai/lenny-skills: fact sheet for the right of reply (edition 2026-12)

Commit tested: [`13598cc`](https://github.com/refoundai/lenny-skills/tree/13598cc54e09399bc1bc1398b0fca284110efb2f). Shared with the maintainer in an issue on their repo before the 5 December 2026 post; their reply, if any, is linked from the README, section 11. Figures from `results/2026-12/`.

**Setup.** 12 realistic PM tasks × 3 runs, Claude Sonnet 5.5 in Claude Code 2.1.331 (`claude plugin eval`), with and without your repo, graded blind against 10 strict criteria per task by Claude Opus 5.5 (the same family as the executor; most criteria count only with a quoted passage). TypeSafe's Jev re-graded every answer (supporting evidence only: no quotes, lower agreement); Google's Gemini re-graded Claude alone and the top repo, plus a blind sample of the main judge's calls. A gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together): a tie means no effect of that size was found, not that there is none. The post names every repo and links the README; it will say that 1 of the 10 likely made Claude better and the other nine can't be told apart from Claude alone.

**Your results** (PM Index points; [95% interval]; an interval that contains 0 is a tie)
- As installed: PM Index 36 vs 37 for Claude alone, a gain of -1 [-6, +4], tie. Jev: +1 [-4, +6], tie.
- Your skills fired on their own in 0 of 36 runs (across the 10 repos: 21 of 360 runs).
- Told to use your mapped skills (11 tasks): +3 [-2, +8], tie, against -2 as installed on those same tasks: a change of +5 [-0.9, +12].
  These forced runs are a second set: a first set was set aside because its generated manifest differed from the repo's own arm by one line and it was judged before the blinding was tightened. That first set had you beating Claude alone: +8 [+0.9, +15], a change of +11 [+7, +15] over as installed. Only the second set counts; both are in the README.
- Separate PM-quality score (3 extra criteria: decision up front, measurable success, owner and date): +2 [-6, +10] as installed, a tie, like every repo.

**Setup choices to check**
1. *Install.* Your README's example copies one folder (`cp -R lenny-skills/skills/writing-prds .claude/skills/`). I installed all 76 folders in `skills/` at `13598cc`, unchanged, but inside a generated plugin (a `plugin.json` only) rather than in `.claude/skills/`, so Claude saw them as `refoundai-lenny-skills:writing-prds` and so on. I haven't compared that with a plain copy.

   For every repo, the agent had Read, Glob, Grep, Skill and Task only (no Bash, Write, web search or MCP tools), in an empty working folder, one message per task; slash commands were installed but never typed, and hooks and agents were installed as shipped. Your skills point to their `references/` files; Claude had the Read tool but never opened them, so only the SKILL.md bodies of the skills it loaded (all in the forced runs) reached the model. Is that a fair way to run your repo?
2. *Task mapping.* Before any run, I mapped 15 of your skills to 11 of the 12 tasks: `ai-evals`, `ai-native-ux`, `ai-product-strategy`, `analyzing-user-feedback`, `competitive-strategy`, `continuous-discovery` and 9 more (full list in contestants.yaml). The map only drives the skills-forced test, not your PM Index. Anything you'd map differently? A map you suggest would be run and reported next to the original, labelled as yours.


**Links.** [Results and method](https://github.com/alexandre-darmon/pm-skills-benchmark#readme) · [per-task results](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/results/2026-12/summary.md) · [every verdict with its quotes](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/results/2026-12/judges) · [your answers](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/outputs/2026-12/refoundai-lenny-skills) · [your entry in contestants.yaml](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/contestants.yaml) · [limits](https://github.com/alexandre-darmon/pm-skills-benchmark#9-what-this-does-not-measure) · [deviations](https://github.com/alexandre-darmon/pm-skills-benchmark#11-editions-and-right-of-reply). Every task is also a valid `claude plugin eval` case, so you can rerun one yourself.

**Deviations from my protocol**, all in README section 11: no one-week maintainer review before the repo went public, no held-out briefs, rubrics frozen after part of this edition's answers existed, human calibration dropped, and the forced test, the PM-quality score and the other judges added after the main results.

**Disclosure.** I maintain a PM skills repo, `ai-pm-skills`, which isn't tested here, and the harness is derived from its evaluation scripts. I wrote the tasks, the criteria and the skill map and chose each install; no outside PM reviewed them.

**Your files.** The run logs in `runs/` include the skill files Claude loaded, verbatim, under your licence (MIT), credited in THIRD_PARTY_NOTICES.md; ask and I'll remove them from the current tree.

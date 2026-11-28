# deanpeters/Product-Manager-Skills: fact sheet for the right of reply (edition 2026-12)

Commit tested: [`476ae12`](https://github.com/deanpeters/Product-Manager-Skills/tree/476ae12917b8e77609eb956bcc2203a4e4ec857d). Shared with the maintainer in an issue on their repo before the 5 December 2026 post; their reply, if any, is linked from the README, section 11. Figures from `results/2026-12/`.

**Setup.** 12 realistic PM tasks × 3 runs, Claude Sonnet 5.5 in Claude Code 2.1.331 (`claude plugin eval`), with and without your repo, graded blind against 10 strict criteria per task by Claude Opus 5.5 (the same family as the executor; most criteria count only with a quoted passage). TypeSafe's Jev re-graded every answer (supporting evidence only: no quotes, lower agreement); Google's Gemini re-graded Claude alone and the top repo, plus a blind sample of the main judge's calls. A gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together): a tie means no effect of that size was found, not that there is none. The post names every repo and links the README; it will say that 1 of the 10 likely made Claude better and the other nine can't be told apart from Claude alone.

**Your results** (PM Index points; [95% interval]; an interval that contains 0 is a tie)
- As installed: PM Index 41 vs 37 for Claude alone, a gain of +4 [-0.2, +9], tie. Jev: +4 [-2, +10], tie.
  The interval only just includes 0, so by the benchmark's rule this is a tie.
- Your skills fired on their own in 0 of 36 runs (across the 10 repos: 21 of 360 runs).
- Told to use your mapped skills (10 tasks): +2 [-4, +9], tie, against +5 as installed on those same tasks: a change of -3 [-11, +5].
  Jev: forced +7 [+2, +12], better than Claude alone, but not with the 10 repos held together; against +6 as installed on those tasks, a change of +0.7 [-6, +8] (Jev is supporting evidence only).
- Separate PM-quality score (3 extra criteria: decision up front, measurable success, owner and date): 0 [-7, +8] as installed, a tie, like every repo. Told to use your mapped skills: +4 [-8, +16] over Claude alone, a rise of +7 [-6, +18] over as installed on those tasks (a tie; across the repos, forcing raised this score by 4 to 5 points on average).

**Setup choices to check**
1. *Install.* I followed your README and installed the all-in-one plugin (95 skills), not the lifecycle bundles, which hold the same skills. I loaded the root plugin at `476ae12` unchanged, the equivalent of:

```
/plugin marketplace add deanpeters/Product-Manager-Skills
/plugin install product-manager-skills@pm-skills
```

   For every repo, the agent had Read, Glob, Grep, Skill and Task only (no Bash, Write, web search or MCP tools), in an empty working folder, one message per task; slash commands were installed but never typed, and hooks and agents were installed as shipped. Runs were one message each, so your interactive skills (6 of the 18 mapped) got no answers to their questions; all of them still produced a full answer. Most mapped skills point to their own `template.md` and `examples/`: Read was allowed, but in the forced runs Claude loaded the skills and never opened those files. The two skills with helper scripts are not mapped to a task. Is that a fair way to run your repo?
2. *Task mapping.* Before any run, I mapped 18 of your skills to 10 of the 12 tasks: `assumption-mapping`, `competitive-analysis-process`, `competitive-research-snapshot`, `discovery-interview-prep`, `discovery-process`, `launch-metrics` and 12 more (full list in contestants.yaml). The map only drives the skills-forced test, not your PM Index. Anything you'd map differently? A map you suggest would be run and reported next to the original, labelled as yours.


**Links.** [Results and method](https://github.com/alexandre-darmon/pm-skills-benchmark#readme) · [per-task results](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/results/2026-12/summary.md) · [every verdict with its quotes](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/results/2026-12/judges) · [your answers](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/outputs/2026-12/deanpeters-product-manager-skills) · [your entry in contestants.yaml](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/contestants.yaml) · [limits](https://github.com/alexandre-darmon/pm-skills-benchmark#9-what-this-does-not-measure) · [deviations](https://github.com/alexandre-darmon/pm-skills-benchmark#11-editions-and-right-of-reply). Every task is also a valid `claude plugin eval` case, so you can rerun one yourself.

**Deviations from my protocol**, all in README section 11: no one-week maintainer review before the repo went public, no held-out briefs, rubrics frozen after part of this edition's answers existed, human calibration dropped, and the forced test, the PM-quality score and the other judges added after the main results.

**Disclosure.** I maintain a PM skills repo, `ai-pm-skills`, which isn't tested here, and the harness is derived from its evaluation scripts. I wrote the tasks, the criteria and the skill map and chose each install; no outside PM reviewed them.

**Your files.** The run logs in `runs/` include, verbatim, the skill files Claude loaded (only in the forced runs), shared under your licence (CC BY-NC-SA 4.0) and credited in THIRD_PARTY_NOTICES.md. As your licence is non-commercial, please tell me if you'd rather they weren't there, and I'll remove them from the current tree.

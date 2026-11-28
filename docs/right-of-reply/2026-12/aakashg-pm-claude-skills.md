# aakashg/pm-claude-skills: fact sheet for the right of reply (edition 2026-12)

Commit tested: [`64deebf`](https://github.com/aakashg/pm-claude-skills/tree/64deebf681e1438c489609f1fa7000dfb331eabe). Shared with the maintainer in an issue on their repo before the 5 December 2026 post; their reply, if any, is linked from the README, section 11. Figures from `results/2026-12/`.

**Setup.** 12 realistic PM tasks × 3 runs, Claude Sonnet 5.5 in Claude Code 2.1.331 (`claude plugin eval`), with and without your repo, graded blind against 10 strict criteria per task by Claude Opus 5.5 (the same family as the executor; most criteria count only with a quoted passage). TypeSafe's Jev re-graded every answer (supporting evidence only: no quotes, lower agreement); Google's Gemini re-graded Claude alone and the top repo, plus a blind sample of the main judge's calls. A gain must be about 8 to 9 points to be told apart from Claude alone (12 with the 10 repos held together): a tie means no effect of that size was found, not that there is none. The post names every repo and links the README; it will say that 1 of the 10 likely made Claude better and the other nine can't be told apart from Claude alone.

**Your results** (PM Index points; [95% interval]; an interval that contains 0 is a tie)
- As installed: PM Index 36 vs 37 for Claude alone, a gain of -0.6 [-6, +5], tie. Jev: 0 [-5, +5], tie.
- Your skills fired on their own in 3 of 36 runs; those 3 runs scored -10 vs Claude alone, too few to conclude (across the 10 repos: 21 of 360 runs).
- Told to use your mapped skills (2 tasks): +5, against -3 as installed on those tasks, a change of +8; 2 tasks are too few for a verdict.
  These forced runs are a second set: a first set was set aside because its generated manifest differed from the repo's own arm by one line and it was judged before the blinding was tightened. That first set gave -7, so read +5 on 2 tasks as a pilot signal (the README shows its range, [-8, +18], but no verdict).
- Separate PM-quality score (3 extra criteria: decision up front, measurable success, owner and date): 0 [-12, +12] as installed, a tie, like every repo.

**Setup choices to check**
1. *Install.* I installed what your README's one-liner installs, the whole repo (all 5 skills) at `64deebf`, but inside a generated plugin (a `plugin.json` only) rather than in `.claude/skills/`, so Claude saw them as `aakashg-pm-claude-skills:status-update-writer` and so on. I haven't compared that with a plain copy. Your one-liner:

```
git clone https://github.com/aakashg/pm-claude-skills.git /tmp/pm-claude-skills && \
  mkdir -p .claude/skills && \
  cp -r /tmp/pm-claude-skills/skills/* .claude/skills/
```

   For every repo, the agent had Read, Glob, Grep, Skill and Task only (no Bash, Write, web search or MCP tools), in an empty working folder, one message per task; slash commands were installed but never typed, and hooks and agents were installed as shipped. Each skill's Step 0 reads a project `CLAUDE.md`, and the runs had none (each brief carries its own context). Is that a fair way to run your repo?
2. *Task mapping.* Before any run, I mapped `idea-validator` to T05 (a discovery plan, a partial fit) and `status-update-writer` to T09 (a steering committee update); the 3 runs where a skill fired on its own were all `status-update-writer` on T09. The map only drives the skills-forced test, not your PM Index. Anything you'd map differently? A map you suggest would be run and reported next to the original, labelled as yours.


**Links.** [Results and method](https://github.com/alexandre-darmon/pm-skills-benchmark#readme) · [per-task results](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/results/2026-12/summary.md) · [every verdict with its quotes](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/results/2026-12/judges) · [your answers](https://github.com/alexandre-darmon/pm-skills-benchmark/tree/main/outputs/2026-12/aakashg-pm-claude-skills) · [your entry in contestants.yaml](https://github.com/alexandre-darmon/pm-skills-benchmark/blob/main/contestants.yaml) · [limits](https://github.com/alexandre-darmon/pm-skills-benchmark#9-what-this-does-not-measure) · [deviations](https://github.com/alexandre-darmon/pm-skills-benchmark#11-editions-and-right-of-reply). Every task is also a valid `claude plugin eval` case, so you can rerun one yourself.

**Deviations from my protocol**, all in README section 11: no one-week maintainer review before the repo went public, no held-out briefs, rubrics frozen after part of this edition's answers existed, human calibration dropped, and the forced test, the PM-quality score and the other judges added after the main results.

**Disclosure.** I maintain a PM skills repo, `ai-pm-skills`, which isn't tested here, and the harness is derived from its evaluation scripts. I wrote the tasks, the criteria and the skill map and chose each install; no outside PM reviewed them.

**Your files.** The run logs in `runs/` include the skill files Claude loaded, verbatim, under your licence (MIT), credited in THIRD_PARTY_NOTICES.md; ask and I'll remove them from the current tree.

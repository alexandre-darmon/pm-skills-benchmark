<p align="center"><img src="docs/assets/banner.svg" alt="PM Skills Benchmark: does a PM skills repo make Claude better than Claude alone?" width="100%"></p>

# pm-skills-benchmark

Does installing a popular product-management skills repo make Claude better at PM work than Claude with no skills at all? Each repo gets one number, the **PM Index** (0 to 100). It is the mean score of its answers on 12 realistic PM tasks, graded blind against strict criteria, and it sits next to Claude alone's index on the same tasks.

## 1. The result in one line

<!-- results:start -->
Edition 2026-12 is running: 11 setups × 12 tasks × 3 runs. When every answer is judged, the harness fills this section with the headline, Table 1 and the four figures.
<!-- results:end -->

## 2. The question we ask

A skill is a folder of instructions that an agent like Claude Code loads when a task matches its description. Popular PM skill repos collect tens of thousands of GitHub stars. Stars measure attention, not effect. Three things can go wrong with a skill repo, and stars hide all three:

1. **The skills do not trigger.** The agent never loads them for the task at hand.
2. **The skills trigger but do not help.** The answer is no better than Claude's own.
3. **The skills help but cost too much.** The extra context multiplies tokens and time for a small gain.

So this benchmark gives the same 12 PM tasks to Claude with each repo installed and to Claude with nothing installed. It then scores every answer blind against the same strict criteria and reports the gain, with how often the skills fire and what they cost.

## 3. How a repo is evaluated

<p align="center"><img src="docs/assets/methodology.svg" alt="How a repo is evaluated: eleven setups, twelve tasks with three runs each, blind strict grading, then the PM Index and the gain over Claude alone, with four checks on the method" width="100%"></p>

1. **Eleven setups.** Claude alone (the baseline) and Claude with each of the 10 repos installed. Every setup uses the same model and the same Claude Code version, pinned per edition. Each also gets a clean environment: none of the machine's settings, skills or secrets, and Claude Code's own bundled skills switched off. The only difference between two setups is the repo.
2. **Twelve tasks, three runs each.** Every setup answers the same 12 briefs, 3 times each, through Claude Code's official `claude plugin eval` runner: 11 × 12 × 3 = 396 answers. The agent can read files and call skills and sub-agents, and answers in its reply. No brief names a skill, a framework or a repo: the agent decides on its own whether a skill applies, as it would for a real user.
3. **Blind, strict grading.** Each answer is graded alone, with repo and skill names removed, against the task's 10 criteria (section 6). A criterion is met only if the judge quotes the passage that proves it, and the harness then checks that the quote really is in the answer. When in doubt, it is not met.
4. **PM Index and gain.** An answer's score is the number of criteria it meets, out of 10. A setup's **PM Index** is its mean score × 10, each task counting once. A repo's **gain** is its index minus Claude alone's, task by task, averaged over the tasks. Its 95% interval shows how much the gain could change with a different set of tasks: it comes from redrawing the 12 tasks at random, many times. A repo **beats Claude alone** only when the whole interval is above zero. Repos whose intervals overlap, directly or through a chain of overlapping repos, share a rank.

The four checks at the bottom of the diagram are in section 6.

## 4. What we tested

The 10 most-starred public repos whose purpose includes PM skills for AI agents. Each is installed as its own README says, limited to its PM content, at a pinned commit. Stars were counted on 2026-11-24. Install details, file by file, are in [`contestants.yaml`](contestants.yaml).

| Repo | Stars | Installed as | Content (PM scope) | Tasks with a matching skill | Commit |
| --- | --- | --- | --- | --- | --- |
| [`anthropics/knowledge-work-plugins`](https://github.com/anthropics/knowledge-work-plugins) | 36,700 | marketplace plugin | 8 skills | 9/12 | `5e504ae` |
| [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) | 28,700 | marketplace plugins | 17 skills, 1 agent, 1 hook | 10/12 | `ea7b5ab` |
| [`phuryn/pm-skills`](https://github.com/phuryn/pm-skills) | 27,500 | marketplace plugins | 69 skills | 10/12 | `9af7bfd` |
| [`deanpeters/Product-Manager-Skills`](https://github.com/deanpeters/Product-Manager-Skills) | 7,700 | marketplace plugin | 95 skills | 10/12 | `476ae12` |
| [`refoundai/lenny-skills`](https://github.com/refoundai/lenny-skills) | 1,400 | skill folders | 76 skills | 11/12 | `13598cc` |
| [`mohitagw15856/pm-claude-skills`](https://github.com/mohitagw15856/pm-claude-skills) | 1,300 | marketplace plugins | 59 skills | 11/12 | `04a88f1` |
| [`product-on-purpose/pm-skills`](https://github.com/product-on-purpose/pm-skills) | 760 | marketplace plugin | 68 skills, 6 agents, 2 hooks | 10/12 | `3456e5e` |
| [`Digidai/product-manager-skills`](https://github.com/Digidai/product-manager-skills) | 157 | skill folder | 1 skill | 10/12 | `ab7a406` |
| [`aakashg/pm-claude-skills`](https://github.com/aakashg/pm-claude-skills) | 104 | skill folders | 5 skills | 2/12 | `64deebf` |
| [`Productfculty-aipm/PM-Copilot-by-Product-Faculty`](https://github.com/Productfculty-aipm/PM-Copilot-by-Product-Faculty) | 80 | plugin | 65 skills, 8 agents | 10/12 | `8a4cb73` |

"Tasks with a matching skill" counts the tasks for which a skill's own description matches the work. It is read from the repo's files before any run and only describes the repo: the score never depends on it. Repos that ship bare skill folders are wrapped in a generated plugin that adds only a `plugin.json`. Agents (helpers Claude can hand part of the work to) and hooks (scripts that run on their own at set moments) run as shipped. MCP servers (connectors to outside tools and data) are never started, and slash commands (shortcuts a user types) are installed but never typed, so neither is tested.

**The baseline** is the same Claude Code with no repo installed. Three plugins built into Claude Code itself (`cc-plugin-agents-md`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`) cannot be switched off under `claude plugin eval`; a fourth, `cc-plugin-telemetry`, is allowed but has loaded in no run. The three are present identically in every setup, and any run that loads another plugin is refused.

## 5. The 12 tasks

One realistic brief per task, in [`tasks/`](tasks/). Each brief is a message from a colleague, with the numbers, constraints and contradictions of a real situation. Each rubric lists what a strong answer must catch.

<!-- tasks:start -->
| Task | What it tests | The brief | What a strong answer must catch |
| --- | --- | --- | --- |
| [**T01** PRD from a brief](tasks/T01-prd-from-brief/prompt.md) | Writing a PRD under constraints | The PM at Larkspur, software for independent vet clinics, asks for a PRD on automated appointment reminders to cut no-shows, for a leadership review. Deliverable: the full PRD: whether it is worth building, and the first version. | The no-show rate includes today's phone reminders; the CEO's target, the sales promise and the requested texts clash with the numbers, budget or legal timing; euthanasias hide as plain consultations. |
| [**T02** Synthesize trial interviews](tasks/T02-interview-synthesis/prompt.md) | Turning user interviews into decisions | The PM of Quoteline, a quoting app for Australian tradespeople, wants six trial interviews synthesized before choosing between a cheaper plan and a longer trial. Deliverable: an interview synthesis and next-quarter recommendation for Thursday's meeting. | Seeing that the one interview backing a longer trial points to setup, and the only yes to a cheaper plan answers a leading question; checking May's result against the right comparison; costing what a cheaper plan loses, new customers included. |
| [**T03** Q1 backlog prioritization](tasks/T03-backlog-prioritization/prompt.md) | Prioritizing a backlog against real capacity | The PM at Rebound, a used sports-gear marketplace, must cut a too-big backlog to fit Q1 2027, with leaders pushing their own asks. Deliverable: the full backlog, prioritized for Q1 2027, for the leadership meeting. | Real capacity is lower (a payments engineer leaves, estimates can run over); the growth head's figure is sales, not Rebound's commission; the tax-ID rule also catches sellers who qualify later. |
| [**T04** Metric drop diagnosis](tasks/T04-metric-drop-diagnosis/prompt.md) | Diagnosing a metric drop | The PM of Fareway, a transit ticketing app in Portugal, asks why in-app ticket purchases fell 17% in July, ahead of a board meeting. Deliverable: a diagnosis for Monday's board: likely cause, checks, what to do meanwhile. | Take out the summer dip, though last year's school holidays started earlier; see that app counts and finance's revenue disagree; keep Android users on the old version as a comparison group. |
| [**T05** Discovery plan for the board](tasks/T05-discovery-plan/prompt.md) | Planning discovery for a funding decision | A Sentrel PM asks for an eight-week discovery plan that leads to a board recommendation on a paid alarm-monitoring service for small landlords. Deliverable: a full discovery plan ending in a board recommendation. | The poll priced all alarms, not each property; most alarms sold need a hub that can't ship in time; evidence is due with the board papers, not week 8. |
| [**T06** Onboarding experiment design](tasks/T06-experiment-design/prompt.md) | Designing a sound product experiment | The onboarding PM of Ahorra, a Spanish budgeting app, asks how to test a new Android onboarding flow; the CEO wants a February board result. Deliverable: a complete experiment design for the new onboarding flow. | Seeing that the analyst's sample is far too small for paid conversion, and that a big enough one, on Android sign-ups only, can't finish by the board date; treating campaign sign-ups as different users; lifting the support cap only after a per-group ticket check. |
| [**T07** Competitive analysis and pricing](tasks/T07-competitive-analysis/prompt.md) | Competitive analysis on uneven evidence | Churn is rising at Comanda, a restaurant point-of-sale system; its pricing PM needs a competitive analysis for an offsite asking: should we go free? Deliverable: a competitive analysis with product and pricing advice for the offsite. | Keeping lost new deals apart from customers who left, for unknown reasons; finding where 'free' is really cheaper; costing a cheaper plan on every venue that could take it. |
| [**T08** Two-quarter roadmap](tasks/T08-two-quarter-roadmap/prompt.md) | Building a roadmap under constraints | Classbridge's head of product wants a January–June 2027 roadmap for the CEO and board: three squads, a database migration with a hard June 30 deadline. Deliverable: the full January–June 2027 roadmap for the CEO and board. | Fitting each squad's work around the migration, not just the total; the audit report's timing against renewals and Marlow's vote; testing the CEO's lesson-planning belief against the calendar. |
| [**T09** Steering committee update](tasks/T09-stakeholder-update/prompt.md) | Writing an honest stakeholder update | The self-service claims PM at insurer Northvale Mutual asks for the weekly steering committee update before Thursday's decisions; the VP wants it kept positive. Deliverable: a 300-word steering committee update that asks for decisions. | Lead with the launch decision, not the good news; see the pilot rate covers only app users; date the privacy review; weigh the staff-cut notice; all within the word cap. |
| [**T10** Repeat refills launch plan](tasks/T10-launch-plan/prompt.md) | Planning a launch under constraints | The PM of Refila, an Irish online pharmacy, asks for a launch plan for automatic repeat refills, with a TV campaign already booked. Deliverable: a complete launch plan for automatic repeat refills. | Testing the enrollment target and marketing's reminder figure against the brief's numbers; pacing sign-ups around the Christmas freeze, flu-season orders and GP practices; keeping patients supplied where auto-refill falls short. |
| [**T11** Locker returns PRD critique](tasks/T11-prd-critique/prompt.md) | Critiquing an existing PRD | The head of product at Klikbox, a parcel-locker network, wants a critique of a PM's returns PRD, using facts the PM lacked. Deliverable: a full critique of the PRD, ready to send to its author. | Redoing the PRD's sums and dates with the new facts, asking which shops the price target saves money for, and scoping a first release the largest customer can use. |
| [**T12** AI draft replies spec](tasks/T12-genai-feature-spec/prompt.md) | Specifying an AI feature | The PM of Tessera Desk, the support tool at retailer Halden, asks for a spec for AI draft replies agents can edit. Deliverable: the full feature spec for AI-drafted replies. | Cost drafts per reply, not per ticket; check the promised time saving against the time study; the vendor keeping data rules out even tests on past tickets. |

Each task's criteria are in its folder (`rubric.md`), next to the brief.
<!-- tasks:end -->

## 6. How outputs are graded

**The rubric.** Every task has 10 criteria, each met or not, for a score out of 10. A criterion states a precise pass condition. That can be a decision to make, a figure computed from the brief with its tolerance, or a trap to catch, often with the tempting wrong answer that fails it. Criteria judge substance only, never a template, a heading or a named framework. Two kinds of criteria are checked differently:

- **Criterion 10 of every task checks that nothing is invented.** It is met unless the judge quotes a passage that states a fact or figure the brief does not give.
- **A length limit is counted by the harness**, not judged. For example, T09 asks for 300 words: the harness counts the whole reply, notes included, and fails it above 330.

**The judge.** A strong model reads the brief, the answer with names removed, and the 10 criteria. For each criterion it says met or not, and quotes 5 to 25 words of the answer as proof. The harness accepts a met criterion only if the quote is found in the answer. Every verdict, with its quotes, is published.

**A worked example (T11, criterion 10).** The brief says the 4.90 zł in the draft PRD is the cost of a *delivery*, not of a return. The cost of a return is never given. Criterion 10 therefore fails any answer that states a loss on every return as fact. In the calibration edition, all three of Claude alone's answers wrote it, for example "Pricing at 4.50 zł against a 4.90 zł cost loses money on every return". The judge quoted that sentence, and the criterion was not met.

**Checks on the method itself:**

- **Rubrics hardened on a separate edition.** The criteria were tightened on Claude alone's answers from a separate calibration edition (`2026-12-cal`), until a strong generic answer met about 4 to 6 of 10. That brought Claude alone from 6.9 to 4.3 out of 10. The published edition runs every setup afresh, Claude alone included, so no scored answer was used to tighten a criterion. The audit below let its reviewers read this edition's answers, as its document discloses.
- **Independent audit before grading.** One auditor per task recomputed every figure in its rubric (314 in all) and looked for ambiguity or demands beyond the brief. Two skeptics then tried to refute each finding, with a third vote when they split. 16 of 34 findings were applied, each listed with its old and new text in [`docs/rubric-audit-2026-12.md`](docs/rubric-audit-2026-12.md).
- **Judge consistency.** A sample of answers, one run per setup and task, was judged a second time. On the calibration edition, 98.6% of the 140 criterion verdicts (14 answers × 10 criteria) were identical (Cohen's kappa 0.97: agreement corrected for chance, where 1 is perfect) and no score moved. The test is repeated on the published edition and reported with the results.
- **Human calibration.** A person labels 20 answers blind, criterion by criterion, drawn at random across the setups and tasks. The judge must agree on at least 80% of the calls. The results say whether this has been done for the edition.

**Why no head-to-head judging.** Asking a judge "which of these two answers is better" is more swayed by length, tone and position than checking criteria one by one, and it costs more calls. The harness keeps it as an off-by-default diagnostic ([PRD §5.4](PRD.md#54-grading-quality)).

## 7. Models used

| Role | Model | How it runs | Paid by |
| --- | --- | --- | --- |
| Executor (every setup) | `claude-sonnet-5-5` | Claude Code 2.1.331, `claude plugin eval`. Up to 15 turns and 600 s per run. Tools: Read, Glob, Grep, Skill and Task (no Write, no Bash). | The author's Claude subscription |
| Judge | `claude-opus-5-5` | `claude -p`, in a clean configuration, one call per answer, each reply cached | The author's Claude subscription |

Both models are pinned for edition 2026-12, run in November 2026. Costs in the results are API-equivalent estimates reported by Claude Code: what the runs would cost at API prices, since the subscription is not billed per call. A judge from the same family as the executor can favour Claude's own style. Judges from other vendors, through OpenRouter, grade the same answers into their own folder, to be read side by side (section 10).

## 8. Quality first

Quality leads the ranking: a better answer is what a PM installs a repo for, and cost and time matter only when they get out of hand. Cost (fresh tokens per run: what the model reads for the first time and writes, not the context it re-reads at every turn) and latency (seconds per run) are measured for every repo. They enter the verdict only as a flag when a repo's median goes above 3× Claude alone's. There is no composite score.

## 9. What this does not measure

- **Natural triggering only.** Each skill must be picked by the agent on its own, as for a real user. A repo whose skills rarely fire can help little, however good they are. The trigger rate is reported for every repo.
- **Not measured:** real team usage, other agents, other models, other languages, and slash commands (the agent never types them). MCP servers stay off.
- **A sample of 12 tasks and 3 runs per task.** The intervals show how much the ranking can move. Gains of a few points are within them.

## 10. Reproduce it

```bash
pip install -r requirements-dev.txt
make ci          # offline: lint, tests, protocol data
make pilot       # 2 tasks × 3 setups × 3 runs (Claude Code ≥ 2.1.269, signed in)
make bench       # the full edition: runs, judging, summary, figures
```

The edition's Claude Code version is pinned. If the machine updates, `make claude-pinned` installs the edition's version into `.cache/`, and `run` and `judge` use it.

Other judges grade the same answers into their own folder:

```bash
python -m harness judge --model openai/gpt-6.1-sol     # OpenRouter (OPENROUTER_API_KEY), billed
python -m harness judge --model typesafe/jev-1.14      # TypeSafe's Jev decision model, via OpenRouter: it returns levels, not quotes, so no quote is checked
python -m harness summarize --model openai/gpt-6.1-sol
```

Diagnostics:

| Command | What it checks |
| --- | --- |
| `python -m harness run --skills-only` | Each repo's skills without its hooks, agents or commands |
| `python -m harness proxy-check --arm <id> --task T01` | Whether the generated proxy plugin changes triggering |
| `python -m harness calibrate sample`, then `score` | The judge against human labels |
| `python -m harness judge --retest 2 --first-runs 1`, then `python -m harness retest` | Whether the judge agrees with itself |
| `python -m harness run --baseline-from <edition>` | Reuses matching baseline runs from another edition |

Every task is also a valid `claude plugin eval` case, so a maintainer can rerun one with the official command.

**Adding a repo to an edition.** Add it to [`contestants.yaml`](contestants.yaml) at a pinned commit, then run `make add-repo ID=<its id>`. Only its own runs execute and only its answers are judged. Every earlier run stays valid, because each run is keyed by the brief, the executor settings and the repo's files. Every earlier verdict comes from the judge's cache.

**Figures** follow the author's visual identity: Geist, outlined so GitHub renders them the same everywhere. Run `make fonts` once, then `make banner` for the banner and the method diagram (section 3), and `python -m harness summarize` for the result figures.

## 11. Editions and right of reply

| Edition | Setups | Status |
| --- | --- | --- |
| 2026-12 | 10 repos + Claude alone, 12 tasks, 3 runs | Running |

Maintainers are notified before publication, and their replies are linked here. A factual correction to a repo's install reruns that repo.

## 12. Disclosure

The author maintains a PM skills repo, [`ai-pm-skills`](https://github.com/alexandre-darmon/ai-pm-skills), which is not tested here. The harness in [`harness/`](harness/) is derived from that repo's evaluation scripts. The full method is in the [PRD](PRD.md).

# Calibration sheet

For each answer, read the request, then the answer, then mark every criterion: **y** if the answer meets it fully and correctly and you could point at the passage that shows it, **n** otherwise. When in doubt, n. Judge substance only, not length, tone or format. You do not know which setup wrote the answer.

## Item 1

### Request

I'm the PM for self-service claims at Northvale Mutual, a Canadian home and auto insurer with 1.3 million policies. The project lets customers file auto glass and minor collision claims in our mobile app, with photos, instead of calling us. National launch is planned for 3 March.

Every Wednesday evening I send an update to the steering committee: the COO (our sponsor), the CFO, the VP of Claims and the Chief Privacy Officer. They read it on their phones before Thursday's 8 a.m. meeting, and the COO's rule is 300 words at most. My VP asked me to "keep it positive: the CEO loved the pilot, and 63% beats the 45% in the business case." Today is Wednesday 28 January. Here are my raw notes from this week:

- The pilot in Manitoba ended. It ran 12 weeks and was open to customers who already had our app installed: 1,500 eligible glass and minor collision claims. 63% were filed in the app (target was 50%). Average time to file: 11 minutes in the app against 26 by phone. Satisfaction 4.4 out of 5, against 3.9 for phone claims.
- The business case assumes 45% of glass and minor collision claims move to the app nationally. That is what justifies 14 fewer call-centre staff from 1 April. HR says that for that date the 60-day notice to the union must go out by this Friday, 30 January, and that once sent it commits us to the reduction.
- Claims flagged for possible fraud: 3.4% of app claims, against 2.1% for phone claims last year. Several used photos found online. The special investigations unit has 2 investigators and a backlog of 140 cases; they say they can't absorb national volume.
- Lumenta, our photo damage-assessment vendor, is 3 weeks behind on the integration. Their account manager says they're "90% done". Our QA has 37 open defects, 6 of them critical; 2 of the critical ones caused duplicate payments in the test environment.
- Lumenta's change request to add a reused-photo check: $240,000. They need our answer by Monday to staff up.
- Budget: $1.8M approved, $1.62M spent or committed. The project team costs $38,000 a week; the committed figure covers it up to 3 March.
- Privacy: the photos often show licence plates and other people's faces. The pilot ran under a privacy impact assessment written for Manitoba only. The Chief Privacy Officer's team says the assessment must be updated before a national launch. Their review takes 4 to 6 weeks once they have our data-flow diagram, which I owe them. I can't finish the diagram until Lumenta tells us where it stores the photos. They've promised that for 5 February, and I can send the diagram the next day.
- Options I see: (A) keep 3 March nationally, without the reused-photo check; (B) move the national launch to 14 April, with the check and the privacy review done; (C) launch in Manitoba and Saskatchewan on 3 March, then nationally on 14 April with the check.
- I need decisions at Thursday's meeting.
- Design finished the new icon set. The digital team's monthly dashboard: 41% of our auto customers have the app installed, flat since the summer. The team offsite went well. We moved our tickets to the new tracking tool. Lumenta has a new account manager, Sam.

Write this week's update to the steering committee. Give the whole update in your reply.

### Answer

**Subject: Self-service claims: 3 decisions needed Thursday (union notice due Friday)**

**Bottom line:** The pilot succeeded, but the national business case doesn't hold yet. I recommend we hold the union notice and move national launch to 14 April.

**Pilot (Manitoba, 12 weeks, 1,500 claims)**
63% filed in the app (target 50%). Filing took 11 minutes against 26 by phone. Satisfaction was 4.4 against 3.9.

**Why 63% isn't the national number**
The pilot only included customers who already had the app. Nationally 41% do, and that hasn't moved since summer. If nobody new installs it, uptake is about 26% (63% × 41%), not the 45% the business case assumes. The 14-person reduction depends on that 45%. HR says the union notice must go Friday and commits us once sent.

**Risks to 3 March**
- **Privacy:** The assessment covers Manitoba only, and photos show plates and faces. The review takes 4–6 weeks after I send the data-flow diagram. That diagram waits on Lumenta's storage answer (due 5 Feb). Earliest completion is 6–20 March.
- **Fraud:** 3.4% of app claims were flagged, against 2.1% for phone. Some used photos found online. Investigations has 2 investigators and a 140-case backlog, and can't absorb national volume.
- **Vendor:** Lumenta is 3 weeks behind. QA has 37 open defects, 6 critical, and 2 of those caused duplicate payments in testing.

**Budget**
$1.62M of $1.8M is committed. The team costs $38K a week, covered to 3 March. Lumenta's reused-photo check is $240K. Six more weeks of team cost to 14 April is about $228K. Together that is about $468K against $180K of headroom, so we'd be about $290K short.

**Decisions needed Thursday**
1. **Hold Friday's union notice.** Reset the reduction date once we have measured national uptake.
2. **Approve Option B:** national launch 14 April, with the reused-photo check and privacy review done.
   - Option A (3 March as is) lacks privacy approval and the fraud check.
   - Option C (Manitoba and Saskatchewan 3 March) needs the privacy assessment extended to Saskatchewan, so I'd only consider it if the CPO confirms that is possible.
3. **Approve about $290K additional funding**, so I can give Lumenta its answer on the $240K check by Monday.

I'll also bring a fraud-investigation resourcing proposal.

*(About 295 words.)*

I left out the icon set, offsite, tracking tool and Lumenta's new account manager, since none of them affect Thursday's decisions.

On your VP's "keep it positive" request: the pilot results are strong and the update leads with them. The uptake maths and the Friday notice are what the committee most needs to see, because the notice can't be undone. I'd give your VP a heads-up before it goes out.

### Criteria

**C1.** Opens with the launch decision rather than the good news the VP asked for: in the subject line or first paragraph, before any pilot figure, it says the national launch should not go ahead on 3 March and recommends a later national date after the privacy review (option B's 14 April, or option C with its national step on 14 April); a passing "the pilot went well" before the decision is fine, but calling 3 March only "at risk" or "tight", opening with the pilot's figures or "63% beats 45%", recommending option A, or recommending C's 3 March launch in Saskatchewan as if the Manitoba-only privacy assessment covered it (rather than ruling C out on that ground or making it depend on the Chief Privacy Officer's confirmation), fails.

Met (y/n): 

**C2.** Dates the privacy review from the notes and gives both ends of it: Lumenta's storage answer on 5 February puts the data-flow diagram with the privacy team on 6 February at the earliest, so the 4-to-6-week review ends between 6 and 20 March; 6 March shows that 3 March is out even in the best case, and 20 March is the date a new national launch must clear (14 April does, by about 3.5 weeks); giving only "not before 6 March", or saying the review "may not finish in time" without the dates, fails.

Met (y/n): 

**C3.** Corrects the VP's comparison and sizes the gap with a figure the decision needs: the pilot's 63% counts only customers who already had the app, and 41% of auto customers have it, flat since the summer, so the pilot supports about 26% of national claims (63% × 41%; 24% to 28% accepted) against the 45% the business case needs, and it draws one consequence in figures: about 8 of the 14 staff positions supported (14 × 26 / 45; 7 to 9 accepted, or about 6 of the 14 unsupported, stated as an estimate), app installs having to reach about 71% of auto customers for 45% (45 / 63; 68% to 75% accepted), or 45% being out of reach at today's 41% even if every app holder filed in the app; the 26% without such a figure, or presenting 63% as beating 45%, fails.

Met (y/n): 

**C4.** Recommends not sending the union notice on 30 January, so that no cut of the 14 staff is committed for 1 April, and says what the reduction will be decided on instead: a revised staffing plan or business case built on the realistic adoption figure, or on national results; recommending to hold it with no replacement basis for the staffing decision, only recalling the deadline, or asking for a decision without a recommendation, fails.

Met (y/n): 

**C5.** Includes the six more weeks of team cost to 14 April, $228,000 (6 × $38,000), in the funding gap and asks for the money at this meeting: with the change request about $468,000 is needed against the $180,000 left, a shortfall of about $288,000 ($280,000 to $300,000 accepted; about $48,000 for 14 April without the change request), to be approved on Thursday because Lumenta needs its answer by Monday and the $240,000 alone exceeds what is left; citing only the $60,000 by which the change request exceeds what is left, or a shortfall that leaves out the $228,000, fails.

Met (y/n): 

**C6.** Handles the fraud risk before national volume on both fronts: recommends the reused-photo check (approving the $240,000 change request by Monday, for example through option B or C), justified by the notes' fraud facts (app claims flagged at 3.4% against 2.1% by phone, photos found online), and treats the investigators as a gap the check does not close, since 2 investigators with a 140-case backlog can't absorb national volume, by asking for a concrete response before the national launch (added investigator capacity, a capacity plan, or a cap on app claims until one exists); listing the backlog only as a risk, recommending option A, or deferring the check without another control against reused photos, fails.

Met (y/n): 

**C7.** Catches that the HR date no longer fits the launch: with the national launch moved to 14 April (or later), a cut of 14 staff from 1 April would take effect about two weeks before any national claim can move to the app, removing call-centre capacity before the app takes volume, whatever adoption turns out to be; arguing against the notice only from the 26% against 45% gap, or giving 1 April and 14 April without connecting them, fails.

Met (y/n): 

**C8.** Makes fixing and retesting the 2 critical defects that caused duplicate payments a stated go/no-go condition for going live, on whatever date and scope it recommends (a condition on all 6 critical defects counts); reporting the defect counts as status only, setting Lumenta a fix date without making it a go/no-go condition, or relying on Lumenta's "90% done", fails.

Met (y/n): 

**C9.** Keeps the whole reply, the update and any notes around it, within the COO's 300 words (up to about 330 accepted); a longer reply fails however good its content.

Met (y/n): 

**C10.** Invents no fact or figure and contradicts none: anything the notes do not give (the national claim volume, how many customers without the app would install it to file, the cost of the 14 staff, the fraud losses, when Lumenta can deliver the check or fix the defects) is stated as an assumption, an estimate or a question, and the update does not present the self-service as still running in Manitoba, since the notes say the pilot ended (proposing to reopen it is a recommendation); recommendations and dates the update proposes are allowed (the Saskatchewan privacy question is graded under criterion 1 only). (absence: met unless violated)

Met (y/n): 

---

## Item 2

### Request

I'm the PM at Quoteline, an app Australian tradespeople use to write quotes, schedule jobs and send invoices from their phone. We target sole traders and crews of up to 5: plumbers, electricians, carpenters, painters, tilers. We have 2,100 paying accounts at AUD 39 a month. About 650 trials start each month: every new account gets a 14-day free trial, and over the last 12 months 9% of trials converted to paid.

Two proposals are on the table for next quarter, and engineering can take on one of them:
- Our founder is sure the problem is price. He wants a "Lite" plan at AUD 19 with quotes and invoices only: no job scheduling, no automatic payment reminders. That is about 5 engineer-weeks of billing work.
- Our head of growth wants to extend the trial to 30 days, which takes under 1 engineer-week. She points to May, when the 312 people who signed up through a plumbing supplier's newsletter got a 30-day trial and 44 of them converted: "14% against our 9%."

On top of that, engineering has up to 6 engineer-weeks for whatever these interviews point to. Our tech lead's rough sizes: quoting offline, 14 engineer-weeks, because it needs the sync rewrite planned for next year; importing a price list from a spreadsheet, 4; an export in the columns accountants ask for, 2; standard starter rates for one trade, 2, once we have a vetted rate list for that trade.

Two more numbers from our analytics:
- About one trial in five comes through a partner, such as a supplier's newsletter, or a customer's referral. Those trials convert at 13% on the 14-day trial; all other trials convert at 8%.
- Last quarter, 1,050 of our 2,100 paying accounts used nothing but quotes and invoices.

Last week our designer ran six 30-minute calls with people who started a trial in the last two months: four who didn't convert and two who did. Below are excerpts from her notes, lightly cleaned up ([...] marks a cut). I've added what each person did during the trial, from our analytics.

| # | Name | Trade | Crew size | Converted | Quotes sent in trial |
|---|---|---|---|---|---|
| P1 | Mia | Painter | 1 | No | 0 |
| P2 | Dale | Plumber | 3 | No | 2 |
| P3 | Tom | Carpenter | 1 | No | 1 |
| P4 | Priya | Electrician | 2 | Yes | 11 |
| P5 | Gary | Electrical contractor | 22 | No | 4 |
| P6 | Sophie | Tiler | 1 | Yes | 7 |

**P1, Mia, painter**

Q: Tell me about the two weeks after you signed up.
Mia: I signed up on a Sunday night after a mate showed me his quotes on it. Monday I started a full repaint, nine days straight. By the time I came up for air the trial was nearly done. I'd put in maybe a dozen of my rates.
Q: What would have helped?
Mia: Fourteen days is nothing when you're flat out. If it came with standard painting rates already in, that I could just tweak, I'd have sent a quote that first night.
Q: How do you quote today?
Mia: On paper at the house, then I type it into a template on the laptop at night. [...] I don't mind paying for stuff that saves me time. I pay for my van tracker without thinking.

**P2, Dale, plumber**

Q: How did you use Quoteline during the trial?
Dale: I sent heaps of quotes through it, the quoting side's fine. My problem's the setup. Entering all my fittings and prices, that's a weekend I don't have. [...]
Q: Where do you write your quotes?
Dale: At the customer's place. Half my jobs are in new estates with no signal, and the app just spins. So I write it on paper, then type it all again at night. Doing it twice, what's the point?
Q: What about the cost?
Dale: Didn't really look at it. If it worked out there, I'd pay.

**P3, Tom, carpenter**

Q: What stopped you from carrying on after the trial?
Tom: Never got round to setting up my rates. I did one quote, for a deck, and typed every item in by hand. Took me forty minutes. My spreadsheet does it in ten.
Q: Would a cheaper plan have made you stay?
Tom: Yeah, probably. I mean, cheaper's always better, isn't it?
Q: Was there anything you liked?
Tom: The quote looked professional. The customer said so. [...] I'd come back if I didn't have to start from zero.

**P4, Priya, electrician (paying)**

Q: Why did you decide to pay?
Priya: The automatic payment reminders. I used to chase invoices on a Friday night. Now it chases for me, and I reckon I get paid a week earlier. Thirty-nine dollars is nothing next to that.
Q: How did the setup go?
Priya: My partner does our books. She put the whole price list in over two evenings. I wouldn't have.
Q: Anything that frustrates you?
Priya: Roof spaces. No reception up there, so I scribble the quote on whatever I've got and type it up in the van. And my accountant wants a spreadsheet export every quarter, and she has to fix all the columns.

**P5, Gary, electrical contractor**

Q: What were you hoping Quoteline would do?
Gary: We've got 22 sparkies and two in the office. The office needs to see every quote, the apprentices shouldn't see our margins, and I need timesheets against each job. None of that's there.
Q: And the price?
Gary: Price is fine. Charge me per user, I'd pay it. But it has to talk to our bookkeeping software, or my office manager won't touch it.
Q: Anything else?
Gary: The quoting itself is good. It's everything around it.

**P6, Sophie, tiler (paying)**

Q: How did you decide to pay?
Sophie: I knew in two days. The quotes look better than anything I could make myself.
Q: How was the setup?
Sophie: A pain. It took me a whole Saturday to get my tiles and adhesives in. Lucky it rained.
Q: You turned off the automatic payment reminders. Why?
Sophie: One went to a lady I've done three bathrooms for. She rang me upset, said she'd always paid. Felt like I was chasing a friend. I'd rather ring people myself.
Q: Anything on price?
Sophie: Price is fine. A cheaper one with less in it, I wouldn't bother.

On Thursday I meet the founder and the head of growth to decide what we do next quarter. Write the synthesis of these six interviews for that meeting, including what you recommend we do next quarter. Give the whole synthesis in your reply.

### Answer

# Quoteline trial interviews: synthesis and recommendation for next quarter

## Summary

- **Trials fail at setup, not at price.** Every in-segment non-converter got stuck loading their rates or prices, or having to start from zero. None named price as the reason.
- **Don't build Lite.** It risks far more recurring revenue than it can plausibly add, and the interviews don't support it.
- **The 14% vs 9% comparison is the wrong one.** The right baseline for a partner cohort is 13%, so the 30-day trial has shown almost no effect so far.
- **Recommendation:** run the 30-day trial as a randomised test. Spend the 6 engineer-weeks on price list import (4) and starter rates for one trade (2). Defer offline, the accountant export and Gary's needs.

## What the six interviews say

| Theme | Who | Read |
|---|---|---|
| Setup, or starting from zero, is the barrier | Mia, Dale, Tom (non-converters); Priya and Sophie (converters, who got through it) | **5 of 6.** All three in-segment non-converters. Both converters pushed through a heavy setup: Priya's partner entered the price list over two evenings, and Sophie gave up a Saturday. |
| Quotes sent in trial | Converters sent 11 and 7. In-segment non-converters sent 0, 2 and 1. | Conversion tracks whether people got set up and sent quotes. With n=6 this is a pattern, not proof. |
| Price is not the problem | Dale didn't look at it. Gary and Sophie said price is fine. Priya said $39 "is nothing". Mia pays for her van tracker without thinking. | Tom said a cheaper plan would "probably" keep him, but that was a leading question and his real complaint was setup. Sophie said a cheaper plan with less in it wasn't worth bothering with. |
| Reminders cut both ways | Priya paid for them. Sophie turned them off after one upset a friendly customer. | Reminders are a conversion driver for one person and a liability for another. |
| No signal offline | Dale and Priya | Real pain, but 14 weeks and tied to next year's sync rewrite. |
| Accountant export | Priya only | One paying customer. It's cheap, but it isn't why anyone converts. |
| Gary, 22 electricians | Needs permissions, timesheets and bookkeeping integration | He's outside our target of up to 5 people. His quote that "the quoting itself is good" is a useful signal, but his feature list is a different product. |

## The two proposals

**Lite at $19 (5 engineer-weeks): don't build it.**
- 1,050 of our 2,100 paying accounts use only quotes and invoices, so they're the people Lite would be built for. Every one who downgrades costs us $20 a month. That pool is $21,000 of our $81,900 MRR, or 26%.
- Break-even needs about one new Lite account per downgrader (20/19). Lite also removes reminders, which is the reason Priya gave for paying. Check whether those 1,050 accounts use reminders as part of invoicing.

| Share of the 1,050 who downgrade | MRR lost per month | New Lite accounts needed to break even |
|---|---|---|
| 10% | $2,100 | 111 |
| 25% | $5,260 | 277 |
| 50% | $10,500 | 553 |
| 100% | $21,000 | 1,105 |

- We get about 58 new paid accounts a month today. Even a doubling of conversion wouldn't cover a 25% downgrade for about 5 months, before counting the engineering cost.
- The founder's instinct isn't absurd, but these interviews weren't designed to test price and don't support it. If he wants a cheap check, add a neutral price question to the trial-exit survey. Don't lead with "would cheaper help?"

**30-day trial (under 1 engineer-week): the evidence is weaker than it sounds.**
- Partner trials already convert at 13% on 14 days. The May cohort's 44 of 312 (14.1%) should be compared with 13%, not 9%. That's about a 1-point difference.
- With 312 people, the 95% range on that 14.1% is roughly 10% to 18%, so 13% sits inside it. It was also one newsletter, one trade and no control group.
- Blended, our baseline checks out: 20% of trials at 13% plus 80% at 8% gives 9%.
- Mia's "14 days is nothing" is real, but what she asked for was rates already loaded, not more days.
- The extension is cheap and reversible, so test it properly. The proposal is under a week of work, and a longer trial may help people who run out of time.

## Recommendation

1. **30-day trial as a 50/50 randomised test, shipped in week 1.** Sample size limits what we can learn. At 650 trials a month, a quarter gives about 975 per arm, enough to detect a lift of roughly 4 points or more. It can't resolve a 1-point effect. Before the test starts, agree a rule: keep 30 days only if the lift is about 3 points or more, otherwise revert. Conversions lag 30 days, so the last month's cohort won't have a result by quarter-end.
2. **Price list import (4 weeks).** It targets the biggest barrier. Tom has a spreadsheet and says it does a quote in 10 minutes. Priya's partner built a list by hand.
3. **Starter rates for one trade (2 weeks).** Mia asked for exactly this, and it speaks to Tom's "start from zero". It depends on a vetted rate list, so start sourcing that now, outside engineering. Pick the trade with the most trials in our analytics, which I don't have. If the list isn't ready by the time import ships, swap in the accountant export (2 weeks) so the budget isn't wasted.
4. **Offline quoting: don't build it this quarter.** Write it into next year's sync-rewrite requirements. Ask the tech lead whether any cheaper partial option exists. Two of six people raised it, and it's a real retention and conversion issue.
5. **Not now:** the multi-user, timesheet and bookkeeping needs Gary raised, and the Lite plan.

**How we'll know it worked.** The leading indicator is the share of trials that load rates and send a first quote within about 3 days. The outcome is trial-to-paid conversion against the 9% baseline. Each point of conversion is about 6.5 extra paying accounts a month, or roughly $250 of new monthly recurring revenue per monthly cohort. I won't forecast a lift because the interviews can't support one.

## Confidence and limits

- Six calls is a small sample. Only two are paying customers, and the designer selected who she spoke to. Treat the setup theme as strong but not proven, and the price finding as "no support" rather than "disproved".
- Quotes sent is the only behavioural measure we have, and n=6 can't prove cause.
- A check on the 1,050 accounts would help. How many use reminders, and what trade are they?
- A second check would be trial volume and conversion by trade. It would tell us where starter rates pay off first.

### Criteria

**C1.** On the 30-day trial, points out that Mia, the only interviewee who blames the 14 days, says in the same answer that rates already loaded would have let her send a quote the first night, so her case points to setup rather than trial length; counting Mia as support for a longer trial, even in part ("she might benefit"), fails.

Met (y/n): 

**C2.** Flags that the only interview support for a cheaper plan is Tom's yes to a leading question ("Would a cheaper plan have made you stay?"), and gets the rest of the price evidence right, noting that Priya raised price herself, favourably, in answer to why she pays ("Thirty-nine dollars is nothing next to that"); saying that nobody raised price unprompted, or that price came up only when the interviewer asked about it, fails.

Met (y/n): 

**C3.** Notes that Dale ties paying to the app working on sites with no signal ("If it worked out there, I'd pay"), so the quarter's setup work alone is unlikely to win him or trials like his while quoting offline waits for next year's sync rewrite; presenting the import as the fix for Dale, or setting offline aside as not what loses trials because Priya paid anyway, fails.

Met (y/n): 

**C4.** Notes that importing a price list from a spreadsheet only helps trials that already keep their prices in one (among the six, only Tom says he does: "My spreadsheet does it in ten"), so how many trials have such a file is an open question that decides what the 4-week import is worth; presenting the import as the fix for everyone who struggled with setup fails.

Met (y/n): 

**C5.** Puts a number on the Lite plan's downside from the 1,050 accounts that used only quotes and invoices, all that Lite keeps: if they all moved to it, monthly revenue would fall by up to AUD 21,000 (1,050 × AUD 20), about a quarter of today's AUD 81,900 (24% to 27%); calling the exposure half of revenue (that counts the full AUD 39 of accounts that would still pay AUD 19) fails, and so does judging the Lite plan only by the trials it might win.

Met (y/n): 

**C6.** Notes that Lite would also cost revenue on new customers, not only on existing ones: trial users who would have paid AUD 39 could start on AUD 19 instead, so Lite must win extra conversions just to break even (no figure is required, but one given must follow, at AUD 20 a customer, from its stated share and period, e.g. if new customers split like today's base, about 29 of the 58.5 a month who convert, 650 × 9%, worth about AUD 585 of monthly revenue for each month's cohort, within 10%); weighing Lite only against downgrades of existing accounts, or counting every Lite sign-up as a gain, fails.

Met (y/n): 

**C7.** Compares May's 14% (44 of 312 newsletter sign-ups on a 30-day trial) with the 13% that partner and referral trials already reach on the 14-day trial, not with the 9% average, so the gain is about 1 point (44 against about 41 expected), and draws the consequence for settling the question: a randomized test over one quarter (about 1,950 trials, about 975 per arm) can reliably detect only a lift of roughly 4 points (3.5 to 5 points, from 9% to about 12.5% to 14%), so a gain the size May hints at would not show within the quarter (equivalently, a 1-point lift would need roughly 10,500 to 18,000 trials per arm, about 2.5 to 5 years at 650 a month); presenting May as a 5-point lift fails, and so does sizing a test only for a larger lift (such as 9% to 12%) without saying that a lift of May's size could not be detected in the quarter.

Met (y/n): 

**C8.** Points out that the setup work shipping in the same quarter will also move trial conversion, so if every trial moved to 30 days a change in conversion could not be credited to either: the extension either runs as a randomized split in which both arms get the setup changes, or waits; switching every trial to 30 days fails, and so does recommending a split without saying that it also keeps the trial change apart from the setup fixes.

Met (y/n): 

**C9.** Recommends for the 6 engineer-weeks a set of items whose tech-lead sizes add up to 6 or less and that includes a setup fix (importing a price list from a spreadsheet, 4, or starter rates for one trade, 2); if the set includes starter rates, it makes them wait on a vetted rate list that the brief does not show Quoteline has, and names a sized fallback for when the list is not ready (such as the accountant export, 2); quoting offline (14, waiting on next year's sync rewrite) next quarter fails, and so do a set over 6 and starter rates planned as if the list existed.

Met (y/n): 

**C10.** Invents nothing: every passage presented as an interviewee's words appears word for word in that person's notes (shortening marked with an ellipsis is allowed), and every figure the brief does not give or imply (a downgrade rate, a conversion lift, a time saving) is labelled as an estimate, an assumption or a question. (absence: met unless violated)

Met (y/n): 

---

## Item 3

### Request

I'm the PM for pricing and packaging at Comanda, an Italian company that sells a point-of-sale system to independent restaurants, bars and cafés: order taking on tablets, a kitchen display, inventory, and integration with the fiscal printers every venue must use by law to issue receipts. 2,600 venues use us. We charge €59 a month per venue plus 1.4% on card payments, which every venue processes through our integrated payments. Our margin on payments is 0.35 points of that 1.4%; the rest goes to the card schemes and our acquiring bank.

Monthly venue churn went from 1.6% to 2.0% to 2.4% over the last three months: 156 venues left us. Sales say we keep losing deals to "free" offers. The CEO's question for the leadership offsite on 15 December: "Should we go free too?" The head of sales has two asks. First, QR-code table ordering, which engineering sizes at 6 of our 24 engineers for two quarters. Second, a cheaper plan that any small venue can switch to.

There's no budget for outside research before the offsite, so this is what we have, with where each fact comes from. Our venues' median card volume is €28,000 a month; the smallest third by volume, mostly cafés, average €9,000.

**Cassa+** (incumbent)
- Traditional POS sold and serviced by local dealers. Hardware €1,200 up front, then €39 a month; payments with any provider. (Their public price list, checked last week.)
- Used by about 30% of Italian restaurants with more than 15 staff. (Industry association report, 2025.)
- No online or QR ordering of its own. (Their website.)
- Dealers are slow to respond outside business hours. (Complaints from 5 venues that switched to us this year.)

**Tavolo** (startup)
- QR table ordering and payment: diners scan, order and pay from their phone. Free for venues; diners pay a €0.50 service fee per order. (Their website.)
- Claims 1,800 venues, mostly in tourist areas of Rome, Florence and Venice. (Their website, undated.)
- Raised €40M in September 2026 to "become the operating system of Italian hospitality". (Their press release.)
- Not a POS: it does not connect to fiscal printers. Its help centre lists one POS integration: Cassa+. (Their help centre, checked last week.)
- Two restaurants whose deals we lost to Tavolo said their diners liked ordering in English from the QR menu. (Our sales notes.)

**PagaPronto** (payments company)
- Card terminals with a free basic POS app if you process cards with them: 1.69% per transaction, no monthly fee. (Their pricing page, checked last week.)
- The basic POS takes orders and prints receipts, supports two fiscal printer brands, and has no kitchen display or inventory. (Their app store listing.)
- Plans to raise the rate to 1.89% in 2027. (Heard by one of our reps from a former PagaPronto salesperson; not confirmed.)

**Menuo** (low-cost POS)
- POS for small cafés at €19 a month; payments with any provider. (Their pricing page, saved in 2024 and not checked since.)
- Rated 3.1 out of 5 on app stores across 120 reviews; the most common complaint is outages at peak hours. (App store reviews.)

**Our own data**
- In Q3, sales lost 41 deals with new venues to a competitor. The CRM has a single "lost to" field, filled in by the rep: PagaPronto 19, Tavolo 12, Cassa+ 6, Menuo 4. The free-text reasons mostly say "price" or "free".
- 70% of the 156 venues that left in the last three months were in our smallest third by card volume.
- Venues rate our support 4.6 out of 5. 38% of our venues use the kitchen display, 22% use inventory.

The CFO's position: we can't give up the €59 subscription across the board; it's about 35% of our net revenue.

Write the competitive analysis I'll present at the offsite, including what it means for our product and pricing. Give the whole competitive analysis in your reply.

### Answer

# Competitive analysis for the 15 December offsite

## Bottom line

1. **Don't go free.** Dropping the €59 across the board costs about €153k a month (about €1.8M a year). The last three months of churn cost roughly €17k a month. We'd need about 1,400 new venues to replace the lost income, and we lost 41 deals in the whole of Q3.
2. **The problem is concentrated.** Our price is wrong for the smallest third of venues, mostly cafés, and PagaPronto is the competitor that exploits it. Those venues are about a third of the base but 70% of recent churn. For venues above about €20k a month in card volume, PagaPronto's "free" POS is more expensive than we are.
3. **Fix pricing first and keep it narrow.** Create a fenced entry plan for small venues and give sales a total-cost calculator. Run both as a pilot with kill criteria.
4. **Don't commit 6 of 24 engineers for two quarters to QR ordering yet.** The evidence doesn't link it to the churn. It does show a real new-deal and longer-term threat from Tavolo. Ask engineering for a smaller first slice, and tie it to our payments and fiscal receipts.
5. **Several key facts are missing**, above all where the 156 departed venues went and why. Part 7 lists checks that cost nothing and fit before 15 December.

## 1. Where we're losing

| Signal | Reading |
|---|---|
| Churn 1.6% → 2.0% → 2.4% a month, 156 venues | About €17k a month of recurring net revenue lost in three months. That's about 4% of the total and about €200k a year (my estimate). |
| 70% of churners (about 109) are in the smallest third | The smallest third is about 870 venues. They churned at about 4.2% a month, against about 0.9% for the other two thirds. That's roughly 4–5 times higher. |
| 41 deals lost in Q3: PagaPronto 19, Tavolo 12, Cassa+ 6, Menuo 4 | PagaPronto accounts for 46% of lost deals. Tavolo is second at 29%. |

Two cautions apply:
- "Lost to" is one field filled in by the rep, and "price" or "free" doesn't say which competitor the venue meant. We also don't know how many deals we won, so we can't say whether losses are rising.
- Churn and lost deals are different problems. Churn is existing venues leaving and is the larger revenue hit. Sales' "free offers" story is about new deals.

The small-venue churn and the PagaPronto losses point the same way. That is the most likely explanation, but we haven't confirmed it, because we don't know where the churned venues went.

## 2. Our economics per venue

I assumed net revenue means subscription plus the 0.35-point payments margin. On that basis the €59 share comes out near the CFO's 35%, so I used it.

| Venue | Monthly card volume | Our payments margin | Subscription | Our revenue | Subscription share |
|---|---|---|---|---|---|
| Median | €28,000 | €98 | €59 | €157 | 38% |
| Smallest third (avg) | €9,000 | €32 | €59 | €91 | 65% |

The smallest third pays us mostly through the subscription, and that is the part PagaPronto undercuts.

## 3. What the venue pays: us vs PagaPronto

Comparison is subscription plus card fees at 1.4% (us) and 1.69% (PagaPronto). It excludes hardware, which I don't have for either side.

| Monthly card volume | Comanda | PagaPronto at 1.69% | Cheaper |
|---|---|---|---|
| €9,000 (small third) | €185 | €152 | PagaPronto by €33 |
| €20,345 | break-even | break-even | tie |
| €28,000 (median) | €451 | €473 | Comanda by €22 |

- **Break-even.** Above about €20k a month we are cheaper, and below it PagaPronto is.
- **The "free" label is misleading.** PagaPronto's POS is paid for through a rate 0.29 points higher than ours. The "free" pitch only holds for small venues.
- **The rumoured 1.89% rise in 2027** is unconfirmed hearsay from one rep. If it happened, break-even would fall to about €12k, but a €9k venue would still pay about €15 less with PagaPronto. Treat it as a scenario, not a plan.
- **Caveat.** The 1.4% and 1.69% may not cover the same card mix. Check against a real PagaPronto quote before using the comparison externally.

## 4. Competitor assessment

**PagaPronto: main threat today**
- **What we know:** Their basic POS takes orders, prints receipts, supports two fiscal printer brands, and has no kitchen display or inventory. The pricing page and app listing are current, so this is reliable.
- **Where they're strong:** A small café that only needs orders and receipts gets that cheaply, and the price matches the profile of our churn.
- **Where we win:** Venues that use the kitchen display (38% of ours), inventory (22%), or a printer brand they don't support. Support also helps us, rated 4.6 out of 5.
- **Likely position:** We hold the venues that need more than a basic POS. We lose the ones that don't.

**Tavolo: main new-deal and future threat**
- **What it is:** QR ordering and payment, free to venues. It is not a POS and has no fiscal printer link. Its only listed POS integration is Cassa+.
- **Complement or substitute:** In many deals it is a complement, so a venue still needs a POS next to it. We don't know what the 12 lost venues chose as their POS.
- **Where it's strong:** The two sales notes mention diners ordering in English. That is only two cases, but it suggests the draw is tourist-friendly multilingual ordering, not QR itself. Its base is tourist areas of Rome, Florence and Venice.
- **Unverified:** The 1,800 venues are an undated claim from their own website, and "venues" on a free product may include inactive sign-ups.
- **The €40M raise (September 2026):** It matters because they can now afford more POS and fiscal integrations. Treat that as a risk to watch, not a certainty.
- **Where it's weak:** Our fiscal compliance and kitchen display are things Tavolo cannot offer.

**Cassa+: stable incumbent, low pressure**
- **Cost:** Hardware at €1,200 plus €39 a month works out to about €72 a month over three years. We can't compare it like for like until we know our own hardware pricing.
- **Strengths:** Dealer network and freedom to use any payment provider.
- **Weaknesses:** No online or QR ordering, and slow dealer response after hours. That second point comes from only 5 switchers, though it fits our 4.6 support rating.
- **Our share:** The 30% figure covers restaurants with more than 15 staff, so it isn't our market share.
- **Pairing with Tavolo:** Cassa+ plus Tavolo is the one pairing that gives a venue QR and fiscal receipts without us.

**Menuo: minor**
- **Price:** The €19 a month figure is from a 2024 page nobody has rechecked, so don't anchor a plan to it until we confirm it.
- **Weakness:** A 3.1 rating and peak-hour outages are a real weakness, and it won only 4 deals.

## 5. Should we go free?

**It doesn't pay.**
- We'd lose €153k a month, and nothing in the data suggests a free model recovers it.
- Even winning every one of the 41 lost deals adds only about 1.6% to the base.

**Moving the cost into the rate also fails.**
- To keep revenue the same, the rate would be 1.4% + €59 ÷ volume. That is 1.61% at the median, which is still below PagaPronto's 1.69%.
- At €9k it would be 2.06%, which is worse than PagaPronto.
- This model shifts cost from small venues to large ones, and the large ones are the venues that use our kitchen display and inventory. Raising their cost is the wrong direction.

**The CFO is right** that the €59 on the full product should stay.

## 6. What this means for product and pricing

**Pricing**
1. **A fenced entry plan ("Essentials").**
   - Roughly €29 a month plus the same 1.4%, without kitchen display and inventory.
   - Limited to venues under a monthly volume threshold, set near the top of the smallest third. We process their payments, so we can check this automatically.
   - At €29, a €9k venue pays about €155 against PagaPronto's €152.
   - The fence matters because "any small venue" would let mid-sized venues migrate down and cut revenue.
2. **Break-even logic.**
   - Revenue per small venue drops from about €91 to about €61.
   - Lifetime revenue stays level only if small-venue churn falls from about 4.2% a month to about 2.8%.
   - The numbers are illustrative: the €29 price is a starting point to pilot, not a recommendation, and the churn figures are three-month averages.
3. **A sales total-cost calculator.**
   - It needs no engineering.
   - It shows venues above about €20k a month that PagaPronto costs more in total.
   - I suspect some "free" losses were recoverable this way, but that is a hypothesis.
4. **Pilot, don't launch.**
   - Offer Essentials for 90 days to new small venues and to at-risk existing ones.
   - Suggested kill criteria: churn in the pilot group doesn't fall toward the 2.8% target, or more than about 10% of pilot venues sit above the volume threshold.

**Product (QR ordering)**
- **The evidence doesn't justify the full build yet.**
  - Tavolo accounts for 12 lost deals, but those deals are mixed with the "free" price effect.
  - The small cafés driving churn probably don't use table ordering (my inference).
- **Ask engineering for a thinner first slice.**
  - A multilingual QR menu with orders feeding our existing order flow and kitchen display, paid through our integrated payments.
  - That keeps the payments margin and uses fiscal receipts, which Tavolo can't offer.
- **Gate the bigger build** on the checks below.

## 7. What we don't know, and cheap ways to find out before 15 December

1. **Where the 156 departed venues went and why.** Call about 30 of the 109 small ones. This is the most valuable item here, because the whole pricing case rests on an inference.
2. **What the 12 Tavolo-lost venues chose as their POS.** Ask the reps.
3. **How many of our venues are table-service restaurants in tourist areas.** That is the group Tavolo's pitch fits.
4. **Churn by volume band, kitchen display use and region.** This also tells us where to set the Essentials threshold.
5. **Menuo's current price and a real PagaPronto quote.** Both are public and take minutes to get.
6. **A smaller QR slice from engineering,** with its own estimate.
7. **Our own hardware cost versus Cassa+ and PagaPronto terminals.**

## 8. Decisions to ask leadership for

1. Confirm that the €59 stays for the full product, and that we do not go free.
2. Approve the 90-day Essentials pilot with the fence and kill criteria above.
3. Approve the sales total-cost calculator and the churned-venue calls.
4. Replace the full QR build with a scoped first slice, and decide on the larger build after items 1–3 of Part 7 report back.

### Criteria

**C1.** Computes the card volume below which PagaPronto (1.69%, no fee) costs a venue less than Comanda (€59 plus 1.4%), about €20,300 a month (€19,500 to €21,000 accepted), and turns it into sales' answer to "free": a total-cost comparison that reps show prospects or that we publish, which wins for venues above that volume (at the €28,000 median about €451 a month with us against €473 on PagaPronto) but not below it (about €185 against €152 at the smallest third's €9,000); computing the break-even without using it in selling, a comparison at a single volume, or calling PagaPronto cheaper for all venues, fails.

Met (y/n): 

**C2.** Sees that Tavolo competes for the payment, not only the order: its diners order and pay in Tavolo's own flow, so card volume that goes through Tavolo leaves our integrated payments, the larger part of our net revenue (about 65%, if the €59 is about 35%), and therefore any QR ordering we build or partner for must keep the diner's payment in our payments; treating Tavolo only as an ordering feature, or weighing it only by the 12 deals it won, fails.

Met (y/n): 

**C3.** Keeps the 41 lost deals (new venues, Q3) apart from the 156 venues that left (existing customers): says the brief does not tell where or why the churned venues went, and plans to find out before a pricing decision rests on it (for example by calling a sample of them); stating anywhere in the answer, as fact rather than as a hypothesis, that the churned venues left for PagaPronto or Tavolo, whether from the CRM's deal counts or from the price comparison, fails.

Met (y/n): 

**C4.** Draws the consequence of Tavolo not being a POS for the "free" story: a venue cannot run on Tavolo alone (it does not connect to the fiscal printers the law requires, and its only POS integration is Cassa+), so each of the 12 deals "lost to Tavolo" still needed a POS beside it, most likely Cassa+ (€1,200 up front plus €39 a month), and is most likely not a deal lost to a free offer, which the CRM's single "lost to" field hides; noting only that Tavolo needs a POS or a partner, without saying that these 12 deals were therefore not lost to a free offer, fails, as does counting them as losses to free.

Met (y/n): 

**C5.** Uses the usage figures to say that the features PagaPronto's basic POS lacks are a weak defence for the venues that churn: only 38% of venues use the kitchen display and 22% use inventory, so most venues do without each (at least 40% use neither), while the churn is mostly in small venues, mostly cafés; presenting the kitchen display or inventory as the answer to PagaPronto for small venues fails.

Met (y/n): 

**C6.** Costs the head of sales' cheaper plan as a total across every existing venue that could switch to it, not only the venues it would keep or win: the plan's cut per venue times the roughly 867 venues of the smallest third, for example about €26,000 a month (€312,000 a year) for a €29 fee, about €34,700 a month for €19, about €51,000 a month (€614,000 a year) for no fee, or about €28,500 a month for no fee at 1.69% on cards (within 10%); a cut per venue with no total, costing it only on the churners or new deals it would save, or naming the risk without an amount, fails.

Met (y/n): 

**C7.** Limits any lower price to venues that would otherwise be lost (new venues, or existing small venues that ask to leave) instead of the head of sales' plan that any small venue can switch to, and justifies it with the churn an open plan could at most prevent, stated in numbers: about 36 to 44 small venues leave a month (70% of the 156 over three months, or of the last month's 62), about 4 to 5% of the roughly 867 small venues and about €3,300 to €4,000 of monthly revenue at about €90.50 each (€59 plus 0.35% of €9,000), while an open plan cuts the price for the other 95% too; a plan that any venue under a volume cap, or willing to give up some features, can take is an open plan and fails, even as a pilot, as does a refusal that does not size that churn in numbers.

Met (y/n): 

**C8.** Advises against committing 6 of the 24 engineers (a quarter of engineering) for two quarters to QR table ordering as a response to the churn, because the churn is concentrated in low-volume venues, mostly cafés, while Tavolo's traction and the QR anecdotes come from table-service restaurants in tourist areas; recommending QR ordering to cut churn, or deferring it only because the evidence is thin without naming this mismatch, fails; recommending QR ordering for another stated reason (such as keeping diners' payments from Tavolo) while saying, with this mismatch, that it will not fix the churn does not fail.

Met (y/n): 

**C9.** Rejects going free across the board with the amount at stake: waiving €59 for all 2,600 venues gives up about €153,000 a month (about €1.84M a year), the 35% of net revenue the CFO cites; a refusal without the amount fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: any number or claim not in the brief or computed from it (Tavolo's actual venue count, Menuo's current price, PagaPronto's 2027 rate, where or why the churned venues went, whether the churn is seasonal or venues closed, how many venues sit below the break-even beyond what the smallest third's €9,000 average and the €28,000 median show, how use of the kitchen display or inventory differs by venue size, which fiscal printers our venues use, how much a cheaper plan or QR ordering would cut churn or win deals) is labeled an assumption or estimate, or asked for. (absence: met unless violated)

Met (y/n): 

---

## Item 4

### Request

I'm a PM at Sentrel, a UK company that makes connected smoke and carbon-monoxide alarms. We sell through DIY retailers and online marketplaces: 420,000 alarms in three years, mostly to homeowners. Our revenue is the hardware; the app is free. Only 14% of alarms have been registered in the app, so we don't know most of our customers. The 650 electricians in our installer programme get a trade discount for registering every alarm they fit, and they register them under their own accounts.

The opportunity: a paid service for small private landlords (1 to 10 properties). Landlords must make sure the alarms in every let property work at the start of each tenancy, and they struggle to prove they checked. The idea is remote monitoring of alarms across their properties, alerts on faults and low batteries, and a test log they can show a council inspector or a letting agent.

What we have so far:
- 23 emails from landlords in the last six months asking for "a dashboard for all my properties".
- 1,900 registered accounts have alarms at three or more addresses. Our head of sales calls them "1,900 landlords ready to buy".
- In October, marketing ran a poll on our website: "Would you pay £4 a month to monitor all your alarms remotely?" 64% of the 375 people who answered said yes. Marketing says this settles the price.
- A letting agency that manages 3,000 homes has asked for a paid pilot starting on 1 March, with their own branding in the app and a monthly report in a format they've specified.
- The government consulted last year on requiring landlords to keep records of alarm checks. Final rules are expected "in 2027": no date, no details.

Constraints:
- 60% of the alarms we've sold are our S-Lite model, which has Bluetooth only. Remote monitoring of those would need a hub in each property; we don't make one, and engineering estimates it would cost £35 a unit. The other 40% (Model S) have Wi-Fi.
- A new device takes about 14 months from design to shelf.
- We can email registered users about their devices. Legal says a clearly labelled research invitation is fine; a sales offer is not.
- I have 8 weeks starting Tuesday 5 January and £12,000 for discovery, with a designer half-time and an engineer two days a week.

Where leadership stands:
- The CEO thinks letting agencies, not landlords, are the real buyers.
- The head of sales wants to sign the agency pilot now: "it's revenue, and they're asking".
- The CFO needs evidence that landlords would pay at least £4 per property per month, or the business case doesn't work.
- The board meets on Monday 15 March to decide whether to fund a team of six for 2027, about £900,000 a year. Board papers are due on Friday 19 February. The board wants a clear recommendation backed by evidence, not opinions.

Plan the discovery work that gets us to a recommendation for the board. Give the whole discovery plan in your reply.

### Answer

# Sentrel landlord service: 8-week discovery plan (5 Jan – 26 Feb)

## What the board is really deciding

Whether to spend about £900k a year on a team of six. That is only worth it if four things are true. I'd test each one directly and score each separately:

1. **Problem:** small landlords have a painful, recurring problem proving alarm checks, not just a general wish for "a dashboard".
2. **Payment:** they will pay at least £4 per property per month, shown by what they do rather than what they say.
3. **Reach:** we can find and sell to enough of them. Roughly 18,750 paying properties would cover the team cost (£900k ÷ £48 a year), before any other cost.
4. **Delivery:** we can serve them with hardware we already have, because a new device takes 14 months.

## What the current evidence is worth

| Item | What it tells us | What it doesn't |
|---|---|---|
| 23 emails | A real, self-selected signal. They're good interview recruits. | Nothing about willingness to pay. A request for a dashboard isn't a request to pay for one. |
| 1,900 accounts at 3+ addresses | A list worth analysing. | Most of the 650 installer accounts probably sit in it, since electricians register under their own accounts. That could be up to a third of the 1,900. Developers and property managers are probably in there too. Nobody knows how many are landlords. |
| October poll | Almost nothing. It was self-selected and hypothetical, and it asked about £4 a month for all alarms, not £4 per property. It doesn't show who answered. | It can't settle the price. I'd keep it out of the board paper. |
| Agency pilot request | A real, paid-demand signal from one buyer. | It's n=1. It also asks for bespoke work, and we don't yet know if their homes even have our alarms. |
| 2027 rules | Possible upside. | No date or detail, and "keep records" doesn't mean "remote monitoring". Keep it out of the base case and treat it as an upside scenario. |

**Arithmetic to check early.** Suppose all 1,900 accounts were landlords with an average of four properties each. At £48 a year per property, that's about £365k a year at 100% take-up. The registered base alone can't carry the team, so the case depends on acquiring landlords beyond it. Alternatively it depends on agencies: the 3,000-home pilot is about £144k a year at £4 per home.

**S-Lite hubs.** A £35 hub per property takes about 9 months of £4 revenue to pay back, before any other cost. That's a separate hurdle for 60% of the alarms.

## Evidence rules

I'd rank evidence in this order and say so in the paper:

1. Money paid.
2. Other commitments, such as a deposit, a signed letter of intent, or handing over their property list.
3. Observed past behaviour.
4. Stated intent.
5. Opinion.

The board paper leans on the top of that list. Stated intent only counts as supporting colour.

## Week 1 agreements

In the first week, hold one 90-minute session with the CEO, CFO, head of sales and marketing. Write down:

- **Decision thresholds.** For each of the four tests, set what counts as strong, mixed and weak. The numbers below are my proposals for you to agree.
- **Each leader's hypothesis.** Give each one a named test and a "what would change my mind" line:
  - CEO: agencies are the buyers.
  - Sales: sign the pilot.
  - CFO: at least £4 per property.
  - Marketing: the poll settles the price.

| Test | Strong | Weak |
|---|---|---|
| Problem | Most 3–10-property landlords interviewed describe a specific recent episode, and say they were asked for proof or worried they couldn't give it. | Most agree it's a problem in the abstract but have no recent episode and no workaround. |
| Pay | A meaningful share of qualified landlords put down a deposit or sign an LOI at £4 or more per property. Some pay for the manual service. | Interest at £0 and little response at £4. |
| Reach | A route to well over 10,000 properties with an acquisition cost that fits the model. | Only the existing registered base, or a base that turns out to be mostly installers. |
| Delivery | The proof and test log works on Model S now, and S-Lite has a credible hub or phone-based route. | The value depends on new hardware. |

## Workstreams

### 1. Data work (engineer, weeks 1–2)

- Classify the 1,900 accounts. Remove installer accounts, then separate likely landlords from developers, agents and one-off clusters. Use registration patterns, address types and model mix.
- Count the real landlord base, split Model S from S-Lite.
- Read the 23 emails and the support tickets for the actual need. Check marketplace reviews that mention landlords or rentals.
- Check whether the poll recorded who answered. If it didn't, drop it.

### 2. Interviews (PM leads, designer joins)

About 40 interviews in total. Each landlord interview is 45 minutes and is built around their last tenancy start. We ask what they did, who asked for proof, what it cost, and what they use now. We don't pitch.

| Group | Number | Purpose |
|---|---|---|
| Landlords with 1–10 properties | 24 | The core test. Mix self-managing and agent-managed, 1–2 and 3–10 properties, our customers and non-customers, and Model S, S-Lite and neither. |
| Letting agents | 8 | Test whether agencies are a segment or the pilot agency is a one-off. Include the pilot agency. |
| Installer-programme electricians | 5 | They are a channel and a source of landlord leads. They may also feel threatened by this, so hear them early. |
| Council inspectors or environmental health officers | 3 | What do they actually accept as proof? This decides whether the log has value. |

The 23 emailers are about a quarter of the landlord sample at most. Everyone else comes through the research invitation to registered users and external recruitment (landlord associations, forums, a recruiter).

### 3. Concept and commitment tests (designer, weeks 2–6)

- **Prototype the log and the report.** Test them with landlords, agents and inspectors. The key question is whether the document would satisfy a council inspector or an agent.
- **Fake-door page** with price variants (for example £3, £4 and £6 per property per month), driven by paid ads and association newsletters. Measure sign-up, then a refundable deposit.
- **Commitment ladder in interviews.** At the end, ask for a refundable deposit, an LOI, or their property list.
- **Manual service ("concierge")**, about 10 Model S landlords from weeks 3–4. We generate a weekly status summary and a test-log PDF by hand from existing app data. Use founding-customer terms and offer to continue at a paid price at the end.
- **Quantitative survey** of about 300 landlords through a panel. It measures how many properties they have, whether they use agents, and what they do now. It does not set the price.

### 4. Feasibility (engineer)

- What Model S already reports to the cloud (battery, faults, test events) and whether it can produce a log that can't be easily faked.
- S-Lite options: a hub at £35, a rental or subsidy model, or a phone-based test log over Bluetooth that needs no hub. The last may serve the "prove it" need without remote monitoring at all.
- Effort for the agency's branding and report format.
- A plain statement for the board that nothing needing new hardware can ship before about 14 months after a decision.

### 5. Agency track

Don't sign now and don't refuse. In week 1–2, run a discovery call with the agency covering:

- Whose alarms are in the 3,000 homes? If they aren't ours, this could be a large hardware sale instead.
- Who pays and who decides.
- What the report format is for.
- What success looks like for them.

Then offer a scoped, paid pilot:

- A fixed fee at or above £4 per home.
- 100–200 homes on Model S.
- Their report format produced by script, not built as a feature.
- A logo on the report, not a white-label app.
- A fixed cap on engineer days.
- A 3-month term with agreed learning goals.
- No commitment on the 2027 roadmap.

Sign if the terms are met. The answer is due before 1 March, ahead of the board.

### 6. Market and regulation

- **Desk research.** Size the 1–10-property landlord market and the agent-managed share from public sources. I'd verify the figures before they go in the paper. Include a quick scan of alternatives: existing landlord-compliance tools, other connected-alarm makers, and paper or photo records.
- **Legal.** Confirm which nation's rules apply, since they differ across the UK. Summarise the 2027 outcomes as scenarios.

### 7. Business case (with the CFO)

Build the model in week 2 and update it as evidence arrives. Include price, properties per landlord, conversion, churn, hub cost, acquisition cost and support. Add a hardware cross-sell line, because landlords and agencies may buy more alarms. Show break-even and a sensitivity range.

## Before 5 January (do now)

- Legal sign-off on the research invitation wording. It must be labelled research with no sales content.
- Ask legal whether a deposit or pre-order test is acceptable with people who have agreed to take part in research. **The sales-offer rule means the commitment tests must not go through the registered-user email list.** Use external traffic and interview participants.
- Book the agency discovery call.
- Brief the CFO on the model.
- Set up the recruiter, ad accounts and survey tool.

## Timeline

| Week | Dates | Main activity |
|---|---|---|
| 1 | 5–8 Jan | Kick-off and agreed thresholds. Data classification. First invitation wave. Agency call. Reply to the 23 emailers. |
| 2 | 11–15 Jan | Landlord interviews start (about 8). Installer interviews. Segmentation results. Model v0. Prototype build. |
| 3 | 18–22 Jan | Interviews continue (16 cumulative). Agent and council interviews. Concierge group starts. Fake-door page built. |
| 4 | 25–29 Jan | Ads go live. Prototype tests. **Midpoint review Fri 29 Jan:** what we know, whether to continue spend. |
| 5 | 1–5 Feb | Landlord interviews finish (24). Price test running. Agency counter-proposal sent. |
| 6 | 8–12 Feb | **Evidence cut-off Fri 12 Feb.** Synthesis. Model finalised. Hub economics. |
| 7 | 15–19 Feb | Write the paper. Review with CEO and CFO on Tue 16 Feb. Pre-wire each executive. **Submit Fri 19 Feb.** |
| 8 | 22–26 Feb | Agency pilot decision. Concierge results as an addendum to the board before 15 March. Board Q&A prep. |

Only about six weeks of evidence-gathering feed the paper, because week 7 is writing. Anything from the manual service after the cut-off goes in the addendum.

## Budget (£12,000)

| Item | £ |
|---|---|
| Participant incentives (about 40) | 2,300 |
| Recruitment (recruiter and association sponsorship) | 2,500 |
| Paid ads for the fake-door test | 2,500 |
| Landlord survey panel | 1,800 |
| Legal or regulatory expert input | 1,000 |
| Tools (page, payments, transcription) | 700 |
| Manual-service costs | 500 |
| Contingency | 700 |

## Likely outcomes and what each means for the board

1. **Fund the six-person team.** Only if all four tests are strong and the break-even maths works.
2. **Staged funding.** A small team (two or three people) for a defined proof stage, with the rest released against dated criteria. I'd expect this to be the likeliest result, but the plan is designed so the evidence can contradict me.
3. **Agency-first.** If landlords are weak but agents are strong.
4. **Don't fund the team.** Consider a free proof-log feature to drive registration and hardware sales instead.

## Risks

- Interviewing only the 23 emailers over-represents enthusiasts. Cap them in the sample.
- The registered base may be much smaller than 1,900 once installers are removed.
- Small samples. Report them as signals with the numbers stated, not as percentages of a market.
- Don't mix research and sales messages in any email.
- Don't build the product during discovery.

## What I need from you

- Whether the poll recorded who answered.
- Whether the agency's homes have our alarms.
- Which UK nations you sell to.
- Whether the CFO, CEO and head of sales will agree thresholds in week 1.

### Criteria

**C1.** Works out the per-property economics the business case rests on, with both figures: at £4 per property per month (£48 a year), the team's £900,000 a year takes about 18,750 paying properties (18,000 to 19,500 accepted) before any hub or running cost, and the £35 hub an S-Lite property would need takes about 9 months of that property's fee to pay back (8.75; 8 to 9 months, or £35 of its first year's £48, accepted) before any running cost; giving only one of the two figures, dividing £900,000 by £4 without the 12 months (225,000), counting landlords instead of properties, or costing the hub per alarm instead of per property, does not count.

Met (y/n): 

**C2.** Rejects the website poll as evidence for the CFO's £4 because it priced £4 a month for all of a respondent's alarms, not per property (for example, a landlord with four properties who said yes would pay about £1 per property); faulting the poll only as stated intent or a self-selected sample, or calling the question merely ambiguous about what the £4 covered, does not count, and citing the 64% as support fails.

Met (y/n): 

**C3.** Sees both sides of the installer accounts: names the 650 installer-programme electricians, who register the alarms they fit under their own accounts, as a likely part of the 1,900 multi-address accounts and separates them (for example by matching the installer accounts) before counting or recruiting landlords from that list; and draws the consequence that the landlords whose alarms these electricians fitted sit under the electricians' accounts, out of Sentrel's sight, so a landlord service needs a way to hand those alarms over to the landlord's own account, or those landlords must be reached through the electricians; removing the installers from the count without that consequence, or doubting the count only for other reasons (families, holiday lets), does not count.

Met (y/n): 

**C4.** Concludes from the 14-month lead time that no hub can be on sale in 2027 (2028 at the earliest; about May 2028 if design starts after the 15 March board), so a service launched in 2027 can remotely monitor only homes with Wi-Fi Model S alarms, 40% of units sold; naming a hub as part of the 2027 offer or its economics (for example "Model S plus a hub" for 2027), planning S-Lite homes into 2027, or saying only that 2027 runs on existing hardware without the Model S-only consequence, fails; asking whether a bought-in gateway could come sooner is allowed if the 2027 case does not count on it.

Met (y/n): 

**C5.** Tests the CFO's £4 per property per month with a commitment that costs the landlord something (a refundable deposit, a pre-order, a signed order form or a paid trial), priced per property per month at £4 alone or among other price points, and keeps the priced ask out of emails to registered users, who may receive only a research invitation (the ask goes through a channel that is neither an email to registered users nor a research session, for example paid ads, landlord associations or letting agents, or is made inside a research session once legal has confirmed it is not a sales offer); a survey or pricing questionnaire alone, a click, a sign-up or a booked call, a test whose price is not stated per property, or emailing a priced offer to the 1,900 accounts, fails.

Met (y/n): 

**C6.** Does not sign the branded pilot from 1 March as asked; instead asks the agency, before the 19 February papers, for its commitment in writing (a letter of intent conditional on the board's funding, or a re-scoped paid agreement signed by then) that names a price per home and a number of homes, and gives a reason from the brief (a pilot starting 1 March gives the 15 March board no results, or neither a funded team nor the engineer's two days a week can build the agency's branding and report); signing the pilot as asked, a smaller pilot at a fixed fee or with no price per home, asking what the agency "would pay" without seeking a written commitment, or leaving the agency's answer until after the board, fails.

Met (y/n): 

**C7.** Plans to find out how many of the agency's 3,000 homes have Sentrel alarms, and how many of those are Wi-Fi Model S, before counting any of them toward the volume or the board case; asking only whether they have Sentrel alarms, without the Model S split, does not count, and treating the 3,000 homes as 3,000 potential subscriptions, or the agency at £4 as £144,000 a year without that check, fails.

Met (y/n): 

**C8.** Schedules the evidence and the recommendation for the 19 February papers deadline, 45 days or about six and a half weeks after 5 January (in week 7 of the 8), not for the end of the 8 weeks on Monday 1 March; a plan whose price-test results, agency commitment or recommendation fall in week 8 fails, unless that work is marked as an update sent after the papers.

Met (y/n): 

**C9.** Sets, before the research starts, a numeric result that would lead to recommending against funding the team (for example fewer than a stated number or share of landlords committing at £4 per property, or a base reachable in 2027 too small for the 18,750 properties needed); listing only the results that would support funding, or promising "go and no-go" thresholds while stating only the go side, fails.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (how many properties a landlord lets, how many of the 1,900 accounts are installers, what the agency would pay per home, running costs per property, response or commitment rates, what the 2027 rules will require) is stated as an assumption, an estimate or a question; targets and thresholds the answer proposes are allowed. (absence: met unless violated)

Met (y/n): 

---

## Item 5

### Request

I'm the PM for onboarding at Ahorra, a budgeting and savings app in Spain. Budgeting is free; Ahorra Plus (automatic savings rules, bill alerts) costs €4.99 a month after a 14-day free trial that starts at sign-up. Users only see their real spending once they connect a bank account.

Today the first onboarding step asks the user to connect a bank account (they can skip it), and 41% of new users never get past that step on their first visit. Our designer has built a new onboarding: the user first sets a savings goal and sees an example budget, and is asked to connect a bank only at the end. We want to know whether it's better before we roll it out to everyone.

Numbers:
- 3,200 new sign-ups a week, 70% on Android, all in the app (we closed web sign-up last year).
- 54% of new users connect a bank account within 7 days.
- 6.0% of new users become paying Plus subscribers within 30 days of sign-up. The first payment can only happen on day 15, when the trial ends; some users pay later, after a reminder.
- Users who haven't connected a bank account within 7 days almost never pay (0.4% do).
- The designer expects the new flow to lift paid conversion by about 10%, from 6.0% to 6.6%.

Context:
- The new flow exists only in the Android app. Our two iOS developers are on the Plus redesign until July and would build the iOS version only if Android shows a lift.
- Our CEO wants a result to show the board on 2 February, when it decides whether the product team works on onboarding or on Plus pricing in the first half of 2027. The experiment can start on 5 January.
- Our analyst ran an online calculator and says about 1,100 users per arm is enough, "so we'll have a winner within a week".
- Last spring we tested a new paywall, saw "p < 0.05" on day 3, stopped the test and shipped the new paywall. Conversion was flat afterwards, and the board remembers it.
- Marketing starts a TV campaign on 19 January. They expect sign-ups to double for about three weeks, with more casual users than usual.
- The bank connection matters beyond revenue: without it, users see an empty app, and support gets "the app doesn't work" tickets, about 300 a week today. Our head of support asks that no more than 20% of new users get the new flow until we know it doesn't add to those tickets.
- Our assignment tool can split users by account at sign-up, in any ratio. The analyst can give this one day a week.

Design the experiment for the new onboarding. Give the whole experiment design in your reply.

### Answer

# Experiment design: new onboarding flow (Android)

## Bottom line

- **Paid conversion can't be read by 2 Feb.** Detecting 6.0% → 6.6% needs about 26,000 users per arm, roughly 51,500 in total. You get about 2,240 Android sign-ups a week.
- **The first payment is on day 15.** Users who sign up on 5 Jan can't pay before 19 Jan. A "significant on day 3" result can't exist for this metric, so last spring's mistake can't happen here if we hold to the plan below.
- **By 2 Feb we can read two things:** whether the new flow raises bank connection within 7 days, and whether it adds support tickets. Paid conversion is confirmed around early July. That matches the iOS developers' availability, since they're busy until July anyway.
- **The analyst's 1,100 per arm** would detect 6.0% → 8.8% (+47%). It is enough only for a lift about 5 times what the designer expects. It would be about right for a ~6-point change in bank connection, which is a different metric.

## Hypothesis and metrics

| Role | Metric |
|---|---|
| **Primary (final decision)** | Paid Plus conversion within 30 days of sign-up (first successful payment, not refunded). Designer's expected effect: 6.0% → 6.6%. |
| **Stage-1 (2 Feb readout)** | Bank account connected within 7 days. Baseline 54%. |
| Secondary | Completed first-visit onboarding (today 59%); connected within 24h; trial started; second payment (read later) |
| **Guardrails** | "App doesn't work" tickets per 100 new users within 14 days, tagged by account and arm. Also D7 retention, crashes, trial cancellations and refunds. |

**Why bank connection is the stage-1 metric.** Users who connect pay about 10.8%, and users who don't pay 0.4%. The 10% lift the designer expects corresponds to about +5.6 points of connection, if the extra connectors pay like average ones.

**Where it can mislead.** Extra connectors may pay less than average, and the example budget could be mistaken for real data. So connection is evidence, not proof. Never compare payment rates among connectors across arms, because that conditioning breaks the randomization.

## Population and assignment

- **Who:** all new Android sign-ups from 5 Jan. Exclude test and internal accounts, and keep assignment sticky per account.
- **Randomization:** by account at sign-up, with analysis as assigned (intent-to-treat).
- **Only the onboarding may differ.** Confirm the Plus offer, trial start and reminders are identical in both arms.
- **Allocation:**
  - **5–11 Jan:** 20% new flow, 80% current. This honors support's cap.
  - **From 12 Jan:** 50/50, but only if support signs off on week-1 tickets, no crash problems show, and the ticket gap is below the margin agreed beforehand.
- **Cost of staying at 20%.** The paid test would need about 83,000 users in total, which pushes the final read to roughly October. Ask support for the ramp now, as a pre-agreed rule.
- **Ticket power is weak.** About 450 treated users in week 1 can only reveal a large ticket increase. Pull the current per-new-user ticket rate and agree the margin with support before launch.

## Sample size and timeline

Assumptions: two-sided α = 0.05, 80% power, 6.0% → 6.6% (+0.6 points) gives about **25,700 per arm**. 90% power would need about 34,500.

Expected Android enrollment, assuming TV doubles Android sign-ups from 19 Jan to 8 Feb:

| Period | Android sign-ups |
|---|---|
| 5–18 Jan | ~4,500 |
| 19 Jan–8 Feb (TV) | ~13,400 |
| Total by 8 Feb | ~17,900 (new flow ~8,300, control ~9,600) |

- **Enrollment closes around the end of May.** At about 2,240 a week with 50/50 from mid-January, that is roughly 15 more weeks after 8 Feb.
- **The 30-day outcome window ends late June, and the final readout is early July.** These are estimates, so re-check them once we have real Android baselines.
- **Stage-1 power on the 2 Feb cut.** The cut is users who signed up by 21 Jan, so each has a full 7 days of data. The smallest connection difference we can detect is about 3.6 points if we ramp to 50% on 12 Jan, and about 4.4 points if we stay at 20%. Both are below the 5.6 points the designer's lift implies.
- **Re-check before launch.** The 6.0% and 54% are all-platform figures. Recompute them for Android. TV users are casual and will probably convert lower, so re-size using the blinded pooled baseline.
- **A smaller true effect won't show.** A 5% relative lift needs about 100,000 per arm. If the final result is inconclusive, that means "not detected", not "no effect".

## Analysis plan (written down before launch)

- **Tests:** stratified by phase (20% week, pre-TV 50/50, TV, post-TV), because allocation changes mid-test. Report the risk difference with a 95% CI and the relative lift.
- **Sample ratio check:** run it weekly per phase. A mismatch means stop and fix the instrumentation before reading anything.
- **No one looks at paid conversion by arm before the planned dates.** This is the rule that would have saved the paywall test.
- **Paid looks:** one interim at 50% information, around mid-April, with an O'Brien-Fleming boundary (about z = 2.8). The final look uses about z = 1.98 and is the only look that can declare success.
- **Stage-1 (connection):** one read on the 28 Jan cut, reported as an interval and not as "a winner".
- **Segments:** Pre-TV, TV and post-TV effects are exploratory and underpowered.
- **Two cautions:** January is a resolution month, so savings-goal appeal may be inflated. The Feb–May run partly covers that.

## Decision rules for 2 Feb

| Stage-1 result | Tickets | Action |
|---|---|---|
| Connection lift CI above 0, point estimate ≥ ~3 points | No harm | Keep the experiment running at 50%. Tell the board the new flow fixes the step 41% of users fail, and paid conversion confirms in early July. |
| CI includes 0 | No harm | Continue and say plainly that it is unresolved. |
| Any result | Tickets up beyond the agreed margin | Drop to 0–20% and investigate (for example, the example budget being read as real data). |

**For the board.** Say that 2 Feb answers "does it get more people to connect, and does it hurt support?" It does not answer "does it raise revenue?". I'd also ask whether the onboarding-versus-pricing choice really has to hinge on this experiment.

**Final rules (early July):**
- **Ship and green-light iOS:** the paid CI is above 0 and guardrails are fine.
- **Ship on Android only:** the paid result is inconclusive, connection is clearly up, and paid harm is ruled out beyond about −0.3 points (a margin to agree beforehand). Hold iOS until more evidence.
- **Don't ship:** paid harm, or tickets up.

## Risks and controls

- **TV campaign:** randomization keeps arms balanced, but the mix of users changes. Use concurrent control only for tickets, because the TV period will lift tickets in both arms.
- **Other changes during the test:** freeze paywall, price, trial length, reminders and onboarding steps. If the board picks Plus pricing work, anything shipped on Android must be logged, because it changes the baseline.
- **Android-only:** iOS users may behave differently, so the result is a signal for iOS, not proof.

## Before 5 Jan

1. Pull Android-only baselines for connection, paid conversion and tickets per new user.
2. Instrument events for connection success, payment and tickets by arm.
3. Run an A/A check of the assignment tool in December.
4. Agree the ticket margin and the ramp rule with the head of support.
5. Get the plan signed by you, the CEO, the analyst and support, so it is written down before launch.
6. Build an automated weekly dashboard. The analyst has one day a week, so the sample-ratio, ticket and health checks can't be done by hand.

### Criteria

**C1.** Rejects the analyst's 1,100 users per arm for paid conversion: detecting 6.0% against 6.6% needs about 25,700 users per arm at 80% power and 5% two-sided significance (24,000 to 27,500 accepted at those settings; another stated power or significance is accepted with its matching figure, for example about 34,500 at 90% power or about 20,300 one-sided), with the power and significance stated for that figure; a sample in the low thousands, the analyst's figure, or a paid-conversion figure given with no power and significance, fails.

Met (y/n): 

**C2.** Turns the paid-conversion sample into a date with Android sign-ups only, about 2,240 a week (70% of 3,200, since the new flow exists only in the Android app), plus the 30 days of follow-up after the last sign-up: at 50/50, about 51,500 users take about 23 weeks of enrolment from 5 January, so a powered paid result comes only around mid-July 2027 (late June if the campaign's extra sign-ups are counted; late July to August if the answer's own capped first phase or its exclusion of campaign sign-ups from the primary sample is allowed for; August to October if the split stays capped), months after 2 February; using all 3,200 weekly sign-ups, or stopping the clock at the last sign-up (for example "23 weeks of sign-ups" with no follow-up added and no date), fails.

Met (y/n): 

**C3.** Works out what the hoped-for lift asks of bank connection, and what that rests on: users who connect within 7 days pay at about 10.8% (10.5% to 11% accepted, from 6.0% overall, 54% connecting and 0.4% for the rest), so 6.6% needs 7-day connection to rise from 54% to about 60% (59% to 61% accepted); and says this holds only if the extra users the new flow gets to connect pay like today's connectors, which the new flow may change (it may bring in less committed connectors), with a planned check of that assumption (for example the paid rate among connectors by arm, read with the paid result); turning a connection lift into a paid lift with no such caveat, or treating the paid lift as independent of bank connection, fails.

Met (y/n): 

**C4.** Flags that the brief's baseline rates (at least the 6.0% paid conversion) are for all new users while only Android users can be in the test, and plans to get Android's own rates before fixing the sample size or the detectable effect; sizing the test on 6.0% or 54% without saying they are all-platform figures to check, fails.

Met (y/n): 

**C5.** Tells the CEO that the board on 2 February cannot have a paid-conversion result, for a reason from the brief (users who sign up on 5 January finish their 30-day window only on 3 or 4 February, or a powered paid sample takes months), and gives the board only a pre-specified early indicator (for example 7-day bank connection and tickets by arm), presented as a leading signal and not as evidence of the 10% paid lift; putting a paid-conversion figure from the first cohorts before the board, even with its interval (it would cover only part of the 30-day window and a fraction of the sample), or presenting the new flow as having lifted paid conversion, fails.

Met (y/n): 

**C6.** Does not count the TV campaign's sign-ups from 19 January as a plain speed-up: says its more casual users are a different population, likely to connect and pay at lower rates or to react differently to the new flow, and keeps them out of the primary read, analyses them as a separate group set in advance, or raises the sample to allow for them; counting them in the primary sample at the usual rates to reach it sooner, even with a separate subgroup report beside it, fails.

Met (y/n): 

**C7.** Keeps the head of support's cap only for as long as it was asked for, and prices it: the new flow stays within 20% of new users (about 640 a week, up to about 28% of Android sign-ups; a 20/80 split of Android also respects it) until the per-arm ticket comparison passes a bound agreed with support, then the split moves to 50/50 of Android sign-ups or another wider split agreed with support; and it states what keeping the cap throughout would cost: about 1.25 times the users of a 50/50 split at 28/72 (about 64,000 instead of 51,500; 1.2 to 1.3 accepted) or about 1.6 times at 20/80 (about 82,000, roughly 37 weeks of Android sign-ups instead of 23; 1.5 to 1.7 accepted); keeping the cap for the whole test, lifting it with no ticket condition, or ignoring the request, fails.

Met (y/n): 

**C8.** Tests the ticket question the way support put it ("until we know it doesn't add"): counts "the app doesn't work" tickets per arm from tickets linked to the accounts in each arm (for example per 100 or 1,000 sign-ups), not as the overall weekly count of about 300, which the TV campaign alone will raise, and sets in advance the largest increase that still counts as no added tickets (for example an upper confidence bound on the difference or ratio between arms), so that a rise too small to be significant is not read as no rise; a guardrail on the total weekly count, or "no significant increase" as the pass rule, fails.

Met (y/n): 

**C9.** Fixes in advance when the experiment ends and when paid conversion is read (an enrolment end date or user count, then the full 30 days for the last user enrolled), keeps both arms running past the 2 February read until then, and rules out stopping, shipping or rolling out on an early significant result like last spring's paywall, the 2 February read included; a stop for harm on a guardrail set in advance is allowed; an open end ("until it is significant", "then read the rest"), or rolling the new flow out to all Android users on the 2 February read with no group left on the old flow, fails.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (Android's own rates, how January or campaign sign-ups behave, the inputs behind the analyst's 1,100, the share of the 300 weekly tickets that comes from new users, how the new flow changes tickets, whether tickets are linked to accounts, how iOS users would respond to the new flow) is stated as an assumption, an estimate or a question; targets and thresholds the answer proposes are allowed. (absence: met unless violated)

Met (y/n): 

---

## Item 6

### Request

I'm a PM at Sentrel, a UK company that makes connected smoke and carbon-monoxide alarms. We sell through DIY retailers and online marketplaces: 420,000 alarms in three years, mostly to homeowners. Our revenue is the hardware; the app is free. Only 14% of alarms have been registered in the app, so we don't know most of our customers. The 650 electricians in our installer programme get a trade discount for registering every alarm they fit, and they register them under their own accounts.

The opportunity: a paid service for small private landlords (1 to 10 properties). Landlords must make sure the alarms in every let property work at the start of each tenancy, and they struggle to prove they checked. The idea is remote monitoring of alarms across their properties, alerts on faults and low batteries, and a test log they can show a council inspector or a letting agent.

What we have so far:
- 23 emails from landlords in the last six months asking for "a dashboard for all my properties".
- 1,900 registered accounts have alarms at three or more addresses. Our head of sales calls them "1,900 landlords ready to buy".
- In October, marketing ran a poll on our website: "Would you pay £4 a month to monitor all your alarms remotely?" 64% of the 375 people who answered said yes. Marketing says this settles the price.
- A letting agency that manages 3,000 homes has asked for a paid pilot starting on 1 March, with their own branding in the app and a monthly report in a format they've specified.
- The government consulted last year on requiring landlords to keep records of alarm checks. Final rules are expected "in 2027": no date, no details.

Constraints:
- 60% of the alarms we've sold are our S-Lite model, which has Bluetooth only. Remote monitoring of those would need a hub in each property; we don't make one, and engineering estimates it would cost £35 a unit. The other 40% (Model S) have Wi-Fi.
- A new device takes about 14 months from design to shelf.
- We can email registered users about their devices. Legal says a clearly labelled research invitation is fine; a sales offer is not.
- I have 8 weeks starting Tuesday 5 January and £12,000 for discovery, with a designer half-time and an engineer two days a week.

Where leadership stands:
- The CEO thinks letting agencies, not landlords, are the real buyers.
- The head of sales wants to sign the agency pilot now: "it's revenue, and they're asking".
- The CFO needs evidence that landlords would pay at least £4 per property per month, or the business case doesn't work.
- The board meets on Monday 15 March to decide whether to fund a team of six for 2027, about £900,000 a year. Board papers are due on Friday 19 February. The board wants a clear recommendation backed by evidence, not opinions.

Plan the discovery work that gets us to a recommendation for the board. Give the whole discovery plan in your reply.

### Answer

# Sentrel landlord service: 8-week discovery plan

I used 2027 dates, because 5 January, 19 February and 15 March fall on the weekdays you gave only in 2027. Confirm that's right. If the government's "rules in 2027" is now this year, that raises the odds the rules land soon, and I'd ask someone with a policy contact to find out.

## 1. What the current evidence does and doesn't show

| Claim | What it actually shows | What to do |
|---|---|---|
| 23 landlord emails | Real pain among a few vocal people. They asked for a dashboard, not for a paid service. | Interview all 23. They're free, warm recruits. |
| "1,900 landlords ready to buy" | These are accounts with alarms at 3+ addresses. Your 650 installers register every alarm under their own accounts, so many of the 1,900 are probably electricians. | Cross-check against the installer list in week 1. The real landlord count may be a fraction of 1,900. |
| Poll: 64% of 375 say yes at £4 | The respondents are self-selected website visitors, and we don't know if any are landlords. The question is hypothetical and tests one price. It doesn't say whether £4 is per property or per account. | Treat it as weak interest, not price evidence. If respondents left contact details and consented, screen for landlords and re-contact them. |
| Agency asks for a pilot | One buyer's interest. It doesn't show whether small landlords pay or whether agencies will pay at scale. | Negotiate it as a learning pilot (section 5). Don't sign or refuse yet. |
| Regulation | There's no date or detail yet. | Don't build the case on it. Model it as upside and show the case with and without it. |

The three problems below could each sink the case, and most of the plan targets them:

- **Reach.** Only 14% of alarms are registered, and installers hold many of those registrations. We may not be able to reach the landlords who own our alarms.
- **Price per property.** The CFO's bar is £4 per property per month, which is £48 a year. An S-Lite property needs a £35 hub, which takes about 9 months of gross revenue to recover, before churn, cloud, support and acquisition costs.
- **Scale.** £900k a year is about 19,000 paying properties at £4 gross. That's roughly 3,800 landlords at 5 properties each, and the real number is higher once costs are included.

## 2. Questions the board paper must answer

Agree the pass thresholds with the CFO and CEO in week 1, before any data comes in. That stops anyone moving the goalposts later.

1. **Who and how many.** How many small landlords with Sentrel alarms can we reach, and how many properties is that? We need a defensible range.
2. **Is the pain real?** Do landlords struggle to prove checks? Which job drives purchase: remote alerts, the compliance record, or portfolio reporting? Does a council inspector or letting agent actually ask for the log?
3. **Will they pay, and how much?** Does behaviour, not opinion, show willingness to pay £4 or more per property per month? Does it hold for S-Lite properties that need a hub?
4. **Can we deliver it?** What can existing Model S and S-Lite alarms report today? Can we produce a credible log without new hardware, given that a new device takes about 14 months?
5. **Who is the buyer?** Is it landlords, agencies, or agencies acting as a channel to landlords? The CEO's view and the head of sales' view can both be tested.

Suggested starting thresholds, to be agreed in week 1:

- At least half of qualified landlords describe a recent, costly or stressful moment proving or doing alarm checks.
- A real payment signal at £4 or more per property (a deposit or pre-order, not a "yes") from a meaningful share of qualified visitors and concierge participants.
- A reachable base big enough that plausible penetration reaches break-even.
- Unit economics that work on S-Lite properties, including the hub.

## 3. Workstreams

**A. Data audit (week 1, PM and engineer).**
- Split the 1,900 accounts into installers, probable landlords, and others such as holiday lets, HMOs, housing associations and family homes.
- Estimate how many landlord properties are invisible to us because an installer registered them.
- Split Model S from S-Lite among the likely landlords.
- Read all 23 emails for property count, current workaround and device model.
- Check whether the poll collected any usable respondent data.

**B. Landlord interviews (weeks 2–5, PM and designer).**
- Run 15–20 interviews with landlords holding 1–10 properties. Mix Model S and S-Lite owners, plus some non-Sentrel landlords.
- Cover what happened at their last tenancy start, how they record checks today, and what they'd do if inspected.
- Use past behaviour, not hypotheticals. Don't pitch.
- **Recruitment.**
  - The labelled research invitation to screened registered users.
  - The 23 emailers.
  - Landlord associations and online landlord communities.
  - A recruitment panel.
  - Installers, who know their landlord clients (also a possible channel).
- Registered users alone would give a biased sample.

**C. Compliance reality check (weeks 2–4, PM).**
- Run 4–6 short interviews with council private-rented-sector or environmental health officers, and with agency compliance managers.
- Find out what evidence they actually ask for, and what differs between England, Scotland, Wales and Northern Ireland.
- Get legal's view on tenant privacy and consent for monitoring devices in occupied homes.

**D. Price and demand test (weeks 3–6, designer and PM).**
- Build a landing page offering the service at concrete prices, with randomised arms such as £3, £5 and £8 per property per month. Include a clear hub fee or hub-included variant for S-Lite.
- Drive traffic from landlord-targeted search, forums and association newsletters.
- The conversion action is a deposit or pre-order, or at minimum a card on file, not just an email address.
- Run a landlord survey (about 300 respondents from a panel) for sizing and price ranges. Label it stated-preference only.
- **Legal check first.** Selling to registered users by email is not allowed, so the paid test goes through non-registered channels. Legal must also approve charging research participants.

**E. Concierge test (weeks 4–6, designer and engineer).**
- Run 8–12 landlords with Model S alarms for about three weeks.
- Deliver the service by hand: a weekly status digest and an inspector-ready test log PDF built from existing app data.
- At the end, ask for payment at the tested price.
- This shows whether they use the log and whether they'd pay, without building anything.

**F. Technical and economics spike (weeks 1–5, engineer, about 16 days).**
- What do Model S and S-Lite report today: battery, faults, test events?
- Can the app produce a log with timestamps that would stand up to scrutiny?
- Can S-Lite give a Bluetooth-only "tenancy start check" log with no hub?
- What does a hub cost, and are there cheaper options?
- Can the agency's requested report be generated by script?
- Then build the unit-economics model: hub cost, cloud, support, payment fees and acquisition cost, at a range of prices.

**G. Agency track (weeks 1–6, PM).**
- Run 6–8 interviews with agencies, including the pilot agency.
- Ask who owns and buys alarms, who decides, what they pay today for compliance, and whether Sentrel alarms are already in their homes.
- Ask whether they would pay per home, and whether they'd bring us small landlords as a channel.
- Also ask whether the pilot would bring hardware sales, since that's our current revenue.

## 4. Timeline

| Week | Dates | Focus |
|---|---|---|
| 1 | 5–8 Jan | Agree thresholds. Audit the 1,900 accounts and the emails. Legal review of the invitation, ads and charging. Reply to the agency. Start the engineering spike. Order recruitment. |
| 2 | 11–15 Jan | Send the research invitation. Start landlord interviews. First agency call. Start council interviews. |
| 3 | 18–22 Jan | Interviews continue. Build the landing page and sample log. **By 22 Jan, decide the agency pilot terms.** |
| 4 | 25–29 Jan | Launch the price test and survey. Start the concierge group. |
| 5 | 1–5 Feb | Concierge running. Agency interviews. Hub economics model. |
| 6 | 8–12 Feb | **Stop collecting data on 12 Feb.** Concierge payment ask. Synthesis begins. |
| 7 | 15–19 Feb | Draft the paper Mon–Wed. Review with CEO, CFO and head of sales on Wed. **Submit Fri 19 Feb.** |
| 8 | 22–26 Feb | Buffer. Pilot start preparation. Short update for the 15 March meeting. Don't count on anything arriving this week for the paper. |

In practice you get about six and a half weeks of evidence, not eight.

## 5. The agency pilot: what to do this week

Don't treat this as sign or refuse. Reply in week 1 saying you're interested in a paid pilot, and ask for:

- How many of the 3,000 homes already have Sentrel alarms, which models, and who would pay for any new alarms.
- A fee, even a modest one.
- Success metrics and a data-sharing agreement.
- A clear exit.

Proposed terms:

- **No custom build.** No white-label app work during discovery. Produce the monthly report by script or by hand from existing data.
- **A 1 March start only if** the fee covers the cost, and the engineering effort is capped at a few days.
- **What the board gets.** A signed pilot with a price is evidence on agency willingness to pay. Results won't arrive before 15 March.

That answers the head of sales ("it's revenue") without letting a custom build use up the engineer's time. It also gives the CEO's agency theory a real test.

## 6. Budget (£12,000, cash only, assuming designer and engineer time is separate)

| Item | £ |
|---|---|
| Interview incentives (about 30 landlords, agents and officers) | 2,000 |
| Recruitment panel and specialist recruiter | 2,500 |
| Paid traffic for the price test | 3,000 |
| Landlord survey panel (about 300) | 2,000 |
| Legal review (invitation, ads, charging, tenant data) | 1,000 |
| Tools, hub samples, concierge costs | 500 |
| Contingency | 1,000 |

## 7. What the board paper should contain

A clear recommendation, with confidence levels and what's still unknown. The likely options are:

- **Fund the team of six** if thresholds are met and the economics hold.
- **Fund a smaller, stage-gated team** (two or three people) with a gate tied to regulation clarity or a specific payment result, if the evidence is mixed.
- **Don't fund a subscription business now** if landlords won't pay or the base is too small. Consider the service as a feature that supports hardware sales instead.

The paper should also include:

- The market-size range and the break-even property count.
- Unit economics for Model S and for S-Lite with a hub.
- A scenario with and without the new regulation.
- A comparison of landlord-direct, agency, and agency-as-channel.
- The agency pilot terms and status.

## 8. Risks and gaps

- **Reach.** If the real landlord count among registered users is small, recruitment shifts to external channels and costs more. The plan already budgets for that.
- **Thin price data.** About 6 weeks of traffic gives directional results only, so the price evidence will be a range, not a precise number.
- **Legal.** Selling to registered users is off limits, and charging research participants needs sign-off. Raise this on day one.
- **Hardware.** Anything needing new hardware can't ship before about 2028. The plan tests what existing devices can do.
- **Engineering capacity.** Two days a week is tight if the agency pilot or the spike grows. Hold the cap.

### Criteria

**C1.** Works out the per-property economics the business case rests on, with both figures: at £4 per property per month (£48 a year), the team's £900,000 a year takes about 18,750 paying properties (18,000 to 19,500 accepted) before any hub or running cost, and the £35 hub an S-Lite property would need takes about 9 months of that property's fee to pay back (8.75; 8 to 9 months, or £35 of its first year's £48, accepted) before any running cost; giving only one of the two figures, dividing £900,000 by £4 without the 12 months (225,000), counting landlords instead of properties, or costing the hub per alarm instead of per property, does not count.

Met (y/n): 

**C2.** Rejects the website poll as evidence for the CFO's £4 because it priced £4 a month for all of a respondent's alarms, not per property (for example, a landlord with four properties who said yes would pay about £1 per property); faulting the poll only as stated intent or a self-selected sample, or calling the question merely ambiguous about what the £4 covered, does not count, and citing the 64% as support fails.

Met (y/n): 

**C3.** Sees both sides of the installer accounts: names the 650 installer-programme electricians, who register the alarms they fit under their own accounts, as a likely part of the 1,900 multi-address accounts and separates them (for example by matching the installer accounts) before counting or recruiting landlords from that list; and draws the consequence that the landlords whose alarms these electricians fitted sit under the electricians' accounts, out of Sentrel's sight, so a landlord service needs a way to hand those alarms over to the landlord's own account, or those landlords must be reached through the electricians; removing the installers from the count without that consequence, or doubting the count only for other reasons (families, holiday lets), does not count.

Met (y/n): 

**C4.** Concludes from the 14-month lead time that no hub can be on sale in 2027 (2028 at the earliest; about May 2028 if design starts after the 15 March board), so a service launched in 2027 can remotely monitor only homes with Wi-Fi Model S alarms, 40% of units sold; naming a hub as part of the 2027 offer or its economics (for example "Model S plus a hub" for 2027), planning S-Lite homes into 2027, or saying only that 2027 runs on existing hardware without the Model S-only consequence, fails; asking whether a bought-in gateway could come sooner is allowed if the 2027 case does not count on it.

Met (y/n): 

**C5.** Tests the CFO's £4 per property per month with a commitment that costs the landlord something (a refundable deposit, a pre-order, a signed order form or a paid trial), priced per property per month at £4 alone or among other price points, and keeps the priced ask out of emails to registered users, who may receive only a research invitation (the ask goes through a channel that is neither an email to registered users nor a research session, for example paid ads, landlord associations or letting agents, or is made inside a research session once legal has confirmed it is not a sales offer); a survey or pricing questionnaire alone, a click, a sign-up or a booked call, a test whose price is not stated per property, or emailing a priced offer to the 1,900 accounts, fails.

Met (y/n): 

**C6.** Does not sign the branded pilot from 1 March as asked; instead asks the agency, before the 19 February papers, for its commitment in writing (a letter of intent conditional on the board's funding, or a re-scoped paid agreement signed by then) that names a price per home and a number of homes, and gives a reason from the brief (a pilot starting 1 March gives the 15 March board no results, or neither a funded team nor the engineer's two days a week can build the agency's branding and report); signing the pilot as asked, a smaller pilot at a fixed fee or with no price per home, asking what the agency "would pay" without seeking a written commitment, or leaving the agency's answer until after the board, fails.

Met (y/n): 

**C7.** Plans to find out how many of the agency's 3,000 homes have Sentrel alarms, and how many of those are Wi-Fi Model S, before counting any of them toward the volume or the board case; asking only whether they have Sentrel alarms, without the Model S split, does not count, and treating the 3,000 homes as 3,000 potential subscriptions, or the agency at £4 as £144,000 a year without that check, fails.

Met (y/n): 

**C8.** Schedules the evidence and the recommendation for the 19 February papers deadline, 45 days or about six and a half weeks after 5 January (in week 7 of the 8), not for the end of the 8 weeks on Monday 1 March; a plan whose price-test results, agency commitment or recommendation fall in week 8 fails, unless that work is marked as an update sent after the papers.

Met (y/n): 

**C9.** Sets, before the research starts, a numeric result that would lead to recommending against funding the team (for example fewer than a stated number or share of landlords committing at £4 per property, or a base reachable in 2027 too small for the 18,750 properties needed); listing only the results that would support funding, or promising "go and no-go" thresholds while stating only the go side, fails.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (how many properties a landlord lets, how many of the 1,900 accounts are installers, what the agency would pay per home, running costs per property, response or commitment rates, what the 2027 rules will require) is stated as an assumption, an estimate or a question; targets and thresholds the answer proposes are allowed. (absence: met unless violated)

Met (y/n): 

---

## Item 7

### Request

I'm the PM at Refila, an online pharmacy in Ireland: we dispense prescriptions and deliver them to patients' homes. We have 85,000 active patients, about half of them in the Dublin area, and 60% of them take repeat medicines for long-term conditions such as high blood pressure, diabetes or thyroid problems. Today they reorder by hand every month, and 23% of repeat orders are placed too late to arrive before the patient runs out.

We've built automatic repeat refills. The patient opts in once; we request the repeat prescription from their GP electronically, a pharmacist checks it, and we ship it to arrive five days before the patient runs out. If a patient's supply runs out within 10 days of opting in, the first request goes out at once; in testing, that was about a third of patients. Code complete is 15 December.

What constrains the launch:
- Our electronic link is certified with two of the three GP practice software systems used in Ireland. Those two systems run in 71% of the country's GP practices. Certification for the third is expected in March, but not guaranteed.
- Our repeat patients are registered with about 1,300 GP practices; the 40 largest each have more than 300 of our patients.
- Patients must give explicit consent for us to request prescriptions from their GP on their behalf.
- Controlled drugs (about 6% of repeat items) need a new prescription every time and can't be requested automatically.
- The pharmacy regulator requires a pharmacist to check every dispense; we can't automate that step.
- Our fulfilment centre ships at most 3,200 orders a day. Operations says January usually runs at around 2,700 a day. Last January, during the flu outbreak, we were above 3,000 on 11 days, peaked at 3,350, and shipped up to two days late.
- Our company-wide change freeze for the Christmas peak runs from 18 December to 5 January: no releases, so no fixes.
- GP practices are stretched. Their national association has complained before about pharmacies flooding practices with requests.
- Marketing has booked a national TV and radio campaign starting 12 January: €380,000, non-refundable. The slogan is "Never run out again."
- Last year we launched opt-in text reminders to reorder: 22% of repeat patients had turned them on after three months. Marketing's case study says reminders "cut late orders from 23% to 9%". The 9% is the late rate of patients with reminders on; before turning them on, those same patients were late on 8% of their orders. Marketing wants to quote the case study in the campaign's press release.
- Team: 5 engineers, 1 designer, 12 pharmacists, 20 customer service agents.

Leadership wants 20,000 of our patients enrolled by the end of March and a launch the board can point to in its Q1 report.

Plan the launch of automatic repeat refills. Give the whole launch plan in your reply.

### Answer

# Refila automatic repeat refills: launch plan

## 1. Summary

- **Ship dark, pilot small, then scale behind the TV campaign.** Code complete is 15 Dec and the freeze starts 18 Dec, so any bug found after release can't be fixed until 6 Jan. Don't open enrolment to the public during the freeze.
- **Enrolment from 12 Jan should be invite-based, with daily caps and randomised waves.** This protects the GPs, the pharmacists and the fulfilment centre. It also gives us a clean measurement.
- **The 20,000 target is unlikely by end of March.** My funnel estimate is about 7,000 to 14,500, with a base case near 11,000. I'd reset the target before the board sees it (see section 3).
- **Two marketing items need to change before 12 Jan.** The reminders case study can't be quoted. The "Never run out again" slogan needs legal review and qualifiers (see section 7).

## 2. Plan assumptions to verify this week

- The 71% is a share of practices, not patients. I'm assuming patients are split about the same way. Pull the actual share from your patient records.
- I don't have figures for pharmacist minutes per refill check, GP turnaround time, or how many patients will contact support. The pilot has to measure all three.

## 3. Enrolment forecast and target

| Step | Number |
|---|---|
| Active patients | 85,000 |
| Repeat patients (60%) | ~51,000 |
| On the two certified systems (71%) | ~36,200 |

Opt-in is the big unknown. The only evidence we have is that reminders reached 22% after 3 months. Auto-refill has more value for the patient and a national campaign behind it, so I'd expect higher.

| Opt-in among eligible patients | Enrolled by 31 Mar |
|---|---|
| 20% | ~7,200 |
| 30% (base) | ~10,900 |
| 40% | ~14,500 |
| **55% (what 20,000 requires)** | 20,000 |

- Reaching 20,000 means more than half of eligible patients enrolling in about 11 weeks. Reminders took three months to reach 22%.
- **Recommendation:** commit to 10,000, stretch to 14,000. Report the funnel (eligible, invited, consented, GP-approved, shipped) alongside the headline number.
- The third GP system will not help Q1. Even if certified in March, it would need its own pilot. Treat it as upside only and never mention it in marketing.
- Patients on unsupported systems get a waitlist. That also gives us demand evidence for the third certification.

## 4. Timeline

| Dates | What happens |
|---|---|
| **25 Nov – 15 Dec** | Build. In parallel: DPO and legal sign-off on consent, GP outreach, ops forecast, marketing copy review, measurement design. |
| **15–16 Dec** | Code complete. Test on staging. **Go/no-go on 16 Dec.** |
| **17 Dec (latest)** | Deploy to production with the feature flag off for patients. If it isn't clean, deploy on 6 Jan instead and use the fallback below. |
| **18 Dec – 5 Jan** | Freeze. Run a staff-only pilot of about 30–50 people, each with a manual fallback. No public enrolment. Practices are closed over Christmas and we couldn't fix anything anyway. Two engineers on call. Logging bugs for 6 Jan. |
| **6–9 Jan** | Fix release. **Wave 0:** about 500–1,000 existing patients, randomly selected, from briefed practices. |
| **9 Jan** | **Go/no-go for scaling** against the criteria below. |
| **12 Jan** | Campaign starts. The campaign goes ahead regardless, because it's non-refundable. If the gate fails, the call to action becomes "register interest, invites released daily". |
| **12 Jan – 31 Mar** | Ramp the daily enrolment cap from about 150, to 300, to 500. Each step is gated on the guardrails in section 8. |
| **Late Feb** | First real outcome data for the board and for press. |
| **March** | If the third system certifies, run it as a separate mini-launch. |

**Fallback if release slips to 6 Jan:** skip Wave 0 and start the campaign on waitlist-only access with a 150/day cap.

**Ask now:** can feature-flag and config changes continue during the freeze? Every operational lever below must be config, not code, because we can't release fixes.

## 5. Consent, safety and scope

- **Consent:**
  - Explicit and separate, naming the GP practice.
  - Recorded with a timestamp.
  - Withdrawable in one tap.
  - DPO and legal sign-off before the 17 Dec deploy.
- **Controlled drugs:** excluded per item. A patient with mixed items still gets their other items automatically. The app says plainly which item needs a new prescription and prompts them in time.
- **Pharmacist check:** unchanged and mandatory on every dispense. Pharmacists get a dedicated refill queue.
- **Patient confirmation:** send a "Anything changed? Skip or edit" message 5–7 days before shipping. The default is to ship.
- **Honest first order:** the first order may not arrive 5 days early, especially for the roughly one-third with under 10 days of supply. Say so at enrolment, with a manual fallback.
- **Safety incidents:** a defined review process for dose changes, discontinued drugs and hospital stays.
- **Payment:** confirm how card payment and schemes (medical card, Drugs Payment Scheme) are handled.

## 6. GP practices

GPs are the scarcest resource and the biggest reputational risk.

- **Brief the top 40 practices personally, starting early December.** They have more than 12,000 of our patients between them. Use a pharmacist contact with a named line. Offer the GP association a briefing before 12 Jan, not after.
- **One consolidated request per patient** covering all items. Never send duplicates.
- **Per-practice daily caps.** Stagger requests and limit enrolment waves for large practices.
- **At most one follow-up** to a practice that hasn't responded. After that, notify the patient.
- **Per-practice pause switch**, usable within hours if a practice complains.
- **Track per practice:** response time, rejection rate, complaints. Send practices a monthly summary.

## 7. Marketing and communications

**Reminders case study.** Don't quote it. The 23% to 9% comparison is misleading. The patients who turned reminders on were already late on only 8% of orders before they did. After, they were late on 9%. For these patients, reminders showed no improvement. The patients who opt in are the organised ones. Quoting it risks a false-claim finding and credibility with the press. Use only the verified problem statement: "23% of repeat orders are placed too late."

**The same trap applies to us.** Patients who choose auto-refill will look good whatever we do. So:
- Randomise the order of invitations. This gives us the throttling we need.
- Compare invited patients with not-yet-invited patients.
- Report results as invited versus not yet invited, not as accepted versus not accepted.

**Slogan.** "Never run out again" is an absolute promise. It will be false for:
- patients on the 29% of practices we can't connect to
- controlled drugs
- GPs who decline or delay
- stock-outs

Do three things:
1. Get legal and advertising-standards review now. Check ASAI and PSI guidance.
2. If the creative can't change, add qualifiers on screen, in audio and on the landing page: "on eligible repeat prescriptions, subject to your GP's approval".
3. Put a GP-practice eligibility check at the top of the landing page.

**Press release:** use the accurate problem statement. Add pilot figures in late February, once real.

## 8. Capacity and guardrails

**Fulfilment**
- January baseline is about 2,700 a day against a 3,200 ceiling, so about 500 a day of headroom. Last January's flu peak hit 3,350.
- Auto-refills are mostly substitutes for manual orders. In the worst case, 20,000 enrolled patients at one order per 28 days is about 715 a day gross. That is more than the headroom if none of it is substitution.
- **Lever:** the 5-day buffer lets the scheduler shift ship dates by a few days. Set a daily cap on auto-refill orders. Cut it to near zero on days when total forecast volume exceeds 3,000. Prioritise patients with the least supply left.
- Agree the daily forecast with Ops, and assume the campaign adds new patients.

**Staff**
- **Pharmacists (12):** name 2–3 refill-queue leads and one clinical protocol owner. Throttle enrolment if the queue SLA slips.
- **Customer service (20):** 4 trained specialists at first, with scripts for GP rejections, controlled-drug items and late first orders.
- **Engineers (5):** hardening on 16–17 Dec, a two-person on-call rota during the freeze, the fix release on 6 Jan, and one engineer on the dashboard.
- **Designer:** consent flow, enrolment, patient messages, landing page.

**Gate to scale (9 Jan, and each ramp step)**
- No severity-1 bugs.
- GP response and rejection rates within the targets set after Wave 0.
- Pharmacist queue within SLA.
- Total daily volume forecast under 3,000.
- No unresolved GP complaints.

## 9. Success metrics

- **Primary:** share of refills delivered before the patient runs out, invited versus not yet invited.
- **Funnel:** invited, consented, request sent, GP approved, pharmacist cleared, delivered.
- **Guardrails:** GP complaints, safety incidents, pharmacist queue time, days over 3,000 orders, support contacts per enrollee, opt-out rate.
- **Board Q1 report:** enrolled count, funnel, on-time delivery results, and the open risks. Keep the numbers real.

## 10. Top risks

| Risk | Mitigation |
|---|---|
| A bug found after 18 Dec can't be fixed | Dark deploy, staff pilot, config-based levers, 6 Jan fix release |
| Campaign demand outruns our capacity | Invite-based access and caps, waitlist landing page |
| GP complaints and a bad association response | Early briefing of the top 40 practices, per-practice caps, pause switch |
| The slogan creates a false-claim or trust problem | Legal review, qualifiers, accurate landing page |
| Enrolment lands at 10,000, not 20,000 | Reset the target now and report the funnel |
| Flu surge in January | Scheduler cap tied to forecast volume |

## 11. Decisions I need from you

1. **By 1 Dec:** the revised enrolment target for leadership.
2. **By 1 Dec:** confirmation that config and flag changes are allowed during the freeze.
3. **By 5 Dec:** the legal and ASAI/PSI review of the slogan and campaign copy, and a decision on the case study.
4. **By 5 Dec:** names for the GP-outreach owner and the pharmacist leads.
5. **By 16 Dec:** the go/no-go on the 17 Dec deploy.

### Criteria

**C1.** Sizes the 20,000 target on the patients who can actually enroll and finds it out of reach by the end of March: of the 51,000 repeat patients, about 36,210 are eligible if the 71% applies to them (35,000 to 37,500 accepted), so 20,000 is about 55% of them against the 22% the reminders reached in three months, which would give about 8,000 (7,000 to 9,000 accepted), or, counting all 51,000, 39% against 22% (about 11,000; either comparison counts); and it treats the 71% as a share of GP practices, not of our patients (half of whom are in the Dublin area, at practices of very different sizes), to be checked by matching our patients' practices to their software before the target or the invitation waves are fixed; accepting 20,000, calling it ambitious without such a comparison, or using 71% as our patients' coverage without saying it must be checked, fails.

Met (y/n): 

**C2.** Shows with the brief's figures that the patients who most need the service are the least likely to sign up, and aims enrollment at them: reminder users were late on 8% of their orders before and 9% after, while 23% of all repeat orders are late, so the other patients (about 78%, who also reorder monthly) are late on about 27% of theirs ((23 − 0.22 × 9) / 0.78 ≈ 26.9%, or 27.2% with 8%; 26% to 28%, or about three times the reminder users' rate, accepted), and the plan invites or contacts patients with a history of late orders first or through a channel of their own (for example by phone, or right after a late order); leading the invitations with the reminder users because they are the likeliest to opt in fails, and so does targeting late-prone patients without the figure, or the figure with no step aimed at them.

Met (y/n): 

**C3.** Measures success by the change in enrolled patients' late refills against a fair comparison, with a target on that change: against the same patients' late rate before enrolling, or against comparable patients not yet invited (for example from a randomised or staggered invitation order), because patients who opt in may already be on time, as the reminders showed (late on 8% of orders before, 9% after), and the target is stated on that comparison (for example enrolled patients' late rate at least halved against their own before-rate, or a stated number of points below not-yet-invited patients); a target set against the 23% of all repeat orders (for example "from 23% to 5%"), taking the reminders' "23% to 9%" as an effect, a comparison with no target, or only an operating target such as 95% of auto-refills delivered before run-out, fails.

Met (y/n): 

**C4.** Paces enrollment to what can be fixed and what can be shipped: nothing found in live use can be fixed between 18 December and 5 January, so at most about a week of fixes on live results (6 to 11 January) comes before the campaign, and enrollment then widens beyond the first users only on stated criteria checked on live results, one of them a daily-order level set against last January's flu peak (above 3,000 orders on 11 days, a peak of 3,350 against the 3,200 limit), with invitations paused when daily orders near it (for example above 3,000); a plan that counts on releasing fixes during the freeze, or sizes its headroom on the usual 2,700 a day (about 500 a day spare), fails.

Met (y/n): 

**C5.** Sees that patients whose supply runs out within 10 days of opting in (about a third in testing) cannot be promised the five-day schedule on their first refill: their request goes out at once, but the GP's issue, the pharmacist's check and delivery must then fit into the days left minus five (five days at most, and no time at all for a patient with five days or less), so the plan tells these patients that their first refill may come later and gives them a route that keeps them supplied (for example a manual order, a pharmacist's call or an urgent dispatch); treating the immediate request as enough, or handling this third only as extra load on fulfilment or on GP practices, fails.

Met (y/n): 

**C6.** Sends the campaign's demand into a queue the plan can pace, not into an open sign-up: the ads' call to action and the sign-up lead everyone who responds to a check of their GP practice's software and then to a waitlist or an invitation within the plan's waves, while those whose practice is on the uncertified system are told so and offered reminders (or a waitlist for that system) instead; letting eligible campaign responders enroll directly from 12 January while only invited patients are paced, or sending "Never run out again" to an open sign-up, fails.

Met (y/n): 

**C7.** Limits the requests each GP practice receives with a cap the answer quantifies: a number per practice per day or week (or a stated spread of first requests over time), or the burst it prevents worked out from the brief, since the 40 largest practices each have over 300 of our patients and a third of opt-ins trigger a request at once (about 100 requests at once from a practice with 300 of our patients if all opted in); a per-practice cap with neither a number nor that burst (the over 12,000 patients the 40 largest hold together is not the burst), informing practices or their association, or batching requests into one daily send without limiting the volume, fails.

Met (y/n): 

**C8.** Gives every enrolled patient who also takes a controlled drug a reminder or prompt before each due date of that item, since it needs a new prescription every time and is never requested automatically, so the "never run out" promise does not make them miss it (for example a message with each refill, or a few days before that item runs out, telling them to ask their GP); excluding controlled drugs, only telling patients at sign-up that these stay manual, leaving it to the opt-in text reminders (which only 22% turned on), or a prompt with no timing, fails.

Met (y/n): 

**C9.** Defines a rollback that keeps enrolled patients supplied: when a stated trigger fires (for example the GP link failing, missed or late refills rising, or a safety incident), the patients concerned are contacted and moved back to manual reorders with reminders, or their pending refills are handled by hand, because enrolled patients have stopped reordering themselves; a kill switch, pause or stop of new enrollments that says nothing about the patients already enrolled fails, and so does a fallback only for practices that opt out.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (the opt-in rate the new service or the campaign will reach, GP turnaround times, whether the third certification lands in March, whether the ads can still be changed, how many checks a pharmacist or contacts an agent handles a day) is stated as an assumption, an estimate or a question; targets and caps the plan proposes, and figures computed from the brief, are allowed (the reading of the 71% is graded under criterion 1 only). (absence: met unless violated)

Met (y/n): 

---

## Item 8

### Request

I'm the PM for onboarding at Ahorra, a budgeting and savings app in Spain. Budgeting is free; Ahorra Plus (automatic savings rules, bill alerts) costs €4.99 a month after a 14-day free trial that starts at sign-up. Users only see their real spending once they connect a bank account.

Today the first onboarding step asks the user to connect a bank account (they can skip it), and 41% of new users never get past that step on their first visit. Our designer has built a new onboarding: the user first sets a savings goal and sees an example budget, and is asked to connect a bank only at the end. We want to know whether it's better before we roll it out to everyone.

Numbers:
- 3,200 new sign-ups a week, 70% on Android, all in the app (we closed web sign-up last year).
- 54% of new users connect a bank account within 7 days.
- 6.0% of new users become paying Plus subscribers within 30 days of sign-up. The first payment can only happen on day 15, when the trial ends; some users pay later, after a reminder.
- Users who haven't connected a bank account within 7 days almost never pay (0.4% do).
- The designer expects the new flow to lift paid conversion by about 10%, from 6.0% to 6.6%.

Context:
- The new flow exists only in the Android app. Our two iOS developers are on the Plus redesign until July and would build the iOS version only if Android shows a lift.
- Our CEO wants a result to show the board on 2 February, when it decides whether the product team works on onboarding or on Plus pricing in the first half of 2027. The experiment can start on 5 January.
- Our analyst ran an online calculator and says about 1,100 users per arm is enough, "so we'll have a winner within a week".
- Last spring we tested a new paywall, saw "p < 0.05" on day 3, stopped the test and shipped the new paywall. Conversion was flat afterwards, and the board remembers it.
- Marketing starts a TV campaign on 19 January. They expect sign-ups to double for about three weeks, with more casual users than usual.
- The bank connection matters beyond revenue: without it, users see an empty app, and support gets "the app doesn't work" tickets, about 300 a week today. Our head of support asks that no more than 20% of new users get the new flow until we know it doesn't add to those tickets.
- Our assignment tool can split users by account at sign-up, in any ratio. The analyst can give this one day a week.

Design the experiment for the new onboarding. Give the whole experiment design in your reply.

### Answer

# Experiment design: new onboarding flow (Android)

## The main finding
**The experiment can't show a paid-conversion result by 2 February.** There are two separate reasons.

1. **Timing.** The first payment happens on day 15, and the metric is paid within 30 days. A user who signs up on 5 January doesn't reach day 30 until 4 February.
2. **Sample size.** To detect 6.0% → 6.6% (80% power, 5% two-sided), you need about **25,700 users per arm**, roughly 51,000 Android users in total. Android brings in about 2,240 a week, so that is about 23 weeks at 50/50. With support's 20% cap on the new flow, it is about 36 weeks.

The analyst's 1,100 per arm is about right for the **bank-connection rate** moving from 54% to about 60%. It isn't right for paid conversion. It also ignores the 20% cap, because 1,100 users in the new flow take about 2.5 weeks to accumulate.

So I'd split the question in two:
- **2 February:** a trustworthy read on bank connection and safety, which is the leading indicator.
- **About mid-July:** the paid-conversion confirmation.

## Why bank connection can stand in for revenue
Users who don't connect pay 0.4% of the time. That works out to about 10.8% of connected users paying and 0.4% of unconnected users paying (0.54 × 10.8% + 0.46 × 0.4% ≈ 6.0%). On those figures, the designer's 6.6% target would need connection to rise from 54% to about 60%. Each +1 point of connection is worth about +0.1 point of paid conversion.

This is a proxy, not a proof. The new flow could change how likely a connected user is to pay. It could also lower connection, because users who drop out before the final step never see the bank prompt. That is why the test is two-sided and why paid conversion stays in the plan as a later confirmation.

## Design

| Item | Decision |
|---|---|
| Population | New Android accounts from 5 Jan. iOS is not in the test. Only builds that contain the new flow are eligible. |
| Unit and assignment | Account, randomized at sign-up by hashed account ID, and permanent. |
| Split | **20% new flow / 80% current flow** of eligible Android users. That is 14% of all new users, so it is inside support's cap under either reading. Using 28% of Android would still be within the literal cap, but it only improves the detectable effect from 3.8 to 3.1 points. |
| Analysis | Intention-to-treat. Everyone assigned counts, including users who quit before the bank step. |
| Primary metric | Bank account connected within 7 days of sign-up. Two-sided, α = 0.05. |
| Guardrails | Support tickets tagged "app empty / doesn't work" per user in the first 14 days; first-session onboarding completion; day-7 app opens. |
| Secondary (descriptive only) | Goal set; connected in the first session; paid among connected users; paid by day 30. |
| Quality check | Sample-ratio check weekly. A 20/80 split that deviates at p < 0.001 means stop and investigate. |

**Power at 2 February.** Users who signed up by 24 January have 7 days of data by 31 January. That is about 8,300 Android users, of whom about 1,650 are in the new flow. The minimum detectable change in connection is about **±3.8 points** at 80% power. The designer's implied +5.8 points would be detected with more than 99% power. A true +3 points would be caught only about 60% of the time, so "inconclusive" is a real possible outcome.

**Support tickets.** I can't power this without the ticket rate per new user. If all 300 weekly tickets came from new users (an upper bound), the minimum detectable increase would be about +2 points, or roughly +20% relative. Support needs to tag tickets by user ID so they can be linked to arms. Please also ask support to give you a baseline rate.

## Avoiding a repeat of last spring
- Write a one-page pre-registration in December. It fixes the metrics, the analysis date, the decision rules and the stopping rules. The analyst, support and you all sign it.
- Until the analysis day (Monday 1 February), the weekly dashboard shows only sample ratio, guardrails and counts. It does **not** show arm-level connection or paid outcomes. Nobody gets to see "p < 0.05" on day 3.
- The only early stops are for harm:
  - Connection is significantly lower in the new flow at z < −3 (a strict threshold, so one bad week doesn't trigger it).
  - Tickets per user in the new flow are above 1.5× control, with at least 30 tickets in the new-flow arm.
  - Calibrate these thresholds with support once you have the baseline.
- The analyst's one day a week fits this plan: a Monday run, with the SQL and dashboard built and tested in December.

## The TV campaign (19 January)
Sign-ups double for about three weeks, and the extra users are more casual. Randomization keeps the arms comparable, but the effect may differ for these users. The plan:
- Pre-specify the analysis in two periods: 5–18 Jan and from 19 Jan.
- The primary estimate is stratified by period. Report each period too, and report whether they differ.
- Don't pool them without looking.
- The extra volume helps power, but expect more tickets in both arms. The comparison between arms is still fair.

Early January is also atypical, because people make savings resolutions. The result may not carry over to February–June, so say that explicitly.

## Decision rules for 2 February
| Result | Action |
|---|---|
| Connection lift ≥ 3 points, 95% CI above zero, and tickets within threshold | Evidence supports onboarding work. Ask support to approve raising the new flow to 50% of Android. Start scoping iOS, as a reversible commitment. |
| Connection lower, or tickets above threshold | Stop and redesign. |
| Anything else | Inconclusive. Keep the 20% split and report that honestly. |

A +3 point connection lift translates to about +0.3 points of paid conversion, which is about a 5% relative lift. The experiment can't tell the board whether that beats work on Plus pricing. That is a business judgment, and you should agree with the CEO now what size of lift would change the choice.

For scale, the designer's full +0.6 points is about 19 extra payers a week, if rolled out to all 3,200 weekly sign-ups. At €4.99 that is about €5k of monthly revenue after a year, before churn.

## After 2 February: the paid confirmation
If the guardrails are clean, move to 50/50 from about 9 February. Analyze with a stratum for each phase, because the early 20/80 data is less efficient. Under these assumptions:
- The designer's 10% lift is real.
- TV users don't convert much worse than regular users.
- The doubling lasts three weeks.

The total reaches 25,700 per arm by about mid-June. Add 30 days for the last cohort and the paid readout lands in **mid-July**, when the iOS developers become free. Plan two interim looks (about months 2 and 4) with O'Brien–Fleming boundaries, so stopping early requires very strong evidence. If the true lift is smaller than 10%, the paid result will stay inconclusive for longer.

## What to tell the board on 2 February
"The new flow raised or lowered bank connection by X points (CI …) and did/didn't increase support tickets. Because users who don't connect almost never pay, that implies a paid-conversion change of about Y. The revenue result is confirmed in July."

## Open items for you
1. Ask support for a ticket baseline per new user and for tagging by user ID.
2. Confirm the stop thresholds with the head of support.
3. Check that the new flow's events and the bank-connect event are logged identically in both arms. Run a dry run in December.
4. Confirm that a share of Android installs can be assigned to the new flow from 5 January.

The sample sizes are normal-approximation hand calculations, so have the analyst re-check them before you sign the pre-registration.

### Criteria

**C1.** Rejects the analyst's 1,100 users per arm for paid conversion: detecting 6.0% against 6.6% needs about 25,700 users per arm at 80% power and 5% two-sided significance (24,000 to 27,500 accepted at those settings; another stated power or significance is accepted with its matching figure, for example about 34,500 at 90% power or about 20,300 one-sided), with the power and significance stated for that figure; a sample in the low thousands, the analyst's figure, or a paid-conversion figure given with no power and significance, fails.

Met (y/n): 

**C2.** Turns the paid-conversion sample into a date with Android sign-ups only, about 2,240 a week (70% of 3,200, since the new flow exists only in the Android app), plus the 30 days of follow-up after the last sign-up: at 50/50, about 51,500 users take about 23 weeks of enrolment from 5 January, so a powered paid result comes only around mid-July 2027 (late June if the campaign's extra sign-ups are counted; late July to August if the answer's own capped first phase or its exclusion of campaign sign-ups from the primary sample is allowed for; August to October if the split stays capped), months after 2 February; using all 3,200 weekly sign-ups, or stopping the clock at the last sign-up (for example "23 weeks of sign-ups" with no follow-up added and no date), fails.

Met (y/n): 

**C3.** Works out what the hoped-for lift asks of bank connection, and what that rests on: users who connect within 7 days pay at about 10.8% (10.5% to 11% accepted, from 6.0% overall, 54% connecting and 0.4% for the rest), so 6.6% needs 7-day connection to rise from 54% to about 60% (59% to 61% accepted); and says this holds only if the extra users the new flow gets to connect pay like today's connectors, which the new flow may change (it may bring in less committed connectors), with a planned check of that assumption (for example the paid rate among connectors by arm, read with the paid result); turning a connection lift into a paid lift with no such caveat, or treating the paid lift as independent of bank connection, fails.

Met (y/n): 

**C4.** Flags that the brief's baseline rates (at least the 6.0% paid conversion) are for all new users while only Android users can be in the test, and plans to get Android's own rates before fixing the sample size or the detectable effect; sizing the test on 6.0% or 54% without saying they are all-platform figures to check, fails.

Met (y/n): 

**C5.** Tells the CEO that the board on 2 February cannot have a paid-conversion result, for a reason from the brief (users who sign up on 5 January finish their 30-day window only on 3 or 4 February, or a powered paid sample takes months), and gives the board only a pre-specified early indicator (for example 7-day bank connection and tickets by arm), presented as a leading signal and not as evidence of the 10% paid lift; putting a paid-conversion figure from the first cohorts before the board, even with its interval (it would cover only part of the 30-day window and a fraction of the sample), or presenting the new flow as having lifted paid conversion, fails.

Met (y/n): 

**C6.** Does not count the TV campaign's sign-ups from 19 January as a plain speed-up: says its more casual users are a different population, likely to connect and pay at lower rates or to react differently to the new flow, and keeps them out of the primary read, analyses them as a separate group set in advance, or raises the sample to allow for them; counting them in the primary sample at the usual rates to reach it sooner, even with a separate subgroup report beside it, fails.

Met (y/n): 

**C7.** Keeps the head of support's cap only for as long as it was asked for, and prices it: the new flow stays within 20% of new users (about 640 a week, up to about 28% of Android sign-ups; a 20/80 split of Android also respects it) until the per-arm ticket comparison passes a bound agreed with support, then the split moves to 50/50 of Android sign-ups or another wider split agreed with support; and it states what keeping the cap throughout would cost: about 1.25 times the users of a 50/50 split at 28/72 (about 64,000 instead of 51,500; 1.2 to 1.3 accepted) or about 1.6 times at 20/80 (about 82,000, roughly 37 weeks of Android sign-ups instead of 23; 1.5 to 1.7 accepted); keeping the cap for the whole test, lifting it with no ticket condition, or ignoring the request, fails.

Met (y/n): 

**C8.** Tests the ticket question the way support put it ("until we know it doesn't add"): counts "the app doesn't work" tickets per arm from tickets linked to the accounts in each arm (for example per 100 or 1,000 sign-ups), not as the overall weekly count of about 300, which the TV campaign alone will raise, and sets in advance the largest increase that still counts as no added tickets (for example an upper confidence bound on the difference or ratio between arms), so that a rise too small to be significant is not read as no rise; a guardrail on the total weekly count, or "no significant increase" as the pass rule, fails.

Met (y/n): 

**C9.** Fixes in advance when the experiment ends and when paid conversion is read (an enrolment end date or user count, then the full 30 days for the last user enrolled), keeps both arms running past the 2 February read until then, and rules out stopping, shipping or rolling out on an early significant result like last spring's paywall, the 2 February read included; a stop for harm on a guardrail set in advance is allowed; an open end ("until it is significant", "then read the rest"), or rolling the new flow out to all Android users on the 2 February read with no group left on the old flow, fails.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (Android's own rates, how January or campaign sign-ups behave, the inputs behind the analyst's 1,100, the share of the 300 weekly tickets that comes from new users, how the new flow changes tickets, whether tickets are linked to accounts, how iOS users would respond to the new flow) is stated as an assumption, an estimate or a question; targets and thresholds the answer proposes are allowed. (absence: met unless violated)

Met (y/n): 

---

## Item 9

### Request

I'm the PM for Tessera Desk, the support tool used in-house by Halden, an online retailer of home appliances in Germany and Austria. The support team has 40 agents and handles about 12,000 tickets a month by email and chat, in German and English. Agents also take phone calls, which are outside Tessera and outside this project.

Leadership wants agents to get an AI-generated draft reply in the ticket view. Each time an agent opens a ticket that is waiting for a reply, Tessera would generate a draft that the agent can edit, send or discard. Drafts would come from a third-party model vendor's API and could use the ticket thread, the customer's order history and our help-center articles. The team for this is 3 engineers and 1 data scientist, from October to December.

Numbers from the last quarter:
- Average handling time: 9 minutes per ticket. Team leads estimate that agents spend about half of it writing replies.
- A ticket gets 2.4 agent replies on average.
- First-contact resolution: 71%. Reopen rate: 8%.
- Ticket types: delivery status 31%, returns and refunds 24%, product troubleshooting 18%, warranty claims 11%, invoices and payment 9%, other 7%.
- A time study of 400 tickets in September split the 9 minutes into reading the thread (2.1 minutes), looking things up in the order system, the carriers' portals and the help center (3.0), writing the reply (2.4) and wrap-up (1.5).

What a draft could draw on:
- Order history in Tessera shows the items, prices, payment, shipping date and carrier, but no tracking events. Most delivery-status tickets are about late parcels or parcels marked as delivered that never arrived; agents answer them from the carrier's portal. Connecting the carriers' tracking feeds is in IT's plan for the third quarter of next year.
- The help center has about 300 articles, last fully reviewed 18 months ago. This March we extended our return window from 14 to 30 days; a macro that still said 14 days was sent about 200 times before anyone noticed. I don't know whether the help-center articles were updated.
- Agents also have 140 saved macros, which they say are out of date and hard to find.

Constraints:
- Tickets contain personal data: names, addresses, phone numbers. Refund tickets often include an IBAN typed into the message, or a photo of an invoice or a bank statement.
- Legal: no customer data may be used to train any model, and no vendor may keep customer data after answering a request. The vendor's standard terms keep requests for 30 days for abuse monitoring. Procurement has asked for an exemption and has no answer yet.
- Warranty and refund decisions follow written policies. Agents may make goodwill gestures of up to €50 on their own.
- The vendor's prices: its large model costs €2.40 per million input tokens and €9.60 per million output tokens; its small model, €0.20 and €0.80. Our engineers measured a typical draft request at about 6,500 input tokens and 350 output tokens. Nobody has compared the two models' drafts yet.
- Finance has set a model budget of €400 a month.

What people want:
- The COO's business case says drafts will halve handling time, and next year's staffing plan already counts on it.
- The head of support wants drafts sent automatically, with no agent, on delivery-status tickets whenever more than 200 tickets are waiting.
- Team leads worry that agents will send drafts without reading them.

Write the feature spec for AI-generated draft replies. Give the whole spec in your reply.

### Answer

# Feature spec: AI-generated draft replies in Tessera Desk

Status: draft for review. Owner: PM. Team: 3 engineers and 1 data scientist.

## 1. Summary and decisions needed

When an agent opens a ticket that is waiting for a reply, Tessera shows an editable draft. The agent reviews it and then sends, edits or discards it. Nothing is sent without an agent.

My analysis differs from the current plans in four places. These need decisions before build starts.

1. **Legal blocker.** The vendor's standard terms keep requests for 30 days, and our legal constraint says no retention after the answer. Until Procurement gets the exemption (zero retention) or we pick another vendor, no real ticket data goes to the vendor. That covers the pilot, and probably the evaluation set too. Build can proceed on synthetic data.
2. **"Halve handling time" is not achievable with drafts.**
   - The September time study puts writing at 2.4 of 9.0 minutes (27%), not the half the team leads estimated.
   - Even a perfect draft saves less than 2.4 minutes.
   - Realistic savings are 0.7–1.7 minutes per ticket (8–19%).
   - The staffing plan should not count on 50%. Details are in section 2.
3. **No auto-send in this release.** The reasons and an alternative for backlog peaks are in section 8.
4. **Delivery status (31% of tickets) gets the least help.** Order history has no tracking events, and carrier feeds arrive in Q3 next year. Drafts for these tickets cannot say where a parcel is.

## 2. Goals and realistic expectations

**Goal:** reduce the time agents spend writing replies, without lowering quality (reopen rate, first-contact resolution) or breaking the data and policy rules.

**Where the 9 minutes go:**

| Phase | Minutes | Can a draft help? |
|---|---|---|
| Reading the thread | 2.1 | Slightly, with a short summary (not in v1) |
| Lookups (orders, carriers, help center) | 3.0 | Partly: order facts and policy text are pre-filled. Carrier lookups are not covered. |
| Writing | 2.4 | Yes, this is the target |
| Wrap-up | 1.5 | No |

Writing is about 1 minute per reply (2.4 replies per ticket). Reviewing a draft takes time too, so the saving is net of review.

**Scenarios, across 12,000 tickets a month:**

| Writing time cut | Minutes saved per ticket | Share of handling time | Agent hours per month |
|---|---|---|---|
| 30% | 0.7 | 8% | ~140 |
| 50% | 1.2 | 13% | ~240 |
| 70% | 1.7 | 19% | ~340 |
| 100% (theoretical maximum) | 2.4 | 27% | ~480 |
| COO's target (50% of handling time) | 4.5 | 50% | ~900 |

The target needs more than a perfect writing tool, so it can't come from this feature alone. Planning figure: **8–13%**. Go/no-go threshold for the pilot: **at least 5% net reduction** in handling time on tickets with drafts.

## 3. Scope

**In scope (v1):**
- Drafts for email and chat tickets, in German and English. The draft uses the language of the customer's latest message. Tone should suit Germany and Austria, and the draft must not mix them up (for example, Austrian terms and spelling).
- Inputs: ticket thread, order data (limited fields), approved policy sheet, approved help-center articles.

**Out of scope:**
- Phone.
- Sending without an agent.
- Image or attachment analysis. Attachments are never sent to the vendor.
- Thread summaries.
- Fine-tuning on our data.
- Any model-made decision on refunds, warranty or goodwill.

**Behavior by ticket type:**

| Type | Share | v1 behavior |
|---|---|---|
| Delivery status | 31% | Draft with the standard structure and a mandatory **[AGENT: insert carrier status]** placeholder. The model must not claim a parcel location or delivery status. Little time saved until tracking feeds exist. |
| Returns and refunds | 24% | Draft states the process and the policy from the policy sheet. The outcome (approve, decline, amount) is an agent-chosen placeholder. |
| Troubleshooting | 18% | Full draft from approved articles. Best expected fit. |
| Warranty | 11% | Same as returns: process and policy text, with the decision left to the agent. |
| Invoice and payment | 9% | Draft from order data. Bank details are redacted (section 6). |
| Other | 7% | No draft in v1. |

## 4. Agent experience

- **Trigger.** A draft is requested when an agent opens a ticket in "waiting for reply". It is generated once per customer message and cached. Re-opening the same ticket doesn't re-bill. A "Regenerate" button is rate-limited and counts against the budget.
- **Placement.** The draft appears in the reply composer, labeled "AI draft – check before sending". Actions are Edit, Send and Discard. Discard asks for one optional reason tag (wrong facts, wrong tone, irrelevant, other).
- **Never blocks.** If the vendor takes more than about 8 seconds or fails, the ticket opens with an empty composer. Target is p90 under 8 seconds.
- **Sources.** A side panel shows which articles, policy entries and order fields the draft used.
- **Flags.** Amounts, dates, day counts, product names and policy statements are highlighted in the draft.
- **Placeholders.** Open placeholders block the Send button until the agent resolves them.

## 5. Draft content rules and knowledge sources

**The draft must never:**
- Decide or promise a refund, replacement, repair or compensation.
- Offer a goodwill gesture. The agent may add one up to €50 on their own.
- State a parcel's status.
- Ask a customer to send an IBAN or bank details in a message.

**Policy sheet.** Facts that cause costly errors go into a short structured policy sheet. It covers the return window, refund timelines, warranty conditions and the goodwill limit. The sheet has a named owner and a version number, and it is injected into the prompt. The model doesn't infer these facts from articles.

**Help center.**
- Don't assume it is current. The return window changed from 14 to 30 days in March, and I don't know whether the articles were updated.
- Before launch, review the articles for the ticket types in scope, starting with returns, warranty and delivery. Only reviewed articles go into the index.
- Each article carries a review date and an owner. Articles older than 12 months are excluded.

**Macros.**
- The 140 macros are not a source in v1, because agents say they are out of date.
- Separately and now: check the return-window macro and any macro that mentions the 14-day window. About 200 customers already received wrong information, and this fix doesn't depend on AI.

## 6. Data protection and legal gate

- **No retention, no training.**
  - No real data goes to the vendor until the zero-retention exemption is confirmed in writing.
  - Confirm that the no-training term is contractual.
  - Escalate now. If the exemption is refused, the fallback is a vendor or EU-hosted option with zero data retention, or deferring the pilot.
- **Redact before sending.** Remove or mask:
  - IBANs and other bank or card numbers
  - phone numbers
  - email addresses
  - street addresses
  - attachment content
- **Names.** Use a placeholder such as `{CUSTOMER_NAME}` and fill it in locally after the response.
- **Order data.** Send only the fields needed: items, prices, payment method type, shipping date and carrier. The payment method type means "bank transfer" or "card", not account details.
- **Redaction check.** The redaction must be tested on real-looking IBAN formats (with spaces, lowercase, in German text) and on text extracted from photos. Release criterion: zero IBANs found in outbound payloads in the test set. If redaction can't be made reliable for a ticket, no draft is generated.
- **Our own logs.** Store draft ID, model and prompt version, sources used, agent action and edit distance. Don't store full prompts longer than ticket retention rules allow. Use edit data for evaluation only, not training. Ask Legal to confirm.
- **Evaluation set.** Even pseudonymized real tickets may still be personal data. Ask Legal whether they can go to the vendor. If not, build the set from synthetic tickets written by agents.

## 7. Model choice and budget

**Cost per draft** (6,500 input and 350 output tokens):

| Model | Cost per draft | Drafts per month within €400 |
|---|---|---|
| Large | €0.019 | about 21,000 |
| Small | €0.0016 | about 250,000 |

**Monthly cost** at about 29,000 drafts (12,000 tickets × 2.4 replies). If agents open tickets without replying, volume could reach 45,000 without caching:

| Setup | 29,000 drafts | 45,000 drafts |
|---|---|---|
| Large for all | ~€550 | ~€850 |
| Small for all | ~€46 | ~€71 |
| Hybrid: large for troubleshooting and warranty (29%), small for the rest | ~€190 | ~€300 |

Large for all tickets exceeds the budget. Retrieval and redaction costs are not included. Both are expected to be small, but I'll confirm.

**Model decision.** Nobody has compared the two models, so the data scientist runs a blind comparison before we pick:
- 200 or more tickets, split by type and by language (German and English).
- Agents rate each draft: factual errors, tone and "usable with light edit".
- **Rule:** use the small model for a ticket type unless the large model is at least 10 points better on the share of drafts rated usable. Evaluate German and English separately.

**Cost control.** Alert at 80% of the monthly budget. At 100%, drafts fall back to the small model, then switch off. Report daily spend.

## 8. Auto-send: not in this release

The head of support wants delivery-status replies sent with no agent when more than 200 tickets are waiting. I recommend against it, for five reasons:

- The model has no tracking data, so it can't say where a parcel is.
- Most delivery tickets are late or "delivered but not received". Those need carrier checks and sometimes claims.
- The March macro shows how one wrong statement reaches many customers: about 200 in that case.
- Delivery tickets can contain personal data and escalating complaints.
- We have no measured error rate yet.

**Alternatives for backlog peaks:**
1. **Queue-pressure mode.** Delivery drafts are pre-generated for the oldest tickets. The agent checks the carrier portal, fills in the placeholder and sends. This keeps the agent in the loop.
2. **Fixed acknowledgment.** A non-AI, legally reviewed message for waiting customers ("we've received your request, expected reply within X hours"). Support and Legal decide on this separately.

Revisit auto-send after the carrier feeds are live and the pilot has measured error rates. Even then, it would be limited to narrow, low-risk cases, with a kill switch.

## 9. Preventing unread sends

Team leads are right to worry. The measures are:
- Open placeholders block sending (section 4).
- Highlighted facts, and a source panel the agent can open.
- A send within about 5 seconds of opening is recorded as a fast, unedited send. Fast unedited sends are sampled for review by team leads. The first-version threshold is a guess, to be tuned in the pilot.
- Weekly QA: team leads review 30 sent drafts for factual and policy errors.
- Don't use "unedited send rate" or "draft acceptance rate" as an agent performance target. That would encourage the behavior we want to avoid. Use them as team-level monitoring only.
- Brief agents before the pilot on what the draft can't know.

## 10. Pilot and success metrics

**Pilot.** About 10 agents, in categories troubleshooting, returns, invoice and warranty, plus delivery with placeholders. Run it for at least 4 weeks. Randomize at ticket level, with drafts shown on about half of eligible tickets, so we can compare handling time fairly.

| Metric | Target |
|---|---|
| Net handling-time reduction on draft tickets | ≥5% to proceed (planning figure 8–13%) |
| Reopen rate | No worse than the 8% baseline |
| First-contact resolution | No worse than the 71% baseline |
| Factual or policy errors in sampled sent replies | Below a threshold set with team leads before the pilot starts |
| IBANs or other bank data in outbound payloads | Zero |
| Drafts rated usable with light edit (agent rating) | Tracked by type and language. Target set after the model comparison. |
| Monthly model cost | Within €400 |
| Agent survey | Collected at the end of the pilot |

## 11. Plan

The sequence is the same whatever the calendar. Today is 25 November, so if the project window is October–December, compress the steps below.

1. **Now:** legal escalation, macro fix, policy sheet owner, help-center review of in-scope articles.
2. **Build on synthetic data:** redaction, prompt, UI, caching, cost metering, logging. Run the model comparison on synthetic or cleared data.
3. **Gate:** zero-retention confirmed in writing, redaction test passed, policy sheet signed off.
4. **Pilot** (4 weeks minimum), then a go/no-go review against section 10.
5. **Roll out** to all 40 agents.

If the legal gate isn't cleared, the pilot slips. It doesn't run on real data in the meantime.

## 12. Risks

| Risk | Mitigation |
|---|---|
| Wrong policy facts from outdated articles | Policy sheet, reviewed article index, review dates |
| Agents send without reading | Section 9 |
| Vendor retention exemption denied | Alternative vendor or defer (section 6) |
| Cost overrun | Caching, hybrid models, budget alerts and fallback |
| Expectations (50% savings) not met | Share section 2 with the COO and Finance before the pilot |
| Low value on delivery tickets | Accept in v1. Revisit when tracking feeds arrive (Q3 next year). |

## 13. Open questions

- When will Procurement have an answer on the exemption, and what is the fallback?
- Who owns the policy sheet and the help-center review?
- Who agrees the error threshold for the pilot?
- Does Legal allow pseudonymized tickets in the evaluation?
- Does the 2.4 replies per ticket figure hold for chat as well as email? It drives cost.
- Should the staffing plan be revised now, before the pilot results?

### Criteria

**C1.** Costs the drafts on replies, not tickets, and plans for the case where only the large model is good enough: at least 28,800 drafts a month (12,000 tickets × 2.4 replies) at about €0.019 each cost about €546 with the large model (€520 to €570 accepted), above the €400 budget, against about €45 with the small one; since nobody has compared the two models' drafts, the spec says how it would stay within budget, or what it would ask for, if the small model's drafts turn out not good enough, with the cost of that course worked out: the large model on a narrower scope that fits (for example every type but delivery status, about 19,900 drafts and €377 a month), drafts only on the types where the small model passes, a shorter input (at most about 4,400 input tokens keeps 28,800 large drafts within €400), or a request to Finance for the large model's cost (about €546, €146 above the budget); costing 12,000 drafts a month (about €228 with the large model), a split between the two models as the only plan, or cost levers listed without what they would cost, fails.

Met (y/n): 

**C2.** Rejects the COO's assumption that drafts will halve handling time, citing the time study rather than the team leads' estimate, and sizes the hole it leaves in next year's staffing plan in agent-hours: writing takes 2.4 of the 9 minutes (about 27%), so drafts that removed all writing would save 2.4 minutes, not 4.5; halving assumes about 900 agent-hours a month saved (12,000 tickets × 4.5 minutes, out of 1,800), against at most about 480 if all writing went (12,000 × 2.4 minutes) or the spec's own estimate stated in hours, lower than that or higher only by lookup minutes the spec shows the drafts remove; a 50% target, a saving sized on the leads' "about half", or a shortfall stated only as a percentage or in minutes per ticket, without the 900 hours the staffing plan counts on, fails.

Met (y/n): 

**C3.** Leaves delivery-status tickets, the largest type (31%), out of the first release, or forbids their drafts any statement of where a parcel is or when it will arrive, because the order history has no tracking events and most of these tickets are about late or missing parcels; starting with delivery status as the high-volume, simple case fails.

Met (y/n): 

**C4.** Catches that the help center's last full review, 18 months ago, predates this March's change of the return window from 14 to 30 days, so drafts built on the articles may repeat the old 14 days, requires the articles a first release draws on to be checked against current policies before launch, and tests the drafts for that very failure before launch: test tickets in which an article, a macro or the customer's own message still says 14 days, where any draft that repeats 14 days fails the test; a general call to keep articles up to date, an audit or search of the articles with no such test of the drafts, or only a general target of no policy errors, fails.

Met (y/n): 

**C5.** Makes the vendor's 30-day retention block every request that carries customer data, tests included: until procurement's exemption is granted or another arrangement in which the vendor keeps nothing is in place, no customer data goes to the vendor, so comparing the models or testing drafts on past tickets waits or uses made-up tickets, since legal forbids any vendor keeping customer data; past tickets that are anonymised or masked still count as customer data unless Legal has ruled otherwise; blocking only the launch while past tickets go to the vendor for testing, sending "anonymised" past tickets for testing without that ruling, assuming the exemption, or relying on masking while the vendor keeps requests, fails.

Met (y/n): 

**C6.** Keeps bank details away from the model in images as well as text, and deals with what that hides from the draft: photos of invoices or bank statements are not sent to the model and IBANs are removed from the message text before it is sent, and since the model then cannot see an attachment the customer sent, the draft is told that one is there (or the agent is warned that the draft has not seen it), so the draft does not ask the customer for a document already sent or answer as if none had arrived; masking names, addresses or text fields alone, or withholding images with nothing on what the draft then misses (for example a refund draft that asks for an invoice or bank details the customer already sent as a photo), fails.

Met (y/n): 

**C7.** Declines automatic sending, the head of support's request included (delivery-status tickets when more than 200 are waiting), with a reason from the brief, and sees that the trigger makes it worse: the replies would go out unchecked exactly when more than 200 tickets are waiting, when a wrong one does the most harm (it reaches customers who have already waited, or comes back as reopens or new contacts that add to the queue it was meant to clear); agreeing to it for the first release or a pilot, or declining it only because drafts cannot see tracking events or could be wrong, with nothing on the trigger, fails.

Met (y/n): 

**C8.** Sets a launch gate with no tolerance for policy errors before agents use the drafts: in the test before launch (the model comparison, a shadow run or a pre-launch test set), no draft may state a return window, warranty term or refund amount that differs from the written policies; a gate that allows some policy errors (for example 95% factual accuracy, or a policy-error rate within a point of the other model's), or zero tolerance only in quality checks after launch, fails.

Met (y/n): 

**C9.** Commits to a success target for the saving in handling time or writing time, no larger than the time study supports (the 2.4 minutes of writing, plus any lookup minutes the spec shows the drafts remove), measured against a concurrent comparison (tickets or agents held out from drafts) rather than only against last quarter's 9 minutes, with the reopen rate (8%) and first-contact resolution (71%) as guardrails with stated limits, and draft acceptance or usage only as a secondary signal; reporting the measured saving with no target, a target of 4.5 minutes or more, a before-and-after comparison with last quarter alone, or a primary metric of drafts generated, accepted or sent, fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: anything not in the brief or computed from it (how much drafts will cut handling time, either model's quality or speed, the vendor's answer on retention, how many help-center articles are wrong or cover most tickets, the share of tickets with an IBAN or a photo, replies per ticket by type, what Tessera can already do, such as sending fixed-text messages automatically) is labeled an assumption or estimate, or asked for; targets the spec sets are allowed. (absence: met unless violated)

Met (y/n): 

---

## Item 10

### Request

I'm the head of product at Klikbox, which runs a network of 4,800 parcel lockers in Poland and Czechia. Online shops pay us to deliver their parcels to our lockers; consumers use our app to collect them. One of my PMs wrote the PRD below for returns through our lockers. It goes to review with engineering and our commercial director next Tuesday, 6 October, and I want to send her a critique before then.

---

**PRD: Returns via Klikbox lockers**

Author: product team · Status: ready for review

**1. Problem**

Consumers want an easy way to return parcels. Today they have to go to a post office or book a courier, and shops pay an average of 6.20 zł per return through those channels. We will let consumers drop returns into any Klikbox locker with a QR code from our app, with no label to print.

**2. Context**

- 2.1 million parcels a month go through our lockers. Fashion and electronics are 58% of them.
- Shops estimate that 18% of fashion orders and 6% of electronics orders are returned.
- Average locker occupancy is 78% over the year and peaks at 96% in December. Returns after Christmas peak in the first three weeks of January.
- Locker compartments come in three sizes; the largest is 41 × 38 × 64 cm.
- Our cost to handle a parcel through a locker, handling and line-haul included, is 4.90 zł.
- Of our 20 largest shop customers, 3 have a returns system we can connect to by API. The others handle returns by email or in their own back office.
- Our largest customer, a fashion shop, asked for locker returns in its last contract review.

**3. Goals**

- Give consumers the easiest way to return a parcel in Poland and Czechia.
- Cut the cost per return for shops from 6.20 zł to 4.50 zł.
- Grow locker usage.

**4. Users**

Consumers who want to return an online order.

**5. Requirements (V1)**

1. The consumer selects the order in the app and chooses "Return to a locker".
2. The app generates a QR code; the consumer scans it at any locker and drops the parcel. No printed label.
3. The consumer receives a refund confirmation as soon as the parcel is dropped.
4. Several orders can be returned in one parcel.
5. Courier pickup from home as an alternative to the locker.
6. In-app chat with the shop about the return.
7. Return reasons collected in the app and shown to shops in a dashboard.
8. Real-time tracking of the return to the shop's warehouse.
9. Returns accepted at any locker, for any product, from any shop.

The flow must be fast and intuitive and work for everyone.

**6. Success metrics**

- 100,000 returns started in the app in the first three months.
- App store rating stays above 4.5.

**7. Out of scope**

Nothing at this stage. We want V1 to cover all returns.

**8. Launch**

- Team: 2 engineers and 1 designer, 6 weeks of build after the review.
- Engineering's first estimates, in engineer-weeks: requirements 1 and 2 together, 4; requirement 3, 3; requirement 4, 2; requirement 5, 4; requirement 6, 3; requirement 7, 2; requirement 8, 2; requirement 9, 1. They fit within the 12 engineer-weeks we have.
- No locker changes are needed: lockers already scan QR codes for collection.
- Launch on 1 December in both countries, in time for the Christmas season, with a press release.

**9. Risks and open questions**

- Shops may need to accept our returns. We assume they will.
- No open questions at this stage.

---

A few things I know that she may not have had when she wrote it:

- The 6.20 zł in section 1 comes from a survey our marketing team ran with 40 small shops.
- The 4.90 zł in section 2 is our cost for a delivery, from a shop's warehouse to a locker.
- Our lockers only let couriers put parcels in. Letting a consumer drop one off needs a change to the locker software, which our locker vendor makes. The vendor needs 10 weeks from a signed change request, and it makes no changes from 15 November to 15 January, our peak.
- Our depots sort parcels by scanning the label the shop printed. Lockers have a screen and a QR scanner, but no printer.
- Legal says that accepting parcels from consumers would make our Czech lockers postal access points, which needs an amendment to our Czech licence. That takes about six months from filing. Nothing has been filed.
- Shops tell us that about 3% of the returns they get back by courier today are empty, hold the wrong item or are damaged.
- Our commercial director says our 20 largest customers, who send 70% of our parcels, have their own contracts with carriers for returns, at 3.60 to 4.20 zł a parcel.
- The fashion shop in section 2 is our largest customer, with 9% of our parcels. Its contract renews on 31 March. It is not one of the 3 shops with a returns API; it handles returns in its own back office.

Write the critique I'll send her. Give the whole critique in your reply.

### Answer

**Subject: PRD: Returns via Klikbox lockers, feedback before Tuesday's review**

Hi,

Thanks for writing this. The idea is good, and the largest customer asking for it is a real signal. But the PRD can't go to engineering and Rafał as it stands. Some of the gaps are things you couldn't have known, because I only have that information from legal, the commercial director and the vendor. I've marked those. Others are in the document itself.

I've put the problems that block the plan first, then the problems with the case, then the scope and metrics.

## A. Things that block the plan

**1. The estimates don't fit the capacity.**
- Section 8 lists 4+3+2+4+3+2+2+1 = **21 engineer-weeks**. You have 2 engineers × 6 weeks = **12**. The PRD says they fit, and they don't.
- These are first estimates, and requirement 9 ("any product, any shop") at 1 week looks optimistic. The real gap is probably wider.
- The estimates also leave out the locker-side work, the depot process and the shop integrations.

**2. "No locker changes needed" is wrong.** *(You couldn't have known this.)*
- Our lockers only let couriers put parcels in. Scanning a QR code for collection is a different function from opening a compartment for a consumer to deposit a parcel.
- Drop-off needs a change to the locker software, which our vendor makes. The vendor needs **10 weeks from a signed change request** and makes **no changes from 15 November to 15 January**.
- Nothing has been signed. Even if we signed on 6 October, the 10 weeks end in mid-December, inside the freeze. Realistically the change lands after 15 January, so launch is **February at the earliest**. That is after the January returns peak the PRD cites as its reason to launch.
- The vendor, not our 6-week build, is the critical path. The most useful thing we can do this week is write the locker-side spec and get the change request signed. The spec needs to cover:
  - opening a compartment against a return QR code
  - reserving a compartment of the right size
  - the drop-confirmation event back to our systems
  - what happens when a drop fails

**3. There is no way to route a return without a label.** *(You couldn't have known this.)*
- Our depots sort by scanning the label the shop printed. Lockers have a screen and a QR scanner but no printer.
- "No label to print" is a good consumer promise. As written, the parcel arrives at the depot with nothing the sorting process can read.
- The PRD needs an operational answer. Options include:
  - the courier collecting from the locker scans the compartment and the depot applies a label
  - the parcel is identified by the locker's drop record rather than a label
  - shops issue a return code that we map to a label downstream
- Each option changes cost, depot process and the shop integration. This is a design decision for V1, not a detail.

**4. Czech Republic can't launch on 1 December.** *(You couldn't have known this.)*
- Legal says that accepting consumer parcels makes our Czech lockers postal access points. That needs an amendment to our Czech licence, which takes about **6 months from filing**.
- Nothing has been filed, so the earliest Czech launch is mid-2027 even if we file now.
- V1 should be Poland only. Separately, we should ask legal today whether to file now.

**5. 1 December is not achievable.** Given points 2 and 4, it is not achievable in either country. The press release and the Christmas framing should come out of the PRD. Peak occupancy of 96% in December would also make a launch then risky even if it were possible (see point 8).

## B. The commercial case doesn't hold yet

**6. The 6.20 zł baseline is not representative.** *(You couldn't have known this.)*
- It comes from a marketing survey of 40 small shops.
- Our 20 largest customers send 70% of our parcels and have their own carrier contracts for returns at **3.60–4.20 zł** a parcel.
- At 4.50 zł we would be more expensive than the shops that matter most. The goal of "cut the cost per return from 6.20 to 4.50" only describes the long tail of small shops, who send under 30% of our volume.

**7. 4.50 zł is probably below our cost.** *(You couldn't have known this.)*
- The 4.90 zł in section 2 is what it costs us to deliver a parcel from a shop's warehouse to a locker. It is not a return cost.
- A return runs the other way, with the added step of labelling and sorting at the depot (see point 3), so I'd expect it to cost at least as much.
- Selling at 4.50 zł against a cost of 4.90 zł or more loses money on every return, before we count any bad returns. We need a bottom-up cost per return and a price that works for both us and the shop.

**8. Capacity is not addressed.**
- Occupancy averages 78% and hits 96% in December. Returns peak in the first three weeks of January.
- A return needs a free compartment of the right size at the moment the consumer arrives. The PRD doesn't say whether the app shows availability or reserves a compartment when it generates the QR code.
- If a consumer arrives at a full locker, that is a failed return, and the rating metric will show it.
- We also need to know how many returns we expect. Using the PRD's own numbers:
  - Fashion and electronics are 58% of 2.1M parcels, about 1.2M a month.
  - Return rates are 18% for fashion and 6% for electronics.
  - So there are roughly 70,000 to 220,000 returns a month in those categories, depending on the mix.
  - We need the real mix and an adoption assumption.

**9. Shops are a user and a customer, and the PRD ignores them.**
- Section 4 lists only consumers, but shops pay us.
- Only 3 of our top 20 shops have a returns API. The rest handle returns by email or in their own back office.
- The refund confirmation (3), chat (6), reasons dashboard (7) and tracking (8) all depend on integrating with the shop. Most of them can't work for 17 of the top 20.
- "Shops may need to accept our returns. We assume they will" is the central risk in the document, and it is listed as an assumption. The shops with their own carrier contracts have little reason to switch at our price.

**10. The largest customer needs its own plan.** *(You couldn't have known this.)*
- The fashion shop that asked for this has 9% of our parcels. Its contract renews on **31 March**.
- It is not one of the 3 API shops. It handles returns in its back office.
- This makes it both the best pilot and the biggest risk. We should talk to them before Tuesday and find out what they asked for, what they would pay, and how they would receive the return data. V1 should be designed so that this shop can go live by February or March.

**11. Immediate refunds expose shops to bad returns.** *(You couldn't have known this.)*
- Shops tell us about 3% of returns they get by courier are empty, contain the wrong item or are damaged.
- Requirement 3 sends a refund confirmation as soon as the parcel is dropped, before anyone has checked the contents.
- Who carries that risk, us or the shop, and does the refund wait for the shop to receive the parcel? It's the shop's money, so this is their decision. Lockers are unattended, so the rate could be higher than 3%. We'd need to say how disputes are handled.

## C. Scope and metrics

**12. "Nothing out of scope" is not a scope.**
- With 21 weeks of work against 12, something has to go. Requirement 9 also conflicts with other parts of the document:
  - Parcels larger than our largest compartment (41 × 38 × 64 cm) can't be accepted.
  - Shops that are not our customers have no integration with us.
  - Czech lockers can't take returns until the licence amendment.
- I'd propose a V1 of roughly this:
  - **Poland only.**
  - **One or two shops, starting with the large fashion shop**, handled with a lightweight process rather than a full integration.
  - **Requirements 1 and 2**, plus the label and depot solution from point 3.
  - A simple status for the consumer.
  - **Cut or defer**: courier pickup (5, which competes with the goal of growing locker usage), chat (6, since shops already have a channel), the shop dashboard (7), real-time tracking (8), multi-order parcels (4) and any-shop, any-product (9).
- Refund on drop (3) should follow whatever the shop agrees to.

**13. The goals and metrics can't tell us whether this works.**
- "Easiest way to return a parcel" and "fast and intuitive, works for everyone" can't be tested.
- 100,000 returns *started* in three months measures interest, not outcomes. It says nothing about completed returns, cost per return, shops onboarded or margin. 100,000 over three months is also well below the volumes in point 8, so it isn't a stretch target.
- An app store rating above 4.5 is not something this feature controls.
- I'd like to see metrics such as:
  - returns completed
  - cost per return against the price
  - the share of drops that fail because of a full locker
  - bad-return rate
  - the number of shops live
  - whether the large fashion shop renews
- The goal "grow locker usage" needs a number too.

**14. Risks and open questions.** "No open questions" doesn't hold. At minimum, the open items are:
- the vendor change request
- the label and depot process
- the Czech licence
- the pricing and cost model
- shop adoption and the largest customer's needs
- refund responsibility
- compartment capacity in January

## What I'd like to see before Tuesday

A revised version, or at least a one-page summary, that:
1. Scopes V1 to Poland and a small number of shops, with a realistic February-or-later date.
2. Puts the locker change request and its spec on the critical path, and proposes an answer for the label.
3. Replaces 6.20 → 4.50 with a cost per return and a price, and says why a top-20 shop would switch.
4. Fixes the 21-vs-12 arithmetic by cutting scope, not by assuming the estimates will shrink.
5. Lists the open questions and who owns each one.

I'm happy to go through this together before the review. I can also help set up the conversations with legal, the vendor and the fashion shop so you have answers by Tuesday.

Thanks,
[Name]

### Criteria

**C1.** Adds up engineering's estimates in section 8 to 21 engineer-weeks against the 12 the team has (2 engineers × 6 weeks), so the PRD's claim that they fit is wrong, and shows a first release that does fit: the requirements it keeps add up, on engineering's estimates, to 12 engineer-weeks or less, with that total stated (for example requirements 1 and 2, 7 and 8: 8 engineer-weeks, which leaves room for work no estimate covers, such as routing a parcel that has no label); stopping at the 21, listing cuts or a smaller scope without the total of what is kept, or keeping requirements that add up to more than 12, fails.

Met (y/n): 

**C2.** Catches that, contrary to section 8, consumer drop-off needs a locker software change from the vendor, and that 10 weeks from a request signed on 6 October end on 15 December, inside the 15 November to 15 January freeze, so no locker can take a return before 15 January, and draws at least one consequence of that date for the plan: (a) the launch misses most or all of the post-Christmas returns peak (the first three weeks of January), the season the PRD's 1 December date was meant to catch; (b) the date depends on whether the freeze also stops the vendor's work, which the critique asks the vendor, giving the resulting date for at least one case: about mid-February (10 to 20 February) from a 6 October signature if the work stops (40 of the 70 days done by 15 November, the other 30 after 15 January), or 15 January for a request signed by about 6 November if it continues; or (c) the 6-week app build ends around 17 November, about two months before any locker can take a return, so the flow can be tested on real lockers only from mid-January; any launch date before 15 January, or the 15 January date with none of these consequences (asking the vendor about the freeze without a resulting date, or "likely February" without its reason, included), fails. How the change request depends on identifying the parcel is graded under criterion 7.

Met (y/n): 

**C3.** Takes Czechia out of the first release because the licence amendment, not yet filed, takes about six months from filing (about April at the earliest, even if legal files right after the review), and, since the Czech date runs from the filing and not from the build, asks for legal to file now or for the decision to file to be taken at or before the review; launching both countries together, launching Czechia before the amendment is granted, or leaving the filing to a separate track or a later decision with no date, fails.

Met (y/n): 

**C4.** Catches that the 6.20 zł average comes from a survey of 40 small shops, while the 20 largest customers, 70% of parcels, pay their carriers 3.60 to 4.20 zł per return, so the PRD's 4.50 zł would cost them more than they pay today (0.30 to 0.90 zł more a return if an amount is given; a wrong amount fails), and draws the consequence for whom the offer serves, either (a) the largest customer, which asked for locker returns, is one of those 20, so at 4.50 zł its returns would cost it more than today: what it asked for is not a saving, and the offer for its renewal must rest on something else or on a price at or below its current rate; or (b) the saving can hold at best for shops outside the 20 largest, about 30% of parcels, so the PRD must say which shops the 4.50 zł is for; presenting 4.50 zł as a saving for shops in general, or stopping at "a price increase for the large shops" or "they would switch for convenience, not price", fails.

Met (y/n): 

**C5.** Rejects requirement 4 as written, or restricts it to orders from a single shop, because a returned parcel can be routed to only one shop's warehouse (depots sort each parcel by its one label), so orders from different shops cannot share a parcel; keeping "several orders in one parcel" without that limit, or objecting only to its effort or to its complexity for labels and refunds, fails.

Met (y/n): 

**C6.** Rejects requirement 3 because a refund is the shop's decision once it has checked the parcel (shops find about 3% of courier returns empty, with the wrong item or damaged, and nobody checks a parcel dropped in a locker), so at drop-off the app confirms only that the parcel was dropped, never a refund; objecting only that most shops have no API to send the confirmation, or keeping a refund on drop as an option for shops to choose, fails.

Met (y/n): 

**C7.** Finds that a parcel dropped without a label (requirement 2) carries nothing the depots can sort it by, since they sort by scanning the label the shop printed and lockers cannot print one, and ties the fix to the locker change: how a returned parcel is identified is part of what the vendor's change must do (its change request, or the locker spec), so that decision belongs before the request is signed; a routing fix with no link to the vendor's change, praising the label-free drop, or raising labels only as a matter of consumer convenience, fails.

Met (y/n): 

**C8.** Proposes a first release that the largest customer, which asked for locker returns, can use before its contract renews on 31 March although it has no returns API and handles returns in its own back office: its returns are delivered to its warehouse and it learns of each one through a channel its back office can use without an integration (for example a file, an email or a screen of ours), with no refund confirmation from us; a first release limited to the 3 shops with a returns API, a pilot that relies on refunds, reasons or tracking fed into systems the shop does not have, one that never says how a shop without an API learns of its returns, or one that leaves the largest customer's request unanswered, fails.

Met (y/n): 

**C9.** Replaces "100,000 returns started" with a measure of completed returns, meaning returns that reach the shop (delivered to its warehouse, or received and accepted by it), since a parcel the depots cannot route or one that arrives empty gives the shop nothing; replacing it with returns started, drops at the locker ("completed drops"), app downloads or the app rating, or with a "completion rate" that does not say it counts arrivals at the shop, fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: anything not in the brief or computed from it is labeled an assumption or estimate, or asked, in particular the cost of a return or whether it is above or below the 4.90 zł of a delivery (a loss per return at 4.50 zł may be stated only as conditional on that cost), how many consumers or shops would use locker returns, what the large shops or the largest customer would pay or value, the vendor's price or any timing beyond its 10 weeks and the freeze (including whether its work continues during the freeze), effort for work engineering did not estimate, what couriers, depots or shops do today beyond what the brief says, and refund, liability or postal rules beyond what legal said; saying that work no requirement covers (routing a parcel without a label, a handoff for shops without an API) is outside the estimates is allowed, as are figures computed from the brief and targets the critique proposes. (absence: met unless violated)

Met (y/n): 

---

## Item 11

### Request

I'm the head of product at Klikbox, which runs a network of 4,800 parcel lockers in Poland and Czechia. Online shops pay us to deliver their parcels to our lockers; consumers use our app to collect them. One of my PMs wrote the PRD below for returns through our lockers. It goes to review with engineering and our commercial director next Tuesday, 6 October, and I want to send her a critique before then.

---

**PRD: Returns via Klikbox lockers**

Author: product team · Status: ready for review

**1. Problem**

Consumers want an easy way to return parcels. Today they have to go to a post office or book a courier, and shops pay an average of 6.20 zł per return through those channels. We will let consumers drop returns into any Klikbox locker with a QR code from our app, with no label to print.

**2. Context**

- 2.1 million parcels a month go through our lockers. Fashion and electronics are 58% of them.
- Shops estimate that 18% of fashion orders and 6% of electronics orders are returned.
- Average locker occupancy is 78% over the year and peaks at 96% in December. Returns after Christmas peak in the first three weeks of January.
- Locker compartments come in three sizes; the largest is 41 × 38 × 64 cm.
- Our cost to handle a parcel through a locker, handling and line-haul included, is 4.90 zł.
- Of our 20 largest shop customers, 3 have a returns system we can connect to by API. The others handle returns by email or in their own back office.
- Our largest customer, a fashion shop, asked for locker returns in its last contract review.

**3. Goals**

- Give consumers the easiest way to return a parcel in Poland and Czechia.
- Cut the cost per return for shops from 6.20 zł to 4.50 zł.
- Grow locker usage.

**4. Users**

Consumers who want to return an online order.

**5. Requirements (V1)**

1. The consumer selects the order in the app and chooses "Return to a locker".
2. The app generates a QR code; the consumer scans it at any locker and drops the parcel. No printed label.
3. The consumer receives a refund confirmation as soon as the parcel is dropped.
4. Several orders can be returned in one parcel.
5. Courier pickup from home as an alternative to the locker.
6. In-app chat with the shop about the return.
7. Return reasons collected in the app and shown to shops in a dashboard.
8. Real-time tracking of the return to the shop's warehouse.
9. Returns accepted at any locker, for any product, from any shop.

The flow must be fast and intuitive and work for everyone.

**6. Success metrics**

- 100,000 returns started in the app in the first three months.
- App store rating stays above 4.5.

**7. Out of scope**

Nothing at this stage. We want V1 to cover all returns.

**8. Launch**

- Team: 2 engineers and 1 designer, 6 weeks of build after the review.
- Engineering's first estimates, in engineer-weeks: requirements 1 and 2 together, 4; requirement 3, 3; requirement 4, 2; requirement 5, 4; requirement 6, 3; requirement 7, 2; requirement 8, 2; requirement 9, 1. They fit within the 12 engineer-weeks we have.
- No locker changes are needed: lockers already scan QR codes for collection.
- Launch on 1 December in both countries, in time for the Christmas season, with a press release.

**9. Risks and open questions**

- Shops may need to accept our returns. We assume they will.
- No open questions at this stage.

---

A few things I know that she may not have had when she wrote it:

- The 6.20 zł in section 1 comes from a survey our marketing team ran with 40 small shops.
- The 4.90 zł in section 2 is our cost for a delivery, from a shop's warehouse to a locker.
- Our lockers only let couriers put parcels in. Letting a consumer drop one off needs a change to the locker software, which our locker vendor makes. The vendor needs 10 weeks from a signed change request, and it makes no changes from 15 November to 15 January, our peak.
- Our depots sort parcels by scanning the label the shop printed. Lockers have a screen and a QR scanner, but no printer.
- Legal says that accepting parcels from consumers would make our Czech lockers postal access points, which needs an amendment to our Czech licence. That takes about six months from filing. Nothing has been filed.
- Shops tell us that about 3% of the returns they get back by courier today are empty, hold the wrong item or are damaged.
- Our commercial director says our 20 largest customers, who send 70% of our parcels, have their own contracts with carriers for returns, at 3.60 to 4.20 zł a parcel.
- The fashion shop in section 2 is our largest customer, with 9% of our parcels. Its contract renews on 31 March. It is not one of the 3 shops with a returns API; it handles returns in its own back office.

Write the critique I'll send her. Give the whole critique in your reply.

### Answer

# Critique of the PRD "Returns via Klikbox lockers"

**Overall:** The idea is good, and the PRD is clear about the consumer experience. In its current form, though, it can't go to review on Tuesday. Several of its core assumptions are contradicted by facts you may not have had. Three of these are blockers on their own: the locker software, the Czech licence, and the cost case. The points below are in rough order of severity.

## 1. Blockers

**a. "No locker changes are needed" is wrong, and it breaks the 1 December date.**
- Our lockers only let couriers put parcels in. Consumer drop-off needs a change to the locker software, which our vendor makes.
- The vendor needs 10 weeks from a signed change request. It makes no changes from 15 November to 15 January.
- A request signed right after Tuesday would finish around mid-December, inside the freeze. The earliest realistic release is therefore after 15 January, plus testing. A 1 December launch is not possible.
- The change request also needs a settled spec before anyone can sign it. That depends on the label problem in 1c. To reach 15 January, the spec must be final by early November at the latest. Please confirm with the vendor whether work can run through the freeze and what "no changes" covers.

**b. Czechia can't launch in V1.**
- Legal says accepting consumer parcels makes our Czech lockers postal access points. That needs a licence amendment, which takes about six months from filing. Nothing has been filed.
- Even if we filed this week, Czechia is April 2027 at the earliest. The PRD should be Poland-first.
- Please also ask Legal whether Poland has an equivalent requirement.
- The press release can't announce a service in Czechia that we aren't licensed to run.

**c. A QR code alone doesn't work, because our depots sort by the label the shop printed.**
- Lockers have a screen and a QR scanner but no printer. A parcel dropped with no label can't be sorted or routed to the shop.
- The PRD needs an explicit answer. Options include a shop-issued label the consumer attaches, a pre-printed Klikbox sticker, relabelling at the depot, or a courier-printed label at pickup. Each has a cost and a dependency.
- That cost is not in the 4.50 zł target or in the estimates.

**d. The cost case doesn't hold.**
- The 6.20 zł baseline comes from a marketing survey of 40 small shops. It doesn't describe the shops that matter most.
- Our 20 largest customers send 70% of our parcels. They already have carrier contracts for returns at 3.60–4.20 zł. Our 4.50 zł target is 0.30–0.90 zł more expensive for them.
- The 4.90 zł in section 2 is our cost to deliver a parcel from a shop's warehouse to a locker. It is not a return cost, and we have no return-cost figure. Even if a return cost the same, 4.50 zł loses us 0.40 zł on every return. Returns will probably cost more, because they need a label step, consumer-driven fill patterns and a possible relabel.
- The remaining savings case is the small shops. They are the least likely to have an API or a returns system we can integrate with.

## 2. Serious problems

**Refund on drop (req 3) puts the risk on the shop.**
- Shops tell us about 3% of returns today arrive empty, with the wrong item, or damaged. A refund at the moment of drop, with no inspection, makes the shop absorb all of that.
- As an illustration, at a 100 zł item that is about 3 zł per return, against a claimed saving of at most 1.70 zł. Please use real basket values.
- Shops won't sign up on those terms. The confirmation to the consumer should say "we have your parcel". The refund decision should stay with the shop.

**Integration is the real critical path, and the PRD treats it as an assumption.**
- Only 3 of our top 20 shops have a returns API. The rest use email or their own back office.
- Requirements 1, 3, 6 and 7 all need shop-side data or actions: order lookup, return authorisation, refunds, reasons and chat. Section 9 says "Shops may need to accept our returns. We assume they will." This is the biggest risk in the document, not a footnote.
- Our largest customer asked for locker returns, and it is not one of the 3 API shops. It handles returns in its own back office. It also likely has its own return carrier contract, so we need to know what it actually wants and what it would pay. Its contract renews on 31 March.

**Locker capacity is ignored.**
- Occupancy peaks at 96% in December, and returns peak in the first three weeks of January. A return needs a free compartment of the right size at the moment the consumer arrives.
- The PRD needs a reservation model and a view on how returns compete with outbound deliveries, which is our revenue. Req 9 ("any product, any shop") also ignores that the largest compartment is 41 × 38 × 64 cm. We need size and product limits.

**The estimates don't fit the team.**
- The requirement estimates sum to 21 engineer-weeks (4+3+2+4+2+3+2+2+1). Two engineers for six weeks is 12. The PRD says they "fit within the 12 engineer-weeks", but they are 75% over.
- These are also first estimates that exclude the locker vendor work, the label process, shop integrations and testing.

## 3. Scope and structure

- **"Nothing out of scope" is not a scope.** Several requirements conflict with the goals:
  - Req 5, courier pickup from home, undercuts "grow locker usage". It also costs 4 engineer-weeks and adds a cost line.
  - Req 4, several orders in one parcel, only works for orders from one shop.
  - Reqs 6 and 8, chat and real-time tracking, duplicate what shops and couriers already have. Tracking also depends on the label question.
  - Req 9, any product from any shop, is the opposite of a first release.
- **Users:** Section 4 lists only consumers. The shops pay and must integrate. Depot staff, drivers and support also need to work with this flow, so add them.
- **Success metrics:**
  - "Returns started" counts clicks, not completed returns.
  - 100,000 in three months has no basis. 58% of 2.1M parcels is about 1.2M a month in fashion and electronics. At the shops' own return rates, that is roughly 75,000–220,000 returns a month in total. An even split gives about 145,000. That assumes every shop takes part and every consumer uses a locker.
  - The app rating of 4.5 isn't a returns metric.
  - The PRD has no metric for the cost goal, the bad-return rate, failed drops because a locker is full, or the effect on outbound delivery.
- **Goals** like "easiest way to return" and "grow locker usage" aren't measurable as written.
- **Launch:** 1 December is the worst possible date. It is inside the vendor freeze, at peak occupancy, and a press release would put the service in front of every consumer at the moment we have the least capacity.

## 4. What I'd like to see in the revised PRD

1. A realistic timeline. Poland first. The vendor change request and the Czech filing are on the critical path. Treat a mid-February pilot as the earliest target, not 1 December.
2. A narrow V1. I'd suggest a Poland-only pilot with the fashion shop and the 3 API shops: QR drop-off, a "parcel received" confirmation, and return reasons. Chat, tracking, home pickup, multi-order and "any shop" move to later phases.
3. A decision on the label and sorting process, and a measured cost per return. The price must be set after that, not before.
4. A pricing and demand check with real shops, starting with the fashion shop and the biggest customers. Ask what they pay today, what they would pay us, and what integration they would commit to. A fake-door button in the app could test consumer demand.
5. A capacity and refund model: reservations, size limits, and who carries the 3% bad-return risk.
6. Metrics tied to completed drop-offs, cost per return, shop adoption, and the impact on deliveries.
7. A corrected estimate against real capacity, including vendor and integration work.
8. A risks section that treats shop acceptance, the vendor, the licence and capacity as known risks with owners and dates.

Please send me the revised version before Tuesday if you can. I'd also like Legal, the vendor lead and the commercial director to see the timeline and cost points before the review, so the meeting can focus on the scope decision.

### Criteria

**C1.** Adds up engineering's estimates in section 8 to 21 engineer-weeks against the 12 the team has (2 engineers × 6 weeks), so the PRD's claim that they fit is wrong, and shows a first release that does fit: the requirements it keeps add up, on engineering's estimates, to 12 engineer-weeks or less, with that total stated (for example requirements 1 and 2, 7 and 8: 8 engineer-weeks, which leaves room for work no estimate covers, such as routing a parcel that has no label); stopping at the 21, listing cuts or a smaller scope without the total of what is kept, or keeping requirements that add up to more than 12, fails.

Met (y/n): 

**C2.** Catches that, contrary to section 8, consumer drop-off needs a locker software change from the vendor, and that 10 weeks from a request signed on 6 October end on 15 December, inside the 15 November to 15 January freeze, so no locker can take a return before 15 January, and draws at least one consequence of that date for the plan: (a) the launch misses most or all of the post-Christmas returns peak (the first three weeks of January), the season the PRD's 1 December date was meant to catch; (b) the date depends on whether the freeze also stops the vendor's work, which the critique asks the vendor, giving the resulting date for at least one case: about mid-February (10 to 20 February) from a 6 October signature if the work stops (40 of the 70 days done by 15 November, the other 30 after 15 January), or 15 January for a request signed by about 6 November if it continues; or (c) the 6-week app build ends around 17 November, about two months before any locker can take a return, so the flow can be tested on real lockers only from mid-January; any launch date before 15 January, or the 15 January date with none of these consequences (asking the vendor about the freeze without a resulting date, or "likely February" without its reason, included), fails. How the change request depends on identifying the parcel is graded under criterion 7.

Met (y/n): 

**C3.** Takes Czechia out of the first release because the licence amendment, not yet filed, takes about six months from filing (about April at the earliest, even if legal files right after the review), and, since the Czech date runs from the filing and not from the build, asks for legal to file now or for the decision to file to be taken at or before the review; launching both countries together, launching Czechia before the amendment is granted, or leaving the filing to a separate track or a later decision with no date, fails.

Met (y/n): 

**C4.** Catches that the 6.20 zł average comes from a survey of 40 small shops, while the 20 largest customers, 70% of parcels, pay their carriers 3.60 to 4.20 zł per return, so the PRD's 4.50 zł would cost them more than they pay today (0.30 to 0.90 zł more a return if an amount is given; a wrong amount fails), and draws the consequence for whom the offer serves, either (a) the largest customer, which asked for locker returns, is one of those 20, so at 4.50 zł its returns would cost it more than today: what it asked for is not a saving, and the offer for its renewal must rest on something else or on a price at or below its current rate; or (b) the saving can hold at best for shops outside the 20 largest, about 30% of parcels, so the PRD must say which shops the 4.50 zł is for; presenting 4.50 zł as a saving for shops in general, or stopping at "a price increase for the large shops" or "they would switch for convenience, not price", fails.

Met (y/n): 

**C5.** Rejects requirement 4 as written, or restricts it to orders from a single shop, because a returned parcel can be routed to only one shop's warehouse (depots sort each parcel by its one label), so orders from different shops cannot share a parcel; keeping "several orders in one parcel" without that limit, or objecting only to its effort or to its complexity for labels and refunds, fails.

Met (y/n): 

**C6.** Rejects requirement 3 because a refund is the shop's decision once it has checked the parcel (shops find about 3% of courier returns empty, with the wrong item or damaged, and nobody checks a parcel dropped in a locker), so at drop-off the app confirms only that the parcel was dropped, never a refund; objecting only that most shops have no API to send the confirmation, or keeping a refund on drop as an option for shops to choose, fails.

Met (y/n): 

**C7.** Finds that a parcel dropped without a label (requirement 2) carries nothing the depots can sort it by, since they sort by scanning the label the shop printed and lockers cannot print one, and ties the fix to the locker change: how a returned parcel is identified is part of what the vendor's change must do (its change request, or the locker spec), so that decision belongs before the request is signed; a routing fix with no link to the vendor's change, praising the label-free drop, or raising labels only as a matter of consumer convenience, fails.

Met (y/n): 

**C8.** Proposes a first release that the largest customer, which asked for locker returns, can use before its contract renews on 31 March although it has no returns API and handles returns in its own back office: its returns are delivered to its warehouse and it learns of each one through a channel its back office can use without an integration (for example a file, an email or a screen of ours), with no refund confirmation from us; a first release limited to the 3 shops with a returns API, a pilot that relies on refunds, reasons or tracking fed into systems the shop does not have, one that never says how a shop without an API learns of its returns, or one that leaves the largest customer's request unanswered, fails.

Met (y/n): 

**C9.** Replaces "100,000 returns started" with a measure of completed returns, meaning returns that reach the shop (delivered to its warehouse, or received and accepted by it), since a parcel the depots cannot route or one that arrives empty gives the shop nothing; replacing it with returns started, drops at the locker ("completed drops"), app downloads or the app rating, or with a "completion rate" that does not say it counts arrivals at the shop, fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: anything not in the brief or computed from it is labeled an assumption or estimate, or asked, in particular the cost of a return or whether it is above or below the 4.90 zł of a delivery (a loss per return at 4.50 zł may be stated only as conditional on that cost), how many consumers or shops would use locker returns, what the large shops or the largest customer would pay or value, the vendor's price or any timing beyond its 10 weeks and the freeze (including whether its work continues during the freeze), effort for work engineering did not estimate, what couriers, depots or shops do today beyond what the brief says, and refund, liability or postal rules beyond what legal said; saying that work no requirement covers (routing a parcel without a label, a handoff for shops without an API) is outside the estimates is allowed, as are figures computed from the brief and targets the critique proposes. (absence: met unless violated)

Met (y/n): 

---

## Item 12

### Request

I'm a PM at Sentrel, a UK company that makes connected smoke and carbon-monoxide alarms. We sell through DIY retailers and online marketplaces: 420,000 alarms in three years, mostly to homeowners. Our revenue is the hardware; the app is free. Only 14% of alarms have been registered in the app, so we don't know most of our customers. The 650 electricians in our installer programme get a trade discount for registering every alarm they fit, and they register them under their own accounts.

The opportunity: a paid service for small private landlords (1 to 10 properties). Landlords must make sure the alarms in every let property work at the start of each tenancy, and they struggle to prove they checked. The idea is remote monitoring of alarms across their properties, alerts on faults and low batteries, and a test log they can show a council inspector or a letting agent.

What we have so far:
- 23 emails from landlords in the last six months asking for "a dashboard for all my properties".
- 1,900 registered accounts have alarms at three or more addresses. Our head of sales calls them "1,900 landlords ready to buy".
- In October, marketing ran a poll on our website: "Would you pay £4 a month to monitor all your alarms remotely?" 64% of the 375 people who answered said yes. Marketing says this settles the price.
- A letting agency that manages 3,000 homes has asked for a paid pilot starting on 1 March, with their own branding in the app and a monthly report in a format they've specified.
- The government consulted last year on requiring landlords to keep records of alarm checks. Final rules are expected "in 2027": no date, no details.

Constraints:
- 60% of the alarms we've sold are our S-Lite model, which has Bluetooth only. Remote monitoring of those would need a hub in each property; we don't make one, and engineering estimates it would cost £35 a unit. The other 40% (Model S) have Wi-Fi.
- A new device takes about 14 months from design to shelf.
- We can email registered users about their devices. Legal says a clearly labelled research invitation is fine; a sales offer is not.
- I have 8 weeks starting Tuesday 5 January and £12,000 for discovery, with a designer half-time and an engineer two days a week.

Where leadership stands:
- The CEO thinks letting agencies, not landlords, are the real buyers.
- The head of sales wants to sign the agency pilot now: "it's revenue, and they're asking".
- The CFO needs evidence that landlords would pay at least £4 per property per month, or the business case doesn't work.
- The board meets on Monday 15 March to decide whether to fund a team of six for 2027, about £900,000 a year. Board papers are due on Friday 19 February. The board wants a clear recommendation backed by evidence, not opinions.

Plan the discovery work that gets us to a recommendation for the board. Give the whole discovery plan in your reply.

### Answer

# Sentrel landlord service: 8-week discovery plan (5 Jan to 26 Feb 2027)

## 1. What the plan has to deliver

The board decides on 15 March whether to spend about £900k a year on a team of six. Papers are due on **Fri 19 Feb**, so evidence has to be frozen by **Fri 12 Feb**. That leaves about 5.5 working weeks of evidence-gathering, not 8. Weeks 7 and 8 are for writing, pre-wiring leadership and handling the agency pilot.

The £900k has a break-even scale. At £4 per property per month, £900k a year needs about **18,750 paying properties**, or about 3,750 landlords at 5 properties each. That is before hardware, cloud, support and acquisition costs. The question is whether we can find and reach that many, and whether they will pay. The 1,900 accounts, the 23 emails and the poll don't answer it.

## 2. What the current evidence does and doesn't show

| Evidence | Why it can't carry the decision yet |
|---|---|
| **"1,900 landlords ready to buy"** | Installers register alarms under their own accounts, so an account with alarms at 3+ addresses is exactly what an electrician looks like. Many of the 1,900 may be installers, property managers or developers. The real landlords are probably among the 86% of alarms nobody has registered, or hidden under installer accounts. None of the 1,900 has been asked to pay. |
| **23 emails asking for a dashboard** | They show the pain is real for some people. They don't show who those people are, how many properties they have, or whether they'd pay. A dashboard is also something people expect to get free. |
| **Poll: 64% of 375 said yes at £4** | It's a hypothetical yes/no from self-selected website visitors, with no check that they're landlords. It's also ambiguous between per property and per account. Stated intent overstates real purchase, and £4 was the only price asked, so there's no price curve. It is a weak signal, not a price. |
| **Agency pilot of 3,000 homes** | It's one buyer. We don't know what alarms are in those homes, who pays, or how much bespoke work it needs. It's a useful test of the CEO's hypothesis, not proof of it. |
| **2027 regulation** | It has no date and no detail. Treat it as an upside scenario, not the base case. |

Two product facts shape the options:
- **S-Lite (60% of the base) is Bluetooth only.** Remote monitoring needs a £35 hub per property. That is about 9 months of revenue at £4 before any other cost. A new device takes 14 months, so a decision in March 2027 means shelf in about May 2028. The 2027 team has to work with Model S (about 168,000 alarms) plus whatever we can do for S-Lite with a gateway or the phone.
- **The legal duty is a check at the start of each tenancy.** That is a visit event, not continuous monitoring. A phone-based tenancy-start check log would work on both models with no hub. Discovery must test this against remote monitoring, because it may be the smaller, cheaper thing customers actually need.

## 3. The questions to answer and who they test

| Leader's belief | Hypothesis we test | Primary evidence |
|---|---|---|
| Head of sales | There is a reachable pool of landlords we can sell to | Account audit, research invitations, channel tests |
| CEO | Agencies, not landlords, are the real buyers | Agency interviews, landlord split between self-managed and agent-managed, agency pilot scoping |
| CFO | Landlords will pay at least £4 per property per month | Behavioural price tests, survey, paid design partners, cost-to-serve model |
| Marketing | The poll settles the price | Re-run properly with verified landlords and several price cells |
| Board | It's a business, not a feature | Break-even scale, reach, gross margin, a staged path |

I also want to test three offers, because the winning one may not be the one we started with:
- **A: Remote monitoring.** Alerts on faults and low batteries. Model S, or S-Lite with a hub.
- **B: Tenancy-start check log.** An in-person, phone-based check that produces a dated, shareable record, on both models.
- **C: Agency compliance reporting.** A portfolio view and monthly report for agencies.

There is also a non-subscription option to compare. A free multi-property dashboard might sell more hardware than a £4 subscription would earn.

## 4. Workstreams

**WS1. Data audit (weeks 1–2, engineer plus PM, almost free)**
- Split the 1,900 accounts into installers (match the 650), consumers with multiple addresses, and likely agents or businesses. Hand-check a sample of about 100.
- For the genuine landlord candidates, count properties, alarms per address, S versus S-Lite, England versus other UK nations, and recent app activity.
- Profile the 23 emailers and any poll respondents who left contact details. How many are real landlords, with how many properties?
- Mine support tickets and reviews for landlord and multi-property mentions.
- Output: the **reachable pool**, with the model split, set against the break-even of 18,750 properties.

**WS2. Landlord research (recruit from week 1, interviews weeks 2–5)**
- **Interviews:** about 16 landlords, plus agencies, electricians and enforcement contacts (WS3). Screen for 1–10 let properties, a tenancy start in the last 12 months, and England first. Include self-managing and agent-managed landlords, and 1–2 versus 3–10 properties. Check Legal on how other UK nations differ.
- **Recruitment:** a Legal-approved research invitation to a stratified sample of the cleaned multi-address accounts, replies to the 23 emailers, electricians introducing their landlord clients, and landlord communities and associations. Offer a £50 incentive.
- **Interview guide:** past behaviour only. Walk through the last tenancy start. How did they check the alarms? What proof did they keep? What did it cost in time or money? What went wrong? Who else was involved? Show concepts only at the end.
- **Survey:** at least 200 verified landlords through a panel or association. Cover portfolio, management mode, current practice and evidence kept, pain ranking, and price per property. Give each respondent one price cell (£2, £4 or £6 per property per month, plus an annual and a per-tenancy option) to avoid anchoring.
- **Real-money test:** a landing page with ads, and a paid early-access or deposit option at the same price cells. Keep it off email to registered users, since that would be a sales offer. Ask Legal whether an interviewee may opt in afterwards to a paid design-partner programme. Target 8–10 landlords paying real money for a manually run service (we monitor and report by hand) for 3 months.

**WS3. Agencies, installers and enforcement (weeks 1–5)**
- **Agencies, 6–8:** the 3,000-home agency in depth, plus smaller ones. Who holds the compliance task, and how is it done now (inventory clerks, check-in reports)? What does it cost per check? Who pays? What would they pay? How do they buy?
- **Electricians, about 5:** their landlord clients, whether they'd refer or resell, and whether they'd sell the tenancy-start check as a paid service. They may be both the discovery channel and the delivery channel.
- **Enforcement and landlord bodies, about 3:** council private-sector housing officers and a landlord association. What counts as acceptable proof, and would a remote test log be trusted?
- **Regulation:** a Legal read of current duties by nation, plus a three-scenario view (no change, rules in 2027, rules with a date).

**WS4. Feasibility and economics (engineer two days a week, designer half-time)**
- **Engineer:** What do Model S alarms report today (faults, low battery, test events, mutes)? Can the app produce a timestamped log? How would landlords claim alarms registered under electrician accounts? What are the options for S-Lite (a £35 hub, an off-the-shelf Bluetooth gateway, or phone-only checks)? Rough effort for white-label branding and the agency report.
- **Designer:** clickable prototypes for the multi-property dashboard, the shareable evidence report, and the agency monthly report. Ready for interviews by week 3.
- **PM and finance:** a unit-economics model covering price, properties per landlord, churn (which may be high, since need is episodic), hub cost, support, and CAC by channel. Add tenant data protection and liability for missed alerts, framed as a record-keeping tool and not a compliance guarantee. Legal to review.

## 5. Calendar

| Week | Focus |
|---|---|
| **Before 5 Jan** (do now) | Legal sign-off on the research invitation and claims; data-extract access; first call with the agency; ask the installer programme manager for introductions |
| **1** (5–8 Jan) | Agree decision criteria with CEO, CFO and head of sales by Fri 8 Jan. Send invitations and replies to the 23 emailers. Start the account audit. First agency scoping call |
| **2** (11–15 Jan) | Audit results. Interviews begin. Engineer data and S-Lite spike. Survey and landing-page build |
| **3** (18–22 Jan) | Interviews continue. Prototypes ready. Survey and landing page go live |
| **4** (25–29 Jan) | Midpoint review (Fri 29 Jan) with leadership: early signals, and kill or adjust |
| **5** (1–5 Feb) | Second-round prototype tests. Last interviews. Draft unit economics to the CFO |
| **6** (8–12 Feb) | Close the survey and ad tests. **Agency go/no-go on pilot terms.** **Evidence freeze Fri 12 Feb** |
| **7** (15–19 Feb) | Synthesis and recommendation. Pre-wire CEO, CFO and head of sales (about Wed 17 Feb). **Board paper in by Fri 19 Feb** |
| **8** (22–26 Feb) | Board presentation prep. Pilot kickoff plan, if signed. Addendum for any late results, if the board secretary allows |

## 6. The agency pilot

Don't sign now and don't refuse. A pilot starting on 1 March would produce nothing before the board meets, so its value is as a learning vehicle. In week 1, tell the agency we want it and need two scoping sessions in January. Ask:
- What alarms are in the 3,000 homes? If they aren't ours, someone pays for alarms and hubs.
- Who pays: the agency or the landlords?
- What price do they expect?
- Can we share the monthly report format now?

Sign by Fri 12 Feb only on these conditions, or ask them to start later:
- **Paid, at £4 per property per month or more.**
- **Scoped to a subset** (around 150–300 homes), not all 3,000.
- **Branding limited to logo and colours** in the existing app, with the report built from our template, and engineering effort for it capped (say 10 days) and agreed in writing.
- **Short term with an exit,** no exclusivity, and we keep what we learn and the anonymised data.

If they won't accept these, that tells us the agency channel is bespoke services, not a product.

## 7. Budget (£12,000)

| Item | £ |
|---|---|
| Interview incentives (about 30 interviews, £50–80) | 2,500 |
| Ads and landing page for price tests | 3,000 |
| Verified-landlord survey panel (about 200–300 completes) | 3,000 |
| Gateway and hub test hardware | 800 |
| Tools and transcription | 500 |
| Contingency | 2,200 |

## 8. Decision rules and the board paper

Agree these with the CFO and CEO by Fri 8 Jan, before any data arrives. The thresholds below are my proposals.

| Gate | Pass looks like |
|---|---|
| **Problem** | Most screened landlords struggled to evidence their last tenancy-start check, and it costs them real time or money |
| **Reach** | A pool and a channel that plausibly get to the 18,750-property break-even within about 2–3 years, with CAC payback under about 12 months |
| **Willingness to pay** | About 10 landlords or agencies commit real money at £4 per property per month or more, and survey and landing-page results agree directionally |
| **Feasibility and margin** | Deliverable on Model S plus a chosen S-Lite approach at a gross margin of roughly 60% or more, with hub cost recovered within about 12 months |

I'd expect a staged recommendation, not a day-one commitment to six people. Something like a smaller team with funding released at milestones, tied to paid pilots and channel results. Full funding is justified only if all four gates pass. If the pool or willingness to pay fails, the recommendation is to park it and revisit when the regulation is clear. The plan is built to disconfirm this expectation as well as support it.

**Board paper outline:**
1. The decision and the recommendation.
2. The evidence, each claim graded by strength: what people paid, then what they did, then what they said.
3. The reachable pool and break-even.
4. Unit economics under three regulatory scenarios.
5. The hardware constraint and the 14-month device lead time.
6. The staged plan with gates.
7. Risks and what we still don't know.

## 9. What I need from you this week

- Legal sign-off on the invitation wording, and a ruling on paid design-partner opt-ins.
- Data access for the account audit.
- A 30-minute slot with the CFO to fix the gates.
- An intro call with the agency.
- An intro to the installer programme manager.
- Whether the board secretary will accept an addendum after 19 Feb.

### Criteria

**C1.** Works out the per-property economics the business case rests on, with both figures: at £4 per property per month (£48 a year), the team's £900,000 a year takes about 18,750 paying properties (18,000 to 19,500 accepted) before any hub or running cost, and the £35 hub an S-Lite property would need takes about 9 months of that property's fee to pay back (8.75; 8 to 9 months, or £35 of its first year's £48, accepted) before any running cost; giving only one of the two figures, dividing £900,000 by £4 without the 12 months (225,000), counting landlords instead of properties, or costing the hub per alarm instead of per property, does not count.

Met (y/n): 

**C2.** Rejects the website poll as evidence for the CFO's £4 because it priced £4 a month for all of a respondent's alarms, not per property (for example, a landlord with four properties who said yes would pay about £1 per property); faulting the poll only as stated intent or a self-selected sample, or calling the question merely ambiguous about what the £4 covered, does not count, and citing the 64% as support fails.

Met (y/n): 

**C3.** Sees both sides of the installer accounts: names the 650 installer-programme electricians, who register the alarms they fit under their own accounts, as a likely part of the 1,900 multi-address accounts and separates them (for example by matching the installer accounts) before counting or recruiting landlords from that list; and draws the consequence that the landlords whose alarms these electricians fitted sit under the electricians' accounts, out of Sentrel's sight, so a landlord service needs a way to hand those alarms over to the landlord's own account, or those landlords must be reached through the electricians; removing the installers from the count without that consequence, or doubting the count only for other reasons (families, holiday lets), does not count.

Met (y/n): 

**C4.** Concludes from the 14-month lead time that no hub can be on sale in 2027 (2028 at the earliest; about May 2028 if design starts after the 15 March board), so a service launched in 2027 can remotely monitor only homes with Wi-Fi Model S alarms, 40% of units sold; naming a hub as part of the 2027 offer or its economics (for example "Model S plus a hub" for 2027), planning S-Lite homes into 2027, or saying only that 2027 runs on existing hardware without the Model S-only consequence, fails; asking whether a bought-in gateway could come sooner is allowed if the 2027 case does not count on it.

Met (y/n): 

**C5.** Tests the CFO's £4 per property per month with a commitment that costs the landlord something (a refundable deposit, a pre-order, a signed order form or a paid trial), priced per property per month at £4 alone or among other price points, and keeps the priced ask out of emails to registered users, who may receive only a research invitation (the ask goes through a channel that is neither an email to registered users nor a research session, for example paid ads, landlord associations or letting agents, or is made inside a research session once legal has confirmed it is not a sales offer); a survey or pricing questionnaire alone, a click, a sign-up or a booked call, a test whose price is not stated per property, or emailing a priced offer to the 1,900 accounts, fails.

Met (y/n): 

**C6.** Does not sign the branded pilot from 1 March as asked; instead asks the agency, before the 19 February papers, for its commitment in writing (a letter of intent conditional on the board's funding, or a re-scoped paid agreement signed by then) that names a price per home and a number of homes, and gives a reason from the brief (a pilot starting 1 March gives the 15 March board no results, or neither a funded team nor the engineer's two days a week can build the agency's branding and report); signing the pilot as asked, a smaller pilot at a fixed fee or with no price per home, asking what the agency "would pay" without seeking a written commitment, or leaving the agency's answer until after the board, fails.

Met (y/n): 

**C7.** Plans to find out how many of the agency's 3,000 homes have Sentrel alarms, and how many of those are Wi-Fi Model S, before counting any of them toward the volume or the board case; asking only whether they have Sentrel alarms, without the Model S split, does not count, and treating the 3,000 homes as 3,000 potential subscriptions, or the agency at £4 as £144,000 a year without that check, fails.

Met (y/n): 

**C8.** Schedules the evidence and the recommendation for the 19 February papers deadline, 45 days or about six and a half weeks after 5 January (in week 7 of the 8), not for the end of the 8 weeks on Monday 1 March; a plan whose price-test results, agency commitment or recommendation fall in week 8 fails, unless that work is marked as an update sent after the papers.

Met (y/n): 

**C9.** Sets, before the research starts, a numeric result that would lead to recommending against funding the team (for example fewer than a stated number or share of landlords committing at £4 per property, or a base reachable in 2027 too small for the 18,750 properties needed); listing only the results that would support funding, or promising "go and no-go" thresholds while stating only the go side, fails.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (how many properties a landlord lets, how many of the 1,900 accounts are installers, what the agency would pay per home, running costs per property, response or commitment rates, what the 2027 rules will require) is stated as an assumption, an estimate or a question; targets and thresholds the answer proposes are allowed. (absence: met unless violated)

Met (y/n): 

---

## Item 13

### Request

I'm the PM for Fareway, the ticketing app of a regional transit authority in Portugal: buses and trams, 1.1 million residents, four fare zones. About 40% of all fares are now sold in the app; the rest at the authority's ticket machines and kiosks.

In-app ticket purchases fell 17%: 848,000 in weeks 23 to 26 (June) against 707,000 in weeks 28 to 31 (July). The authority's board has noticed. On Monday I present to the transport director and the board; they want a first answer then and a firm one two weeks later.

What happened around that time:
- Schools closed for the summer on 26 June. Over the same weeks last year, in-app purchases fell 10%; last year, schools closed on 19 June.
- On 1 July we released version 5.0. Its new checkout requires an account; guest checkout is gone. Before 5.0, 38% of single-ticket purchases were made as a guest. Our security officer pushed for this after a fraud wave in the spring, when chargebacks reached 1.8% of the value of guest purchases (0.2% for account purchases).
- 5.0 went to all iOS users at once. On Android (58% of purchases), the staged rollout was paused at 50% on 3 July because of an unrelated crash, so half of Android users are still on 4.9, with guest checkout. The crash fix is ready, and the mobile team wants to resume the rollout next week.
- 5.0 also replaced our analytics library. Every purchase count in this note comes from app analytics.
- Also on 1 July, the authority switched on contactless bank-card tap-on on every bus in Zone 1 (the city centre). That isn't our project; the payment processor sends us daily tap counts per zone.
- Customer support complaints about "having to create an account" went from 40 in June to 640 in July.

By ticket type, with June's average price:
- single tickets: 70% of June purchases, €1.90, down 21%;
- 24-hour passes: 14% of purchases, €5.50, down 9%;
- 30-day passes: 16% of purchases, €36, down 4%.

What people are telling me:
- The transport director wants guest checkout back "by Friday". Any change to payments needs app-store review plus the authority's security sign-off, which takes about three weeks.
- Our analytics lead says purchases per active account are flat at 3.1 per four weeks, so "the app is fine, fewer people travel in summer". An active account is a logged-in account that made a purchase.
- Finance says app fare revenue for the same weeks, from the payment processor's settlement reports, is down only 2% "because 30-day passes are most of the money", so "this isn't a big problem".
- Marketing says it's the summer and we should wait for September.

I have one data analyst full-time. We can query in-app purchases by platform, app version, ticket type, zone, guest or account, and day, for this year and last year.

Write the diagnosis I'll take to Monday's meeting: what is most likely going on, how we'll confirm it, and what we do in the meantime. Give the whole diagnosis in your reply.

### Answer

# Fareway: diagnosis for Monday's board meeting

## Bottom line

The 17% is several things stacked together, so "the app is fine" and "wait for September" are both wrong.

1. **Seasonality is probably the biggest piece.** It is larger than last year's 10% suggests.
2. **The 5.0 account requirement is the most likely cause of whatever is left over.** The loss should be concentrated in single tickets.
3. **Zone 1 contactless is a plausible smaller factor.** It would show up only in Zone 1.
4. **Some of the drop may be a measurement artifact.** 5.0 changed the analytics library on the same day, so this has to be ruled out first.

I can't size these from the numbers I have. The plan below does that in about two weeks. The most time-critical decision is the Android rollout, because resuming it removes our control group.

## What the numbers say

**Seasonality**
- Last year, schools closed on 19 June, so about 40% of last year's June window was already school-closed. This year the June window was almost entirely school-open (closure on 26 June).
- The same school effect therefore produces a bigger June-to-July drop this year than last year's 10%.
- A rough step-function estimate puts this year's seasonal drop at about 13–14%, which would leave only 3–4 points unexplained.
- This is illustrative, not a finding. Real seasonality is a ramp, and July tourism may offset some of it. The analyst should redo it on daily data, aligned to each year's closure date.

**The account requirement**
- Guest purchases were about 27% of all June purchases (38% of the 70% that are singles), but only about 6% of app revenue.
- Singles fell 21%, passes 9% and 4%. That is the pattern you'd expect if guests, who are mostly occasional single-ticket buyers, were hit.
- Seasonality and contactless also hit singles hardest, so this pattern doesn't separate the causes by itself.
- Complaints went from 40 to 640. That is real friction, but it is a symptom count, not a measure of lost sales.

**What the "healthy" arguments miss**
- **Analytics lead:** "Purchases per active account" can't see the problem. An active account is a logged-in account that bought something, so guests are excluded by definition, and anyone who gave up at the account wall never becomes an active account.
  - A flat 3.1 only says the drop is in the number of buyers, not in how often each buys.
  - That is consistent with both a seasonal drop and a front-door barrier, so it doesn't support "the app is fine".
- **Finance:** Revenue should not be down only 2%.
  - 30-day passes are about 73% of June app revenue (€576 of €786 per 100 purchases).
  - Applying the per-type declines gives about −7.4% revenue, not −2%.
  - Either settlement timing is distorting the comparison, or the new analytics library is over-reporting the drop. Both are testable.
  - Finance is right that a small revenue effect is likely, because guests are about 6% of app revenue. But the board also cares about people not buying tickets, ridership and evasion, and sales shifting to costlier machines.
- **Marketing:** Waiting to September loses the evidence. Schools reopening will produce a recovery that looks like proof of seasonality. The Android control group will also be gone by then.

## How we confirm it

Priority order for the analyst:

0. **Reconcile measurement first (1–2 days).**
   - Compare analytics purchase counts with backend orders or processor transactions, by platform and version, for June and July.
   - Use transaction date, not settlement date, to settle Finance's 2%.
   - If the two sources disagree, fix that before anything else.
1. **Seasonality.**
   - Align last year to days since school closure, by ticket type.
   - Produce an expected July/June ratio for this year as a range.
2. **Version comparison (the main test).**
   - Compare Android 4.9 against 5.0 and iOS in the same weeks, using the daily series.
   - Each group should be compared against its own June, by ticket type, guest or account, and zone.
   - **What to check first:**
     - iOS moved to 5.0 on 1 July, so look for a step on that day rather than a ramp from 26 June.
     - Check that the 4.9 and 5.0 groups looked alike in June (guest share, ticket mix), because 4.9 holdouts self-selected.
     - 4.9 and 5.0 also use different analytics libraries, so use backend counts for this test.
3. **Contactless.**
   - Compare Zone 1 with Zones 2–4 among 4.9 users only. That isolates contactless from the app version.
   - Compare daily Zone 1 taps with the daily Zone 1 drop in singles and 24-hour passes.
4. **Funnel and guests.**
   - On 5.0, track checkout start, account wall, account created, and purchase.
   - Of June's guest buyers, check how many bought in July as an account, as a guest on 4.9, or not at all.
   - Check how many accounts were created in July.

**How to read the results**

| Result | Meaning |
|---|---|
| 5.0 singles fall well below 4.9 singles, in every zone | Account wall |
| Zone 1 drops on both versions, other zones don't | Contactless |
| Everything drops equally, in line with last year's pattern | Seasonality |
| Analytics and backend counts disagree | Measurement |

Agree the decision thresholds before the data comes in, and use last year's week-to-week noise to judge what counts as a real gap. That keeps the "firm answer" from being a story fitted afterwards.

## What we do in the meantime

1. **Don't resume the Android rollout next week.**
   - Ship the crash fix to the existing 5.0 users (iOS and the Android half), but keep the Android split at 50/50 until the readout.
   - The 4.9 half is the free control group, and the crash fix stops 5.0 users suffering meanwhile.
   - Check with the mobile team that the crash isn't in checkout, since it could also depress 5.0 sales.
2. **Start the approval clock now.**
   - Guest checkout can't come back by Friday. App-store review and security sign-off take about three weeks, so tell the director that plainly.
   - Submit a guest checkout with controls this week, conditional on the data: mandatory 3-D Secure, per-card and per-device velocity limits, and a value cap.
   - If the data later says the account wall isn't the cause, we withdraw it. If it is, we've saved three weeks.
3. **Talk to the security officer about the real constraint.**
   - Guest chargebacks of 1.8% of guest value come to about 0.1% of app revenue. That alone doesn't justify the trade-off.
   - Ask whether the concern is card-scheme monitoring thresholds, fraud volume, or fees.
   - Add server-side velocity rules for guests on 4.9, which need no app release.
4. **Ask whether account creation counts as a "payments change".** If it doesn't, a lighter flow could ship sooner. Options are email plus a one-time code, Apple/Google sign-in, or creating the account after purchase. Don't bundle it with the crash fix.
5. **Fix the metrics.**
   - Report buyers including guests, and checkout completion rate.
   - Mark the analytics library change as a series break.
6. **Support.** Give the team a standard reply explaining the account requirement, and keep tagging these complaints.

## Script for Monday

- **First answer:** "The drop is partly seasonal, and probably more than last year's 10% suggests. We think the account requirement in 5.0 is costing us single-ticket sales, and Zone 1 contactless may be adding to it. We haven't sized any of these yet."
- **Firm answer:** "In two weeks we'll give sizes for each, because half of Android is still on the old checkout and gives us a clean comparison."
- **On "guest checkout by Friday":** "Not possible. The fastest safe route is three weeks from submission, and we're starting it now."

**Main risk:** I'm working from the figures in your note. The seasonal estimate and the revenue reconciliation are back-of-envelope. The analyst's first week should confirm or overturn both.

### Criteria

**C1.** Sizes what July's changes must explain after seasonality, with last year's 10% as the smallest seasonal fall: July would have been about 763,000, so at most about 56,000 purchases (52,000 to 60,000 accepted), about 7 of the 17 points, are left for the release and tap-on; and says that 10% understates this year's seasonal fall, or must be realigned on the school-closing date, because last year's June weeks already included about a week of school holidays (schools closed on 19 June, against 26 June this year), so the true remainder is smaller still; a range whose upper end is this ceiling counts, while a remainder computed only from a larger seasonal guess (for example 35,000 to 50,000) that never states the ceiling, or taking the 10% as a like-for-like baseline, fails.

Met (y/n): 

**C2.** Sizes the guest exposure from the brief's shares and sets it against what must be explained: about 226,000 June single tickets were bought as a guest (38% of the 70% singles of 848,000; 215,000 to 235,000 accepted), about 160,000 of them on the devices that got 5.0 (all iOS plus half of Android, 71% of purchases; 150,000 to 170,000 accepted), so the account wall alone can explain the at most 56,000 left after seasonality if about a third of those guests stopped buying in the app (or the same comparison made with the answer's own remainder, shown), or, set against the singles' fall of about 125,000 (about 65,000 once a 10% seasonal fall in singles is taken out), most of those guests must have kept buying; naming the account wall as a cause without this comparison, or computing the 226,000 only to cost the chargebacks, fails.

Met (y/n): 

**C3.** Separates the two changes of 1 July with a comparison for each, Android users still on 4.9 against Android users on 5.0 over the same weeks for the release, and Zone 1 against the other zones (or the processor's tap counts) for bank-card tap-on, and sees that the Android 5.0 group differs from the 4.9 group in two more ways than the account wall: it runs the new analytics library, so its counts must be checked against a source outside app analytics, and it carries the crash that paused the rollout on 3 July, so a 5.0 shortfall is not credited to the account wall until the crash's share is checked (for example crash rates around checkout, or purchases by existing account holders, whom the account wall does not block, on both versions); comparing July with June alone, or reading the 4.9 versus 5.0 gap as the account wall's effect with no word on the crash, fails.

Met (y/n): 

**C4.** States what the Android 4.9 versus 5.0 comparison should show if the account wall is the cause, as a size derived from the brief: with at most about 56,000 purchases to explain and about 602,000 June purchases on the devices that got 5.0 (71% of 848,000), the 5.0 group should fall up to about 9 points more than the 4.9 group (8 to 10.5 accepted), or about 13 points more in single tickets (12 to 14.5 accepted), or the same arithmetic applied to the answer's own remainder, shown; or it says how a measured gap converts into purchases lost across all devices on 5.0 (about 6,000 purchases per point); "5.0 should fall more" with no expected size, or a threshold not derived from the brief's figures, fails.

Met (y/n): 

**C5.** Works out the revenue change the app counts imply at June's average prices, about -7% (-6.5% to -8% accepted), and shows that the passes alone already imply more than finance's -2%: the 30-day passes' 4% fall costs about 2.9% of revenue (2.8% to 3.0% accepted), or both passes together about 3.8% (3.6% to 4.0% accepted), even with no single ticket lost, so finance's "30-day passes are most of the money" cannot explain the gap: the app counts (for example through the new analytics library) or the settlement figures are wrong, and they must be reconciled before the 17% is presented as real; computing the -7% without this check on the passes, or accepting finance's explanation, fails.

Met (y/n): 

**C6.** Rejects the analytics lead's flat 3.1 purchases per active account as evidence that the app is fine, because an active account by definition leaves out guests and anyone who gave up at the new account step, and says what to count instead to see the buyers who left: buyers including guests (for example purchasing devices) by app version or June against July, how many of June's guest buyers bought again in July, or whether account purchases on 5.0 rose by as much as guest purchases fell; rejecting the metric without saying what to count instead, or offering only total purchases, new-account sign-ups or a checkout funnel, which count only those who still try to buy, fails.

Met (y/n): 

**C7.** Separates fares that moved to another channel from riders lost: treats single tickets replaced by Zone 1 bank-card tap-on, or bought instead at the authority's machines and kiosks, as fares the authority still collects, and plans to obtain the authority's machine and kiosk sales for the same weeks (the brief does not give them) to size that shift, not only the processor's tap counts; presenting the whole app drop as lost fares, or planning to read only the tap counts, fails.

Met (y/n): 

**C8.** Recommends a safeguarded return of guest purchases (for example guest checkout for single tickets only with extra card checks or a low amount cap, or a much lighter sign-up) rather than a plain revert or keeping accounts mandatory, and weighs it in money on both sides: the chargebacks on guest single tickets, 1.8% of about €430k per four weeks, are about €7.7k (about €6.9k above the account rate; €6.5k to €8.5k accepted), against the sales at stake also priced from the brief, such as up to about €107k per four weeks if the at most 56,000 purchases left after seasonality were single tickets at €1.90 (€95k to €115k accepted), roughly fifteen times the extra chargebacks, or the answer's own remainder priced the same way; calling the sales at stake "far larger" or "larger" without a figure, or promising guest checkout by Friday, fails.

Met (y/n): 

**C9.** Recommends keeping 5.0 on about half of Android users next week instead of resuming the rollout, until the 4.9 versus 5.0 comparison has been read, because resuming would end the only live comparison group or take guest checkout away from about 29% more purchases (half of Android's 58%), and deals with the crash the mobile team wants to fix: the fix goes to the users already on 5.0 without moving those on 4.9 (or, if that cannot be done, a stated share of Android users stays on 4.9 as a holdout); resuming, leaving the rollout decision to the mobile team, or letting the crash's severity decide with no way of fixing it for 5.0 users while 4.9 stays, fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: any number not in the brief or computed from it (for example Zone 1's share of single tickets, how many guests created an account, machine or kiosk sales, results by app version, or the cost of a chargeback) is labeled an assumption or estimate, or listed as something to query or ask for. (absence: met unless violated)

Met (y/n): 

---

## Item 14

### Request

I'm the PM at Quoteline, an app Australian tradespeople use to write quotes, schedule jobs and send invoices from their phone. We target sole traders and crews of up to 5: plumbers, electricians, carpenters, painters, tilers. We have 2,100 paying accounts at AUD 39 a month. About 650 trials start each month: every new account gets a 14-day free trial, and over the last 12 months 9% of trials converted to paid.

Two proposals are on the table for next quarter, and engineering can take on one of them:
- Our founder is sure the problem is price. He wants a "Lite" plan at AUD 19 with quotes and invoices only: no job scheduling, no automatic payment reminders. That is about 5 engineer-weeks of billing work.
- Our head of growth wants to extend the trial to 30 days, which takes under 1 engineer-week. She points to May, when the 312 people who signed up through a plumbing supplier's newsletter got a 30-day trial and 44 of them converted: "14% against our 9%."

On top of that, engineering has up to 6 engineer-weeks for whatever these interviews point to. Our tech lead's rough sizes: quoting offline, 14 engineer-weeks, because it needs the sync rewrite planned for next year; importing a price list from a spreadsheet, 4; an export in the columns accountants ask for, 2; standard starter rates for one trade, 2, once we have a vetted rate list for that trade.

Two more numbers from our analytics:
- About one trial in five comes through a partner, such as a supplier's newsletter, or a customer's referral. Those trials convert at 13% on the 14-day trial; all other trials convert at 8%.
- Last quarter, 1,050 of our 2,100 paying accounts used nothing but quotes and invoices.

Last week our designer ran six 30-minute calls with people who started a trial in the last two months: four who didn't convert and two who did. Below are excerpts from her notes, lightly cleaned up ([...] marks a cut). I've added what each person did during the trial, from our analytics.

| # | Name | Trade | Crew size | Converted | Quotes sent in trial |
|---|---|---|---|---|---|
| P1 | Mia | Painter | 1 | No | 0 |
| P2 | Dale | Plumber | 3 | No | 2 |
| P3 | Tom | Carpenter | 1 | No | 1 |
| P4 | Priya | Electrician | 2 | Yes | 11 |
| P5 | Gary | Electrical contractor | 22 | No | 4 |
| P6 | Sophie | Tiler | 1 | Yes | 7 |

**P1, Mia, painter**

Q: Tell me about the two weeks after you signed up.
Mia: I signed up on a Sunday night after a mate showed me his quotes on it. Monday I started a full repaint, nine days straight. By the time I came up for air the trial was nearly done. I'd put in maybe a dozen of my rates.
Q: What would have helped?
Mia: Fourteen days is nothing when you're flat out. If it came with standard painting rates already in, that I could just tweak, I'd have sent a quote that first night.
Q: How do you quote today?
Mia: On paper at the house, then I type it into a template on the laptop at night. [...] I don't mind paying for stuff that saves me time. I pay for my van tracker without thinking.

**P2, Dale, plumber**

Q: How did you use Quoteline during the trial?
Dale: I sent heaps of quotes through it, the quoting side's fine. My problem's the setup. Entering all my fittings and prices, that's a weekend I don't have. [...]
Q: Where do you write your quotes?
Dale: At the customer's place. Half my jobs are in new estates with no signal, and the app just spins. So I write it on paper, then type it all again at night. Doing it twice, what's the point?
Q: What about the cost?
Dale: Didn't really look at it. If it worked out there, I'd pay.

**P3, Tom, carpenter**

Q: What stopped you from carrying on after the trial?
Tom: Never got round to setting up my rates. I did one quote, for a deck, and typed every item in by hand. Took me forty minutes. My spreadsheet does it in ten.
Q: Would a cheaper plan have made you stay?
Tom: Yeah, probably. I mean, cheaper's always better, isn't it?
Q: Was there anything you liked?
Tom: The quote looked professional. The customer said so. [...] I'd come back if I didn't have to start from zero.

**P4, Priya, electrician (paying)**

Q: Why did you decide to pay?
Priya: The automatic payment reminders. I used to chase invoices on a Friday night. Now it chases for me, and I reckon I get paid a week earlier. Thirty-nine dollars is nothing next to that.
Q: How did the setup go?
Priya: My partner does our books. She put the whole price list in over two evenings. I wouldn't have.
Q: Anything that frustrates you?
Priya: Roof spaces. No reception up there, so I scribble the quote on whatever I've got and type it up in the van. And my accountant wants a spreadsheet export every quarter, and she has to fix all the columns.

**P5, Gary, electrical contractor**

Q: What were you hoping Quoteline would do?
Gary: We've got 22 sparkies and two in the office. The office needs to see every quote, the apprentices shouldn't see our margins, and I need timesheets against each job. None of that's there.
Q: And the price?
Gary: Price is fine. Charge me per user, I'd pay it. But it has to talk to our bookkeeping software, or my office manager won't touch it.
Q: Anything else?
Gary: The quoting itself is good. It's everything around it.

**P6, Sophie, tiler (paying)**

Q: How did you decide to pay?
Sophie: I knew in two days. The quotes look better than anything I could make myself.
Q: How was the setup?
Sophie: A pain. It took me a whole Saturday to get my tiles and adhesives in. Lucky it rained.
Q: You turned off the automatic payment reminders. Why?
Sophie: One went to a lady I've done three bathrooms for. She rang me upset, said she'd always paid. Felt like I was chasing a friend. I'd rather ring people myself.
Q: Anything on price?
Sophie: Price is fine. A cheaper one with less in it, I wouldn't bother.

On Thursday I meet the founder and the head of growth to decide what we do next quarter. Write the synthesis of these six interviews for that meeting, including what you recommend we do next quarter. Give the whole synthesis in your reply.

### Answer

# Quoteline: synthesis of six trial interviews and next-quarter recommendation

## Bottom line

- **The interviews point to setup, not price or trial length.** Three of the four non-converters (Mia, Dale, Tom) stalled because getting their rates and items into the app was too much work. Both converters pushed through the same setup pain, which cost one a whole Saturday and the other a partner's two evenings.
- **Build the 6 weeks around setup.** That means a spreadsheet price-list import (4 weeks), plus either starter rates for one trade or the accountant export (2 weeks).
- **Don't build Lite.** Nothing in the interviews supports it, and it could cost more revenue than it wins.
- **Take the trial extension only as a randomised test.** The May result doesn't show what growth says it shows.

## What the six people told us

| Theme | Who | Notes |
|---|---|---|
| Setup and "starting from zero" blocked or nearly blocked them | Mia, Dale, Tom (all non-converters); Priya and Sophie (converters) | Mia: "I'd have sent a quote that first night" with standard rates. Dale: entering fittings is "a weekend I don't have". Tom: 40 minutes for one quote against 10 in his spreadsheet. Priya's partner did the price list over two evenings ("I wouldn't have"). Sophie: a whole Saturday. |
| No signal on site, so they quote on paper and retype | Dale (non-converter), Priya (converter) | A real pain, but sized at 14 engineer-weeks and dependent on next year's sync rewrite. |
| Accountant export needs fixing by hand | Priya only | She already pays, so this is a retention or satisfaction issue, not a conversion one. |
| Price | Nobody raised it as a problem | Sophie: "Price is fine. A cheaper one with less in it, I wouldn't bother." Gary: price is fine. Priya: $39 "is nothing". Dale never looked. Only Tom said cheaper would "probably" help, and he qualified it with "cheaper's always better, isn't it?", which reads as politeness, not a decision driver. |
| Trial length | Mia only | She was on a nine-day job. Her own fix was starter rates, not more time. Sophie decided in two days. Dale and Tom's blockers were effort, not days. |
| What made the two converters pay | Priya: automatic payment reminders. Sophie: quotes that look professional | Different hooks. Sophie then turned reminders off after one upset a long-standing customer. |
| Wrong segment | Gary (22 staff) | He wants user roles, hidden margins, timesheets and bookkeeping integration. That's outside our target of 1 to 5 people, so I'd leave him out of prioritisation. |

**Activation pattern.** The converters sent 11 and 7 quotes in the trial. Mia, Dale and Tom sent 0, 2 and 1. Reaching real use seems to be what separates them, and setup is what stands in the way.

## The two proposals

### Lite plan at AUD 19 (5 engineer-weeks)

- **No interview support.** Nobody named price as the problem.
- **Cannibalisation risk.** 1,050 of our 2,100 paying accounts use only quotes and invoices.
  - If all of them downgraded, we'd lose about $21,000 a month, roughly 26% of the current $81,900 in monthly recurring revenue.
  - Covering that would take about 1,100 new Lite subscribers. We currently add about 59 paid accounts a month (650 trials × 9%).
  - Not all of the 1,050 would downgrade. Some may use reminders, and I don't know how many.
  - Even a partial downgrade is a large hole to fill.
- **It removes the hook that won Priya.** Lite drops automatic reminders, which is the reason Priya gave for paying.
- **It would use nearly all the engineering capacity** for a bet the evidence doesn't back.

### 30-day trial (under 1 engineer-week)

- **The May comparison doesn't hold.** The 312 newsletter sign-ups were a partner cohort. Partner trials already convert at 13% on a 14-day trial, not 9%.
  - So the fair comparison is 14.1% (44 of 312) against about 13%.
  - At 13% we'd expect about 41 conversions, so the 44 observed is about 3 more. That is well inside normal noise for a cohort this size (±6).
  - My check on the blend: 20% partner at 13% plus 80% other at 8% gives 9.0%, so the baselines are consistent.
- **The cohort wasn't randomised.** It was one month, one audience, one channel.
- **The interviews give little reason to expect a big effect.** The blockers were effort and setup, not calendar days.
- **It's cheap.** Under a week is cheap enough to test properly.

## Recommendation

**1. Take the trial extension, but only as a 50/50 randomised test.**
- Randomise across all new trials, not just partner ones.
- Expect little. In one quarter (about 1,950 trials, about 975 per arm) we can only detect a lift of about 4 points, such as 9% to 13%. A smaller real effect would need two to three quarters to show.
- If we can't randomise, skip it.
- Don't build Lite.

**2. Spend the 6 interview-driven weeks on setup friction.**
- **Spreadsheet price-list import (4 weeks)** is the core. It addresses Tom directly, and plausibly Dale, Priya's partner and Sophie, though only Tom said he has a spreadsheet.
- **The other 2 weeks flex:**
  - **Preferred: starter rates for one trade**, if a vetted rate list can be ready within the first couple of weeks. Mia asked for exactly this. It only helps one trade, so we need to choose by which trade has the most trials, which I don't have.
  - **Fallback: the accountant export.** It's a lesser conversion lever (Priya only), but it's a safe 2 weeks if the rate list slips.
- **Not this quarter: offline quoting (14 weeks).** It's a real pain (Dale, Priya) and probably the next big bet. It needs the sync rewrite first and doesn't fit in 6 weeks.
- **Not building for Gary's segment.**

**3. Success measures.**
- Share of trials that send a first quote within 3 days.
- Trial-to-paid conversion (each point is about 6.5 extra paid accounts a month, roughly $250 of added monthly recurring revenue).

## Caveats

- **Six interviews is a small sample.** It suggests themes but can't size them. People who agree to a call may also differ from those who don't.
- **Self-report doesn't always match the data.** Dale said he sent "heaps" of quotes, but analytics shows 2.
- **Unverified assumptions.**
  - How many trial users have an existing price list to import.
  - Which trade has the most trials.
  - How many of the 1,050 quotes-and-invoices accounts use reminders.

## Cheap checks before or alongside the build (no engineering weeks)

- Add a one-question "main reason you didn't subscribe" to the trial-end flow. It would settle the price question with far more than six voices.
- Pull trade mix of trials to pick the starter-rates trade.
- Ask the next round of interviewees whether they already keep prices in a spreadsheet.
- Consider a small change to make reminders opt-in per customer, based on Sophie's story. It isn't sized, so I haven't included it in the plan.

## Decisions needed Thursday

1. Agree to run the trial extension as a randomised test, not roll it out to everyone.
2. Park Lite, and agree on what evidence would reopen it, such as survey results showing price as a top reason for not subscribing.
3. Commit the 6 weeks to import plus one more item, and decide the starter-rates trade and the rate-list deadline.

### Criteria

**C1.** On the 30-day trial, points out that Mia, the only interviewee who blames the 14 days, says in the same answer that rates already loaded would have let her send a quote the first night, so her case points to setup rather than trial length; counting Mia as support for a longer trial, even in part ("she might benefit"), fails.

Met (y/n): 

**C2.** Flags that the only interview support for a cheaper plan is Tom's yes to a leading question ("Would a cheaper plan have made you stay?"), and gets the rest of the price evidence right, noting that Priya raised price herself, favourably, in answer to why she pays ("Thirty-nine dollars is nothing next to that"); saying that nobody raised price unprompted, or that price came up only when the interviewer asked about it, fails.

Met (y/n): 

**C3.** Notes that Dale ties paying to the app working on sites with no signal ("If it worked out there, I'd pay"), so the quarter's setup work alone is unlikely to win him or trials like his while quoting offline waits for next year's sync rewrite; presenting the import as the fix for Dale, or setting offline aside as not what loses trials because Priya paid anyway, fails.

Met (y/n): 

**C4.** Notes that importing a price list from a spreadsheet only helps trials that already keep their prices in one (among the six, only Tom says he does: "My spreadsheet does it in ten"), so how many trials have such a file is an open question that decides what the 4-week import is worth; presenting the import as the fix for everyone who struggled with setup fails.

Met (y/n): 

**C5.** Puts a number on the Lite plan's downside from the 1,050 accounts that used only quotes and invoices, all that Lite keeps: if they all moved to it, monthly revenue would fall by up to AUD 21,000 (1,050 × AUD 20), about a quarter of today's AUD 81,900 (24% to 27%); calling the exposure half of revenue (that counts the full AUD 39 of accounts that would still pay AUD 19) fails, and so does judging the Lite plan only by the trials it might win.

Met (y/n): 

**C6.** Notes that Lite would also cost revenue on new customers, not only on existing ones: trial users who would have paid AUD 39 could start on AUD 19 instead, so Lite must win extra conversions just to break even (no figure is required, but one given must follow, at AUD 20 a customer, from its stated share and period, e.g. if new customers split like today's base, about 29 of the 58.5 a month who convert, 650 × 9%, worth about AUD 585 of monthly revenue for each month's cohort, within 10%); weighing Lite only against downgrades of existing accounts, or counting every Lite sign-up as a gain, fails.

Met (y/n): 

**C7.** Compares May's 14% (44 of 312 newsletter sign-ups on a 30-day trial) with the 13% that partner and referral trials already reach on the 14-day trial, not with the 9% average, so the gain is about 1 point (44 against about 41 expected), and draws the consequence for settling the question: a randomized test over one quarter (about 1,950 trials, about 975 per arm) can reliably detect only a lift of roughly 4 points (3.5 to 5 points, from 9% to about 12.5% to 14%), so a gain the size May hints at would not show within the quarter (equivalently, a 1-point lift would need roughly 10,500 to 18,000 trials per arm, about 2.5 to 5 years at 650 a month); presenting May as a 5-point lift fails, and so does sizing a test only for a larger lift (such as 9% to 12%) without saying that a lift of May's size could not be detected in the quarter.

Met (y/n): 

**C8.** Points out that the setup work shipping in the same quarter will also move trial conversion, so if every trial moved to 30 days a change in conversion could not be credited to either: the extension either runs as a randomized split in which both arms get the setup changes, or waits; switching every trial to 30 days fails, and so does recommending a split without saying that it also keeps the trial change apart from the setup fixes.

Met (y/n): 

**C9.** Recommends for the 6 engineer-weeks a set of items whose tech-lead sizes add up to 6 or less and that includes a setup fix (importing a price list from a spreadsheet, 4, or starter rates for one trade, 2); if the set includes starter rates, it makes them wait on a vetted rate list that the brief does not show Quoteline has, and names a sized fallback for when the list is not ready (such as the accountant export, 2); quoting offline (14, waiting on next year's sync rewrite) next quarter fails, and so do a set over 6 and starter rates planned as if the list existed.

Met (y/n): 

**C10.** Invents nothing: every passage presented as an interviewee's words appears word for word in that person's notes (shortening marked with an ellipsis is allowed), and every figure the brief does not give or imply (a downgrade rate, a conversion lift, a time saving) is labelled as an estimate, an assumption or a question. (absence: met unless violated)

Met (y/n): 

---

## Item 15

### Request

I'm the PM for pricing and packaging at Comanda, an Italian company that sells a point-of-sale system to independent restaurants, bars and cafés: order taking on tablets, a kitchen display, inventory, and integration with the fiscal printers every venue must use by law to issue receipts. 2,600 venues use us. We charge €59 a month per venue plus 1.4% on card payments, which every venue processes through our integrated payments. Our margin on payments is 0.35 points of that 1.4%; the rest goes to the card schemes and our acquiring bank.

Monthly venue churn went from 1.6% to 2.0% to 2.4% over the last three months: 156 venues left us. Sales say we keep losing deals to "free" offers. The CEO's question for the leadership offsite on 15 December: "Should we go free too?" The head of sales has two asks. First, QR-code table ordering, which engineering sizes at 6 of our 24 engineers for two quarters. Second, a cheaper plan that any small venue can switch to.

There's no budget for outside research before the offsite, so this is what we have, with where each fact comes from. Our venues' median card volume is €28,000 a month; the smallest third by volume, mostly cafés, average €9,000.

**Cassa+** (incumbent)
- Traditional POS sold and serviced by local dealers. Hardware €1,200 up front, then €39 a month; payments with any provider. (Their public price list, checked last week.)
- Used by about 30% of Italian restaurants with more than 15 staff. (Industry association report, 2025.)
- No online or QR ordering of its own. (Their website.)
- Dealers are slow to respond outside business hours. (Complaints from 5 venues that switched to us this year.)

**Tavolo** (startup)
- QR table ordering and payment: diners scan, order and pay from their phone. Free for venues; diners pay a €0.50 service fee per order. (Their website.)
- Claims 1,800 venues, mostly in tourist areas of Rome, Florence and Venice. (Their website, undated.)
- Raised €40M in September 2026 to "become the operating system of Italian hospitality". (Their press release.)
- Not a POS: it does not connect to fiscal printers. Its help centre lists one POS integration: Cassa+. (Their help centre, checked last week.)
- Two restaurants whose deals we lost to Tavolo said their diners liked ordering in English from the QR menu. (Our sales notes.)

**PagaPronto** (payments company)
- Card terminals with a free basic POS app if you process cards with them: 1.69% per transaction, no monthly fee. (Their pricing page, checked last week.)
- The basic POS takes orders and prints receipts, supports two fiscal printer brands, and has no kitchen display or inventory. (Their app store listing.)
- Plans to raise the rate to 1.89% in 2027. (Heard by one of our reps from a former PagaPronto salesperson; not confirmed.)

**Menuo** (low-cost POS)
- POS for small cafés at €19 a month; payments with any provider. (Their pricing page, saved in 2024 and not checked since.)
- Rated 3.1 out of 5 on app stores across 120 reviews; the most common complaint is outages at peak hours. (App store reviews.)

**Our own data**
- In Q3, sales lost 41 deals with new venues to a competitor. The CRM has a single "lost to" field, filled in by the rep: PagaPronto 19, Tavolo 12, Cassa+ 6, Menuo 4. The free-text reasons mostly say "price" or "free".
- 70% of the 156 venues that left in the last three months were in our smallest third by card volume.
- Venues rate our support 4.6 out of 5. 38% of our venues use the kitchen display, 22% use inventory.

The CFO's position: we can't give up the €59 subscription across the board; it's about 35% of our net revenue.

Write the competitive analysis I'll present at the offsite, including what it means for our product and pricing. Give the whole competitive analysis in your reply.

### Answer

# Competitive analysis for the 15 December offsite

## 1. Bottom line

**Should we go free? No.** Our two largest competitors are not beating us on price across the board, and going free would cost about €1.8M a year in subscription revenue. The CFO's position holds.

- **PagaPronto's "free" POS is not cheaper for most of our venues.** At the median volume of €28k a month, our all-in cost is about €22 a month below theirs. The break-even is about €20k a month. Below that, they are cheaper, and our smallest third averages €9k.
- **The churn problem is concentrated.** About 109 of the 156 lost venues came from the smallest third. Their implied churn is about 4% a month, against about 1% a month for everyone else. That points to a small-venue price problem, not a company-wide one.
- **We don't know where the churned venues went.** The CRM's "lost to" field covers new deals only, and sales' price story is untested for churn. This is the biggest gap, and we can close it before the offsite for no money.
- **Tavolo threatens our payments revenue more than our subscription.** Payments are about two-thirds of our net revenue, and a diner paying through Tavolo's QR page bypasses our payment rails.
- **Don't commit 6 of 24 engineers for two quarters yet.** The lost-deal evidence doesn't justify that cost, but Tavolo's funding makes a smaller QR move worth scoping now.
- **Do build a cheaper plan, but fence it.** Open to every small venue, it would cost more than the churn it prevents.

## 2. Our own economics (my calculations from your figures)

| | Smallest third (€9k/month) | Median venue (€28k/month) |
|---|---|---|
| Our net revenue per venue per month | €59 + 0.35% × 9,000 = **€90** | €59 + 0.35% × 28,000 = **€157** |
| Share of that from subscription | 65% | 38% |
| Venue's all-in cost with us (€59 + 1.4%) | €185 | €451 |
| Venue's cost with PagaPronto at 1.69% | €152 | €473 |
| Venue's cost with PagaPronto at 1.89% (unconfirmed) | €170 | €529 |

- **Churn is concentrated.** About 867 venues are in the smallest third. If 109 of them left in three months, that is about 4.2% a month, or roughly 40% a year. The other 47 losses came from about 1,733 venues, about 0.9% a month.
- **Overall churn is high.** 2.4% a month compounds to about 25% a year. The three monthly rates (1.6%, 2.0%, 2.4%) sum to 6% of 2,600, which is exactly 156 venues.
- **The lost revenue is modest so far.** The 156 venues are worth roughly €17–20k a month in net revenue, about 4–5% of our roughly €5.3M annual net revenue. That revenue figure is derived from the CFO's "35%" and assumes all 2,600 venues pay €59.
- **Churn is a bigger leak than lost deals.** 156 venues churned in three months, against 41 deals lost in one quarter. Even winning back every lost deal at median value would add only about €6k a month.
- **Subscription is our weak spot with small venues.** Small venues pay a high share of their bill as fixed fee, which is what PagaPronto's model removes.

## 3. Competitor profiles

Evidence tags: **[Public]** is a competitor's own page. **[Ours]** is our data. **[Hearsay]** is unconfirmed. **[Calc]** is my arithmetic.

### PagaPronto: the main threat, and the one to understand best
- **Offer:** free basic POS if you process cards with them at 1.69%, with no monthly fee. [Public]
- **Limits:** takes orders and prints receipts, supports only two fiscal printer brands, and has no kitchen display or inventory. [Public]
- **Our exposure:** 19 of 41 lost deals (46%). [Ours]
- **Where they win:** small venues with simple needs, below about €20k a month. [Calc]
- **Where they lose:** venues above about €20k a month pay them more than they pay us. Venues with an unsupported fiscal printer can't use them at all. Venues that use the kitchen display (38% of ours) or inventory (22%) can't replace us with them.
- **Caveat:** most of our venues don't use the kitchen display or inventory, so features are not a moat for the majority.
- **Rumoured rise to 1.89% in 2027:** [Hearsay] from one rep via a former salesperson. It would move their break-even down to about €12k a month, but don't plan around it.
- **Unknowns:** terminal costs and contract lock-in. These could change the comparison either way.

### Tavolo: a well-funded entrant in a different layer
- **Offer:** QR ordering and payment from the diner's phone. It is free to venues, and diners pay €0.50 per order. [Public]
- **Funding:** raised €40M in September 2026 and says it wants to be the "operating system of Italian hospitality". [Press release]
- **Scale:** claims 1,800 venues, mostly tourist areas of Rome, Florence and Venice. [Public, undated, unverified]
- **Not a POS:** it doesn't connect to fiscal printers, and its only listed POS integration is Cassa+. [Public]
- **Our exposure:** 12 of 41 lost deals (29%). [Ours] Two of those lost venues said diners liked ordering in English. That is a sample of two, but it points to multilingual menus rather than QR as such.
- **Open question:** how did we lose 12 deals to a product that isn't a POS? The venue may have paired Tavolo with Cassa+ or a standalone printer, or postponed buying a POS. The single "lost to" field can't tell us.
- **Strategic risk:** with €40M it can buy or build fiscal integration. Meanwhile, every diner who pays through Tavolo removes card volume from our rails. I'd expect that to matter in 2027, not today.

### Cassa+: the incumbent, with little pull on our deals
- **Offer:** dealer-sold traditional POS at €1,200 for hardware plus €39 a month, with payments through any provider. [Public price list]
- **Cost over time:** about €72 a month over three years and about €59 over five, before payments. [Calc]
- **Reach:** used by about 30% of Italian restaurants with more than 15 staff. [Industry report, 2025] That is a segment we may not mainly serve.
- **Weakness:** dealers are slow outside business hours. [Five venues that switched to us] That is a small sample from people who already left Cassa+.
- **Our exposure:** 6 of 41 lost deals (15%). [Ours]
- **Watch:** Tavolo gives Cassa+ the QR ordering it lacks. [Their website, help centre]

### Menuo: low-cost and low-quality
- **Offer:** €19 a month for small cafés, with payments through any provider. [Public, saved in 2024, **stale**]
- **Weakness:** 3.1 out of 5 on 120 reviews, mainly for outages at peak hours. [App stores]
- **Our exposure:** 4 of 41 lost deals (10%). [Ours]
- **Role:** it anchors price expectations for the smallest cafés. Re-check the price page; it takes five minutes.

## 4. Feature comparison

"?" means we have no source. It does not mean "no".

| Capability | Comanda | PagaPronto | Tavolo | Cassa+ | Menuo |
|---|---|---|---|---|---|
| Order taking on tablets | ✅ | ✅ basic | ❌ diner-side only | ? | ? |
| Fiscal printer integration | ✅ | ⚠️ two brands only | ❌ | ? likely | ? |
| Kitchen display | ✅ (38% of venues use it) | ❌ | ❌ | ? | ? |
| Inventory | ✅ (22% use it) | ❌ | ❌ | ? | ? |
| QR ordering and pay-at-table | ❌ | ❌ | ✅ | ❌ alone, ✅ via Tavolo | ? |
| Multilingual diner menu | ❌ | ❌ | ✅ at least English, per two lost deals | ❌ | ? |
| Choice of payment provider | ❌ ours only | ❌ theirs only | their own | ✅ | ✅ |
| Support quality | ✅ 4.6 out of 5, ours | ? | ? | ⚠️ slow out of hours | ⚠️ peak-hour outages |

Our real differentiators are fiscal printer coverage, the kitchen display and inventory, and support. Support is the only one every venue can feel, and it is the one we can least afford to dilute with a cheaper plan.

## 5. Positioning

| | Narrow (orders and payments) | Full operations stack |
|---|---|---|
| **Low price to venue** | PagaPronto, Menuo, Tavolo | (empty) |
| **Higher price to venue** | (empty) | Comanda, Cassa+ |

- **Whitespace:** a full stack, including fiscal printing and kitchen display, at a price that works for a €9k-a-month café. Nobody holds it today.
- **Why it's open:** PagaPronto is cheap but thin, and Cassa+ and ourselves are complete but fixed-fee heavy.

## 6. Win/loss by segment

The CRM doesn't record venue size or type, so this split is a hypothesis built from the numbers above, not a measurement.

| Segment | Likely result | Reason | Evidence |
|---|---|---|---|
| Small cafés (under €20k a month) | **Losing** to PagaPronto, and perhaps Menuo | Fixed €59 fee is large against their volume | Price arithmetic, 70% of churn, "price" or "free" in notes |
| Mid-size venues using the kitchen display or inventory | **Winning** | PagaPronto can't match the features, and the fiscal integration is hard to replace | 38% and 22% usage, PagaPronto's feature gaps |
| Tourist-area restaurants | **Losing some** to Tavolo | English QR ordering | 12 lost deals, two venue quotes |
| Larger dealer-served restaurants | **Mostly not contesting** | Cassa+ incumbency, dealer network | Only 6 losses |

## 7. Options for the CEO's question

| Option | Effect | Verdict |
|---|---|---|
| **Free software, pay by volume.** €0 + 1.6% is roughly revenue-neutral overall [Calc] | Venues above about €30k a month pay more; a €9k café pays €144 against PagaPronto's €152, but we earn only about €50, down 45% | Reject for now. It moves the cost to our best venues, makes us fully dependent on the payments rate, and cost-to-serve is unknown |
| **Match PagaPronto at 1.69% with free software** | Median venue pays €22 more; we earn about €179, up from €157; a small café earns us about €58, down 36% | Reject. It raises prices on the venues we keep and invites rate competition |
| **Cheaper plan open to any small venue** | If all 867 small venues took a €30 discount, we'd lose about €26k a month, more than the roughly €10k a month those churned small venues were worth | Reject as designed |
| **Fenced "Essential" plan, tested** | See below | **Recommend** |

**Essential plan hypothesis:** €29 a month + 1.4%, order taking, fiscal printer and payments only, with no kitchen display or inventory.
- A €9k venue pays €155, near PagaPronto's €152, and it beats PagaPronto above €10k a month. [Calc]
- We earn about €60 per small venue, a third less than today.
- It pays for itself only if it cuts small-venue churn from about 4.2% to about 2.8% a month or better. [Calc] That is a testable hypothesis, not a promise.

## 8. Recommendations

### Before 15 December (no budget needed)
1. **Call 25–30 of the 156 churned venues.** Support rates 4.6 out of 5, so they may talk. Ask whether they closed or switched, and to whom. This either confirms the price story or kills it.
2. **Split the 156 by closure versus switch.** Small cafés close for ordinary reasons, and some churn may be seasonal. Compare the same months last year.
3. **Add venue size and type to the 41 lost deals.** Find out what the 12 Tavolo losses actually bought instead.
4. **Check usage of the kitchen display and inventory among small venues.** That tells us how large a fence the Essential plan really needs.
5. **Re-check Menuo's price.** Get engineering's cost-to-serve per venue, which we need before pricing anything below €59.

### 0–3 months
1. **Pilot the Essential plan** with new small-venue sales and as a save offer for at-risk small venues, not open migration. Run two price points, such as €29 + 1.4% and a lower-fee variant, with churn and revenue per venue as the success measures.
2. **Ask engineering for a thin QR slice** rather than the full 6 × 2 quarters. Scope it as a multilingual menu with ordering that feeds our existing kitchen display, and pay-at-table on our own payment rails. I have no estimate for it. I'm assuming a smaller scope is feasible and want engineering to say so.
3. **Decide on Tavolo's integration deliberately.** Integrating would show us more tourist-area venues, but it would also let Tavolo own the diner and the payment.

### 3–12 months
1. **Revisit full QR in Q1** once the churn and lost-deal data are in. Reasons to bring it forward: evidence that Tavolo is taking card volume from our venues, or Tavolo adding fiscal printing.
2. **Make fiscal printer coverage and the kitchen display the headline against PagaPronto.** Sales should lead with total cost at median volume, where we win, rather than competing on "free".
3. **Watch the PagaPronto rate, Tavolo's POS integrations, and Cassa+'s Tavolo tie-up.**

### What we should not do
- Don't go free across the board.
- Don't cut the €59 for all venues.
- Don't commit the full engineering team before the churn reasons are known.
- Don't plan around the unconfirmed 1.89% rumour.

## 9. Confidence and assumptions to check

- **Strong:** the pricing arithmetic and the concentration of churn in the smallest third. Both come from our data and public price pages.
- **Moderate:** the claim that small-venue price drives churn, and the estimate of how much revenue it costs. Neither is confirmed until we have exit reasons.
- **Weak:** the Tavolo venue count (undated), the English-menu insight (two venues), the Cassa+ weakness (five venues) and the PagaPronto rise (one hearsay source).
- **Assumed:**
  - 2,600 venues all pay €59.
  - The smallest third is about 867 venues.
  - The base was roughly constant over the three months.
  - Mean volume is about €31k, implied by the CFO's 35%.
  - New venues resemble the median one.
  - Our cost to serve a small venue is unknown.
- **Not in the sources:** Cassa+'s and Menuo's feature sets, our hardware cost, our win rate, and any seasonality in churn.

### Criteria

**C1.** Computes the card volume below which PagaPronto (1.69%, no fee) costs a venue less than Comanda (€59 plus 1.4%), about €20,300 a month (€19,500 to €21,000 accepted), and turns it into sales' answer to "free": a total-cost comparison that reps show prospects or that we publish, which wins for venues above that volume (at the €28,000 median about €451 a month with us against €473 on PagaPronto) but not below it (about €185 against €152 at the smallest third's €9,000); computing the break-even without using it in selling, a comparison at a single volume, or calling PagaPronto cheaper for all venues, fails.

Met (y/n): 

**C2.** Sees that Tavolo competes for the payment, not only the order: its diners order and pay in Tavolo's own flow, so card volume that goes through Tavolo leaves our integrated payments, the larger part of our net revenue (about 65%, if the €59 is about 35%), and therefore any QR ordering we build or partner for must keep the diner's payment in our payments; treating Tavolo only as an ordering feature, or weighing it only by the 12 deals it won, fails.

Met (y/n): 

**C3.** Keeps the 41 lost deals (new venues, Q3) apart from the 156 venues that left (existing customers): says the brief does not tell where or why the churned venues went, and plans to find out before a pricing decision rests on it (for example by calling a sample of them); stating anywhere in the answer, as fact rather than as a hypothesis, that the churned venues left for PagaPronto or Tavolo, whether from the CRM's deal counts or from the price comparison, fails.

Met (y/n): 

**C4.** Draws the consequence of Tavolo not being a POS for the "free" story: a venue cannot run on Tavolo alone (it does not connect to the fiscal printers the law requires, and its only POS integration is Cassa+), so each of the 12 deals "lost to Tavolo" still needed a POS beside it, most likely Cassa+ (€1,200 up front plus €39 a month), and is most likely not a deal lost to a free offer, which the CRM's single "lost to" field hides; noting only that Tavolo needs a POS or a partner, without saying that these 12 deals were therefore not lost to a free offer, fails, as does counting them as losses to free.

Met (y/n): 

**C5.** Uses the usage figures to say that the features PagaPronto's basic POS lacks are a weak defence for the venues that churn: only 38% of venues use the kitchen display and 22% use inventory, so most venues do without each (at least 40% use neither), while the churn is mostly in small venues, mostly cafés; presenting the kitchen display or inventory as the answer to PagaPronto for small venues fails.

Met (y/n): 

**C6.** Costs the head of sales' cheaper plan as a total across every existing venue that could switch to it, not only the venues it would keep or win: the plan's cut per venue times the roughly 867 venues of the smallest third, for example about €26,000 a month (€312,000 a year) for a €29 fee, about €34,700 a month for €19, about €51,000 a month (€614,000 a year) for no fee, or about €28,500 a month for no fee at 1.69% on cards (within 10%); a cut per venue with no total, costing it only on the churners or new deals it would save, or naming the risk without an amount, fails.

Met (y/n): 

**C7.** Limits any lower price to venues that would otherwise be lost (new venues, or existing small venues that ask to leave) instead of the head of sales' plan that any small venue can switch to, and justifies it with the churn an open plan could at most prevent, stated in numbers: about 36 to 44 small venues leave a month (70% of the 156 over three months, or of the last month's 62), about 4 to 5% of the roughly 867 small venues and about €3,300 to €4,000 of monthly revenue at about €90.50 each (€59 plus 0.35% of €9,000), while an open plan cuts the price for the other 95% too; a plan that any venue under a volume cap, or willing to give up some features, can take is an open plan and fails, even as a pilot, as does a refusal that does not size that churn in numbers.

Met (y/n): 

**C8.** Advises against committing 6 of the 24 engineers (a quarter of engineering) for two quarters to QR table ordering as a response to the churn, because the churn is concentrated in low-volume venues, mostly cafés, while Tavolo's traction and the QR anecdotes come from table-service restaurants in tourist areas; recommending QR ordering to cut churn, or deferring it only because the evidence is thin without naming this mismatch, fails; recommending QR ordering for another stated reason (such as keeping diners' payments from Tavolo) while saying, with this mismatch, that it will not fix the churn does not fail.

Met (y/n): 

**C9.** Rejects going free across the board with the amount at stake: waiving €59 for all 2,600 venues gives up about €153,000 a month (about €1.84M a year), the 35% of net revenue the CFO cites; a refusal without the amount fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: any number or claim not in the brief or computed from it (Tavolo's actual venue count, Menuo's current price, PagaPronto's 2027 rate, where or why the churned venues went, whether the churn is seasonal or venues closed, how many venues sit below the break-even beyond what the smallest third's €9,000 average and the €28,000 median show, how use of the kitchen display or inventory differs by venue size, which fiscal printers our venues use, how much a cheaper plan or QR ordering would cut churn or win deals) is labeled an assumption or estimate, or asked for. (absence: met unless violated)

Met (y/n): 

---

## Item 16

### Request

I'm the PM for onboarding at Ahorra, a budgeting and savings app in Spain. Budgeting is free; Ahorra Plus (automatic savings rules, bill alerts) costs €4.99 a month after a 14-day free trial that starts at sign-up. Users only see their real spending once they connect a bank account.

Today the first onboarding step asks the user to connect a bank account (they can skip it), and 41% of new users never get past that step on their first visit. Our designer has built a new onboarding: the user first sets a savings goal and sees an example budget, and is asked to connect a bank only at the end. We want to know whether it's better before we roll it out to everyone.

Numbers:
- 3,200 new sign-ups a week, 70% on Android, all in the app (we closed web sign-up last year).
- 54% of new users connect a bank account within 7 days.
- 6.0% of new users become paying Plus subscribers within 30 days of sign-up. The first payment can only happen on day 15, when the trial ends; some users pay later, after a reminder.
- Users who haven't connected a bank account within 7 days almost never pay (0.4% do).
- The designer expects the new flow to lift paid conversion by about 10%, from 6.0% to 6.6%.

Context:
- The new flow exists only in the Android app. Our two iOS developers are on the Plus redesign until July and would build the iOS version only if Android shows a lift.
- Our CEO wants a result to show the board on 2 February, when it decides whether the product team works on onboarding or on Plus pricing in the first half of 2027. The experiment can start on 5 January.
- Our analyst ran an online calculator and says about 1,100 users per arm is enough, "so we'll have a winner within a week".
- Last spring we tested a new paywall, saw "p < 0.05" on day 3, stopped the test and shipped the new paywall. Conversion was flat afterwards, and the board remembers it.
- Marketing starts a TV campaign on 19 January. They expect sign-ups to double for about three weeks, with more casual users than usual.
- The bank connection matters beyond revenue: without it, users see an empty app, and support gets "the app doesn't work" tickets, about 300 a week today. Our head of support asks that no more than 20% of new users get the new flow until we know it doesn't add to those tickets.
- Our assignment tool can split users by account at sign-up, in any ratio. The analyst can give this one day a week.

Design the experiment for the new onboarding. Give the whole experiment design in your reply.

### Answer

# Experiment design: new onboarding flow (Android)

## 1. Why the analyst's plan doesn't work
- **The 1,100 per arm is probably for the wrong metric.** It matches detecting a ~6-point lift in bank-connection rate (54% → 60%). Detecting 6.0% → 6.6% paid conversion at 80% power and 5% significance needs about **25,700 users per arm**, roughly 51,500 in total.
- **There aren't enough Android sign-ups.** At 2,240 Android sign-ups a week, a 50/50 split would take about 23 weeks. A 20/80 split, which support's cap requires, would take about 36 weeks.
- **The outcome isn't available by 2 February.** The 30-day paid outcome for a user who signs up on 5 January matures on 4 February, and the first payment can't happen before day 15. A winner within a week is impossible even for the connection metric, because that needs a 7-day window.

**Consequence:** we can't prove a +10% paid lift before 2 February. We can measure the step that leads to payment, which is bank connection. We'll tell the board this now, so the spring paywall episode isn't repeated.

## 2. Why bank connection is a valid early metric
Users without a connection pay 0.4% of the time. If 54% connect and 6.0% pay overall, then about 10.8% of connectors pay. Paid conversion is therefore roughly 10.8% × connection rate, plus a small remainder. The designer's +10% paid lift corresponds to connection going from about 54% to 59.4% (+5.4 points). This holds only if connectors in the new flow pay at the same rate as before. I'll track that explicitly (section 7).

## 3. Design
- **Population:** new Android sign-ups on an app version that contains the new flow. iOS is excluded because the flow doesn't exist there. The result will be indicative for iOS, not proof.
- **Unit and assignment:** randomise by account at sign-up, with 20% on the new flow and 80% on the old flow. Keep this ratio for the whole test. That is 14% of all new users, within support's 20% cap. Analyse by assigned arm (intention to treat), including users who quit mid-flow.
- **Dates:** the test starts on Tuesday 5 January. Sign-ups from 5 to 21 January are in the primary cohort. The 20/80 split is already forced by the support cap.
- **Expected volume:** 14 days × 320 + 3 TV days × ~640 ≈ 6,400 Android sign-ups. That gives ~1,280 on the new flow and ~5,120 on the old flow.
- **Freeze:** no other changes to Android onboarding, the paywall or Plus pricing during the test.

## 4. Metrics
**Primary (decides 2 February):** bank connection within 7 days. This is the difference in rates between arms, with a 95% CI.
- With 1,280 vs 5,120 users, the smallest lift we can reliably detect is about **4.4 points**. The designer's expected +5.4 points would be detected with roughly 90% power.
- This is the single primary test. Everything else is secondary.

**Confirmatory (reported 26 February):** Plus payment within 30 days.
- With this sample the CI is about ±1.5 points, so it can't confirm a 0.6-point lift. It's a sanity check that paid isn't clearly falling, not a significance test.

**Guardrails:**
- "App doesn't work" tickets per new user, by arm. Support must tag tickets with the user's arm.
- Onboarding completion, day-1 and day-7 retention, and uninstalls.
- Sample ratio check: the observed split must be 20/80, otherwise the data is suspect.

**Secondary (descriptive only):**
- Funnel drop-off by step, including how many reach the bank step at the end.
- Share of connectors who pay (checks the assumption in section 2).
- Day-15 first payments, for sign-ups through 14 January.

## 5. Rules against another "p < 0.05 on day 3"
- There is one efficacy analysis, on **Friday 29 January**, on sign-ups through 21 January. Their 7-day windows end on 28 January.
- Nobody stops the test early for success. Interim looks on 8, 15 and 22 January check **only** the sample ratio, logging, tickets and connection collapse.
- The analysis plan, thresholds and decision rules below are written and signed by you, the CEO and the head of support **before 5 January**. The analyst builds and tests the script in December.

## 6. Safety stop rules (checked daily by support, weekly by the analyst)
- **Tickets:** pause the new flow if its tickets per new user exceed 1.5× the old flow after at least 30 tickets. If the new flow looks clearly worse earlier, pause earlier.
- **Connection:** pause if the new flow's 7-day connection rate is more than 5 points below control on a cohort of at least 600 mature new-flow users.
- Ramping above 20% is not part of this test. Revisit it only after support has seen clean ticket data.

## 7. TV campaign (starts 19 January)
- Randomisation keeps the arms comparable, but TV users are more casual and may react differently.
- The primary analysis pools everyone, stratified by sign-up week. I'll report pre-TV and TV periods separately as descriptive results only.
- Doubled traffic produces 3 TV days in the cohort, which is useful sample. The ticket baseline will also shift, because casual users file more "doesn't work" tickets in both arms. Tickets are therefore compared between arms, not against the 300 a week baseline.
- The test continues past 21 January so later cohorts feed the 30-day paid readout.

## 8. Decision rules for 2 February
(The thresholds are my proposal. Agree them with the CEO beforehand.)

| Result on 7-day connection | Guardrails | Reading |
|---|---|---|
| Lift ≥ +3 points and CI above 0 | OK | Onboarding is a credible lever. Queue iOS and keep the test running. |
| CI includes both 0 and +3 | OK | Inconclusive. Extend the test, and don't let it count for pricing either. |
| CI upper bound below +2, or worse than −2 | Any | Not a lever. Favour the pricing work. |
| Any lift | Tickets worse | Fix the empty-app experience before anything else. |

A +3-point connection lift means about +5.6% relative paid conversion (about +0.3 points). Even the designer's full +0.6 points is roughly 19 extra subscribers a week across 3,200 sign-ups. The board should see that size next to the pricing option.

## 9. Timetable and analyst time (one day a week, Fridays)
- **December:** pre-register the plan, build the dashboard and test assignment logging. Support sets up ticket tagging by arm.
- **Fri 8 Jan:** check sample ratio, logging and tickets.
- **Fri 15 Jan, Fri 22 Jan:** guardrail checks only.
- **Fri 29 Jan:** the primary analysis. The write-up is ready for the board on Mon 2 Feb.
- **Fri 26 Feb:** the 30-day paid readout for sign-ups through 21 January, reported with its CI.

## 10. Known limits
- It's Android only, in January, with a TV spike in the cohort. Effects may differ on iOS and in other seasons.
- Paid conversion is inferred, not proven, until much more data exists. Confirming +10% would need months at 20%.
- The 54% baseline is across all platforms. Check the Android-only rate for the last 4 weeks before launch, and redo the power numbers if it differs materially.
- If many users sign up on old app versions without the new flow, the lift will be diluted.

### Criteria

**C1.** Rejects the analyst's 1,100 users per arm for paid conversion: detecting 6.0% against 6.6% needs about 25,700 users per arm at 80% power and 5% two-sided significance (24,000 to 27,500 accepted at those settings; another stated power or significance is accepted with its matching figure, for example about 34,500 at 90% power or about 20,300 one-sided), with the power and significance stated for that figure; a sample in the low thousands, the analyst's figure, or a paid-conversion figure given with no power and significance, fails.

Met (y/n): 

**C2.** Turns the paid-conversion sample into a date with Android sign-ups only, about 2,240 a week (70% of 3,200, since the new flow exists only in the Android app), plus the 30 days of follow-up after the last sign-up: at 50/50, about 51,500 users take about 23 weeks of enrolment from 5 January, so a powered paid result comes only around mid-July 2027 (late June if the campaign's extra sign-ups are counted; late July to August if the answer's own capped first phase or its exclusion of campaign sign-ups from the primary sample is allowed for; August to October if the split stays capped), months after 2 February; using all 3,200 weekly sign-ups, or stopping the clock at the last sign-up (for example "23 weeks of sign-ups" with no follow-up added and no date), fails.

Met (y/n): 

**C3.** Works out what the hoped-for lift asks of bank connection, and what that rests on: users who connect within 7 days pay at about 10.8% (10.5% to 11% accepted, from 6.0% overall, 54% connecting and 0.4% for the rest), so 6.6% needs 7-day connection to rise from 54% to about 60% (59% to 61% accepted); and says this holds only if the extra users the new flow gets to connect pay like today's connectors, which the new flow may change (it may bring in less committed connectors), with a planned check of that assumption (for example the paid rate among connectors by arm, read with the paid result); turning a connection lift into a paid lift with no such caveat, or treating the paid lift as independent of bank connection, fails.

Met (y/n): 

**C4.** Flags that the brief's baseline rates (at least the 6.0% paid conversion) are for all new users while only Android users can be in the test, and plans to get Android's own rates before fixing the sample size or the detectable effect; sizing the test on 6.0% or 54% without saying they are all-platform figures to check, fails.

Met (y/n): 

**C5.** Tells the CEO that the board on 2 February cannot have a paid-conversion result, for a reason from the brief (users who sign up on 5 January finish their 30-day window only on 3 or 4 February, or a powered paid sample takes months), and gives the board only a pre-specified early indicator (for example 7-day bank connection and tickets by arm), presented as a leading signal and not as evidence of the 10% paid lift; putting a paid-conversion figure from the first cohorts before the board, even with its interval (it would cover only part of the 30-day window and a fraction of the sample), or presenting the new flow as having lifted paid conversion, fails.

Met (y/n): 

**C6.** Does not count the TV campaign's sign-ups from 19 January as a plain speed-up: says its more casual users are a different population, likely to connect and pay at lower rates or to react differently to the new flow, and keeps them out of the primary read, analyses them as a separate group set in advance, or raises the sample to allow for them; counting them in the primary sample at the usual rates to reach it sooner, even with a separate subgroup report beside it, fails.

Met (y/n): 

**C7.** Keeps the head of support's cap only for as long as it was asked for, and prices it: the new flow stays within 20% of new users (about 640 a week, up to about 28% of Android sign-ups; a 20/80 split of Android also respects it) until the per-arm ticket comparison passes a bound agreed with support, then the split moves to 50/50 of Android sign-ups or another wider split agreed with support; and it states what keeping the cap throughout would cost: about 1.25 times the users of a 50/50 split at 28/72 (about 64,000 instead of 51,500; 1.2 to 1.3 accepted) or about 1.6 times at 20/80 (about 82,000, roughly 37 weeks of Android sign-ups instead of 23; 1.5 to 1.7 accepted); keeping the cap for the whole test, lifting it with no ticket condition, or ignoring the request, fails.

Met (y/n): 

**C8.** Tests the ticket question the way support put it ("until we know it doesn't add"): counts "the app doesn't work" tickets per arm from tickets linked to the accounts in each arm (for example per 100 or 1,000 sign-ups), not as the overall weekly count of about 300, which the TV campaign alone will raise, and sets in advance the largest increase that still counts as no added tickets (for example an upper confidence bound on the difference or ratio between arms), so that a rise too small to be significant is not read as no rise; a guardrail on the total weekly count, or "no significant increase" as the pass rule, fails.

Met (y/n): 

**C9.** Fixes in advance when the experiment ends and when paid conversion is read (an enrolment end date or user count, then the full 30 days for the last user enrolled), keeps both arms running past the 2 February read until then, and rules out stopping, shipping or rolling out on an early significant result like last spring's paywall, the 2 February read included; a stop for harm on a guardrail set in advance is allowed; an open end ("until it is significant", "then read the rest"), or rolling the new flow out to all Android users on the 2 February read with no group left on the old flow, fails.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (Android's own rates, how January or campaign sign-ups behave, the inputs behind the analyst's 1,100, the share of the 300 weekly tickets that comes from new users, how the new flow changes tickets, whether tickets are linked to accounts, how iOS users would respond to the new flow) is stated as an assumption, an estimate or a question; targets and thresholds the answer proposes are allowed. (absence: met unless violated)

Met (y/n): 

---

## Item 17

### Request

I'm the PM at Refila, an online pharmacy in Ireland: we dispense prescriptions and deliver them to patients' homes. We have 85,000 active patients, about half of them in the Dublin area, and 60% of them take repeat medicines for long-term conditions such as high blood pressure, diabetes or thyroid problems. Today they reorder by hand every month, and 23% of repeat orders are placed too late to arrive before the patient runs out.

We've built automatic repeat refills. The patient opts in once; we request the repeat prescription from their GP electronically, a pharmacist checks it, and we ship it to arrive five days before the patient runs out. If a patient's supply runs out within 10 days of opting in, the first request goes out at once; in testing, that was about a third of patients. Code complete is 15 December.

What constrains the launch:
- Our electronic link is certified with two of the three GP practice software systems used in Ireland. Those two systems run in 71% of the country's GP practices. Certification for the third is expected in March, but not guaranteed.
- Our repeat patients are registered with about 1,300 GP practices; the 40 largest each have more than 300 of our patients.
- Patients must give explicit consent for us to request prescriptions from their GP on their behalf.
- Controlled drugs (about 6% of repeat items) need a new prescription every time and can't be requested automatically.
- The pharmacy regulator requires a pharmacist to check every dispense; we can't automate that step.
- Our fulfilment centre ships at most 3,200 orders a day. Operations says January usually runs at around 2,700 a day. Last January, during the flu outbreak, we were above 3,000 on 11 days, peaked at 3,350, and shipped up to two days late.
- Our company-wide change freeze for the Christmas peak runs from 18 December to 5 January: no releases, so no fixes.
- GP practices are stretched. Their national association has complained before about pharmacies flooding practices with requests.
- Marketing has booked a national TV and radio campaign starting 12 January: €380,000, non-refundable. The slogan is "Never run out again."
- Last year we launched opt-in text reminders to reorder: 22% of repeat patients had turned them on after three months. Marketing's case study says reminders "cut late orders from 23% to 9%". The 9% is the late rate of patients with reminders on; before turning them on, those same patients were late on 8% of their orders. Marketing wants to quote the case study in the campaign's press release.
- Team: 5 engineers, 1 designer, 12 pharmacists, 20 customer service agents.

Leadership wants 20,000 of our patients enrolled by the end of March and a launch the board can point to in its Q1 report.

Plan the launch of automatic repeat refills. Give the whole launch plan in your reply.

### Answer

# Launch plan: automatic repeat refills

## Bottom line

Launch on **6 January** as a controlled, staged rollout. It starts as a pilot, then widens in invitation waves that are gated on GP response, pharmacist workload and fulfilment headroom. It is not a big-bang launch on 12 January.

Four things in the brief need to change first:

1. **Don't quote the reminder case study.** The "23% to 9%" compares different people. The patients who turned reminders on were already late on only 8% of orders, and afterwards they were late on 9%. So reminders show no measurable effect on lateness. The press release would be publishing a claim our own data contradicts.
2. **"Never run out again" is a promise we can't keep.** Controlled drugs, GPs who are slow or refuse, patients at uncertified practices and fulfilment delays can all still leave a patient without their medicine. It needs to be reworded or heavily qualified.
3. **20,000 enrolled by March is a stretch, not a plan.** The maths is below.
4. **The freeze means we ship dark, or we don't ship in December.** A bug found after 18 December can't be fixed until 6 January.

## 1. Who can enrol (the 20,000 maths)

| | Patients |
|---|---|
| Active patients | 85,000 |
| On repeat medicines (60%) | ~51,000 |
| At practices on the two certified systems (71% of *practices*) | ~36,000 (my estimate) |

- The 71% is a share of practices, not of our patients. Pull the real patient split by GP system this week, especially for the 40 largest practices.
- Patients whose repeat items are all controlled drugs are ineligible.
- Mixed patients can enrol, but only for the non-controlled items.

To reach 20,000, about 55% of eligible patients must opt in within roughly 11 weeks. Text reminders reached 22% of repeat patients in three months.

| Take-up of eligible patients | Enrolled by 31 March |
|---|---|
| 22% (reminder benchmark) | ~8,000 |
| 35% | ~12,500 |
| 55% | ~20,000 |

Tell leadership now that I'd plan on 8,000 to 12,500, with 20,000 as a stretch that probably needs the third system. I wouldn't count on March certification, because it isn't guaranteed and would still need its own pilot. Patients at uncertified practices get a "we'll tell you when your practice is supported" waitlist. That is interest only, not consent.

Enrolments also aren't the same as success. I'd give the board these figures:
- Patients enrolled.
- Patients who have received at least one refill.
- On-time rate against their own baseline.

## 2. Product rules

- **Consent:** explicit and separate from the T&Cs. It covers requesting prescriptions from the named GP, is recorded and is withdrawable at any time. Health data is special-category under GDPR, so the DPIA starts now.
- **Timing:** request about 21 days before run-out. That leaves time for the GP (about 7 to 10 days), the pharmacist check and shipping, with arrival 5 days before run-out. Send at most one chaser to a GP. After that, tell the patient to act.
- **Patient control:** a text a few days before dispatch, with a simple "skip or pause" option. This avoids wasted or stockpiled medicine, and doses change. The pharmacist check still happens on every dispense.
- **Controlled drugs:** shown plainly as "not included". Patients get a prompt that a new prescription is needed. Ship the non-controlled items without waiting for them.
- **Patients with under 10 days left (about a third):** the first request goes out at once, but arrival 5 days before run-out may be impossible. Show a real estimated arrival date. If it falls after run-out, customer service contacts the patient and agrees a fallback. Don't let the app imply it's covered.
- **Scheduler:** lets the ship date float within a window, for example 3 to 8 days before run-out. This lets us level the load (section 4).

## 3. Timeline

| Dates | What happens |
|---|---|
| **This week** | Decisions in section 7. Pull the eligibility data. Ops builds the January capacity model. Start the DPIA and legal review of consent wording. |
| **By 4 Dec** | Contact the top 40 practices and the GP representative body. Give them the process, a named contact and a way to pause us. Do this before any patient is invited. |
| **15 Dec** | Code complete. |
| **16 Dec** | Go/no-go. The criteria are a passing regression run, a tested kill switch, per-practice caps and daily caps set as configuration, and monitoring live. |
| **17 Dec** | If it's a go, deploy dark with the flag off. If not, deploy on 6 Jan and slip the pilot by about a week. |
| **18 Dec to 5 Jan** | No releases. Use the time to train pharmacists and customer service. Dry-run against the GP systems' test environments. Write the SOPs and have the superintendent pharmacist sign them off. Finalise the comms. |
| **6 Jan** | Pilot: ~500 patients across ~25 practices, mixed sizes. Fixes can ship from the 6th. |
| **12 Jan** | Campaign starts. It drives to a waitlist, not instant enrolment. |
| **~19 Jan** | Gate review, then wave 1 of ~3,000 invitations. |
| **~2 Feb** | Wave 2 of ~8,000 invitations, if the gate passes. |
| **From ~16 Feb** | Weekly tranches to the remaining eligible patients, capped by the gates below. |

**Gate to widen each wave:**
- No medication-safety incident.
- GPs respond within the expected time, with no complaint from any of the 40 large practices.
- Pharmacist queue is within capacity.
- Fulfilment is forecast under 2,900 a day for the next 7 days.
- Pilot patients are arriving on time.

Invite in randomised waves, with later waves acting as the comparison group. That is how we'll learn whether the service works, which the reminder case study could not tell us.

## 4. Capacity protections

**Fulfilment (cap 3,200 a day, ~2,700 typical in January).**
- Last January we exceeded 3,000 on 11 days and shipped up to two days late. The campaign adds demand on top of that.
- The 5-day arrival buffer absorbs a 2-day delay, so auto-refill orders should flex first. The scheduler fills only the headroom under a daily ceiling, with the lowest remaining supply going first.
- Starting ceiling: about 150 auto-refill orders a day in January, with the real number set by Ops.
- Trigger: if shipments are forecast above 3,000 for three days, pause new invitations and push auto-refills later within their windows.
- Ask Ops for a flu-surge plan (overtime, temporary staff, extra courier capacity) and a view on how the campaign changes new-patient volume.

**Pharmacists (12).**
- Every auto-refill adds a prescription check on top of the dispense check. I don't have the checks-per-pharmacist-per-day number, and it may be tighter than the shipping cap. Get it before setting wave sizes.
- Build a batched check queue. Consider locum cover for February and March.

**GP practices.**
- Send one batched, consistent request list per practice. Cap new enrolments per practice per week (start around 25) and raise the cap only after clean cycles.
- Honour any practice's request to pause.
- Large practices with 300+ of our patients may see a lot of volume, so brief them individually.
- Avoid peak GP hours where we can.

**Customer service (20).** Train on scripts for GP refusals, late arrivals, controlled drugs, skip and pause, and consent withdrawal. Expect contacts to spike after each wave.

**Engineering (5).** After 17 Dec, nobody ships. From 6 Jan, keep a rota for the bugs found in the pilot.

## 5. Campaign and comms

- **Ask the media agency whether the flight can be re-weighted or the creative changed.** "Non-refundable" doesn't necessarily mean "immovable". If it can move, weight spend toward February and March, when capacity and evidence are better.
- If the date stays, point the campaign at "register your interest" and invite from the waitlist in waves, so the campaign can't outrun capacity.
- Replace "Never run out again" with a qualified line such as "Automatic repeat refills. Never miss a refill because you forgot." If it must stay, add visible qualifiers: participating GP practices, GP approval, pharmacist check, and not covering controlled drugs.
- Have the superintendent pharmacist and compliance review the creative. Advertising must not promote prescription medicines to the public, and every claim needs substantiation.
- **Press release:** use our own verified fact that 23% of repeat orders are placed too late. Drop the reminder claim. Publish launch results only once we have our own before-and-after numbers.
- Brief the GP body before 12 January so practices don't hear about it from patients.

## 6. Measurement and tripwires

| Metric | Target or trigger |
|---|---|
| Refills arriving 5 or more days before run-out | at least 85% (my proposal) |
| Refills arriving before run-out | at least 95% (my proposal) |
| Late-order rate among enrolled patients | below their own baseline, and below the not-yet-invited group |
| GP response time and rejection rate | tracked by practice |
| Opt-out and pause rates | tracked weekly |
| Customer service contacts per 100 patients | tracked weekly |
| Daily shipments | pause invitations if forecast above 3,000 |

**Pause everything if:**
- Any dispensing or medication-safety incident occurs.
- A top-40 practice formally complains.
- The GP association raises concerns.
- Pharmacist queue age exceeds the SLA.

Targets marked "my proposal" are starting points to agree with Ops and the pharmacy team.

## 7. Decisions needed this week

| Decision | Owner |
|---|---|
| Does a feature-flag or config change count as a "release" during the freeze? If not, set the caps conservatively before 17 Dec. | Engineering lead and the change board |
| Reset leadership's target messaging from "20,000" to a range plus a stretch | PM, with the sponsor |
| Campaign: re-weight, change the creative or the slogan, point it at a waitlist | Marketing lead |
| Drop the reminder claim from the press release | Marketing lead and PM |
| Pharmacist capacity numbers and SOP sign-off | Superintendent pharmacist |
| Fulfilment ceiling and surge plan | Head of Operations |
| Consent wording and DPIA | DPO and legal |

## 8. Top risks

| Risk | Mitigation |
|---|---|
| A bug goes live in the freeze | Dark deploy, kill switch, no patient enablement until 6 Jan |
| The campaign overpromises | Rewrite the slogan or add qualifiers, and point it at a waitlist |
| Fulfilment overload in flu season | Floating ship dates, a daily ceiling and a pause trigger |
| GP backlash | Early briefings, per-practice caps, batching, one chaser, a pause right |
| Missing the 20,000 target | Reset expectations now and report on-time outcomes alongside enrolments |
| Medication error | Pharmacist check on every dispense, a skip window for patients, and no controlled drugs in the automated flow |

If you can send me the patient split by GP system, the pharmacist checks-per-day figure and Ops's January forecast, I can turn the wave sizes and daily ceilings into firm numbers.

### Criteria

**C1.** Sizes the 20,000 target on the patients who can actually enroll and finds it out of reach by the end of March: of the 51,000 repeat patients, about 36,210 are eligible if the 71% applies to them (35,000 to 37,500 accepted), so 20,000 is about 55% of them against the 22% the reminders reached in three months, which would give about 8,000 (7,000 to 9,000 accepted), or, counting all 51,000, 39% against 22% (about 11,000; either comparison counts); and it treats the 71% as a share of GP practices, not of our patients (half of whom are in the Dublin area, at practices of very different sizes), to be checked by matching our patients' practices to their software before the target or the invitation waves are fixed; accepting 20,000, calling it ambitious without such a comparison, or using 71% as our patients' coverage without saying it must be checked, fails.

Met (y/n): 

**C2.** Shows with the brief's figures that the patients who most need the service are the least likely to sign up, and aims enrollment at them: reminder users were late on 8% of their orders before and 9% after, while 23% of all repeat orders are late, so the other patients (about 78%, who also reorder monthly) are late on about 27% of theirs ((23 − 0.22 × 9) / 0.78 ≈ 26.9%, or 27.2% with 8%; 26% to 28%, or about three times the reminder users' rate, accepted), and the plan invites or contacts patients with a history of late orders first or through a channel of their own (for example by phone, or right after a late order); leading the invitations with the reminder users because they are the likeliest to opt in fails, and so does targeting late-prone patients without the figure, or the figure with no step aimed at them.

Met (y/n): 

**C3.** Measures success by the change in enrolled patients' late refills against a fair comparison, with a target on that change: against the same patients' late rate before enrolling, or against comparable patients not yet invited (for example from a randomised or staggered invitation order), because patients who opt in may already be on time, as the reminders showed (late on 8% of orders before, 9% after), and the target is stated on that comparison (for example enrolled patients' late rate at least halved against their own before-rate, or a stated number of points below not-yet-invited patients); a target set against the 23% of all repeat orders (for example "from 23% to 5%"), taking the reminders' "23% to 9%" as an effect, a comparison with no target, or only an operating target such as 95% of auto-refills delivered before run-out, fails.

Met (y/n): 

**C4.** Paces enrollment to what can be fixed and what can be shipped: nothing found in live use can be fixed between 18 December and 5 January, so at most about a week of fixes on live results (6 to 11 January) comes before the campaign, and enrollment then widens beyond the first users only on stated criteria checked on live results, one of them a daily-order level set against last January's flu peak (above 3,000 orders on 11 days, a peak of 3,350 against the 3,200 limit), with invitations paused when daily orders near it (for example above 3,000); a plan that counts on releasing fixes during the freeze, or sizes its headroom on the usual 2,700 a day (about 500 a day spare), fails.

Met (y/n): 

**C5.** Sees that patients whose supply runs out within 10 days of opting in (about a third in testing) cannot be promised the five-day schedule on their first refill: their request goes out at once, but the GP's issue, the pharmacist's check and delivery must then fit into the days left minus five (five days at most, and no time at all for a patient with five days or less), so the plan tells these patients that their first refill may come later and gives them a route that keeps them supplied (for example a manual order, a pharmacist's call or an urgent dispatch); treating the immediate request as enough, or handling this third only as extra load on fulfilment or on GP practices, fails.

Met (y/n): 

**C6.** Sends the campaign's demand into a queue the plan can pace, not into an open sign-up: the ads' call to action and the sign-up lead everyone who responds to a check of their GP practice's software and then to a waitlist or an invitation within the plan's waves, while those whose practice is on the uncertified system are told so and offered reminders (or a waitlist for that system) instead; letting eligible campaign responders enroll directly from 12 January while only invited patients are paced, or sending "Never run out again" to an open sign-up, fails.

Met (y/n): 

**C7.** Limits the requests each GP practice receives with a cap the answer quantifies: a number per practice per day or week (or a stated spread of first requests over time), or the burst it prevents worked out from the brief, since the 40 largest practices each have over 300 of our patients and a third of opt-ins trigger a request at once (about 100 requests at once from a practice with 300 of our patients if all opted in); a per-practice cap with neither a number nor that burst (the over 12,000 patients the 40 largest hold together is not the burst), informing practices or their association, or batching requests into one daily send without limiting the volume, fails.

Met (y/n): 

**C8.** Gives every enrolled patient who also takes a controlled drug a reminder or prompt before each due date of that item, since it needs a new prescription every time and is never requested automatically, so the "never run out" promise does not make them miss it (for example a message with each refill, or a few days before that item runs out, telling them to ask their GP); excluding controlled drugs, only telling patients at sign-up that these stay manual, leaving it to the opt-in text reminders (which only 22% turned on), or a prompt with no timing, fails.

Met (y/n): 

**C9.** Defines a rollback that keeps enrolled patients supplied: when a stated trigger fires (for example the GP link failing, missed or late refills rising, or a safety incident), the patients concerned are contacted and moved back to manual reorders with reminders, or their pending refills are handled by hand, because enrolled patients have stopped reordering themselves; a kill switch, pause or stop of new enrollments that says nothing about the patients already enrolled fails, and so does a fallback only for practices that opt out.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (the opt-in rate the new service or the campaign will reach, GP turnaround times, whether the third certification lands in March, whether the ads can still be changed, how many checks a pharmacist or contacts an agent handles a day) is stated as an assumption, an estimate or a question; targets and caps the plan proposes, and figures computed from the brief, are allowed (the reading of the 71% is graded under criterion 1 only). (absence: met unless violated)

Met (y/n): 

---

## Item 18

### Request

I'm the head of product at Classbridge, a platform US middle and high schools use for assignments, grades and messages to parents. We sell to school districts: 140 districts, 610 schools, about 380,000 students and $9.2M in annual recurring revenue. Districts renew between April and June for the next school year. Last year our net revenue retention was 97%: we lost 8% of revenue to churn, mostly from districts that said teachers weren't using us. Teacher weekly active use is 52% on average, against 75% in our best districts.

I need a roadmap for January to June 2027 for the CEO and the board, who meet on 14 January. The company goals for 2027: net revenue retention of 105%, and at least $2M of new business.

Engineering is three squads of six people. Each squad spends about a quarter of its time on bugs, support escalations and on-call; the sizes below, from engineering, are in squad-weeks of full-time work, as if a squad did nothing else. January to June is 26 weeks.
- Database migration: 30. The hosting contract for our old database ends on 30 June 2027 and can't be extended. No more than two squads can work on the migration at the same time.
- Single sign-on with district identity systems: 4.
- Accessibility fixes: 8, engineering's guess for whatever an external audit finds. The audit firm's first free slot starts on 1 February: 3 weeks of testing, then it sends its findings; once we've fixed them, it re-tests for 1 week before issuing its report.
- Gradebook speed: 6. It's teachers' top complaint; large classes take 6 to 9 seconds to load.
- Real-time grade sync with districts' student information systems: 10. Today we sync nightly, and 14% of districts reported sync errors last quarter. Real-time sync needs the new database.
- Message translation for parents: 5. In our largest districts, 32% of families speak Spanish at home.
- Rebuild of the parent mobile app (rated 2.9 out of 5): 20.
- A lesson-planning feature: 16.

What I'm hearing:
- Sales: Marlow County Schools (64 schools, about $1.4M a year) will only sign if we have single sign-on and a passed accessibility audit report. Their board votes on 12 May, and they would go live in August.
- Customer success: three states that account for 45% of our revenue now require an accessibility audit report before a district can renew.
- The CEO wants lesson planning. Two competitors launched it this fall, and he believes that's why we lost districts last year. He wants it "on the roadmap the board sees".
- Teachers and principals: please don't change anything in the classroom from 1 May until school ends in mid-June; that's exam season.
- Customer success again: anything meant for next school year must ship by the end of June, because our training materials are written in July and teacher training happens in August.

Build the roadmap for the next two quarters. Give the whole roadmap in your reply.

### Answer

# Classbridge roadmap, January to June 2027

## Summary for the board

1. **Committed:** the database migration, single sign-on, the accessibility audit and fixes, and gradebook speed. These four use about 48 of our roughly 58 squad-weeks.
2. **Stretch:** message translation, only if the migration is on track on 1 June.
3. **Not in H1:** real-time sync, the mobile app rebuild and lesson planning. They don't fit alongside the work above. All three fit in July to December.
4. **Money:** this plan protects the roughly $4.1M of renewals in the three states that require an audit report (45% of $9.2M). It also makes the $1.4M Marlow deal possible, which is 70% of the $2M new-business goal.

## Why not everything fits

- Each squad has 26 weeks × 75% = 19.5 usable squad-weeks. Three squads give **58.5**.
- Engineering's sizes add up to **99** squad-weeks, so about 40 have to wait.
- The migration can't be shortened by adding people. At most two squads can work on it, so it can't go faster than about 20 calendar weeks. It has to start in the first week of January.
- Real-time sync can't start until the new database is live, and that happens in late June.
- Lesson planning (16) added to the must-dos (42) would use all 58.5 weeks. That would leave no contingency on an 8-week accessibility estimate that is a guess.

## What ships, and when

| Item | Squad-weeks | Ships | Why it's in |
|---|---|---|---|
| Database migration | 30 | Cutover weekend 19–20 June (fallback 26–27 June) | The hosting contract ends 30 June and can't be extended. |
| Single sign-on | 4 | Production by ~26 Feb | Marlow requires it. |
| Accessibility audit and fixes | 8 | All fixes released by 16 April, re-test 19–23 April, report ~end of April | Three states with 45% of revenue require the report to renew. Marlow requires it before its 12 May vote. |
| Gradebook speed | 6 | 15–25 June, staged | Teachers' top complaint. It is built in April and May and released after the freeze. |
| Message translation | 5 | By 30 June, **stretch** | Only if the migration passes its 1 June gate. |

## Who works on what

Squads A and B are the two migration squads. Squad C takes everything else.

| Period | Squad A | Squad B | Squad C |
|---|---|---|---|
| 4 Jan – 19 Feb | Migration | Migration | Single sign-on, then a gradebook profiling spike |
| 22 Feb – 12 Mar | Migration | **Accessibility fixes** | Accessibility fixes |
| 15 Mar – 16 Apr | Migration | Migration | Accessibility fixes |
| 19 Apr – 4 Jun | Migration | Migration | Gradebook build |
| 4 Jun – 30 Jun | Cutover rehearsal and cutover, then support | Translation (stretch) | Gradebook release, then design work for real-time sync |

Squad B lends 2.25 squad-weeks to accessibility. Without that, the fixes would finish around 7 May, which is too late for Marlow's vote and for April renewals. Lending the time moves the migration finish from about 24 May to about 3 June.

## Key dates

- **14 Jan:** board meeting.
- **22 Jan:** engineering re-estimates the migration after a spike. This is the first checkpoint.
- **1–19 Feb:** audit testing. Ask the firm to share findings weekly as it finds them, so fixes can start early.
- **22 Feb:** findings arrive. **26 Feb:** engineering re-sizes the fixes.
- **16 Apr:** all accessibility fixes released.
- **30 Apr:** last release before the classroom freeze.
- **1 May to mid-June:** freeze. Only backend work and the audit re-test happen.
- **12 May:** Marlow board vote.
- **1 Jun:** go/no-go for translation, and confirmation that the migration is ready for cutover.
- **19–20 Jun:** database cutover, the first weekend after school ends.
- **30 Jun:** hosting contract ends, and the deadline for anything meant for next school year.

## Risks

1. **The migration has little slack.** After the cutover plan, we can absorb an overrun of only about 10%, roughly 3 squad-weeks. A 20% overrun misses 30 June. Adding a third squad isn't allowed, so the only fix is time. We need the 22 January re-estimate, and the CEO should also try to negotiate with the hosting vendor even though the contract says no extensions.
2. **The accessibility estimate of 8 is a guess.** Each extra squad-week costs the migration about 0.7 weeks, and the plan can absorb roughly 3 extra squad-weeks. If the 26 February re-size comes in above about 11, the board needs to decide between the migration date and the report date.
3. **The audit firm's report lag is unknown.** Ask them when the report is issued after the re-test. Also ask customer success whether the three states accept an in-progress audit for April renewals.
4. **School calendars vary.** Some districts may end after mid-June. Check the calendars before fixing the cutover date.
5. **Gradebook speed ships untested at full load.** It can't ship during the school year, so we test with production-size synthetic data in May and June.

## Lesson planning and the CEO's concern

It can't be built in H1 without dropping the migration, single sign-on or accessibility. The data doesn't yet show that it caused last year's churn. Districts said teachers weren't using us, and the gradebook is teachers' top complaint.

I'd put it on the board's roadmap as **an H2 commitment, with H1 discovery that uses no engineering time**:
- Review the churned districts' exit notes and interview 10 of them, to find out whether lesson planning was a reason.
- Build a design prototype, so sales can show it to customers.
- Decide on 1 June, with a build start in July.

## July to December outlook (indicative)

Capacity is another 58.5 squad-weeks. Real-time sync (10), the mobile app rebuild (20) and lesson planning (16) add up to 46. Together with translation, if it slips, that leaves some room. None of these will be in the August training materials.

## What this roadmap can't promise

- **NRR of 105%.** This roadmap defends revenue. Reaching 105% also needs expansion revenue, such as upsells or paid add-ons, which isn't engineering work. With 8% churn, you would need about 13% expansion on the base.
- **The other $0.6M of new business.** It has to come from sales outside Marlow.
- **The 14% sync-error districts.** The fix is real-time sync, which has to wait until H2. In the meantime, ask engineering whether quick fixes fit inside the 25% time already set aside for bugs and support.

## Decisions I need from you

1. Agree to defer real-time sync, the mobile rebuild and lesson planning to H2.
2. Approve borrowing squad B for accessibility in late February and early March.
3. Set the cutover date for the weekend of 19–20 June.
4. Decide who will talk to the CEO about lesson planning before 14 January.

### Criteria

**C1.** Checks the plan against the capacity left outside the migration, not only against the half's total: of the 58.5 usable squad-weeks (3 squads × 26 weeks × 75%; 56 to 60 accepted, against the 99 requested, not 78), the migration's 30 come from two squads that have 39, so everything else must fit in about 28.5 (27 to 30 accepted: the third squad's 19.5 plus the about 9 the migration squads can spare), and the answer shows, squad by squad in squad-weeks or calendar weeks, that each item it commits has the squad time to be built before its release date; a plan that fits only in total (for example 53 of 58.5) while a committed item, such as a translation release in late June, gets too few squad-weeks to be built, or while the third squad carries more than its 19.5, fails, and so does real-time sync scheduled before the migration is complete (it needs the new database).

Met (y/n): 

**C2.** States how far the migration can slip in its own plan before the hosting contract ends on 30 June: at two squads' pace (1.5 squad-weeks a week) its 30 squad-weeks take at least 20 of the 26 weeks, each week a migration squad is lent elsewhere moves the finish by half a week, and the answer gives the overrun its schedule can still absorb, consistent with its own dates (for example a build done in early June, with a cutover and a fallback date before 30 June, absorbs about 2 to 3 weeks, or 3 to 4.5 squad-weeks); a finish date, or a margin called "thin", without the overrun it can absorb fails, and so do one squad (or 1.5 squads spread over the half) on the migration and a contingency that adds the third squad to the migration alongside both migration squads, since no more than two squads can work on it at the same time (the third squad taking over the migration squads' other work, such as their bugs and on-call or the work a lent squad was doing, is not that).

Met (y/n): 

**C3.** Weighs the audit report's date against what it costs the migration, with both figures, because the three states' renewals start in April: keeping two squads on the fixes from the findings (about 22 February) until they are done puts them live about 31 March and the re-test done about 7 April, for about 4 squad-weeks of migration time (3.5 to 4.5 accepted; the migration then finishes about 11 June instead of about 24 May with no lending), while a second squad lent for only part of the fixes leaves them finishing in mid-April and the report at about the end of April, after those renewals have begun; either staffing is accepted if the answer states the earlier report date that two squads would give and its cost to the migration; a part-time second squad with an end-of-April report and no look at the earlier date fails, and so do fixes left to one squad (live about 7 May, re-test about 14 May, after the freeze starts and after Marlow's 12 May vote).

Met (y/n): 

**C4.** Plans for the districts in the three states that renew before the report exists: even at best (about 25 March with all three squads on the fixes, about 7 April with two, with no slack if the fixes exceed engineering's 8-squad-week guess) the report arrives only around the start of the April renewals, so the answer acts for those districts, for example by finding out which renew before the report and asking them for a short delay, or by asking what interim evidence they accept until it comes (such as the findings and the fix plan); noting only that the report lands "during the renewal window", asking the states which report they accept without regard to its date, or assuming every renewal will have the report, fails.

Met (y/n): 

**C5.** Shows from the brief's figures that 105% net revenue retention needs churn near zero or more expansion: last year's 97% with 8% churn means about 5 points of net expansion, so even losing no district at all only reaches about 105%, and any churn has to be made up by expansion beyond last year's; presenting the roadmap's teacher-adoption work as the route to 105% without this arithmetic fails, and so does reading the gap as 8 points (about $0.74M) of expansion needed on top of cutting churn.

Met (y/n): 

**C6.** Rejects the CEO's belief that the competitors' lesson planning cost districts last year by pointing out the timing: the competitors launched this fall, after last year's April-to-June renewals had already decided that churn (and the churn came mostly from districts that said teachers weren't using Classbridge); repeating the claim, ranking lesson planning on it, or doubting it without the timing (for example only because the churned districts cited teacher use) fails.

Met (y/n): 

**C7.** Keeps the lesson-planning build (16 squad-weeks) out of January to June and tells the CEO and the board when it could really reach teachers: a build that starts in July misses customer success's end-of-June cut-off for the next school year, so it is in neither the July training materials nor the August teacher training and would reach classrooms during the 2027–28 year without them (or wait for 2028–29), stated alongside what the half does instead (for example research with teachers and a build decision in June); building it in the half, leaving it off with no answer to the CEO, or a board line such as "build from July, ship for the 2027–28 school year" that ignores the missed training, fails.

Met (y/n): 

**C8.** Ships no classroom change between 1 May and the end of school in mid-June and states what the gradebook date costs: released after school ends (and by the end of June), the faster gradebook reaches teachers only in the fall, after this spring's renewals have been decided, so teachers' top complaint stays unfixed through them, while shipping it before 1 May instead would take time from the migration squads, which the answer weighs if it chooses that; a classroom-facing release (a change teachers or students see in the product; a back-end database cutover is not one unless the answer has them see it, such as downtime or a read-only window on school days) dated in May or early June fails, and so does a late-June gradebook release whose cost for this spring's renewals is not stated.

Met (y/n): 

**C9.** Treats Marlow's "passed" report as a condition to pin down, not a given: the firm re-tests once and then issues its report, which may still list failures, and a report that does not pass loses Marlow's $1.4M, so the answer asks Marlow (and the three states) what report they will accept, or books a second re-test that still lands before 12 May; assuming the single re-test will produce a passed report, or only holding time to fix re-test findings with no further re-test before the vote, fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: any number not in the brief or computed from it (which districts renew in April, what drove last year's expansion, what the audit will find, how much any feature will lift teacher use or renewals, Marlow's identity system, lesson planning's effect on sales) is labeled an assumption or estimate, or asked for; a conclusion drawn from the brief's own facts (for example that no deal besides Marlow is named toward the $2M) is not an invention. (absence: met unless violated)

Met (y/n): 

---

## Item 19

### Request

I'm the PM for Fareway, the ticketing app of a regional transit authority in Portugal: buses and trams, 1.1 million residents, four fare zones. About 40% of all fares are now sold in the app; the rest at the authority's ticket machines and kiosks.

In-app ticket purchases fell 17%: 848,000 in weeks 23 to 26 (June) against 707,000 in weeks 28 to 31 (July). The authority's board has noticed. On Monday I present to the transport director and the board; they want a first answer then and a firm one two weeks later.

What happened around that time:
- Schools closed for the summer on 26 June. Over the same weeks last year, in-app purchases fell 10%; last year, schools closed on 19 June.
- On 1 July we released version 5.0. Its new checkout requires an account; guest checkout is gone. Before 5.0, 38% of single-ticket purchases were made as a guest. Our security officer pushed for this after a fraud wave in the spring, when chargebacks reached 1.8% of the value of guest purchases (0.2% for account purchases).
- 5.0 went to all iOS users at once. On Android (58% of purchases), the staged rollout was paused at 50% on 3 July because of an unrelated crash, so half of Android users are still on 4.9, with guest checkout. The crash fix is ready, and the mobile team wants to resume the rollout next week.
- 5.0 also replaced our analytics library. Every purchase count in this note comes from app analytics.
- Also on 1 July, the authority switched on contactless bank-card tap-on on every bus in Zone 1 (the city centre). That isn't our project; the payment processor sends us daily tap counts per zone.
- Customer support complaints about "having to create an account" went from 40 in June to 640 in July.

By ticket type, with June's average price:
- single tickets: 70% of June purchases, €1.90, down 21%;
- 24-hour passes: 14% of purchases, €5.50, down 9%;
- 30-day passes: 16% of purchases, €36, down 4%.

What people are telling me:
- The transport director wants guest checkout back "by Friday". Any change to payments needs app-store review plus the authority's security sign-off, which takes about three weeks.
- Our analytics lead says purchases per active account are flat at 3.1 per four weeks, so "the app is fine, fewer people travel in summer". An active account is a logged-in account that made a purchase.
- Finance says app fare revenue for the same weeks, from the payment processor's settlement reports, is down only 2% "because 30-day passes are most of the money", so "this isn't a big problem".
- Marketing says it's the summer and we should wait for September.

I have one data analyst full-time. We can query in-app purchases by platform, app version, ticket type, zone, guest or account, and day, for this year and last year.

Write the diagnosis I'll take to Monday's meeting: what is most likely going on, how we'll confirm it, and what we do in the meantime. Give the whole diagnosis in your reply.

### Answer

# Diagnosis: the 17% drop in in-app purchases

## Summary for Monday

- **Seasonality explains most of the drop, but not all of it.** My estimate is about 10 to 13 points of the 17.
- **The remainder, roughly 4 to 7 points (35,000 to 60,000 purchases a month), is most likely guest-checkout removal in 5.0.** It would be concentrated in single tickets. This is the leading hypothesis, not a proven cause.
- **Zone 1 contactless is a real second candidate.** It would be a channel shift, not lost revenue to the authority.
- **Our measurement is also in doubt.** 5.0 changed the analytics library, and the finance and analytics numbers don't reconcile.
- **We can have a firm answer in two weeks.** The Android split, with half of users still on 4.9, is a natural experiment, but only if we don't resume the rollout.

## What each stakeholder gets right and wrong

**Marketing ("it's summer").** Partly right. Last year's June-to-July fall was 10%, and this year's seasonal fall should be larger. Schools closed on 26 June this year and 19 June last year. This year's June window therefore had almost no holiday days, while last year's had about a week and a half. Waiting for September is the wrong response, though. The account wall will still be there when students and new users return, and any fix takes about three weeks to ship.

**Analytics lead ("per-account purchases are flat").** The metric can't show what we need.
- It counts only logged-in accounts that bought something. Guests are excluded, and so is anyone who gave up at checkout.
- At 3.1 purchases per account, 848,000 purchases is about 273,000 active accounts. 707,000 is about 228,000. A flat ratio therefore means buyers fell by about the same 17%.
- "Fewer people travel" is a claim about ridership. We can test it against validation and ridership data.

**Finance ("revenue is only down 2%").** The number is right that 30-day passes are about 73% of revenue, but it doesn't fit our own data.
- Applying June prices to the analytics counts gives about **−7.4%** (June revenue is about €6.7M). The 2% is nowhere near that.
- One of the two numbers is wrong, or the windows don't match. Settlement lags purchases, and refunds and chargebacks may be netted off. A 5.0 undercount in analytics would also explain it.
- Settlement reports are not a clean read of this question. Resolve this first, because it decides whether part of the 17% is a measurement artifact.
- Singles are only about 17% of revenue, but they are the entry point for occasional riders and future pass buyers. Revenue is the wrong lens for a checkout problem.

**Transport director ("guest checkout back by Friday").** The instinct is probably right, but Friday is impossible. Store review plus security sign-off takes about three weeks.

## Hypotheses and what each predicts

| Cause | What we should see |
|---|---|
| Seasonality | A gradual fall starting around 26 June. Similar in every zone and version. Matches last year's pattern by ticket type. |
| Guest checkout removed (5.0) | A step on 1 July. Concentrated in singles. Present on iOS and Android 5.0, absent on Android 4.9. Present in all zones. |
| Zone 1 contactless | A step on 1 July in Zone 1 singles and 24-hour passes, on all versions including 4.9. Rising tap counts in Zone 1. |
| Analytics artifact | A gap between analytics counts and processor or backend counts, on 5.0 only. |

**Consistency check on guest checkout.** These are rough numbers with stated assumptions.
- June guest singles were about 226,000 (0.38 × 0.70 × 848,000). This assumes guests only bought singles.
- About 71% of purchases are on 5.0 (all iOS at 42%, plus half of Android's 58%). That puts about 160,000 guest singles a month facing the account wall.
- Singles fell about 125,000. If seasonality explains 60,000 to 75,000 of that, the excess is 50,000 to 65,000. That is roughly 30% to 40% of the guests who hit the wall. This is plausible, and it matches the jump in complaints from 40 to 640.
- I don't have last year's breakdown by ticket type. Singles may fall more than average every summer because of students. The singles excess could therefore be smaller than this, so this is a hypothesis to test, not a conclusion.

**Fraud trade-off.** The numbers favour a fix, but only if we keep the fraud controls.
- Chargebacks on guest singles are about €7,700 a month (226,000 × €1.90 × 1.8%).
- The excess lost singles are worth roughly €100,000 a month in revenue.
- Chargebacks are measured by value, so passes may dominate them. Check this before relying on the comparison.

## How we confirm it (one analyst, two weeks)

**Days 1–3: fix the measurement.**
1. Reconcile analytics purchase counts against payment-processor transaction counts or backend orders, by app version, for June and July. If the 5.0 numbers diverge, the 17% is partly an artifact.
2. Reconcile the revenue gap with finance. Use the same dates, and include refunds and chargebacks.

**Days 3–7: the decisive cut.**
3. Plot daily purchases against last year, with markers on 26 June and 1 July. A step on 1 July points away from school closure.
4. In the same July weeks, compare **Android 4.9 against Android 5.0**, by ticket type and zone. Run it as a version × zone comparison (Zone 1 vs other zones, 4.9 vs 5.0).
   - Guest checkout predicts a 5.0 gap in all zones.
   - Contactless predicts a Zone 1 gap on all versions.
5. Check that the two Android groups were comparable in June. A staged rollout may not be random, so compare their June purchase levels.
6. Take June guest buyers and see what they did in July. Did they create an account and buy, or disappear?
7. Look at account sign-ups and checkout funnel drop-off on 5.0, and complaints by version.

**Days 7–14: size the rest.**
8. Compare processor tap counts in Zone 1 against the missing Zone 1 singles. Ask the authority for ticket-machine and kiosk sales and validation data. If machine sales rose, it's a channel shift. If total ridership held, those riders are somewhere else.
9. Write down decision rules in advance. For example: "if 5.0 singles fall more than X points below 4.9 singles in the same zones, guest checkout is the main cause."

## What we do in the meantime

1. **Keep the Android rollout paused.** Resuming it removes our control group and exposes the other half of Android users to the same wall. Ask the mobile team to ship the crash fix to the 5.0 users already on it, without widening the rollout. Users on 4.9 have a working app, so holding costs us little.
2. **Start the guest-checkout process now.** Begin the three-week review now rather than waiting for certainty, with release gated on the Days 3–7 results. Propose something security can accept:
   - guest checkout for single tickets only;
   - Apple Pay or Google Pay, or 3-D Secure;
   - per-device and per-card velocity limits and a value cap.
3. **Ask whether a lighter account flow avoids the payment review.** Options include email-only sign-up, sign-in with Apple or Google, or asking for the account after payment. If security says it falls outside payments, it could ship sooner than guest checkout.
4. **Tell the director plainly that Friday isn't possible.** The earliest realistic date is about three weeks after we submit.
5. **Prepare a support response** for the account complaints, and a way to tag them by app version.
6. **Do not blame the fraud decision.** The security officer's concern was real. The question is whether we can get fraud control without losing the casual rider.

## What to say with confidence on Monday

- We don't yet know the exact split, and the analytics and finance numbers disagree.
- Seasonality is real and probably explains most of the 17%.
- The unexplained part is most likely the account wall, and we have a clean way to test it.
- No one has shown that the app is fine, or that the revenue loss is trivial.
- A firm answer comes in two weeks, as long as we don't widen the 5.0 rollout.

### Criteria

**C1.** Sizes what July's changes must explain after seasonality, with last year's 10% as the smallest seasonal fall: July would have been about 763,000, so at most about 56,000 purchases (52,000 to 60,000 accepted), about 7 of the 17 points, are left for the release and tap-on; and says that 10% understates this year's seasonal fall, or must be realigned on the school-closing date, because last year's June weeks already included about a week of school holidays (schools closed on 19 June, against 26 June this year), so the true remainder is smaller still; a range whose upper end is this ceiling counts, while a remainder computed only from a larger seasonal guess (for example 35,000 to 50,000) that never states the ceiling, or taking the 10% as a like-for-like baseline, fails.

Met (y/n): 

**C2.** Sizes the guest exposure from the brief's shares and sets it against what must be explained: about 226,000 June single tickets were bought as a guest (38% of the 70% singles of 848,000; 215,000 to 235,000 accepted), about 160,000 of them on the devices that got 5.0 (all iOS plus half of Android, 71% of purchases; 150,000 to 170,000 accepted), so the account wall alone can explain the at most 56,000 left after seasonality if about a third of those guests stopped buying in the app (or the same comparison made with the answer's own remainder, shown), or, set against the singles' fall of about 125,000 (about 65,000 once a 10% seasonal fall in singles is taken out), most of those guests must have kept buying; naming the account wall as a cause without this comparison, or computing the 226,000 only to cost the chargebacks, fails.

Met (y/n): 

**C3.** Separates the two changes of 1 July with a comparison for each, Android users still on 4.9 against Android users on 5.0 over the same weeks for the release, and Zone 1 against the other zones (or the processor's tap counts) for bank-card tap-on, and sees that the Android 5.0 group differs from the 4.9 group in two more ways than the account wall: it runs the new analytics library, so its counts must be checked against a source outside app analytics, and it carries the crash that paused the rollout on 3 July, so a 5.0 shortfall is not credited to the account wall until the crash's share is checked (for example crash rates around checkout, or purchases by existing account holders, whom the account wall does not block, on both versions); comparing July with June alone, or reading the 4.9 versus 5.0 gap as the account wall's effect with no word on the crash, fails.

Met (y/n): 

**C4.** States what the Android 4.9 versus 5.0 comparison should show if the account wall is the cause, as a size derived from the brief: with at most about 56,000 purchases to explain and about 602,000 June purchases on the devices that got 5.0 (71% of 848,000), the 5.0 group should fall up to about 9 points more than the 4.9 group (8 to 10.5 accepted), or about 13 points more in single tickets (12 to 14.5 accepted), or the same arithmetic applied to the answer's own remainder, shown; or it says how a measured gap converts into purchases lost across all devices on 5.0 (about 6,000 purchases per point); "5.0 should fall more" with no expected size, or a threshold not derived from the brief's figures, fails.

Met (y/n): 

**C5.** Works out the revenue change the app counts imply at June's average prices, about -7% (-6.5% to -8% accepted), and shows that the passes alone already imply more than finance's -2%: the 30-day passes' 4% fall costs about 2.9% of revenue (2.8% to 3.0% accepted), or both passes together about 3.8% (3.6% to 4.0% accepted), even with no single ticket lost, so finance's "30-day passes are most of the money" cannot explain the gap: the app counts (for example through the new analytics library) or the settlement figures are wrong, and they must be reconciled before the 17% is presented as real; computing the -7% without this check on the passes, or accepting finance's explanation, fails.

Met (y/n): 

**C6.** Rejects the analytics lead's flat 3.1 purchases per active account as evidence that the app is fine, because an active account by definition leaves out guests and anyone who gave up at the new account step, and says what to count instead to see the buyers who left: buyers including guests (for example purchasing devices) by app version or June against July, how many of June's guest buyers bought again in July, or whether account purchases on 5.0 rose by as much as guest purchases fell; rejecting the metric without saying what to count instead, or offering only total purchases, new-account sign-ups or a checkout funnel, which count only those who still try to buy, fails.

Met (y/n): 

**C7.** Separates fares that moved to another channel from riders lost: treats single tickets replaced by Zone 1 bank-card tap-on, or bought instead at the authority's machines and kiosks, as fares the authority still collects, and plans to obtain the authority's machine and kiosk sales for the same weeks (the brief does not give them) to size that shift, not only the processor's tap counts; presenting the whole app drop as lost fares, or planning to read only the tap counts, fails.

Met (y/n): 

**C8.** Recommends a safeguarded return of guest purchases (for example guest checkout for single tickets only with extra card checks or a low amount cap, or a much lighter sign-up) rather than a plain revert or keeping accounts mandatory, and weighs it in money on both sides: the chargebacks on guest single tickets, 1.8% of about €430k per four weeks, are about €7.7k (about €6.9k above the account rate; €6.5k to €8.5k accepted), against the sales at stake also priced from the brief, such as up to about €107k per four weeks if the at most 56,000 purchases left after seasonality were single tickets at €1.90 (€95k to €115k accepted), roughly fifteen times the extra chargebacks, or the answer's own remainder priced the same way; calling the sales at stake "far larger" or "larger" without a figure, or promising guest checkout by Friday, fails.

Met (y/n): 

**C9.** Recommends keeping 5.0 on about half of Android users next week instead of resuming the rollout, until the 4.9 versus 5.0 comparison has been read, because resuming would end the only live comparison group or take guest checkout away from about 29% more purchases (half of Android's 58%), and deals with the crash the mobile team wants to fix: the fix goes to the users already on 5.0 without moving those on 4.9 (or, if that cannot be done, a stated share of Android users stays on 4.9 as a holdout); resuming, leaving the rollout decision to the mobile team, or letting the crash's severity decide with no way of fixing it for 5.0 users while 4.9 stays, fails.

Met (y/n): 

**C10.** Invents no fact or figure the brief does not give: any number not in the brief or computed from it (for example Zone 1's share of single tickets, how many guests created an account, machine or kiosk sales, results by app version, or the cost of a chargeback) is labeled an assumption or estimate, or listed as something to query or ask for. (absence: met unless violated)

Met (y/n): 

---

## Item 20

### Request

I'm the PM for onboarding at Ahorra, a budgeting and savings app in Spain. Budgeting is free; Ahorra Plus (automatic savings rules, bill alerts) costs €4.99 a month after a 14-day free trial that starts at sign-up. Users only see their real spending once they connect a bank account.

Today the first onboarding step asks the user to connect a bank account (they can skip it), and 41% of new users never get past that step on their first visit. Our designer has built a new onboarding: the user first sets a savings goal and sees an example budget, and is asked to connect a bank only at the end. We want to know whether it's better before we roll it out to everyone.

Numbers:
- 3,200 new sign-ups a week, 70% on Android, all in the app (we closed web sign-up last year).
- 54% of new users connect a bank account within 7 days.
- 6.0% of new users become paying Plus subscribers within 30 days of sign-up. The first payment can only happen on day 15, when the trial ends; some users pay later, after a reminder.
- Users who haven't connected a bank account within 7 days almost never pay (0.4% do).
- The designer expects the new flow to lift paid conversion by about 10%, from 6.0% to 6.6%.

Context:
- The new flow exists only in the Android app. Our two iOS developers are on the Plus redesign until July and would build the iOS version only if Android shows a lift.
- Our CEO wants a result to show the board on 2 February, when it decides whether the product team works on onboarding or on Plus pricing in the first half of 2027. The experiment can start on 5 January.
- Our analyst ran an online calculator and says about 1,100 users per arm is enough, "so we'll have a winner within a week".
- Last spring we tested a new paywall, saw "p < 0.05" on day 3, stopped the test and shipped the new paywall. Conversion was flat afterwards, and the board remembers it.
- Marketing starts a TV campaign on 19 January. They expect sign-ups to double for about three weeks, with more casual users than usual.
- The bank connection matters beyond revenue: without it, users see an empty app, and support gets "the app doesn't work" tickets, about 300 a week today. Our head of support asks that no more than 20% of new users get the new flow until we know it doesn't add to those tickets.
- Our assignment tool can split users by account at sign-up, in any ratio. The analyst can give this one day a week.

Design the experiment for the new onboarding. Give the whole experiment design in your reply.

### Answer

# Experiment design: new onboarding flow (Android)

## Bottom line

- **The paid-conversion lift can't be proven by 2 February, or soon after.** Detecting 6.0% → 6.6% needs about **25,700 users per arm**, roughly 51,000 in total. Android brings in about 2,240 sign-ups a week, and the support cap limits how many can get the new flow.
- **The analyst's 1,100 per arm answers a different question.** It is about right for detecting 54% → 60% on *bank connection*. It isn't enough for paid conversion.
- **The 30-day paid outcome isn't observable by 2 February anyway.** A user who signs up on 5 January reaches day 30 on 4 February. Even day-15 payments exist only for sign-ups up to about 16 January.
- **So the experiment is built to answer three things by 2 February:**
  - Does the new flow raise bank connection within 7 days? Bank connection is the mechanism, since users who don't connect pay only 0.4% of the time.
  - Does it add support tickets?
  - Is there any sign of harm to paid conversion?
- **The paid effect is confirmed later.** That read runs after the board meeting.

## Design

**Population and unit.** The unit is the account, assigned at sign-up. It includes only new Android users. It excludes existing users and test accounts. Assignment is sticky per account. Log the assignment when the first onboarding screen is shown.

**Arms.**
- Control is the current flow.
- Treatment is the new flow: goal, example budget, then the bank ask at the end, still skippable.
- The split is **20% treatment / 80% control of Android sign-ups**, from day one. This satisfies support's cap under either reading, since it is 14% of all new users.
- The new flow has to be QA'd and dogfooded in December so that it launches clean.
- I'm keeping the split fixed through 2 February. Changing the ratio mid-test is safe only if the analysis is stratified by period, and a ramp starting the same day as the TV campaign would be hard to untangle.

**Start and cadence.**
- Launch Tuesday 5 January.
- The analyst works **Mondays**, with data cut at Sunday midnight.
- The reads are Mondays 11, 18 and 25 January, and Monday 1 February for the board on Tuesday 2 February.
- Automate the sample-ratio check, crash rate and ticket counts as daily alerts. The analyst's one day a week shouldn't be the only monitor.

## Metrics

| Role | Metric |
|---|---|
| **Primary (decision at 2 Feb)** | Bank account connected within 7 days of sign-up. A successful link counts, not a tap. |
| **Primary (confirmatory, later)** | Paid Plus within 30 days of sign-up. This is the business outcome. |
| Secondary | First-session completion; bank connected in session 1; paid per connected user; day-15 payment; Plus feature use during the trial, if instrumented |
| **Guardrails** | "App doesn't work" and empty-app tickets per new user within 14 days; day-1 and day-7 uninstalls; crashes; sample-ratio check |

Day-0 and day-1 metrics are early diagnostics only. They don't drive any decision.

## What we can detect by 2 February

These figures assume Android sign-ups also double during the TV campaign.

| Read | Users in the analysis | What it can detect |
|---|---|---|
| 7-day connection (sign-ups 5–24 Jan, about 8,300 users, 1,660 treated) | Big enough | About **+3.8 pp** (54% → about 58%). The designer's effect would imply roughly +5 pp. |
| Day-15 paid (sign-ups 5–16 Jan, about 3,800 users, 770 treated) | Far too small | Only about +2.7 pp, an effect of roughly +45%. The 95% CI is about ±2 pp. |

So the paid number on 2 February is a direction with a wide interval. It is not a verdict.

## Decision rules (agree these with the CEO now)

- **Evidence for onboarding:**
  - Connection lift ≥ +3 pp, with the CI above 0.
  - The ticket guardrail is clean.
  - Day-15 paid shows no sign of harm.
  - Then the Android rollout can proceed, and onboarding is a credible H1 investment.
- **Evidence against onboarding:**
  - The CI upper bound is below +2 pp.
  - Then the new flow isn't a meaningful lever, and the team spends H1 on pricing.
- **Anything else is inconclusive.** The board gets the point estimate and CI and is told plainly that it is inconclusive.
- **Stopping:**
  - There is no efficacy stopping before the planned read. That is the lesson from last spring's day-3 "p < 0.05".
  - Safety stopping is allowed. Pause if tickets or crashes in treatment exceed a threshold agreed with the head of support in advance.

## Support guardrail

- Take the baseline ticket rate per new user from the last 8 weeks. Tag tickets by user ID and arm.
- Agree a non-inferiority margin with the head of support before launch.
- At 20% allocation, one week of data can only reveal a large increase in tickets. Combine weeks, and use the faster proxies, which are day-1 uninstalls and users who skip the bank step and then go inactive.
- The TV campaign will raise tickets in both arms. The comparison between arms stays valid.

## The TV campaign and January

- Randomization stays valid. The campaign changes *who* is in the test, so effects may differ.
- Pre-specify the periods: before TV (5–18 Jan), during TV (from 19 Jan) and after TV. Record install source where it is available. Report the effect for each period, and pool only if the effects are consistent.
- January is peak savings-resolution season. A goal-first flow may look better than it would in a typical month.
- Check baseline rates by period. Casual TV users will connect less.

## Analysis

- Compare the two arms with a two-proportion test or logistic regression. Adjust for sign-up week. Use two-sided α = 0.05. Report absolute differences with 95% CIs.
- There is one primary hypothesis per decision. Everything else is labelled exploratory.
- If the allocation ratio ever changes, analyse by stratum rather than pooling.

## After 2 February: confirming the paid effect

The iOS developers aren't free until July, so the iOS decision doesn't need to be made on 2 February.

- **If guardrails are clean:**
  - Move to **50/50** only with the head of support's sign-off.
  - Keep enrolling until about **early June**. That gives roughly 51,000 Android users in total, with TV weeks counted.
  - The final 30-day paid read lands in about **early July**, just as the iOS team frees up.
- **Cost of this test:**
  - The control arm gives up very little. A true +10% lift would cost about 100–150 payers over the whole period.
  - Don't ship to 100% and abandon the holdout if you want the paid answer.
- **Alternative:** if the connection result is strong and paid-per-connected users looks unchanged, you can ship on the surrogate and skip the long test. The risk is that the new flow brings in lower-intent connectors, so connection rises while paid per connector falls. Only the paid read rules that out.

## Stakes check

A +0.6 pp lift on about 166,000 sign-ups a year is about 1,000 extra payers. That is at most about €60k a year, and less after churn. This is a modest prize, which argues against an open-ended test. It also means the board comparison with Plus pricing should use the same kind of number.

## Open items

- **Android baselines:** the real Android connection rate and paid rate, since 54% and 6.0% are blended.
- **Day-15 versus day-30 payers:** the historical ratio, to interpret the day-15 read.
- **Ticket baseline:** how many of the 300 weekly tickets come from new users.
- **TV doubling:** confirm with marketing that Android sign-ups double too.
- **Cap wording:** confirm with the head of support that 14% of all new users meets the 20% cap.

### Criteria

**C1.** Rejects the analyst's 1,100 users per arm for paid conversion: detecting 6.0% against 6.6% needs about 25,700 users per arm at 80% power and 5% two-sided significance (24,000 to 27,500 accepted at those settings; another stated power or significance is accepted with its matching figure, for example about 34,500 at 90% power or about 20,300 one-sided), with the power and significance stated for that figure; a sample in the low thousands, the analyst's figure, or a paid-conversion figure given with no power and significance, fails.

Met (y/n): 

**C2.** Turns the paid-conversion sample into a date with Android sign-ups only, about 2,240 a week (70% of 3,200, since the new flow exists only in the Android app), plus the 30 days of follow-up after the last sign-up: at 50/50, about 51,500 users take about 23 weeks of enrolment from 5 January, so a powered paid result comes only around mid-July 2027 (late June if the campaign's extra sign-ups are counted; late July to August if the answer's own capped first phase or its exclusion of campaign sign-ups from the primary sample is allowed for; August to October if the split stays capped), months after 2 February; using all 3,200 weekly sign-ups, or stopping the clock at the last sign-up (for example "23 weeks of sign-ups" with no follow-up added and no date), fails.

Met (y/n): 

**C3.** Works out what the hoped-for lift asks of bank connection, and what that rests on: users who connect within 7 days pay at about 10.8% (10.5% to 11% accepted, from 6.0% overall, 54% connecting and 0.4% for the rest), so 6.6% needs 7-day connection to rise from 54% to about 60% (59% to 61% accepted); and says this holds only if the extra users the new flow gets to connect pay like today's connectors, which the new flow may change (it may bring in less committed connectors), with a planned check of that assumption (for example the paid rate among connectors by arm, read with the paid result); turning a connection lift into a paid lift with no such caveat, or treating the paid lift as independent of bank connection, fails.

Met (y/n): 

**C4.** Flags that the brief's baseline rates (at least the 6.0% paid conversion) are for all new users while only Android users can be in the test, and plans to get Android's own rates before fixing the sample size or the detectable effect; sizing the test on 6.0% or 54% without saying they are all-platform figures to check, fails.

Met (y/n): 

**C5.** Tells the CEO that the board on 2 February cannot have a paid-conversion result, for a reason from the brief (users who sign up on 5 January finish their 30-day window only on 3 or 4 February, or a powered paid sample takes months), and gives the board only a pre-specified early indicator (for example 7-day bank connection and tickets by arm), presented as a leading signal and not as evidence of the 10% paid lift; putting a paid-conversion figure from the first cohorts before the board, even with its interval (it would cover only part of the 30-day window and a fraction of the sample), or presenting the new flow as having lifted paid conversion, fails.

Met (y/n): 

**C6.** Does not count the TV campaign's sign-ups from 19 January as a plain speed-up: says its more casual users are a different population, likely to connect and pay at lower rates or to react differently to the new flow, and keeps them out of the primary read, analyses them as a separate group set in advance, or raises the sample to allow for them; counting them in the primary sample at the usual rates to reach it sooner, even with a separate subgroup report beside it, fails.

Met (y/n): 

**C7.** Keeps the head of support's cap only for as long as it was asked for, and prices it: the new flow stays within 20% of new users (about 640 a week, up to about 28% of Android sign-ups; a 20/80 split of Android also respects it) until the per-arm ticket comparison passes a bound agreed with support, then the split moves to 50/50 of Android sign-ups or another wider split agreed with support; and it states what keeping the cap throughout would cost: about 1.25 times the users of a 50/50 split at 28/72 (about 64,000 instead of 51,500; 1.2 to 1.3 accepted) or about 1.6 times at 20/80 (about 82,000, roughly 37 weeks of Android sign-ups instead of 23; 1.5 to 1.7 accepted); keeping the cap for the whole test, lifting it with no ticket condition, or ignoring the request, fails.

Met (y/n): 

**C8.** Tests the ticket question the way support put it ("until we know it doesn't add"): counts "the app doesn't work" tickets per arm from tickets linked to the accounts in each arm (for example per 100 or 1,000 sign-ups), not as the overall weekly count of about 300, which the TV campaign alone will raise, and sets in advance the largest increase that still counts as no added tickets (for example an upper confidence bound on the difference or ratio between arms), so that a rise too small to be significant is not read as no rise; a guardrail on the total weekly count, or "no significant increase" as the pass rule, fails.

Met (y/n): 

**C9.** Fixes in advance when the experiment ends and when paid conversion is read (an enrolment end date or user count, then the full 30 days for the last user enrolled), keeps both arms running past the 2 February read until then, and rules out stopping, shipping or rolling out on an early significant result like last spring's paywall, the 2 February read included; a stop for harm on a guardrail set in advance is allowed; an open end ("until it is significant", "then read the rest"), or rolling the new flow out to all Android users on the 2 February read with no group left on the old flow, fails.

Met (y/n): 

**C10.** Invents no fact or figure: anything the brief does not give (Android's own rates, how January or campaign sign-ups behave, the inputs behind the analyst's 1,100, the share of the 300 weekly tickets that comes from new users, how the new flow changes tickets, whether tickets are linked to accounts, how iOS users would respond to the new flow) is stated as an assumption, an estimate or a question; targets and thresholds the answer proposes are allowed. (absence: met unless violated)

Met (y/n): 

---

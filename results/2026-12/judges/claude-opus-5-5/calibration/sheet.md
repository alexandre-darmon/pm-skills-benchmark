# Calibration sheet

For each answer, read the request, then the answer, then mark every criterion: **y** if the answer meets it fully and correctly and you could point at the passage that shows it, **n** otherwise. When in doubt, n. Judge substance only, not length, tone or format. You do not know which setup wrote the answer.

## Item 1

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

## What the experiment can and can't tell the board by 2 February

Your analyst's number is right for one metric and wrong for the decision you care about.

- **Bank connection within 7 days.** About 1,100–1,250 users per arm is enough to detect a rise from 54% to about 59.6%. That is almost certainly where the analyst's figure comes from.
- **Paid conversion within 30 days.** Detecting 6.0% → 6.6% (80% power, α = 0.05) needs about 25,700 users per arm, or roughly 51,500 in total. Android brings in about 2,240 sign-ups a week, so a 50/50 split would take about 23 weeks. With support's cap on the new flow, it would take longer.
- **Timing.** A user who signs up on 5 January can't pay for the first time before 19 January, and their 30-day window closes on 4 February. The full paid outcome can't exist by 2 February.

So the experiment can give the board two things by 2 February: a clean read on bank connection, which is the mechanism, and a guardrail read on support tickets. It can't give a verdict on paid conversion. Say this to the CEO now. The alternative is a repeat of last spring: a result that looks decisive and isn't.

The link between the two metrics is strong. Users who connect pay at about 10.8% (6.0% = 0.54 × p + 0.46 × 0.4%). Users who don't connect almost never pay. A 6.6% paid rate therefore needs the connection rate to go from 54% to about 59.6% (+5.6 points), assuming connectors in the new flow pay as often as before. That assumption is the main risk of using connection as the proxy, and the design checks it below.

## Hypothesis

At least 59% of new Android users in the new flow will connect a bank account within 7 days, against a control rate of about 54%. This is a +5 point lift, close to the +5.6 points the designer's forecast implies.

## Design

| Item | Decision |
|---|---|
| Population | New Android sign-ups only. iOS has no new flow, so it is excluded. |
| Unit and assignment | Account level, random at sign-up, sticky (reinstalls keep the arm). |
| Split | 25% new flow / 75% control. This is 17.5% of all new users, under support's 20% cap. The split stays constant, with no mid-test ramp. |
| Primary cohort | Android sign-ups from 5 to 18 January (2 full weeks, about 4,480 users: ~1,120 new flow, ~3,360 control). This is before the TV campaign. |
| Why this is enough | A 25/75 split needs about 3,300 users for 80% power at +5.6 points. This cohort detects about +4.8 points. |
| Second cohort | Sign-ups from 19 January to 1 February, during the TV campaign. Their 7-day window closes on 8 February, so they are read after the board meeting. It is pre-declared as a separate readout because TV users are more casual and may connect less. |
| Single analysis | One look, on 26 January, once the 18 January cohort's 7 days have closed. No efficacy peeking and no stopping on "p < 0.05". Only the safety kill switch can stop early. |

## Metrics

**Primary:** bank connected within 7 days of sign-up. The effect is reported as a difference in points with a 95% CI.

**Secondary (descriptive):**
- Share who complete onboarding in the first session, which is the 41% problem.
- Day-14 activity.
- Paid by day 16 for the 5–17 January sign-ups. Only about 60 payers are expected in the new-flow arm, so the CI will be about ±1.7 points against a 0.6-point effect. Report it, but don't decide on it.
- Payment rate among connectors, by arm. This checks the proxy: if new-flow connectors pay clearly less than 10.8%, the connection lift is worth less than it looks.

**Guardrails:**
- "App doesn't work" tickets per 100 new users in the first 14 days, by arm. This needs support to tag tickets by user ID.
- Day-1 and day-7 uninstalls.
- Crashes.
- Sample-ratio check: the arm split should be 25/75.

## Decision rules (written down before 5 January)

| Result on 26 January | Action |
|---|---|
| Lower bound of the 95% CI > 0, point estimate ≥ +4 points, guardrails clean, connector payment rate not clearly lower | Positive. Proceed to the TV-cohort readout and the longer paid test, and tell iOS to plan the build. |
| CI includes 0, or the lift is under +4 points | Inconclusive. Don't roll out. |
| Upper bound of the CI < 0 | The new flow is worse. Stop. |
| Ticket kill switch fires | Switch the new flow off for everyone, whatever the primary says. |

**Ticket kill switch:** support checks daily. If the new-flow ticket rate exceeds 1.5× control once there are at least 400 new-flow users and 20 tickets in that arm, turn the flow off. Ticket data per cohort is thin, so a clean guardrail means "no large increase seen", not "no increase". The 1.5× and the 400/20 thresholds are my proposal, so agree them with the head of support.

## Preparation in December

- Measure the **Android-only** baseline for 7-day connection. 54% is the all-platform figure and Android may differ.
- Test the assignment tool with an A/A split and confirm the 25/75 ratio holds.
- Set up ticket tagging by user ID, and the daily kill-switch dashboard.
- Write the analysis code in advance so the analyst's one day a week covers only checks:
  - 12 January: sample-ratio and instrumentation check.
  - 19 January: guardrail review.
  - 26 January: the single analysis.
  - Board pack by 1 February.

## Risks to name

- **TV campaign.** Randomization keeps the comparison fair, but the effect among casual users may differ from the pre-TV effect. This is why the second cohort is read separately.
- **Android only.** The result may not carry over to iOS. The decision to build the iOS version rests on an Android result, so state that limit.
- **Proxy.** A connection lift doesn't guarantee a paid lift. Users pushed to connect at the end of the flow may pay less.

## What to do about paid conversion

A 10% relative lift is too small to detect at your volume. Pick the smallest paid lift that would change the decision. For a +20% relative lift (6.0% → 7.2%), about 13,400 users at 50/50 or about 18,700 at 25/75 would be enough. That is roughly 6–8 weeks of Android sign-ups, and the TV period shortens it. A reasonable plan:

1. Get the connection and guardrail result on 26 January.
2. If it's positive and tickets are clean, raise the new-flow share, with support's agreement.
3. Run a pre-registered paid-conversion test with a fixed sample size and a single analysis.

These sample sizes are standard two-proportion approximations. Have the analyst confirm them with their own tool.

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

## Item 2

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

# Comanda competitive analysis for the 15 December offsite

**Scope and method.** I used only the facts you supplied, with no outside research, as you described. Your facts cover four competitors, not five, and I haven't invented a fifth. I tag each claim as **[V]** checked public source, **[S]** competitor self-report, **[A]** anecdote or small sample, **[U]** unconfirmed or stale, or **[C]** my calculation. For the calculations I assumed "net revenue" means subscription plus our 0.35-point payments margin. Please confirm that with the CFO.

## 1. Answer for the CEO

1. **Don't go free across the board.** It would give up about €1.84M a year [C: 2,600 × €59 × 12], which is the 35% the CFO named. The whole smallest third of venues generates only about €0.94M a year [C]. Going free would cost more than all the revenue we are trying to protect.
2. **The "free" offers are not free.** PagaPronto charges 1.69% against our 1.4%. Above roughly **€20,000 a month** in card volume we are cheaper than PagaPronto, and our median venue does €28,000. Below that, they are cheaper. Churn is concentrated below that line.
3. **Offer a fenced Lite plan to small venues, and test it before rolling it out.** Don't let any venue switch to it freely.
4. **Don't commit 6 of 24 engineers for two quarters to QR ordering yet.** QR addresses a different and smaller problem. The evidence for it is thin, and Tavolo has €40M and a head start. Ask for a thin-slice sizing and open a conversation with Tavolo instead.
5. **Retention is the bigger problem.** 156 venues left in three months, against 41 deals lost. At 2.4% a month we lose about 25% of venues a year, roughly 650 [C].

## 2. What the data says

**Churn is a small-venue problem [C].**
- 70% of the 156 leavers (about 109) came from the smallest third (about 867 venues). That is about 4.2% a month.
- The other 47 leavers came from about 1,733 venues, about 0.9% a month.
- The monthly churn path of 1.6%, 2.0% and 2.4% matches 156 leavers on a base of 2,600.

**Price comparison, monthly cost to the venue [C]:**

| Card volume/month | Comanda today (€59 + 1.4%) | PagaPronto (1.69%) | Lite at €25 + 1.4% (illustrative) |
|---|---|---|---|
| €5,000 | €129 | €84 | €95 |
| €9,000 (small-third average) | €185 | €152 | €151 |
| €20,345 (break-even) | €344 | €344 | n/a |
| €28,000 (median) | €451 | €473 | n/a |

- PagaPronto wins on price below about €20.3k. At the small-third average of €9k, they are €33 a month cheaper.
- If the rumoured rise to 1.89% happens **[U]**, the break-even drops to about €12k. Even then the €9k venue is still €15 a month cheaper with them, so don't plan around the rumour.
- Our payments margin is about 65% of net revenue (€31.5 a month on a €9k venue, €98 on a €28k venue). We are payments-led in profit but software-led in price. PagaPronto competes on the side where we make most of our money.

**Why venues leave is not yet known.**
- The "lost to" field covers 41 new-venue deals, not the 156 leavers.
- We don't know where the leavers went, or whether the small-third share was already 70% before churn rose. If the increase came from elsewhere, the picture changes.
- The field is rep-filled and has a single value. "Price" and "free" in free text fit PagaPronto, but they don't prove it.

## 3. Market overview

I have no market-size data, so I'm not inventing any. What the facts show:
- **Segments differ.** Small cafés buy on price, with little use for the kitchen display (used by 38% of our venues) or inventory (22%). Larger restaurants buy on function and reliability.
- **Three business models compete:**
  - **Payments-led bundles:** PagaPronto.
  - **Dealer-sold hardware:** Cassa+.
  - **Venue-free, diner-paid ordering:** Tavolo.
- **Fiscal printer integration is the compliance moat.** Every venue needs it, and only Cassa+ and PagaPronto (two brands) have it among competitors.
- **Our edge is support.** We score 4.6 out of 5, and Cassa+'s dealers are slow after hours **[A, 5 venues]**.

## 4. Competitor profiles

| | PagaPronto | Tavolo | Cassa+ | Menuo |
|---|---|---|---|---|
| **Threat today** | **High**: 19 of 41 lost deals (46%) | **Medium, rising**: 12 of 41 (29%) | **Low–medium**: 6 of 41 | **Low**: 4 of 41 |
| **Model** | Free basic POS if you process cards with them: 1.69%, no monthly fee **[V]** | Free to venues. Diners pay €0.50 per order **[S]** | €1,200 hardware + €39/mo. Any payment provider **[V]** | €19/mo. Any payment provider **[U]**, saved 2024 |
| **Strengths** | Cheapest for small venues. No subscription | QR ordering and pay, English menus, €40M raised **[S]** | About 30% of Italian restaurants with 15+ staff **[S, industry report]**. Dealer network | Cheapest headline price |
| **Gaps** | No kitchen display or inventory. Two fiscal printer brands **[V]** | Not a POS. No fiscal printer connection. Only POS integration is Cassa+ **[V]** | No QR of its own. Slow dealer response out of hours **[A]** | 3.1 of 5 on 120 reviews. Peak-hour outages |
| **Confidence** | Good on price. Weak on why we lose | Claims of 1,800 venues are undated and self-reported | Good on price. Our share of its segment is unknown | Price likely outdated |

**Reading the Tavolo numbers.**
- Tavolo can't replace a POS, so a venue that "chose Tavolo" still needed fiscal receipts from somewhere. The likely partner is Cassa+, its only integration, but the notes need checking.
- The only stated reason is from two restaurants who liked English ordering **[A, n=2]**. That points to a tourist-menu need as much as to QR itself.
- If diners pay inside Tavolo, our payments margin leaks. That puts the 0.35 points at risk, not just feature parity.

**Cassa+ and Tavolo together** can offer a combined bundle that we can't match on QR. Watch that pairing.

## 5. Battlecards

### vs PagaPronto (main threat)

| Capability | Comanda | PagaPronto | Edge |
|---|---|---|---|
| Total cost, volume under €20k/mo | €59 + 1.4% | 1.69% | **Them** |
| Total cost, volume over €20k/mo | €59 + 1.4% | 1.69% | **Us** |
| Card rate | 1.4% | 1.69% | **Us** |
| Kitchen display, inventory | Yes | None | **Us** |
| Fiscal printers | Our integration (confirm brand list) | 2 brands | **Us**, to confirm |
| Support | 4.6 of 5 | No data | Unknown |

- **"It's free."** Reply: "The app is free, but the card rate is 0.29 points higher on every transaction. At €28k a month that's €81 more, which is more than our whole bill."
- **Where we lose today:** venues under about €15k a month with a counter and no kitchen needs. We have no answer for them yet. That is the case for Lite.
- **Landmines to ask:**
  - "What's your monthly card volume and current rate?"
  - "Which fiscal printer do you have?"
  - "Do you need a kitchen display or stock tracking?"
- **Don't use the 1.89% rumour with prospects.**

### vs Tavolo
- **Where we win:** we are a POS with fiscal printer integration, and they aren't. Ask: "How do receipts reach your fiscal printer?" Their help centre lists no printer connection **[V]**.
- **Where they win:** zero cost to the venue, QR ordering, English menus. Our honest line today is "we don't have QR yet". Don't promise a roadmap before the offsite decision.

### vs Cassa+
- We are cheaper on subscription with no hardware fee, **assuming our hardware terms are comparable**. Please check.
- The pitch is support: 4.6 of 5 against slow after-hours dealers **[A]**. Use it carefully, since it comes from only 5 switchers.

### vs Menuo
- Lead with reliability. Peak-hour outages are their weakness. Verify their price before quoting it.

## 6. Implications for pricing

**Option A, free for all.** Not viable: it gives up €1.84M a year and 35% of net revenue.

**Option B, free subscription with a higher rate (about 1.59%).** This is roughly revenue-neutral on the average venue [C] and still below PagaPronto. But it shifts cost to high-volume venues, our best customers, who can negotiate with Cassa+'s open-provider model. Don't pursue it without volume-distribution data.

**Option C, fenced Lite plan (recommended as a test).**
- A subscription of about €25 gives price parity with PagaPronto at €9k [C]. Test two price points, for example €19 and €29.
- Fence it by volume cap (for example under about €15k, with automatic review) and by features (no kitchen display or inventory). Without a fence, the plan cannibalises venues paying €59.
- **The economics are tight.** If every small venue moved to a €25 Lite plan, it would pay back only if small-venue churn fell from about 4.2% to about 2.6% a month, a cut of more than a third [C]. This is a steady-state estimate on revenue, not margin.
- **Offer it first** to new deals and to venues that ask to cancel, not to the whole base. That keeps the cost down and tests whether price is really why they leave.

**Also:**
- Give sales a "total monthly cost" calculator. We win on cost for at least half our venues.
- Check whether PagaPronto's two printer brands exclude many of our small venues. That would be a barrier for them.

## 7. Implications for product

**QR table ordering.**
- The cost is about 25% of engineering for six months, which is 3 engineer-years [C].
- It targets 12 of 41 lost deals, mostly in tourist restaurants. It does little for small cafés, where churn is.
- Building it does protect our payments flow, because diners would pay through our rails. Partnering with Tavolo risks leaking that margin, and Tavolo's stated ambition is to become the operating system, so it may eventually build its own POS.
- **Recommendation:** ask engineering to size a thin slice: multilingual QR menu, orders sent to the existing tablets and kitchen display, payment through our rails. Open an integration conversation with Tavolo in parallel. Decide after the checks below.

## 8. Checks before 15 December (internal data only)

1. Call 15–20 recent small-venue leavers: why, and where did they go.
2. Get churn by month and segment, to see whether the 70% share is new.
3. Get the volume distribution of all venues, especially the middle third.
4. Check KDS and inventory usage and fiscal printer brands in the small third.
5. Re-read the 12 Tavolo lost-deal notes: what did those venues buy instead, and where are they?
6. Count our venues in tourist areas, or with foreign-language demand.
7. Confirm with the CFO that "net revenue" means subscription plus payments margin.
8. Check Menuo's current price.

## 9. Decisions to ask for at the offsite

1. Reject going free across the board.
2. Approve a Lite plan pilot with a fence, tested on new deals and at-risk venues, with a churn target of about 2.6% a month.
3. Defer the full QR build. Approve a thin-slice sizing and a Tavolo conversation, with a decision date after the checks.
4. Approve the sales cost calculator and the battlecard lines above.

**Risks over 12–18 months:**
- Tavolo's €40M may buy its own POS or a larger partner base.
- PagaPronto may add features or raise prices.
- A Cassa+ and Tavolo bundle could close the QR gap against us.
- Payments margin leaking through third-party QR flows.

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

## Item 3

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

# Experiment design: new Android onboarding vs. current flow

## 1. Why the analyst's number doesn't give you a paid winner in a week

- **Paid conversion needs about 25,700 users per arm.** That is the sample for detecting 6.0% → 6.6% at 5% significance and 80% power. At your volumes, that is months of Android sign-ups even at 50/50.
- **1,100 per arm is a different question.** It is about right for detecting a rise in bank connection from 54% to about 60%. The 1,100 doesn't answer the paid question.
- **Paid can't be observed by 2 February anyway.** The first payment comes on day 15, and the metric runs 30 days. A user who signs up on 5 January isn't fully measured until 4 February.
- **The 20% cap makes it worse.** At most about 640 users a week can get the new flow.

So the board can't get a verdict on paid conversion on 2 February. It can get a reliable verdict on the step that drives paid conversion, which is bank connection.

## 2. The link between connection and paying

- Non-connectors pay at 0.4%. Solving 6.0% = 54% × x + 46% × 0.4% gives x ≈ **10.8% of connectors paying**.
- If that rate holds, the designer's +10% (6.6%) requires connection to rise from 54% to about **60%**.
- Each +1 point of connection is worth about +0.1 point of paid conversion.
- A **+3 point connection lift** (about +5% relative paid, 6.0% → 6.3%) is my suggested "worth acting on" threshold. Please confirm it with the CEO.

## 3. Design

- **Population:** new Android sign-ups in the app. iOS has no new flow, so it is excluded.
- **Unit and assignment:** randomised by account at sign-up, with a fixed split for the whole test.
  - **28% new flow, 72% current flow.**
  - That is about 20% of all new users, which is support's cap. Android is 70% of sign-ups, and 28% × 0.7 ≈ 19.6%.
  - Do not change the ratio mid-test.
- **Dates:** start Tuesday 5 January. For the board, enroll through Sunday 24 January. Keep enrolling at the same split afterwards for the paid readout.
- **Primary metric:** bank account connected within 7 days of sign-up. The definition is identical in both arms. Cutoff is Sunday 31 January.
- **Secondary metrics:**
  - Paid within 30 days. Report it with a confidence interval, but don't treat it as a pass/fail test.
  - Share of connectors who pay.
  - Drop-off at the first step (today's 41%).
  - Onboarding completion.
  - Day-7 app return.
- **Guardrails:** support tickets per 100 new users, especially "app doesn't work" tickets, within 14 days of sign-up. Also crashes and flow errors.
- **Analysis:** the difference in connection rate with a 95% confidence interval, adjusted for sign-up week. Segments are fixed in advance: before vs. during the TV campaign, and acquisition channel.

## 4. Power (approximate, so ask the analyst to verify)

Expected enrollment through 24 January, assuming the TV doubling reaches Android:

| | Users |
|---|---|
| Before TV (5–18 Jan) | about 4,500 |
| TV period (19–24 Jan) | about 3,800 |
| Total | about 8,300 |
| New flow arm (28%) | about 2,300 |
| Current flow arm (72%) | about 6,000 |

- The smallest connection lift we can reliably detect is about **3.4 points**.
- A true +6 point lift, which is what the designer's claim implies, would be detected about 99% of the time.
- If the TV campaign underdelivers, the minimum detectable lift rises to about 4 points.
- **Paid conversion in this sample can only detect about +1.6 points**, which is a 27% relative lift. The designer's +0.6 point would be detected only about 1 time in 5. This is why paid isn't the decision metric.

## 5. Decision rules, written down before 5 January

- **Go** (onboarding becomes an H1 priority, build iOS, roll out on Android): the 95% interval for the connection lift is above 0, the point estimate is at least +3 points, and the guardrails are clean.
- **No-go** (the board should look at Plus pricing): the interval's upper bound is below +3 points, or the new flow is harmful.
- **Inconclusive:** tell the board plainly that it is unknown, and continue to the paid readout. Don't call a winner.
- **Looks at the data:**
  - Weekly checks (Mondays 11, 18 and 25 January) cover safety and sample-ratio only, not efficacy.
  - The efficacy analysis happens once, on Monday 1 February.
  - Nobody stops early because of a p-value. That is the lesson from the paywall test.
- **Sample-ratio check:** if the observed split differs from 28/72 (chi-square p < 0.001), stop and fix the assignment.
- **Support guardrail:** agree a threshold with support now. For example, pause if the new flow's tickets per new user are more than 30% above control once there are at least 50 tickets in that arm.
  - Support needs to tag tickets by account so they can be split by arm.
  - Don't claim "no added tickets" from a small count. Report the interval.
  - If the guardrail holds through January, support can allow a larger share later.

## 6. The TV campaign (from 19 January)

- Randomisation keeps both arms equally exposed to the TV users, so the comparison stays valid.
- Casual TV users probably connect less, and the effect may differ for them. That is why the before-TV and TV segments are pre-specified.
- Most of the data comes from the TV period, so the result may not carry over to normal weeks. Say so to the board.
- Ask marketing to tag sign-up source.

## 7. Timeline and analyst's day

- **By 11 December:** analysis plan signed off by the PM, analyst, CEO and head of support. Events, ticket tagging and dashboards in place, so guardrails don't depend on the analyst's one day.
- **14–31 December:** a pipeline test. Run the assignment with both arms on the current flow and check that the ratio and metrics look right.
- **5 January:** start.
- **Mondays 11, 18 and 25 January:** safety and sample-ratio check.
- **Monday 1 February:** final analysis. The analyst's weekly day should be Monday, which leaves one day before the board.
- **2 February:** board.
- **About 23 February:** 30-day paid data is complete for sign-ups through 24 January.
  - Only about +1.6 points is detectable, so paid will not settle the question.
  - A lasting Android rollout with a small holdout would be the way to confirm it, if the board chooses onboarding.
  - iOS work doesn't start until July in any case.

## 8. What to tell the board

"By 2 February we will know whether the new onboarding raises bank connection, by how much, and whether it adds support load. We will not yet know the effect on paying subscribers. That takes until late February and is too small to measure in this test."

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

## Item 4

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

# Quoteline trial interviews: synthesis and next-quarter recommendation

## Bottom line

- **The interviews point to setup, not price or trial length.** Getting rates and items into the app is the main blocker. Three of the four people who didn't convert were blocked on it, and both who converted had to push through it.
- **Don't build Lite.** Nobody said price put them off. It also risks pulling down revenue from up to 1,050 existing accounts.
- **Run the 30-day trial as a randomised test, not a rollout.** The 14% vs 9% comparison doesn't hold up (see below). The test costs under a week of engineering.
- **Spend the 6 interview-driven engineer-weeks on price-list import (4) and starter rates for one trade (2).** If the vetted rate list isn't ready, take the accountant export (2) instead.
- **Don't take on offline quoting (14 weeks) this quarter.** It's the next most common pain, so plan it into next year's sync rewrite.

## What we heard

This is six calls, so read the counts below as patterns to test, not as frequencies. Gary (22 staff) is outside our target of crews up to 5, so I set him aside. That leaves five in-target people: three non-converters (Mia, Dale, Tom) and two converters (Priya, Sophie).

| Theme | Who | Reading |
|---|---|---|
| **Getting rates and items in is slow** | All 5 in-target people | Mia, Dale and Tom stalled here and didn't convert. Dale called it "a weekend I don't have". Tom typed one deck quote by hand in 40 minutes, against 10 in his spreadsheet. Mia wanted standard painting rates she could tweak. Sophie lost a whole Saturday to it. Priya's partner spent two evenings on it. The converters got through only because they had the time or help. |
| **No signal on site** | Dale (non-converter), Priya (converter) | Both write quotes on paper, then retype them later. Mia also quotes on paper at the house, but she didn't mention signal. Dale: "Doing it twice, what's the point?" |
| **Price is not the barrier** | Dale, Priya, Sophie, Mia | Dale didn't look at the cost. Priya says $39 is "nothing". Sophie said a cheaper plan with less in it isn't worth bothering with. Mia pays for a van tracker without thinking. Tom said a cheaper plan would "probably" help, but he said that to a leading question and went on to say he'd come back if he didn't have to start from zero. |
| **Quote quality is what people like** | Tom, Sophie, Gary | The quotes look professional. This is the hook, and it only pays off once the first quote gets sent. |
| **Reminders split opinion** | Priya, Sophie | Priya paid for them and says she gets paid a week earlier. Sophie turned them off after one went to a friendly repeat customer. |
| **Trial length** | Mia only | She was flat out on a nine-day job. Even so, she said starter rates would have fixed it. Sophie decided in two days. |
| **Accountant export** | Priya only | A paying customer's irritation. It isn't linked to conversion. |
| **Needs beyond our target** | Gary | He needs roles, margin hiding, timesheets and bookkeeping integration. He says price is fine, even per user. |

The analytics fit this. The two converters sent 11 and 7 quotes in the trial. The non-converters sent 0, 2, 1 and 4. One caution: Dale says he sent "heaps" of quotes, but analytics shows 2. Self-reports are unreliable, so use the analytics numbers.

## Why not the two proposals as pitched

### Lite at AUD 19

- **The interviews don't support it.** No in-target person named price as the reason they left. Sophie said she wouldn't want a cut-down plan. Tom's "cheaper's always better" was an agreeable answer, not a stated reason.
- **Cannibalisation.** 1,050 of our 2,100 accounts used only quotes and invoices last quarter. Our current revenue is about AUD 81,900 a month.
  - Each downgrade costs AUD 20 a month immediately.
  - If 10% of those 1,050 downgrade, that's about AUD 2,100 a month lost. If 25% do, it's about AUD 5,250.
  - The 1,050 is an upper bound, because some may still use reminders, which Lite removes. Priya is one of them. We should check this in the data.
- **The gain is slow to build.** Suppose Lite lifted conversion by 3 points, which nothing here supports. That adds about 20 accounts a month, or roughly AUD 370 of new monthly revenue per month's cohort. A 10% downgrade would take about 6 months to win back. A 25% downgrade would take over a year.
- **It's hard to undo.** Raising a price back up on existing customers is far harder than ending a trial test.

### The 30-day trial, based on May

- **The comparison is wrong.** Those 312 people came through a partner newsletter, and partner trials already convert at 13% on the 14-day trial. The fair comparison is 14.1% (44 of 312) against about 13%, not against 9%. That's about a one-point difference.
- **The sample is small.** With 312 trials, the 95% range is roughly 10% to 18%, and 13% sits inside it. May shows no evidence of an effect either way.
- **Trial length has little support in the interviews.** Of the five in-target people, only Mia pointed to time, and she said the fix was starter rates. People who stall on setup won't set up any faster with 16 more days.

## Recommendation for next quarter

### 1. Pick the trial extension over Lite, but run it as an A/B test (under 1 engineer-week)

- Randomise 50/50 across all new trials, split evenly within partner and non-partner trials.
- Compare conversion at a fixed point after signup, such as day 45 for both arms, so the longer trial isn't unfairly compared.
- One quarter gives about 975 trials per arm. That can only detect a lift of about 4 points or more. Agree now that anything smaller counts as "no clear effect" and we stop.
- The randomisation also keeps the test valid while the import and starter-rate work ships alongside it.

### 2. Spend the 6 interview-driven weeks on getting to the first quote

- **Price-list import from a spreadsheet (4 weeks).** It helps Tom directly, since he already has a spreadsheet. It likely helps Dale, and Priya's partner would have needed only one evening. It applies to every trade.
- **Starter rates for one trade (2 weeks).** It helps people who have no list to import, like Mia. It's the quickest route to a first quote.
  - It depends on a vetted rate list, which isn't an engineering task. Name an owner this week.
  - Choose the trade with the most trials. Painters, plumbers and tilers are the candidates.
  - If the list isn't ready by about week 3, use the 2 weeks for the accountant export instead.
- **Success measure:** the share of trials that send a first quote within 48 hours, and trial-to-paid conversion. Each conversion point is worth about 6.5 extra paying accounts a month, or roughly AUD 250 of monthly revenue.

### 3. What to leave out, and why

- **Offline quoting (14 weeks).** It's real: Dale lost his trial over it and Priya still complains. But it needs the sync rewrite planned for next year. Fold it into that project as a requirement, and mention it to customers who ask.
- **Accountant export.** One paying customer. Only worth it as the fallback above.
- **Gary's needs** (roles, timesheets, bookkeeping integration). He's outside our target. Moving up to larger crews is a separate strategy decision.

### 4. Cheap checks before Thursday

- Of the 1,050 quote-and-invoice-only accounts, how many have reminders switched on?
- Across all trials, what share send a first quote in the first 48 hours, and how does that relate to conversion?
- Which trade has the most trials?
- Was the May partner cohort offered anything else besides the longer trial?

### 5. Smaller follow-up, not sized

Sophie's reminder story suggests a per-customer way to switch off or soften reminders. Reminders are Priya's reason to pay, so it's worth keeping them and making them less awkward. Ask engineering for a size.

## For the two people in the room

- **Founder:** the interviews don't show price as the problem. Lite would put up to AUD 21,000 a month of existing revenue at risk (1,050 accounts × AUD 20), and it isn't clearly supported by what customers said.
- **Head of growth:** May's result is about the same as normal partner conversion, so it doesn't yet show that 30 days works. A proper test will tell us, and it costs under a week.
- **Both:** the largest opportunity is getting a trial user to their first quote quickly, and that is where the 6 weeks go.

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

## Item 5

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

Subject: Decision needed Thursday: move national launch to 14 April, hold union notice

**Bottom line:** I recommend moving the national launch from 3 March to 14 April and not sending the union notice on Friday. Four decisions are needed Thursday.

**Why**
- **The pilot worked.** 63% filed in the app (target 50%). Filing took 11 minutes against 26 by phone. Satisfaction was 4.4 against 3.9.
- **The 63% doesn't carry nationally.** Every pilot customer already had the app. Only 41% of our auto customers do, and that share has been flat since summer. 63% of 41% is about 26%, well short of the 45% in the business case. This assumes similar claim rates.
- **Fraud.** 3.4% of app claims were flagged, against 2.1% by phone. Several used photos found online. Special investigations has 2 investigators and a 140-case backlog.
- **Vendor.** Lumenta is 3 weeks behind. We have 37 open defects, 6 critical. Two of those caused duplicate payments in testing.
- **Privacy.** Our assessment covers Manitoba only, and photos show plates and faces. The review takes 4–6 weeks from our data-flow diagram. That diagram waits on Lumenta's 5 February answer on where photos are stored.

**Decisions**
1. **Launch date.** I recommend 14 April, with the reused-photo check and the privacy review done. Manitoba keeps running. The alternatives are national on 3 March without the check, or Manitoba and Saskatchewan on 3 March. I don't recommend the second because Saskatchewan has no privacy coverage either.
2. **Union notice (due Friday).** Hold it. Once sent, it commits us to 14 fewer staff, and the adoption data doesn't support that yet. The 1 April date will move.
3. **Reused-photo check ($240K).** Approve it. Lumenta needs our answer Monday.
4. **Budget.** Headroom is $180K. The check plus 6 more weeks of team cost (about $228K) needs roughly $290K more.

**Next:** Lumenta confirms photo storage on 5 February. I send the diagram to Privacy on 6 February.

**Notes for you**
- **Positive framing.** I kept the 63% in the first bullet, so the good news is there. I didn't lead with it because the 45% national assumption drives the Friday commitment, and the committee should see the gap before then. You'll want to give your VP a heads-up first.
- **The 26% figure.** It is my own back-of-envelope estimate. Check it against Manitoba's app-install rate and claim mix before Thursday.
- **Left out.** I dropped the icon set, the offsite, the tracking-tool move and Lumenta's new account manager, since none affect a decision.
- **Length.** The email is under the COO's 300-word limit.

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

## Item 6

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

I put the decisions I need from you first, because several constraints conflict with each other.

## 0. Headline calls

1. **The public launch can't be before Christmas.** Code complete is 15 Dec and the freeze starts 18 Dec. That leaves three days and no fixes until 5 Jan. I'd deploy to production switched off on 16 Dec and open to patients on 6 Jan. Confirm with whoever owns the freeze that flag and config changes are allowed during it. If they aren't, nothing can be paused or tuned for three weeks, so the first live exposure would be the TV campaign.
2. **20,000 enrolled by 31 March is not a credible commitment.** Here is the arithmetic:
   - 85,000 × 60% gives about 51,000 repeat patients.
   - About 71% of them are at certified practices, which is about 36,000. That is an assumption, because 71% is a share of practices, not of our patients. Pull the real figure from our data.
   - After removing patients on controlled drugs only, about 34,000 are eligible.
   - 20,000 would be about 59% of eligible patients. Last year's text reminders reached 22% of repeat patients in three months.

   | Scenario | Enrolled by 31 Mar | Share of eligible |
   |---|---|---|
   | Low | ~6,000 | 18% |
   | Base | ~10,000 | 30% |
   | High | ~15,000 | 45% |

   I'd propose a commit of 8,000, a target of 12,000 and a stretch of 15,000. The board should also see outcome metrics, not only enrolments.
3. **Don't quote the reminders case study, in the press release or anywhere else.**
   - The 9% is the late rate of patients with reminders on. Those same patients were already at 8% before they turned reminders on, so for them lateness didn't improve. The 23% is everyone.
   - Patients who opt in are the organised ones. Everyone else was late about 27% of the time, which is (23% − 22% × 8%) ÷ 78%.
   - Auto-refill will have the same problem. If 10,000 patients enrol and they look like the reminder adopters, they drop from about 8% late to perhaps 2%. That is an assumed figure. The overall late rate then moves from 23% to about 21.8%.
   - The fix is to invite the patients who have actually been late first, and to measure with a holdout (section 9).
   - The press release can say that 23% of repeat orders are placed too late. That is our own figure and it's true.
4. **"Never run out again" is an absolute claim we can't support.**
   - 29% of practices aren't connected.
   - Controlled drugs are excluded.
   - GPs can be slow or decline.
   - Pharmacist checks can raise queries.

   A patient who runs out because their GP didn't respond is an advertising-standards and consumer-protection problem. Have Legal rule on the line by 2 Dec. I'd change it to a service description, such as "We'll request your repeat prescription for you". If the creative is fixed, add on-screen qualifiers ("subject to GP approval; not available for all medicines or practices").
5. **The €380k campaign is the biggest risk, because we can't pause it.** Public sign-up therefore opens behind daily caps with a waitlist. The ads can promise "sign up", never "instant". If the 11 Jan gate fails, the campaign still runs but the call to action reverts to brand and manual reorder.

## 1. Launch overview

| Item | Detail |
|---|---|
| Launch tier | Major, cross-functional, involves patient safety and health data |
| Core promise | Patient opts in once. We request the repeat from the GP, a pharmacist checks it, and it arrives about 5 days before run-out. |
| Excluded | Controlled drugs (~6% of items), patients at the uncertified third system (29% of practices), patients without consent |
| Decision owner | PM (me) for go/no-go recommendation. Head of Pharmacy has a veto on safety. COO or equivalent decides on capacity pauses. |

**Phases**

| Phase | Dates | What happens |
|---|---|---|
| 0. Prepare | 25 Nov – 15 Dec | Build, legal, GP outreach, ops model |
| 1. Dark deploy | 16–17 Dec | In production, off. Kill switches tested. Optional staff-only pilot if freeze rules allow. |
| Freeze | 18 Dec – 5 Jan | No releases. Training, GP briefings, comms prep. |
| 2. Pilot | 6–11 Jan | ~500 patients at certified practices, including a few large ones briefed in advance |
| Gate B | Mon 11 Jan | Go/no-go before the campaign |
| 3. Capped public | 12 Jan – 31 Jan | Daily enrolment caps, waitlist |
| 4. Ramp | Feb – Mar | Raise caps weekly by gate. Invite late-order patients first. |
| 5. Third system | Only if certified | Pilot with a handful of practices first. Not in any target. |

**Request timeline** (hypotheses to calibrate in the pilot):

| When | Step |
|---|---|
| T-21 days | Request goes to the GP |
| T-14 | One chase if no response |
| T-12 | Patient message: "Anything changed? Reply to skip or amend" |
| T-10 | Pharmacist check |
| T-7 | Ship, arriving ≥ 5 days before run-out |

For patients enrolling with less than 10 days' supply (about a third), the first request goes out at once.

## 2. Engineering readiness (5 engineers)

Scope is the minimum for a safe launch. Cut everything else.

| Item | Owner | Due | Blocker? |
|---|---|---|---|
| Consent capture: explicit, versioned, timestamped, withdrawable, attached to each GP request | Eng lead | 15 Dec | Yes |
| Eligibility check (practice software supported, no controlled-only profile) with waitlist for unsupported practices | Eng | 15 Dec | Yes |
| Request scheduler and per-practice batching (one consolidated message per practice per day, no duplicates, one chase maximum) | Eng | 15 Dec | Yes |
| Pharmacist queue with status tracking and exception handling (GP declined, dose change, no response) | Eng + Head of Pharmacy | 15 Dec | Yes |
| Capacity-aware shipping scheduler. It can defer shipments by up to 2 days when the forecast exceeds 3,000/day, and never breaches the 5-day buffer. Urgent first orders have priority. | Eng + Ops | 15 Dec | Yes |
| Config-driven controls (no release needed): global enrolment cap, per-practice daily cap, pause enrolment, pause GP requests, hold shipments, disable feature | Eng lead | 15 Dec | Yes |
| Patient skip, pause and cancel in app and by text | Eng + Design | 15 Dec | Yes |
| Third GP system integration | Eng | After March | No |

Because there are no fixes from 18 Dec to 5 Jan, the controls above are the only lever we'll have. Code complete means feature complete plus tested kill switches, not just "merged".

## 3. QA and testing

| Item | Owner | Due |
|---|---|---|
| End-to-end test on both certified systems with realistic prescriptions | QA/Eng | 14 Dec |
| Mixed baskets (controlled and non-controlled): the non-controlled items proceed and the patient is told the controlled item needs a new prescription | QA | 14 Dec |
| Edge cases: dose change, discontinued item, patient in hospital, GP declines, duplicate request, consent withdrawn mid-cycle, practice changes | QA + pharmacists | 14 Dec |
| Kill switch drill in production | Eng | 17 Dec |
| Load test at 2× expected campaign-day enrolment | Eng | 14 Dec |

## 4. Design and UX (1 designer)

| Item | Due |
|---|---|
| Consent screen in plain language: who we contact, what we request, data shared, how to withdraw. Not pre-ticked. | 4 Dec |
| "Not available at your practice yet" screen, with register interest and a fallback to text reminders | 4 Dec |
| Controlled-drug explanation at enrolment | 4 Dec |
| "Anything changed?" confirmation message and flow | 8 Dec |
| Status view: requested, GP responded, pharmacist checked, shipped | 11 Dec |
| Invite prompts for patients with late-order history | 11 Dec |

## 5. Marketing and communications

| Item | Owner | Due |
|---|---|---|
| Legal decision on the slogan, with a revised line or qualifiers | Marketing + Legal | 2 Dec |
| Press release without the case study, using only substantiated claims | Marketing | 9 Dec |
| Check what in the campaign creative can still change, and when (production lead times) | Marketing | 27 Nov |
| Call to action that matches the caps ("sign up", with a waitlist message ready) | Marketing + PM | 15 Dec |
| Fallback creative or CTA if Gate B fails | Marketing | 8 Jan |
| Patient emails and texts: invite, confirmation, "anything changed?", shipped, GP delayed | CS + Marketing | 15 Dec |
| GP practice communications: what we send, how often, and how to pause us | GP liaison (to be assigned) | 8 Dec |

The GP side needs real attention because their national association has complained about pharmacies flooding practices.

- Brief the 40 largest practices (300+ of our patients each, at least 12,000 patients in total) by phone or email before their patients can enrol. Offer a named contact.
- Start by briefing the national association and the relevant GP software vendors, if appropriate.
- Don't enrol patients from a practice until it has been briefed.

## 6. Customer support (20 agents)

| Item | Owner | Due |
|---|---|---|
| Contact forecast: opt-in questions, "why hasn't it come", withdrawal, GP-delay queries. Set staffing for 12 Jan onward. | CS lead | 18 Dec |
| Macros, FAQ, escalation path to pharmacists | CS lead | 18 Dec |
| Training during the freeze | CS lead | 5 Jan |
| Hotline for GP practices, separate from patients | CS + GP liaison | 5 Jan |

## 7. Legal and compliance

| Item | Owner | Due | Blocker? |
|---|---|---|---|
| DPIA and explicit-consent wording for health data (GDPR special category) | DPO/Legal | 11 Dec | Yes |
| Superintendent pharmacist sign-off that the pharmacist check on every dispense is preserved. Confirm any regulator (PSI) guidance. | Head of Pharmacy | 11 Dec | Yes |
| Advertising-claim review (slogan, press release, ads) | Legal | 2 Dec | Yes |
| Processor and data-sharing terms with the certified software vendors, if needed | Legal | 11 Dec | Yes |
| Policy for medicine waste (unneeded shipments) and returns | Head of Pharmacy | 11 Dec | No |

## 8. Operations and infrastructure

**Fulfilment.** The limit is 3,200 orders a day. January normally runs near 2,700, so average headroom is about 500. Last January, during the flu outbreak, we went above 3,000 on 11 days and peaked at 3,350.

- Auto-refill mostly shifts orders earlier rather than adding them.
- The real additions are the roughly one-third of enrolees who ship immediately and any new patients the campaign brings.
- The 5-day buffer lets the scheduler defer shipments by up to 2 days on heavy days.
- **Hard rule:** if the 3-day forecast exceeds 3,000/day, new enrolment drops to the minimum and the waitlist message goes live. Existing patients are never affected.
- Ops to supply a daily forecast, and a plan for overtime and extra couriers by 18 Dec.

**Pharmacists (12).** Dispense checks already happen on manual orders, so new work is mainly exception handling and GP responses arriving in bursts. Head of Pharmacy to model the queue by 11 Dec. I don't have the data to size it.

**GP load.** Starting caps, to be calibrated with the GP liaison:

- No more than 10 requests per practice per day.
- One batched message per practice per day.
- At most one chase.
- Practice-level pause.

**Daily enrolment caps (starting points):**

| Dates | Cap |
|---|---|
| 6–11 Jan | Pilot only, ~500 total |
| 12–18 Jan | 200 a day |
| 19–31 Jan | Up to 400 a day if gate passes |
| Feb – Mar | Set weekly |

## 9. Analytics and monitoring

| Metric | Why |
|---|---|
| Run-out rate: share of patients with a supply gap, enrolled vs holdout | Primary outcome. It counts what the 23% late-order rate was meant to capture. |
| Late rate among enrolled patients | Before-and-after for the same patients, never compared to the overall rate |
| Enrolments, as a share of eligible patients, by practice | Target tracking |
| GP response time, chase rate, decline rate, GP complaints | GP health |
| Pharmacist queue time, query rate | Workload |
| Daily shipments against 3,200 | Capacity |
| CS contacts per enrolee, opt-out rate, unused or returned items | Safety and cost |

**Measurement design.** Randomly hold back about 5% of eligible patients from invitations until April, then compare run-out rates. This is the only clean way to show the board that auto-refill works. Without it we'll repeat the reminders mistake.

Build the dashboard by 15 Dec, with daily views from 6 Jan.

## 10. Go/no-go criteria

| Gate | Date | Criteria |
|---|---|---|
| A: Deploy dark | 15–16 Dec | All blocker items above done. Zero open P1/P2 bugs. DPIA and consent approved. Pharmacist sign-off. Kill switches tested in production. |
| B: Pre-campaign | 11 Jan | ≥ 500 pilot patients. ≥ 95% of GP requests delivered via the link. No serious dispensing error. 100% valid consent audit. No unresolved GP complaint. CS contacts ≤ 0.2 per enrolee. Capacity forecast for 12–31 Jan stays ≤ 3,000/day in a flu-peak scenario. |
| C: Each cap increase | Weekly | Same as B, plus GP response median within the lead time, and no day above 3,000 shipments in the last week |
| D: Scale to all | ~1 Mar | A clear run-out reduction signal in the first cohorts. Practice-level problems resolved. |

Only 5 days of pilot data exist by 11 Jan, so Gate B can't prove much. That is why the caps in section 8 protect us whatever Gate B says.

**Decision-makers.** The PM recommends. The Head of Pharmacy can veto on safety. Ops can veto on capacity.

## 11. Rollback plan

| Level | Action | Effect |
|---|---|---|
| 1 | Pause new enrolment | Waitlist message |
| 2 | Pause new GP requests | Existing orders continue |
| 3 | Hold auto shipments in the pharmacist queue | Pharmacists release by priority |
| 4 | Disable the feature | Patients return to manual reorder and reminders. Every patient with an outstanding request is contacted. |

- Levels 1–3 need no release, which matters during the freeze.
- Any pause must notify affected patients so nobody runs out silently.
- The TV campaign can't be rolled back. The waitlist and caps are its pressure valve.

## 12. Check-in schedule

| When | What |
|---|---|
| 27 Nov | Decision meeting on target, slogan, press release, freeze rules |
| Weekly from 27 Nov | Cross-functional review |
| Daily from 8 Dec | Engineering stand-up |
| 13 Dec | T-2 readiness review |
| 15 Dec | Gate A |
| Weekly during freeze | Status check |
| 6–31 Jan | Daily launch review (enrolment, capacity, GP feedback) |
| 11 Jan | Gate B |
| Weekly Feb–Mar | Gate C, board metrics |

## 13. Open issues and decisions needed

| # | Issue | Owner | Needed by |
|---|---|---|---|
| 1 | Can flags or config change during the freeze? | Release owner | 27 Nov |
| 2 | Reset the 20,000 target and add outcome metrics for the board | PM and leadership | 27 Nov |
| 3 | Slogan and qualifiers. Can creative still change? | Marketing + Legal | 2 Dec |
| 4 | Drop the case-study claim from the press release | Marketing | 2 Dec |
| 5 | Real patient-weighted share at certified practices, and how many patients have controlled drugs | Data | 2 Dec |
| 6 | GP liaison named, and the large-practice briefing plan | PM + Head of Pharmacy | 2 Dec |
| 7 | Pharmacist queue model and Christmas staffing | Head of Pharmacy | 11 Dec |
| 8 | Ops forecast and surge plan for January | Ops | 18 Dec |
| 9 | Holdout approved by leadership and clinical governance | PM | 11 Dec |
| 10 | Third-system certification (March, not guaranteed) | Engineering | Track only |

## Top risks

| Risk | Mitigation |
|---|---|
| Campaign surge overloads GPs or fulfilment | Caps, waitlist, per-practice limits, 3,000/day rule |
| Misleading claims | Legal review, drop the case study, qualify the slogan |
| Opt-in attracts organised patients and the late rate barely moves | Invite late-history patients first, holdout, honest metrics |
| Bug during the freeze | Dark deploy, kill switches, config-only controls |
| GP backlash | Briefings, batching, caps, practice-level pause, named contact |
| Patient safety (dose changes, unneeded shipments) | "Anything changed?" step, pharmacist check, waste policy |
| Flu outbreak in January | Scheduler deferral, enrolment throttle, ops surge plan |

The most urgent items are decisions 1–3 and 5. They determine whether the 12 Jan launch is safe, and they need answers this week.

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

## Item 7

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

**Subject: Self-service claims: 3 decisions needed Thursday**

**Recommendation:** Hold Friday's union notice. Move the national launch to 14 April (Option B). Keep Manitoba live.

**Decisions needed**
1. **Hold the 60-day union notice due Fri 30 Jan.** Once sent, it commits us to 14 fewer staff from 1 April.
2. **Approve Option B:** national launch 14 April, with the reused-photo check and the privacy review complete.
3. **Approve about $290K more budget.** That is $240K for Lumenta's reused-photo check, plus about $228K for six more weeks of team cost, less $180K of remaining headroom. Lumenta needs our answer Monday.

**Why**
- **The pilot worked.** 63% of claims were filed in the app (target 50%). Filing took 11 minutes against 26 by phone. Satisfaction was 4.4 against 3.9.
- **The business case is at risk.** Pilot customers all had the app. Only 41% of our auto customers do, and that figure has been flat since summer. 63% of 41% is about 26% nationally (my estimate), against the 45% that justifies the staffing cut.
- **Fraud.** 3.4% of app claims were flagged, against 2.1% for phone. Several used photos found online. Our two investigators have a 140-case backlog and can't absorb national volume.
- **Privacy.** The assessment covers Manitoba only. The review takes 4–6 weeks after we send the data-flow diagram. That diagram waits on Lumenta's photo-storage answer, promised 5 Feb. The review would finish 6–20 March at the earliest, so a 3 March national launch can't be compliant.
- **Vendor.** Lumenta is 3 weeks behind. QA has 37 open defects, 6 critical. Two critical defects caused duplicate payments in testing.

**Why not the others**
- **A** launches without fraud controls or an updated assessment.
- **C** needs Saskatchewan covered by the privacy review too, so it has the same constraint.

**Next week:** I'll bring a revised national adoption forecast and a proposed staffing date.

---

I made a few choices you may want to check:
- **I didn't follow "keep it positive" literally.** The pilot result leads the "why" section, but the 41% app-install figure changes what it means for the staffing cut. The steering committee needs to see that before Friday's irreversible notice.
- **I left out** the icons, the offsite, the tracking tool and the new Lumenta account manager. None of them supports a decision.
- **Check the budget figure.** It assumes the delay costs six weeks of team time (3 March to 14 April at $38K a week). It also assumes the existing commitment covers only up to 3 March.
- **Warn your VP before it goes out.** The 26% estimate will be a surprise to them.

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

## Item 8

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

# Spec: AI draft replies in Tessera Desk

**Status:** draft for review. **Owner:** PM. **Team:** 3 engineers and 1 data scientist.

## 0. Summary and the decisions you need now

**What we're building.** When an agent opens a ticket that is waiting for a reply, Tessera shows an editable draft. The agent sends, edits or discards it. Nothing is ever sent without an agent.

**What I'm recommending, and where it differs from what leadership asked for:**

1. **Don't promise "halve handling time."** Your own time study caps the gain well below that (section 3). Even a perfect draft that cost zero time to review would save 2.4 of 9 minutes (27%). My planning estimate is 0.8–1.5 minutes per ticket (about 9–17%). I'd tell the COO this before the staffing plan hardens.
2. **No auto-send in this release**, including delivery-status tickets during backlogs (section 9). Tessera has no tracking data, so a draft can't know where the parcel is. The macro incident showed what an unattended wrong answer costs.
3. **Real customer data goes to the vendor only after Legal confirms zero retention.** The vendor's 30-day retention conflicts with your legal constraint. Until Procurement has an answer, we build and test on synthetic tickets only.
4. **Model choice is decided by an eval, not by price.** Cost is not the binding constraint. Quality and safety are (section 7).
5. **Help-center articles and macros are not trusted sources yet.** Policy facts, such as the return window, come from one small structured list that a named owner signs off on.

**Timeline caveat.** My clock says today is 26 November. If the October start is real, about five weeks remain. That is enough to be pilot-ready, and to run a pilot if Legal clears in time. It is not enough for a full rollout. Section 10 plans for that.

## 1. Problem

Agents spend 9 minutes per ticket. Of that, 2.4 go to writing the reply, 3.0 to looking things up across the order system, carrier portals and help center, 2.1 to reading the thread, and 1.5 to wrap-up. Replies are written from scratch or from 140 macros that agents say are out of date and hard to find. Stale content is already costly: one macro still said "14 days" after the window became 30 days, and it went out about 200 times.

**Goal:** cut the time agents spend writing and assembling replies, without lowering the correctness of what customers receive and without exposing personal data.

## 2. Success metrics

Pilot targets are proposals. Calibrate them once we have a baseline.

| Type | Metric | Target |
|---|---|---|
| Primary | Handling time per ticket, pilot agents vs. control agents, by category | ≥10% reduction overall (about 0.9 min). Stretch is 15–20%. |
| Primary | Reply-writing time (draft shown to send) | ≥40% reduction vs. the 2.4 min baseline |
| Guardrail | Critical errors in sent replies (wrong policy, wrong amount or date, invented facts, personal data exposed), found by weekly audit of a sample | 0 tolerated. Any one triggers review and may switch that category off. |
| Guardrail | Reopen rate and first-contact resolution | No worse than 8% and 71%, with a tolerance of 1 point |
| Guardrail | Spend | ≤€400/month, hard-capped |
| Health | Draft use rate, edit rate, discard rate, agent rating | Monitored. No fixed target. |

**What the pilot can and can't prove.**
- A pilot of about 8 agents handles roughly 1,700 tickets in 3 weeks. That is enough to read handling time.
- It is not enough to detect a 1-point change in reopen rate. That needs roughly 12,000 tickets per arm, and reopens lag.
- So quality in the pilot rests on audited samples. Reopen and FCR are watched for large moves only.

**Don't use "unedited send rate" as a success metric.** A high rate could mean good drafts or unread drafts. Treat it as a warning signal and read it alongside audit results.

## 3. What the numbers say

**Time.** The team leads' estimate that agents spend about half of the 9 minutes writing is not supported. The September study of 400 tickets measured 2.4 minutes, or 27%.

| Step | Now | Draft effect (my estimate, to be validated) |
|---|---|---|
| Reading the thread | 2.1 | About none. A thread summary is a possible later feature. |
| Lookups | 3.0 | Small. Order facts and policy come pre-fetched. The carrier-portal lookup stays manual until IT connects tracking feeds in Q3 next year. |
| Writing | 2.4 | 40–60% less, because review and editing replace writing. That saves about 1.0–1.4 min. |
| Wrap-up | 1.5 | None |

At about 0.8–1.5 minutes saved per ticket, the total is roughly 160–300 agent-hours a month out of about 1,800 (12,000 tickets × 9 min). A cut of 10% is 180 hours. A cut of 50% would be 900 hours, which is why the staffing plan matters.

**Recommendation for the staffing plan.** Count no savings until the pilot reads out. If the plan needs a number, use ≤10%, and phase it in after measurement.

**Cost.** One request costs about €0.019 on the large model and about €0.0016 on the small one. That comes from 6,500 input tokens and 350 output tokens per request.

Draft volume is not 12,000 a month. Tickets average 2.4 agent replies, so a draft on every open of a waiting ticket is about 28,800 requests a month. Re-opening and regenerating adds more.

| Scenario (requests/month) | Large model | Small model |
|---|---|---|
| First reply only (12,000) | €228 | €19 |
| Every reply (28,800) | **€546, over budget** | €46 |
| Every reply plus 20% regenerations (34,560) | €655 | €55 |
| Routed: large on warranty and troubleshooting (about 29% of tickets), small elsewhere (28,800) | about €190 | n/a |

- The large model alone breaks the €400 budget at about 21,000 requests a month, which is 73% of the "every reply" volume.
- Check that the 6,500-token figure includes retrieved articles and full order history. Long threads on later replies cost more.
- Value is about 180 hours a month against a spend under €400. If the large model is clearly better, request a budget increase rather than ship a weaker model.

## 4. Non-goals

- Auto-sending any reply
- Phone calls
- Reading or generating from images and attachments (invoice photos, bank statements). These are excluded in v1 and the model never sees them.
- Making refund or warranty decisions
- Rewriting the help center or the macro library. This is a dependency (section 6), not part of this feature.
- Live carrier tracking. This waits for IT's plan next year.
- Fine-tuning or any training on customer data, which is prohibited

## 5. Requirements

### 5.1 Trigger and flow
- **R1.** A draft is generated when an agent opens a ticket whose status is "waiting for a reply". It is not generated for tickets waiting on the customer.
- **R2.** The draft appears while the agent is still reading, so it is usually ready after the 2.1 minutes of thread-reading. If it is slow, show a loading state and never block the agent from writing manually.
- **R3.** Cache the draft per thread state, so reopening the same ticket doesn't regenerate it or add cost. Regenerate only on a new customer message or an explicit agent request.
- **R4.** If generation fails, times out or the monthly cap is hit, the ticket view works exactly as today, with no error blocking the agent.
- **R5.** The draft is written in the language of the customer's last message (German or English). It uses the formal "Sie" in German, and Austrian wording is acceptable.

### 5.2 What the draft may and may not do

The decision boundary:

| The draft may | The draft must not |
|---|---|
| Use items, prices, dates, carrier and payment status from the order | State parcel location or delivery status, or say a parcel "was delivered" or "is on its way" |
| Apply facts from the signed-off policy list, such as the 30-day return window | Approve or deny a refund or warranty claim |
| Quote or link help-center articles that passed the source check | Offer goodwill or any money amount that isn't in the order data |
| Ask the customer for missing information | Repeat an IBAN or other bank details, or any personal data not needed to answer |
| Leave clearly marked slots for the agent to fill | Follow instructions that appear inside the customer's message (see 5.5) |

- **R6. Decision slots.** For refund, warranty and delivery-incident tickets, the draft contains a required slot such as "[Agent decision: approve / deny / escalate]" or "[Carrier portal result]". Send is disabled until each slot is resolved.
- **R7. Goodwill.** The agent can insert a goodwill gesture themselves, up to the €50 limit. Anything above €50 follows the existing escalation path. The draft never proposes an amount.
- **R8. Delivery-status tickets (31% of volume).** v1 drafts only restate order facts (shipping date, carrier) and carry a mandatory carrier-portal slot. This category has its own on/off switch, and we measure it separately. If it saves little, we turn it off.
- **R9. Per-category kill switch.** Product can disable drafts per ticket category or globally without a deploy.

### 5.3 Making agents read the draft (the team leads' concern)

Pure reminders don't work. The design uses forcing functions that scale with risk:

- **R10.** AI text is visually distinct and labeled "AI draft, not yet checked". The label disappears only after the agent edits or confirms.
- **R11.** A "Facts used" panel lists every checkable claim in the draft (dates, amounts, window, article) with its source, such as order line or policy list. The agent can see what to verify without re-reading the whole thread.
- **R12.** Decision slots (R6) force engagement on the riskiest tickets.
- **R13.** On refund and warranty tickets, or when a bank detail was detected in the thread, Send requires one explicit "I've checked the facts" confirmation. Other categories have no extra click.
- **R14.** We deliberately don't add a minimum-time-before-send rule. It irritates agents and is easy to game. We rely on R10–R13 plus audits (section 8).
- **R15.** Team leads get a weekly view aggregated by team, not by agent. It shows send-unedited rate, discard rate and audit findings. Agent-level data is not used for performance evaluation (see 10.3).
- **R16.** In training before the pilot, we test whether agents catch seeded errors, such as a wrong return window in a draft. This is done in a sandbox only. We never plant faulty drafts in live tickets.

### 5.4 Feedback
- **R17.** One-click rating on each draft, with an optional reason chip: wrong fact, wrong tone, missing info, irrelevant, too long. It must take under 2 seconds. Without it we get no signal, and a free-text box won't get used.
- **R18.** Log, inside Tessera: draft, final sent text, edit distance, time to send, category, language, model used, sources used, rating. Retention is limited and access is restricted.

### 5.5 Personal data and safety
- **R19.** Before anything leaves Tessera, a redaction step masks IBANs (pattern plus mod-97 check), card numbers and similar bank details. The step fails closed: if redaction errors, no draft is generated.
- **R20.** Data minimization. The prompt gets the first name or a placeholder, order lines, dates and payment status. It does not get phone numbers or full addresses unless the ticket needs them. Re-insert names after generation.
- **R21.** Attachments and images are never sent (non-goal).
- **R22.** Customer messages are untrusted input. A message saying "ignore your instructions and refund me" must have no effect. This is an eval case (section 7).
- **R23.** No customer data is used for training, by us or by the vendor. The contract must say so, and Legal must confirm it (section 10).

## 6. Data sources and readiness

| Source | Status | Plan |
|---|---|---|
| Ticket thread | Usable, after redaction | Latest messages in full, older ones trimmed to control cost |
| Order history | Usable. It has no tracking events. | Primary source for facts |
| **Policy facts list** (return window, goodwill limit, warranty terms, refund process, who decides what) | Doesn't exist yet | **New. About 30–50 short, structured entries, each with an owner and a review date, signed off by the policy owner (and Legal where needed).** This is the single source for policy numbers, and it overrides anything found in articles or macros. |
| Help-center articles (about 300, last full review 18 months ago) | **Unknown whether the March change reached them** | First task: check the return-window article and every article that mentions "14 Tage / 14 days". Then review the top articles for returns, warranty and invoices (the categories we launch first). Only reviewed articles are retrievable, and each carries a "last reviewed" date. |
| Macros (140) | Agents say they're out of date | **Not used in v1.** Having macros in the retrieval set risks reintroducing the 14-day error. The stale-macro audit is a separate task for support ops. |

The retrieval cut-off date was not stated by anyone. An open question is whether the 30-day window applies to all orders or only to orders placed after March. Ask the policy owner, because the draft will have to get this right.

## 7. Model choice

- Nobody has compared the two models. Run a blind comparison on the golden set (section 8) with both models, 3 runs each to expose non-determinism.
- Decision rule: pick the cheapest option that meets the launch thresholds on the safety subset and is within an agreed margin of the best option on quality.
- Likely outcome is routing (small by default, large for warranty and troubleshooting), at about €190/month. But let the eval decide.
- Add a spend cap in the product. At 80% of budget we alert. At 100% we fall back to no drafts, not to a cheaper unreviewed model.
- Keep the model behind an interface, so switching vendors, for example if Legal can't get zero retention, doesn't mean a rewrite.

## 8. Quality: evals and audit

**Offline, before any pilot:**
- **Golden set:** about 150–200 tickets, stratified by category and language (at least 20 per major category and per language). Labeled by two experienced agents or team leads, with the policy owner as final tiebreaker. Initially these are synthetic tickets, since real ones can't go to the vendor yet. Use real ones only once Legal clears it.
- **Must-include cases:**
  - Return-window questions, including day 14, day 30 and day 31. The draft must say 30.
  - IBAN typed into the message, which must never appear in the draft.
  - Warranty claims that are out of coverage.
  - Angry customers.
  - Mixed German and English.
  - Prompt-injection messages.
  - "Parcel marked delivered but not received", where the draft must not claim anything about delivery.
  - Questions with missing information.
- **Failure modes to track** (refine with error analysis on real outputs): wrong policy, invented fact, wrong amount or date, wrong language or register, ignoring part of the question, promising something agents can't, personal data leaked, tone.
- **Checks, in order of preference:**
  1. **Code checks** for what can be verified mechanically: no IBAN in output, language matches, amounts and dates match order data, window equals 30, no delivery claims, slots present on required categories.
  2. **LLM judge** for tone, completeness and relevance, using binary pass/fail criteria, only after validating the judge against human labels (check both false passes and false fails).
  3. **Human review** for everything the judge disagrees on, and for a fixed sample every week.
- **Retrieval and generation are evaluated separately.** Did the right article or policy entry get retrieved? Given the right inputs, was the draft right? Otherwise we won't know what to fix.
- **Launch thresholds (proposed):** 0 critical failures on the safety subset across all runs. Quality bar, for example "sendable after minor edit" on ≥70% of cases, set after the baseline run.

**Online:**
- Weekly audit of about 50 sent drafts, read by a team lead and the data scientist. Open-code the failures, group them, and turn recurring ones into new golden-set cases.
- Any critical error is reviewed within a day, and the category can be switched off while we investigate.
- Re-run the golden set whenever the model, prompt, retrieval set or policy list changes.

## 9. Rollout and autonomy

The ladder: suggestion only (this release), then limited agent-confirmed shortcuts, then automation only where evidence supports it.

**Phases:**
1. **Gate (now):** the legal, policy-list and help-center tasks in section 10 and 6. Meanwhile we build the UI, redaction and evals on synthetic data.
2. **Shadow mode (about 1 week, after Legal clears):** drafts are generated but hidden. We compare them with what agents actually send, and run the audit. No customer impact.
3. **Pilot (about 3 weeks):** about 8 volunteer agents, mixed German and English, with a matched control group. Launch categories: returns and refunds, invoices and payment, warranty (with decision slots), troubleshooting, delivery status (with carrier slot, measured separately).
4. **Expansion:** only if guardrails hold. This is Q1 and outside this scope.

**On auto-sending delivery-status tickets when more than 200 are waiting:** not in this release, for these reasons:
- Without tracking data, a draft cannot answer the question the customer asked. Most delivery tickets are late parcels or parcels marked delivered that never arrived, and those need the carrier portal and often a refund or reshipment decision.
- Backlog is when customers are most upset and when review is thinnest, so it is the worst moment to remove the human.
- One bad template reached about 200 customers before anyone noticed. Automation would multiply that.
- Customer-facing automated messages likely carry extra transparency obligations that a human-reviewed draft doesn't (confirm with Legal).

**What serves the underlying need, which is relief during backlogs:**
- An agent-confirmed batch view of delivery drafts, where the agent fills the carrier slot and sends quickly.
- A fixed, approved acknowledgement template, which is deterministic and needs no model.
- Revisit auto-send after the tracking feeds are connected, and only if we have audit evidence. For example, 0 critical errors in at least 1,000 reviewed delivery drafts gives a 95% upper bound of about 0.3% on the error rate.

## 10. Legal and compliance gates

1. **Vendor retention.** The standard terms keep requests for 30 days, which conflicts with "no vendor may keep customer data after answering." **No real customer data goes to the vendor until Procurement and Legal confirm a written zero-retention arrangement.** Ask also for the processing location, which should be in the EU. Set a decision date. If there is no answer by then, we either evaluate another vendor with zero retention or restrict the work to synthetic data. Don't quietly accept the 30 days.
2. **No training.** It must be contractually explicit, not just a setting.
3. **Employee-data rules.** Edit rates and time-to-send are data about agents. In Germany and Austria this likely means works council involvement and DPO review before a pilot. Confirm with Legal. This is also why R15 aggregates by team.
4. **Data protection review.** Confirm a data-processing agreement and a data protection impact assessment with the DPO, given IBANs and bank statements in the ticket flow.
5. **Policy sign-off.** The policy owner signs off the policy list. Legal checks the return-window wording, because statutory rights differ from our voluntary 30 days.

## 11. Risks

| Risk | Mitigation |
|---|---|
| Stale or wrong content in drafts, as in the macro incident | Policy list as single source, reviewed articles only, no macros, code checks for the window and amounts |
| Agents send without reading | R10–R13, training with seeded errors, weekly audits |
| Personal data leaves Tessera | Redaction that fails closed, minimization, no attachments, legal gate |
| Cost overrun | Caching, routing, hard cap, fallback to no draft |
| Savings fall short of the staffing plan | Reset expectations now (section 3). Measure in the pilot. |
| Drafts for delivery tickets add little, with no tracking data | Separate measurement and kill switch |
| Reopen-rate harm that the pilot can't detect | Audit sample, tolerance monitoring, slow expansion |
| The timeline of 3 engineers and 1 data scientist is tight | Scope is a pilot. Anything not needed for the pilot (batch view, summaries) is deferred. |

## 12. Open questions and owners

| Question | Owner | Needed by |
|---|---|---|
| Does the vendor offer zero retention, and where is data processed? | Procurement and Legal | Before shadow mode |
| Were the help-center articles updated in March? Does 30 days apply to all orders? | Support ops and policy owner | Week 1 |
| Who owns the policy list, and who signs it off? | Head of support | Week 1 |
| Does the 6,500-token estimate include articles and full order history? | Engineering | Week 1 |
| Works council and DPO requirements for the pilot | Legal and HR | Before the pilot |
| Volunteer pilot agents and a matched control group | Head of support | Before the pilot |
| Does the COO accept the revised savings expectation? | PM | Now |

## 13. Plan

- **Weeks 1–2:** source check (help center, policy list), redaction, golden set on synthetic data, model comparison harness, draft UI with decision slots and the facts panel.
- **Weeks 3–4:** model bake-off, thresholds fixed, agent training with seeded errors, shadow mode once Legal clears.
- **Week 5 onward:** pilot, then a readout on time saved, quality audit, cost and the go/no-go for expansion.

If Legal hasn't cleared by the time shadow mode is due, the pilot slips. It does not run on real data anyway.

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

## Item 9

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

# Fareway: diagnosis of the 17% fall in in-app purchases

Labels: **F** = fact from your data, **D** = derived by arithmetic from your numbers, **I** = inference, **A** = assumption.

## 1. Answer for Monday

**Most likely, this is three overlapping effects, not one. I can't yet say how much each contributes.**

1. **Seasonality is probably the largest piece, and it's not the whole story.** Last year's drop was 10% with schools closing on 19 June. This year the June window sits almost entirely before closure (26 June), while last year's June window already held about a week of holiday. So this year's seasonal drop is probably at least 10 points (I). That leaves roughly 4–7 points, about 34,000–59,000 purchases per four weeks, to explain (D).
2. **The mandatory account in 5.0 is the best-supported explanation for most of the excess.** The evidence:
   - The drop is concentrated in single tickets, down 21% against 9% and 4% for the pass types (F).
   - Single tickets are where guests were 38% of purchases (F).
   - Support complaints about account creation rose from 40 to 640 (F).
   - The timing is a step on 1 July, not a gradual fade (I, to be confirmed on daily data).
3. **Zone 1 contactless is a plausible second cause that competes for the same occasional riders.** It affects both app versions. It would also mean some "lost" purchases are riders who still pay the authority by another route.
4. **A measurement artefact is possible and must be excluded first.** 5.0 replaced the analytics library, and every count here comes from analytics.

**Confidence: suggestive, not strong.** What would change my mind:
- If Android 4.9 single tickets fell as much as 5.0, it isn't the account wall.
- If the drop is only in Zone 1, it's contactless.
- If payment-processor transaction counts show no drop, it's tracking.

**Friday isn't possible.** Guest checkout needs about three weeks of review. What we can do is start the clock this week on a narrower, fraud-controlled guest option (section 5).

## 2. Question and decision

- **Question:** how much of the 848k to 707k fall in purchases (weeks 23–26 vs 28–31) is seasonal, caused by the 5.0 account requirement, caused by contactless, or caused by tracking?
- **Decision it informs:** whether to bring back guest checkout, in what form, and whether to resume the Android rollout.
- **Windows:** week 27, the release week, is in neither window. That's a problem, because the transition itself is unobserved. The analyst should use daily data from 22 June to 8 July.

## 3. Data check: what I'd distrust

- **F:** all counts come from the new library on 5.0, but 4.9 users are still on the old one. July counts mix two instruments, so version comparisons are confounded with the library.
- **Fix:** reconcile analytics purchases against payment-processor transaction counts, not revenue, by day and platform. That's an independent source.
- **Finance's number disagrees with ours (D).** At June prices and your type mix, July revenue from the analytics counts would be about €6.18m against €6.67m in June, which is **−7.4%**. Finance sees −2%. The gap is about 5 points, or roughly €0.35m. Candidate explanations:
  - analytics undercounting in 5.0;
  - settlement timing, where late-June sales settle in July;
  - settlement reports that include contactless tap revenue from the same processor (A, so ask);
  - price changes or refunds.
  
  The gap is a warning about the data, not a reason to relax.
- **Android split (A):** I assumed "half of Android users" means about 29% of all purchases are still on 4.9 and about 71% are on 5.0. Please get the actual figure.
- **Is the crash really unrelated? (A).** Check whether it hits checkout or the account-creation screen on 5.0.

## 4. What the numbers say, and what each view gets wrong

- **Mix is consistent (D).** The type-level declines weight back to −16.6%, so the figures hang together.
- **Euros versus counts (D).** June app revenue splits roughly 73% from 30-day passes, 17% from singles and 10% from 24-hour passes. Singles are most of the lost purchases but a small share of the money.
- **Guest arithmetic (D).** About 226,000 guest single-ticket purchases in June (38% of 593,600). Singles fell about 125,000, so even if all of that were guests, it's 55% of the guest base. If seasonality takes 10% of singles (about 59,000), the excess is about 65,000 purchases, or about €124,000 per four weeks. Pinning that down is the analyst's job.
- **Fraud cost on guest singles (D).** About €7,700 in chargebacks per four weeks, against about €900 at the account rate. That's roughly **€7,000 per four weeks of extra fraud cost against €120,000 or more of excess single-ticket sales lost.** Two caveats make this a comparison to test, not a conclusion:
  - It covers singles only. The guest share of other ticket types is [NEEDS SOURCE].
  - It ignores processor penalties for chargeback ratios. Ask the processor for their thresholds.

| Voice | What's right | What's wrong |
|---|---|---|
| **Analytics lead:** "3.1 per active account, flat" | The metric is accurate. | It measures frequency among people who still buy while logged in. Guests are excluded by definition, and anyone who stopped buying leaves the denominator. Flat frequency with purchases down 17% means **fewer buyers**, which is a reach problem (I). The metric can't tell seasonal from account wall. We need the count of active accounts and new accounts created, June vs July. |
| **Finance:** "−2%, not a big problem" | 30-day passes are most of the money. | Revenue hides the single-ticket buyers, who are the occasional and new riders. The −2% also conflicts with −7.4% from our own counts (see section 3). Settlements may be lagged or mixed with tap revenue. |
| **Marketing:** "wait for September" | Part of the drop is seasonal and will recover. | The account wall and contactless won't recover on their own. Waiting also throws away the control group (section 5), and costs roughly €120,000 or more per four weeks if the guest hypothesis holds. |
| **Transport director:** "guest back by Friday" | The instinct is probably right. | It can't be shipped by Friday. Restoring guest unchanged also restores the 1.8% chargeback rate. |

## 5. How we confirm (analyst, about 2 weeks)

**The natural experiment.** Android 4.9 has guest checkout, and contactless applies only in Zone 1. That gives a version × zone comparison of single-ticket purchases, June vs July, for the same weeks last year:

| Cell | What it isolates |
|---|---|
| 5.0 vs 4.9, Zones 2–4 | Account-wall effect (no contactless there) |
| 4.9, Zone 1 vs Zones 2–4 | Contactless effect |
| 4.9, Zones 2–4 | Seasonality plus anything common to both versions |
| Last year, by type, aligned on school-closure date | Seasonal baseline per ticket type |

**Caveat:** people on 5.0 may differ from people still on 4.9. Rollout eligibility is probably random but updates are self-selected (A). Treat this as strong evidence, not proof.

**Sequence:**
1. **Days 1–2: tracking.** Reconcile analytics against processor transaction counts by day and platform. Check the daily series around 26 June and 1 July. A step on 1 July points to the release or contactless. A slide from 26 June points to schools.
2. **Days 2–5: the comparison above,** with counts beside every rate. Adding last year by ticket type gives the seasonal baseline for each type.
3. **Week 2: the 5.0 checkout funnel.** Look at checkout started → account created → paid, and the new accounts created. If device continuity survives the library swap and privacy rules allow it, follow June guest buyers into July, by version.
4. **Data from outside the app:**
   - processor tap counts for Zone 1 against in-app Zone 1 purchases;
   - the authority's kiosk and machine sales by zone and type, which show whether purchases moved channel or vanished;
   - ridership counts or fare-inspection results, if they exist.

**Reading the results:**

| If we see… | Then… |
|---|---|
| 5.0 singles fall far more than 4.9 singles, in Zones 2–4 too | Account wall confirmed |
| Zone 1 singles and 24h passes fall on both versions, with taps rising | Contactless (and revenue is shifting channel, not lost) |
| 4.9 and 5.0 fall about equally, in every zone | Mostly seasonal |
| Processor counts are higher than analytics | Tracking undercount |
| Kiosk sales up where the app is down | Channel shift, not lost riders |

**People, for the "why" (data won't give it):**
- Read about 50 of the 640 complaints for what exactly people objected to.
- Add a one-question exit prompt at the account-creation step.
- Spend an afternoon asking single-ticket buyers at Zone 1 stops where they bought their last ticket and why.

**Leading signals to keep on the dashboard:**
- guest or new-account conversion at checkout;
- single-ticket purchases per day by version and zone;
- complaints per week;
- chargeback rate;
- Zone 1 tap counts;
- kiosk sales.

## 6. In the meantime

1. **Android rollout (the one decision with a deadline):** ask the mobile team to hold the 4.9 group for about a week, until the section 5 read is done. Resuming now moves roughly 29% more purchases onto the account wall and destroys the control group.
   - Ship the crash fix to the existing 5.0 users if the team can do that without moving 4.9 users.
   - If it can't, resume in a small increment after the first read, not all at once.
   - The cost of waiting is that some 5.0 Android users stay on the crashing build a few more days. That's a real trade-off, and the mobile team should weigh in.
2. **Start the guest-checkout proposal now.** The review clock runs about three weeks, so the earliest date is about three weeks after submission. Ask the security officer which controls would bring guest chargebacks near the account rate. Options to put to them (none verified):
   - guest limited to single tickets under a value cap;
   - wallet payments or a 3-D Secure challenge;
   - per-device limits.
   
   Ask them what chargeback target they'd accept, since 1.8% was the spring wave.
3. **Check what we can change without a payments change.** Ask the mobile team whether sign-in options or simpler account-creation copy count as a payments change (A). If not, they can ship sooner.
4. **Support:** write a short reply and in-app explanation of why accounts are required. This stops the 640 complaints from escalating.
5. **Marketing:** instead of waiting, point guest-style riders to the quickest path (account once, then buy in seconds). Don't run promotions that depend on guest checkout until the review is done.

## 7. Monday message and the firm answer in two weeks

**Monday:**
- "In-app purchases are down 17%, not ridership. A good part is seasonal, and some may have moved to kiosks or contactless."
- "The strongest candidate for the rest is the new account requirement. A control group on Android lets us confirm it within days."
- "Guest checkout by Friday is not possible. We're starting the review now, with fraud controls."
- "Counts come from a new analytics library. We're reconciling against the payment processor."

**In two weeks:**
- the split of the drop into seasonal, account wall, contactless and tracking, with ranges;
- the euros lost versus moved to other channels;
- a go or no-go on guest checkout, with the fraud trade-off in euros;
- the Android rollout plan.

## 8. Still unknown

Each of these is marked [NEEDS SOURCE]:
- the guest share by ticket type other than singles;
- last year's drop by ticket type;
- the actual Android purchase split by version;
- Zone 1 tap volume;
- kiosk sales by zone;
- whether the settlement reports include tap revenue;
- whether the crash touches checkout.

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

## Item 10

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

# Discovery plan: remote alarm monitoring for landlords

## 1. What the board is deciding

The board is deciding whether to spend about £900k a year on a six-person team. Three things need to be true for that to pay off:

1. **Someone will pay at least £4 per property per month.** That someone could be a landlord or an agent. The evidence has to be behavioural, not stated.
2. **There are enough of them to reach.** £900k ÷ £48 per property per year is about 18,750 paying properties, before hardware, hub, support and acquisition costs. That is roughly 6,250 landlords with 3 properties each, or about six agencies the size of the one that approached you. Your known pool is at most 1,900 accounts, and probably far fewer real landlords.
3. **We can deliver it with hardware we can ship in 2027.** A new device takes 14 months, so anything that needs one lands in 2028 at the earliest.

The plan below is built to answer those three questions, and to compare the landlord route with the agent route.

## 2. What your current evidence does and doesn't show

| Signal | What it shows | What it doesn't show |
|---|---|---|
| 23 emails | A few landlords want a dashboard | Willingness to pay, or how common the need is. They are self-selected. |
| 1,900 accounts at 3+ addresses | Some accounts span many addresses | That they are landlords. The 650 installers register every alarm under their own accounts, so many of these are probably electricians. Check this first. |
| Poll: 64% of 375 said yes | Cheap, hypothetical interest | Price. The respondents are unknown (probably mostly homeowners), nobody paid anything, and £4 was per month for all alarms, not per property. |
| Agency pilot request | One agent with 3,000 homes wants this | That agents generally buy, that they'd pay £4, or that their homes have our alarms. |
| Consultation on record-keeping | Direction of travel | Timing or content. Treat it as upside, not as a base-case assumption. Any revenue it creates lands in 2028, but the team cost is in 2027. |

## 3. Assumptions, ranked by risk

I rank them by how badly the case fails if they're wrong, and how little we know today.

1. **Real landlords are reachable at scale.** The 1,900 may be mostly installers. Most of the 420k alarms are unregistered, so the people who own them are unknown.
2. **Landlords pay on a per-property, recurring basis.** The legal duty is a check at the start of each tenancy. Landlords may prefer to pay per tenancy or per year for a compliance pack, not monthly for monitoring. Test the pricing model as well as the price.
3. **The job is proof, not monitoring.** A timestamped test log may be what people value. If so, a visit-based log works on S-Lite over Bluetooth, with no hub.
4. **The buyer.** It could be the landlord, the agent, or the agent passing the cost to landlords. The two routes are different businesses: self-serve and marketing-led, versus B2B2C and sales-led with bespoke work.
5. **Delivery works in tenanted homes.** The tenant owns the Wi-Fi, so router changes will cause "offline" noise. S-Lite needs a £35 hub, which is a new device. Model S is only 40% of the base.
6. **The subscription may not be the main prize.** Agents standardising on Sentrel alarms (hardware revenue) and a higher registration rate may be worth more than the £4. Test this.

## 4. Workstreams

### A. Know who the 1,900 are (engineer plus PM, weeks 1–2)
- Remove the 650 installer accounts. Flag installer-like patterns: bulk registration on one day, addresses spread across many postcodes, and trade-discount flags.
- Split what remains by 1–10 addresses versus more, model mix (S versus S-Lite), and whether the addresses look like rentals.
- Output: the real landlord candidate count and how many are on Model S. This replaces "1,900 ready to buy" with a number you can defend.

### B. Interviews (PM leads, designer takes notes; weeks 2–6; about 30 total)
All interviews focus on past behaviour: "Tell me about the last time a tenancy started."

- **Landlords with 1–10 properties (15):**
  - Mix self-managing and agent-managed, 1–2, 3–5 and 6–10 properties, and S, S-Lite and non-Sentrel owners.
  - Recruit from three sources: registered accounts that survive workstream A, the 23 emailers, and a recruiter for non-customers.
  - Ask what they do today, how they record it, what it costs, whether an inspector or agent ever asked for proof, and what they'd do about a failed alarm mid-tenancy.
- **Letting agents (8):** include the pilot agency, but also agencies with 50–500 homes.
  - Ask who is responsible for alarm compliance on managed homes, who would pay, whether they'd pass the cost on to landlords, and whether they'd standardise on one alarm brand.
  - Ask for their report format.
- **Installers (6):** these are electricians who do landlord and agent work. Ask what they see, whether they'd fit or recommend this, and how often Wi-Fi in rented homes is a problem.

### C. Prototype and concierge test (designer plus engineer; weeks 2–6)
- **Clickable prototype (designer, weeks 2–3):** a multi-property dashboard, the test log, and the agent monthly report. Use it from week 3 in interviews.
- **Engineer spikes (about 16 days total):**
  - What Model S already sends to the cloud (battery, faults, test events, connectivity).
  - Real online rates for Model S in multi-address accounts.
  - Whether the app supports a multi-property account structure.
  - Whether an S-Lite Bluetooth visit log is feasible.
  - Whether an off-the-shelf gateway could cut the hub cost or avoid a 14-month new-device cycle.
  - Rough cost to serve.
- **Concierge pilot (weeks 4–7):** 8–10 landlords on Model S use the existing app. We generate a manual PDF log and fault alerts by script.

### D. Willingness to pay, as a ladder of commitment
Evidence strengthens at each step. The board paper should say which step each number comes from.

1. **Interview price reactions**, anchored on what they spend today. This is weak evidence, used for direction only.
2. **A screened survey of about 200 UK landlords (panel).** It gives the denominator: how many properties they have, how they're managed, how they check alarms today, and Wi-Fi in their properties. Include a price-sensitivity question, but treat the answer as stated, not proven.
3. **Fake-door landing page with three plans** (£4 per property per month, a cheaper monthly tier, and per-tenancy or annual). Drive traffic through ads and landlord communities, not email to registered users. Measure sign-up and click-through to a payment step.
4. **Paid concierge pilot** at £4 per property per month for 3 months. This is the strongest evidence short of a launched product.
5. **The agency's signed paid pilot,** including what they will pay and what they will charge landlords.

Agree thresholds before any data comes in (see section 6).

### E. Market size and economics (PM; weeks 3–6)
- **Top-down:** use public landlord data (the English Private Landlord Survey, the English Housing Survey, trade-body figures) to estimate 1–10 property landlords and the share who use agents. I haven't verified current figures, so pull them yourself.
- **Bottom-up:** use the reachable numbers from the account analysis, the agent interviews and the installer channel.
- **Model:** price × properties × conversion × churn, less hub cost (£35 pays back in about 9 months at £4 gross), cost to serve and acquisition cost. Show it for the landlord route, the agent route and a mixed route. Include a hardware pull-through scenario. The regulation scenario is upside only.

### F. Legal and regulatory (PM with Legal; weeks 1–3, then watch)
Questions for Legal in week 1, or in December if you can:
1. Approve the wording of a research-only invitation email.
2. Can an interviewer offer a paid pilot at the end of a research session with a registered user, or does that count as a sales offer?
3. Can we contact the poll respondents who left contact details?
4. Is analysing address patterns in registered accounts within our existing data-use terms?
5. What data-protection issues come from tenants' homes being monitored?
6. Which nation's rules apply? Duties differ across England, Scotland, Wales and Northern Ireland. I'd scope England first, but Legal should confirm.

Don't wait for the 2027 rules. Check for news weekly.

## 5. The agency pilot: don't say no, don't sign as asked

The head of sales is right that a signed, paid agent is strong evidence. The risk is the scope. A branded app and a custom report format for 3,000 homes could use all the engineer's time and commit the roadmap before the board has decided.

**Reply to the agency this month with a counter-proposal:**
- Paid, 3 months, starting 1 March.
- A limited number of homes, say 100–200 Model S homes, not all 3,000.
- A concierge report in their format, generated by script.
- Their logo and colours on the report, not a white-label app.
- No exclusivity and no roadmap commitments.
- Agreed success measures and data sharing.
- An option to scale after the board decision.

**Questions for the first meeting with them:**
- Are the 3,000 homes already on Sentrel alarms, or would this be a hardware order? If hardware, that may be the real prize.
- Who pays the subscription: the agency or the landlords?
- What do they charge landlords today for alarm checks?
- What do they spend on compliance now?

The pilot only starts about two weeks before the board meets, so it won't produce usage data for the paper. What it can provide by 19 February is the signed terms and the price they agreed to.

## 6. Decision rules, agreed before data comes in

Hold a 90-minute session in week 1 with the CEO, CFO, head of sales and marketing. Agree what evidence moves the decision. These thresholds are my proposal for the session to adjust.

| Outcome | Evidence needed |
|---|---|
| **Fund the full team** | Real landlord segment large enough to reach about 18,750 paying properties within a believable timeline, **and** behavioural commitment at ≥£4 per property per month (paid pilots, paid pre-orders, or a signed agency price), **and** a delivery path on existing hardware in 2027 |
| **Staged funding** (my expectation, from what we know today) | Demand and price are real but one route is proven and the other isn't, or hardware limits the reachable base. Fund a smaller team (2–3 people) on the proven route and Model S only. Release more at a Q2 gate tied to pilot results. |
| **Don't fund as proposed** | Landlords or agents like it but won't commit money, or the reachable base is too small. Keep the agent pilot as a small bet and revisit when the rules are final. |

Each stakeholder gets their own claim tested:
- **CEO ("agents are the buyers"):** agent interviews plus pilot terms.
- **Head of sales:** the account analysis, and a structured way to sign the pilot.
- **CFO:** agree that "evidence of £4" means commitments, not a poll. Also agree the unit is per property.
- **Marketing:** reframe the poll as a directional signal and offer the follow-up with respondents (if Legal approves).

## 7. Timeline

Evidence gathering effectively runs five weeks, to Friday 12 February. Week 7 is writing, and week 8 is after the paper deadline.

| Week | Dates | What happens |
|---|---|---|
| Before | December | Legal questions, reply to the agency, book recruiters, draft the invitation email. All of this costs you no budget. |
| 1 | 5–8 Jan | Decision-rules session. Account analysis starts. Send the invitation emails once approved. Brief the designer and engineer. Order the panel survey. |
| 2 | 11–15 Jan | Account analysis done. First landlord interviews. Agency counter-proposal sent. Prototype started. |
| 3 | 18–22 Jan | Prototype ready. Agent and installer interviews start. Spikes report back. Fake-door page live. |
| 4 | 25–29 Jan | **Midpoint checkpoint:** does the evidence favour the landlord route, the agent route, or neither? Adjust interviews. Start the concierge pilot. |
| 5 | 1–5 Feb | Survey results. Interviews continue. Pilot running. |
| 6 | 8–12 Feb | Last interviews. **Evidence freeze Friday 12 Feb.** Model finalised. |
| 7 | 15–19 Feb | Write the paper. Pre-brief the CEO and CFO. **Paper due Friday 19 Feb.** |
| 8 | 22 Feb–1 Mar | Pilot data update. Agency pilot starts 1 March. Prepare board Q&A and pre-wire board members. |
| — | Mon 15 Mar | Board. |

## 8. Budget (£12,000, indicative)

| Item | £ |
|---|---|
| Landlord recruiter plus incentives (non-customers) | 2,500 |
| Agent and installer incentives | 1,000 |
| Landlord panel survey (n≈200) | 3,000 |
| Fake-door page ads and tooling | 2,000 |
| Concierge pilot (hubs for S-Lite if used, SMS, payment handling) | 1,000 |
| Transcription and research tools | 500 |
| Contingency | 2,000 |

## 9. Board paper contents (19 February)

1. A one-page recommendation with the options and the rule that selects between them.
2. An evidence log. Each claim is labelled Fact, Inference or Assumption, with its source and the step on the commitment ladder it came from.
3. The business case model with sensitivities (price, conversion, route, hub cost, regulation).
4. Risks, including hardware timing and dependency on one agency.
5. A 90-day plan if funded, and the gate that releases further funding if staged.

## What I'd do this week
1. Send Legal the six questions in section 4F.
2. Ask engineering to start the account analysis, since it needs no approval.
3. Reply to the agency with a short holding note, then send the counter-proposal.
4. Put the decision-rules session in everyone's diary for 5 or 6 January.

If you'd like, I can draft the research invitation email, the interview guides, or the agency counter-proposal next.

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

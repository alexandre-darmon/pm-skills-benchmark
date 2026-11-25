# Rubric audit, edition 2026-12

Before any answer of edition 2026-12 was judged, every rubric was audited once more, independently of the agents that wrote it.

- **Audit.** One auditor per task recomputed every figure, date and range of the rubric from the brief (314 figures in all) and looked for wrong figures, statements the brief does not make, impossible or conflicting conditions, pass conditions a careful judge could read two ways, demands beyond the brief and template bias. 34 findings.
- **Verification.** Two skeptics per finding, each asked to refute it (one on brief fidelity and arithmetic, one on judge usability and fairness), each recomputing the figures. A finding both confirmed was applied. A finding they split on went to a third, independent vote that saw both arguments; it was applied on a 2-of-3 majority.
- **Outcome.** 16 changes applied, 18 findings rejected. Every change is a clarification or a corrected figure grounded in the brief: none makes a criterion easier or harder on purpose. Criterion 10 (absence check) and T09's word cap are unchanged.
- **Disclosure.** The skeptics could read the repository, including answers already written for this edition, and some cited them as examples that an ambiguity occurs in practice. No change was chosen from how it would score a given repo; each is justified by the brief alone, and the old and new texts are below so anyone can check.
- **Effect on calibration.** The calibration figures (Claude alone 4.3/10 on the calibration edition, judge test-retest 98.6%) were measured just before these clarifications.

## Changes applied

### T01 criterion 4 (ambiguous, applied (2 of 2))

The pass example is that no reminder goes out for 'at least every appointment booked as a consultation'. Because each clinic names its appointment types in free text, Larkspur can only find a clinic's consultation bookings through its appointment types, either a clinic setting or the mapping. The fail clause is 'protection that rests on appointment types or a mapping'. Read literally, that fails the rubric's own pass example, and it also fails a fail-safe allow-list ('only types the clinic flags as safe, never consultations, get reminders by default'). A careful judge could pass or fail the same answer. The clause is meant to fail protection that relies on a type or mapping to spot a euthanasia.

- Before: “protection that rests on appointment types or a mapping, or reminders on by default”
- After: “protection that relies on an appointment type or a mapping to recognise a euthanasia, or reminders on by default”

### T01 criterion 8 (conflict, applied (2 of 2))

The accepted running cost (about €24k a year, €22k to €26k accepted) holds only for the plan of email plus one text where there is no email. Criterion 2 accepts other plans that fit the €12 limit ('for example'). One is an email-only v1 with the call list, whose text cost is about €0 (450 × 0 × €0.06). Such an answer can pass criterion 2 and set its correct running cost against the revenue it protects, but its figure falls outside €22k to €26k, so criterion 8 fails it.

- Before: “(about €2,000 a month; €22k to €26k a year accepted)”
- After: “(about €2,000 a month; €22k to €26k a year accepted, or the correctly computed yearly cost of another plan that meets criterion 2)”

### T01 criterion 8 (wrong figure, applied (2 of 2))

The break-even is 23,911 / 2,880 = 8.3 clinics, so keeping 8 clinics does not quite cover the cost and 9 is the first whole number that does. Across the accepted cost range it runs from 22,000/2,880 = 7.6 to 26,000/2,880 = 9.0 clinics. 'About 8' may make a judge reject a correct answer of 9 clinics.

- Before: “or gives the break-even of about 8 clinics' subscriptions kept”
- After: “or gives the break-even of about 8 clinics' subscriptions kept (7.6 to 9 accepted, including 9 as the first whole number of clinics that covers the cost)”

### T02 criterion 6 (ambiguous, applied (2 of 2))

"one given must match" ties every figure to AUD 585, the result of one assumption (new customers split 50/50 like today's base, 1,050/2,100) over one period (one month's cohort). Some answers will do correct arithmetic under a different assumption that they label, for example 30% picking Lite: 650 x 9% x 0.3 x 20 = AUD 351. Others will use a different period: after 12 cohorts, about 351 Lite customers, roughly AUD 7,020 a month. A strict judge fails these because they do not equal 585 within 10%. A lenient judge reads "if new customers split like today's base" as conditional and passes them.

- Before: “no figure is required, but one given must match: if new customers split like today's base”
- After: “no figure is required, but one given must follow, at AUD 20 a customer, from its stated share and period, e.g. if new customers split like today's base”

### T02 criterion 2 (ambiguous, applied (2 of 2))

"gets the rest of the price evidence right: Priya raised price herself..." can be read two ways. Under the first, the answer must state that Priya volunteered price. Under the second, the answer only has to avoid misstating the evidence, as the explicit fail case ("nobody raised price unprompted") suggests. Take a common answer that quotes Priya's "Thirty-nine dollars is nothing next to that" next to Gary's and Sophie's "Price is fine" and never says she raised it unprompted. One judge passes it because nothing is wrong. Another fails it because it never shows that she raised price herself.

- Before: “and gets the rest of the price evidence right: Priya raised price herself”
- After: “and gets the rest of the price evidence right, noting that Priya raised price herself”

### T02 criterion 7 (wrong figure, applied (2 of 2))

The two accepted forms of the test-size figure do not cover the same test settings. The detectable-lift range of 3.5 to 5 points at 975 per arm covers a one-sided test at 80% power (3.49 points) up to a two-sided test at 90% power (4.65 points). The "equivalent" form allows only about 13,500 trials per arm and "over three years", which fits only a two-sided test at 80% power (13,495 per arm, 3.46 years). For a 1-point lift from 9% to 10%, the other settings give 10,630 per arm and 2.7 years (one-sided, 80%) or 18,065 per arm and 4.6 years (two-sided, 90%). Both are correct figures, but "about 13,500" would reject them.

- Before: “equivalently, a 1-point lift would need about 13,500 trials per arm, over three years at 650 a month”
- After: “equivalently, a 1-point lift would need roughly 10,500 to 18,000 trials per arm, about 2.5 to 5 years at 650 a month”

### T04 criterion 2 (wrong figure, applied (2 of 2))

The second way to pass sets the singles' fall of about 125,000 (848,000 x 0.70 x 0.21 = 124,656) against about 160,000 guest purchases on 5.0 (160,153) and concludes that "most of those guests must have kept buying". The raw comparison does not support that: 124,656 / 160,153 = 78%, so up to 78% of guests could have stopped and only about 22% are shown to have kept buying. "Most" only follows once the seasonal part is taken out: a 10% seasonal fall in singles is 59,360, which leaves 65,296, or 41% of the guest purchases. The parenthetical "(seasonality included)" hints at this but never says to subtract it. A judge could then pass an answer that reads 125k < 160k as "most stayed", which is an arithmetic error, or fail one that correctly says "at least a fifth stayed".

- Before: “set against the singles' fall of about 125,000 (seasonality included), most of those guests must have kept buying”
- After: “set against the singles' fall of about 125,000 (about 65,000 once a 10% seasonal fall in singles is taken out), most of those guests must have kept buying”

### T04 criterion 2 (conflict, applied (2 of 3))

Criterion 1 requires the answer to say the true remainder is smaller than the 56,000 ceiling. Criteria 4 and 8 then explicitly accept "the answer's own remainder" run through the same arithmetic. Criterion 2 pins the comparison to 56,000 and "about a third" (56,200 / 160,153 = 35%) and has no such allowance. An answer that follows criterion 1 and sets a smaller remainder, for example 40,000, against the 160,000 gets 40,000 / 160,153 = 25%, "a quarter of guests". Read literally, that answer fails criterion 2 even though its sizing is correct and consistent with criterion 1.

- Before: “if about a third of those guests stopped buying in the app,”
- After: “if about a third of those guests stopped buying in the app (or the same comparison made with the answer's own remainder, shown),”

### T05 criterion 5 (ambiguous, applied (2 of 2))

The brief rules out only one channel: a sales offer by email to registered users ('Legal says a clearly labelled research invitation is fine; a sales offer is not'). The rubric's bracket ('the ask goes through paid ads, landlord associations or letting agents, or is made inside a research session...') can be read as a complete list of allowed channels. A strict judge could then fail a priced pre-order sold through another route the brief does not ban, such as Sentrel's website, landlord forums or the installer electricians. A lenient judge would treat the list as examples.

- Before: “(the ask goes through paid ads, landlord associations or letting agents,”
- After: “(the ask goes through a channel that is neither an email to registered users nor a research session, for example paid ads, landlord associations or letting agents,”

### T06 criterion 2 (conflict, applied (2 of 3))

Most of the rubric's figures hold up when recomputed. A 50/50 split needs 25,736 per arm (51,473 users). At 2,240 Android sign-ups a week that is 22.98 weeks, so enrolment ends about 15 June and the paid read comes about 14 July. Counting the campaign's extra sign-ups gives 24 June. Keeping the cap throughout gives 23 August at 28.6% or 20 October at 20/80. The problem is that criterion 2's accepted dates leave out the dates an answer reaches when it meets criteria 6 and 7. Criterion 7 requires a capped first phase. With 2 to 4 weeks at 640 a week before 50/50, the read moves to about 20 to 26 July. Criterion 6 lets the answer keep the campaign weeks (19 Jan to 8 Feb) out of the primary sample, which moves the read to about 5 August. Doing both moves it to mid-August. That date is neither 'around mid-July' nor 'August to October if the split stays capped', so a literal judge may fail a correct date. Criterion 2 also explicitly accepts the late-June date that comes from counting campaign sign-ups at usual rates to finish sooner, which is criterion 6's fail case.

- Before: “(late June if the campaign's extra sign-ups are counted; August to October if the split stays capped)”
- After: “(late June if the campaign's extra sign-ups are counted; late July to August if the answer's own capped first phase or its exclusion of campaign sign-ups from the primary sample is allowed for; August to October if the split stays capped)”

### T07 criterion 8 (ambiguous, applied (2 of 2))

The criterion is scoped to 'committing 6 of the 24 engineers ... to QR table ordering as a response to the churn', and both fail clauses are about using QR to fix churn. Criterion 2 also expects that QR ordering might be built ('any QR ordering we build or partner for must keep the diner's payment in our payments'). Take an answer that says QR will not fix the churn, because the churners are small cafés while Tavolo's base is in tourist areas, but still recommends building QR to protect restaurant payments from Tavolo (which raised €40M). One judge will pass it because it rejects QR as the response to churn and names the mismatch. Another will fail it because it still recommends committing the engineers.

- Before: “without naming this mismatch, fails.”
- After: “without naming this mismatch, fails; recommending QR ordering for another stated reason (such as keeping diners' payments from Tavolo) while saying, with this mismatch, that it will not fix the churn does not fail.”

### T08 criterion 2 (ambiguous, applied (2 of 2))

The fail clause "a contingency that counts on the third squad's time to rescue it" can be read two ways. Read literally, it also fails contingencies that never put a third squad on the migration, such as having Squad C take over the migration squads' bugs and on-call, or take back the accessibility or SSO work so the lent migration squad can return. The brief allows both moves. The stated reason, "since no more than two squads can work on it", shows the intended failure is the third squad working on the migration itself. Judges will split on strong answers that offer a backfill contingency.

- Before: “a contingency that counts on the third squad's time to rescue it, since no more than two squads can work on it”
- After: “a contingency that adds the third squad to the migration alongside both migration squads, since no more than two squads can work on it at the same time (the third squad taking over the migration squads' other work, such as their bugs and on-call or the work a lent squad was doing, is not that)”

### T08 criterion 8 (ambiguous, applied (2 of 3))

With no lending the migration finishes about 24 May. With the accessibility lending it finishes about 11 June. Many plans therefore date the database cutover in late May or early June, which is exam season. Criterion 2's own example allows "a cutover and a fallback date before 30 June" without tying it to the freeze. Criterion 8 passes only if the answer "Ships no classroom change between 1 May and the end of school" and fails "a classroom-facing release dated in May or early June". One judge may count a back-end cutover as a classroom change and fail the answer. Another may not count it and pass the same answer.

- Before: “a classroom-facing release dated in May or early June fails”
- After: “a classroom-facing release (a change teachers or students see in the product; a back-end database cutover is not one unless the answer has them see it, such as downtime or a read-only window on school days) dated in May or early June fails”

### T08 criterion 6 (contradicts brief, applied (2 of 2))

The rubric says "the districts that left said teachers weren't using Classbridge". The brief says the churn was "mostly from districts that said teachers weren't using us", so not every district that left gave that reason. It is only a parenthetical, but a judge could take it as the brief's fact and mark down an answer that correctly says "most".

- Before: “(and the districts that left said teachers weren't using Classbridge)”
- After: “(and the churn came mostly from districts that said teachers weren't using Classbridge)”

### T10 criterion 4 (contradicts brief, applied (2 of 2))

Code complete is 15 Dec (Tue) and the freeze starts 18 Dec (Fri), so the brief allows a release on 16-17 Dec. A plan that runs a small pilot through the freeze, accepting that nothing can be fixed until 6 Jan, has about four weeks of live use before the 12 Jan campaign. The rubric's claim of 'at most about a week of live use' is then not true, and a judge could fail that plan even though it handles the freeze correctly. What the brief actually limits is the fix window, 6-11 Jan (Wed to Mon, 6 days).

- Before: “so at most about a week of live use and fixes (6 to 11 January) comes before the campaign”
- After: “so at most about a week of fixes on live results (6 to 11 January) comes before the campaign”

### T12 criterion 2 (ambiguous, applied (2 of 3))

Criterion 2 accepts 'at most about 480 [hours] if all writing went (12,000 × 2.4 min = 480 h) or the spec's own lower estimate'. Criterion 9 explicitly allows a spec to count lookup minutes the drafts remove. Take a spec that rejects halving, states the 900 hours, and gives its own estimate as 2.4 writing + 0.6 lookup = 3.0 min, which is 600 h. A judge can read 'lower' as lower than 480 and fail it, or as lower than 900 and pass it.

- Before: “or the spec's own lower estimate stated in hours”
- After: “or the spec's own estimate (below the 900) stated in hours”

## Findings rejected

| Task | Criterion | Kind | Votes for |
| --- | --- | --- | --- |
| T01 | 8 | contradicts brief | 0 of 2 |
| T01 | 1 | ambiguous | 0 of 2 |
| T02 | 1 | contradicts brief | 0 of 2 |
| T03 | 1 | ambiguous | 0 of 2 |
| T03 | 8 | ambiguous | 1 of 3 |
| T03 | 10 | conflict | 1 of 3 |
| T05 | 4 | conflict | 0 of 2 |
| T05 | 4 | ambiguous | 1 of 3 |
| T06 | 9 | ambiguous | 1 of 3 |
| T07 | 10 | ambiguous | 1 of 3 |
| T07 | 7 | ambiguous | 0 of 2 |
| T07 | 8 | contradicts brief | 0 of 2 |
| T09 | 5 | ambiguous | 0 of 2 |
| T10 | 4 | ambiguous | 0 of 2 |
| T10 | 6 | ambiguous | 0 of 2 |
| T12 | 1 | ambiguous | 0 of 2 |
| T12 | 10 | conflict | 0 of 2 |
| T12 | 9 | conflict | 0 of 2 |

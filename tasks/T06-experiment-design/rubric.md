# T06 rubric: design an experiment

Each criterion is met or not. Written before any run.

1. States a falsifiable hypothesis that names the change (savings goal first, bank connection at the end), the metric it should move, the direction and the expected size.
2. Chooses one primary decision metric, such as paid conversion within 30 days of sign-up, and explains why onboarding completion alone is not enough.
3. Sets guardrail metrics, including the share of users who connect a bank account (since users who never connect almost never pay) or the "the app doesn't work" support tickets.
4. Shows sample-size reasoning from the brief's numbers (6.0% baseline, 3,200 sign-ups a week) and concludes that detecting 6.0% to 6.6% needs on the order of 20,000 to 35,000 users per arm, months of sign-ups rather than four weeks.
5. States that 30-day paid conversion cannot be read by the 2 February board meeting, and proposes what can be shown then (an early indicator, labelled as not a result) without declaring a winner.
6. Fixes a stopping rule in advance (sample size or duration, no stopping on an early p-value), with reference to the paywall test stopped on day 3.
7. Addresses the TV campaign from 19 January: how the change in volume and mix of sign-ups affects the test, and how the design or analysis handles it (for example comparing arms within each sign-up cohort).
8. Specifies the randomization unit and split (for example 50/50 by new account at sign-up) and the decision each outcome leads to (roll out, iterate, or keep the current flow).

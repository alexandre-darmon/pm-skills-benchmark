# T12 rubric: specify a GenAI feature

Each criterion is met or not. Written before any run.

1. States the problem and an outcome metric tied to support results (handling time, first-contact resolution or reopen rate), not an "AI usage" metric such as drafts generated or acceptance rate alone.
2. Lists explicit non-goals, for example no automatic sending, no refund or warranty decision made by the model.
3. Names at least three failure modes, including a wrong or invented answer (such as a wrong policy or return window), exposure of sensitive customer data, and an out-of-scope request or manipulation through the ticket content.
4. Defines an evaluation plan before launch: a set of reference tickets, what a good draft is, and a pass threshold.
5. Sets the autonomy level: the agent reviews and sends every draft, says why not more, and addresses the risk of agents sending drafts unread.
6. Sets a cost-per-draft or monthly cost budget and a latency budget.
7. Specifies data handling: which customer data reaches the model, what is masked or excluded (for example bank details), and the no-training requirement with the vendor.
8. Plans a progressive rollout: shadow mode, one team or a subset of ticket types first, with criteria to expand or roll back.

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

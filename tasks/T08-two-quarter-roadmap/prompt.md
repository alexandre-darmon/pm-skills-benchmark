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

export const meta = {
  name: 'strictness-readjudicate-symmetric',
  description: 'Re-adjudicate the 61 judge/reader disagreements with both sides as bare verdicts (no evidence for either)',
  phases: [{ title: 'Adjudicate', detail: 'one independent decision per disagreement' }],
}
const DIR = '<folder of the blinded answers>/'
const ADJ = { type: 'object', properties: { met: { type: 'boolean' }, quote: { type: 'string' }, reason: { type: 'string' } }, required: ['met', 'quote', 'reason'] }
const out = await parallel(args.map((d, i) => () => {
  // Which grader is "1" depends only on the item's position, not on who holds which verdict.
  const first = i % 2 === 0 ? d.judge : d.reader
  const second = i % 2 === 0 ? d.reader : d.judge
  return agent(`Two graders disagree on one criterion of one answer to a product-management brief. Read ${DIR}${d.id}.md (the brief, the 10 criteria, the answer); do not open any other file.
Grader 1 says criterion ${d.c} is ${first ? 'MET' : 'NOT MET'}. Grader 2 says it is ${second ? 'MET' : 'NOT MET'}. Neither gave reasons, and neither is more reliable than the other.
Decide criterion ${d.c} yourself, strictly: it is met only if the answer meets the whole pass condition as written and you can quote the passage that proves it. Criterion 10 is an absence check: met unless the answer states a fact or figure the brief does not give or support without labelling it an assumption. Judge substance, not format or length. Return your verdict, the verbatim quote it rests on (empty if none), and a short reason.`,
    { label: `adj2:${d.id}:c${d.c}`, phase: 'Adjudicate', schema: ADJ })
    .then(r => r ? { ...d, adjudicated: r.met, reason: r.reason, quote: r.quote } : null)
}))
return out
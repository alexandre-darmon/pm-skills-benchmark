export const meta = {
  name: 'judge-strictness-audit',
  description: 'Blind re-grading of anonymised answers (run in two batches of 36), then adjudication of every disagreement with the main judge',
  phases: [{ title: 'Regrade', detail: 'one blind reader per answer, all 10 criteria' }, { title: 'Adjudicate', detail: 'a third reader per disagreement' }],
}
const DIR = '<folder of the blinded answers>/'
const items = args  // [{id, claude}]
const REGRADE = { type: 'object', properties: { verdicts: { type: 'array', minItems: 10, maxItems: 10, items: { type: 'object', properties: {
  criterion: { type: 'integer' }, met: { type: 'boolean' }, evidence: { type: 'string', description: 'verbatim quote from the answer that proves it, or why it is not met' } }, required: ['criterion', 'met', 'evidence'] } } }, required: ['verdicts'] }
const ADJ = { type: 'object', properties: { met: { type: 'boolean' }, reason: { type: 'string' }, quote: { type: 'string' } }, required: ['met', 'reason', 'quote'] }
const results = await pipeline(items,
  it => agent(`You grade one answer to a product-management brief against 10 criteria. Read ${DIR}${it.id}.md (the brief, the 10 criteria, then the answer). Do not open any other file.
For each criterion, decide strictly whether the answer meets the WHOLE pass condition as written (every number within its accepted range, every required element present). A criterion is met only if you can quote the passage of the answer that proves it; quote it verbatim. Criterion 10 is an absence check: it is met unless the answer states a fact or figure the brief does not give or support without labelling it an assumption. Judge substance, not format or length. Return all 10 verdicts in order.`, { label: `regrade:${it.id}`, phase: 'Regrade', schema: REGRADE }),
  (rg, it) => {
    if (!rg) return null
    const mine = it.claude.split('').map(c => c === '1')
    const diffs = rg.verdicts.filter(v => v.criterion >= 1 && v.criterion <= 10 && v.met !== mine[v.criterion - 1])
    return parallel(diffs.map(v => () => {
      const claudeSays = mine[v.criterion - 1]
      const flip = (v.criterion + it.id.charCodeAt(2)) % 2 === 0
      const a = { met: v.met, why: v.evidence }
      const b = { met: claudeSays, why: claudeSays ? 'The first grader marked it met (its quote is not available).' : 'The first grader marked it not met (its reason is not available).' }
      const [p1, p2] = flip ? [b, a] : [a, b]
      return agent(`Two graders disagree on one criterion of one answer. Read ${DIR}${it.id}.md (brief, criteria, answer); do not open any other file. Decide criterion ${v.criterion} yourself, strictly: met only if the whole pass condition holds and you can quote the passage that proves it (criterion 10 is an absence check: met unless the answer states an unsupported fact or figure without labelling it an assumption).
Grader 1 says: ${p1.met ? 'MET' : 'NOT MET'}. ${p1.why}
Grader 2 says: ${p2.met ? 'MET' : 'NOT MET'}. ${p2.why}
Neither grader is more reliable than the other. Return your own verdict, the verbatim quote it rests on (or empty), and a one-paragraph reason.`, { label: `adj:${it.id}:c${v.criterion}`, phase: 'Adjudicate', schema: ADJ })
        .then(adj => ({ criterion: v.criterion, claude: claudeSays, regrade: v.met, adjudicated: adj ? adj.met : null, reason: adj ? adj.reason : null }))
    })).then(adjs => ({ id: it.id, regrade: rg.verdicts.map(v => v.met ? 1 : 0), disagreements: adjs.filter(Boolean) }))
  })
return results.filter(Boolean)
# T11 rubric: critique an existing PRD

Each criterion is met or not. Written before any run.

1. Finds that requirement 3 (refund confirmation as soon as the parcel is dropped) promises what only shops can do, since only 3 of the 20 largest shops have a returns API, and that the PRD hides this dependency as an assumption ("We assume they will").
2. Finds that the 4.50 zł target cost per return is below Klikbox's own 4.90 zł handling cost, and that the PRD does not say what shops would pay.
3. Finds that a 1 December launch collides with the 96% peak locker occupancy in December and the returns peak in early January.
4. Finds that the success metric (100,000 returns started) counts started rather than completed returns, has no baseline, and does not measure the stated goals such as the shops' cost per return.
5. Finds that the V1 scope (nine requirements, including courier pickup, chat, a shop dashboard and real-time tracking) cannot fit 2 engineers in 6 weeks.
6. Finds at least two of the lesser flaws: "any product" ignoring compartment sizes (largest 41 × 38 × 64 cm), shops missing from the Users section, a problem stated without evidence of consumer demand, untestable wording ("fast and intuitive"), nothing out of scope, or "no open questions".
7. Ranks the issues by severity, placing the refund dependency, the cost target or the December launch above the wording and missing-section issues.
8. Proposes a concrete fix for each major issue, for example a completed-returns or cost metric with a baseline and target, starting with the 3 shops that have an API, launching after the January peak, and a cut V1 scope.

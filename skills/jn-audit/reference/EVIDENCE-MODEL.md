# Evidence model

Evidence is a vector, not a ladder. Use the minimum dimensions necessary for the claim; mark irrelevant dimensions N/A and missing ones UNKNOWN. Do not collapse them to a numeric score.

| Dimension | Question | Typical evidence |
| --- | --- | --- |
| Authority | What is required, allowed or out of scope? | Accepted contract, decision, current upstream specification; intent and authority status |
| Implementation | What does the actual path do? | Frozen source, callers, state transitions, locks, error paths |
| Runtime witness | What actually happened under specified conditions? | Reproducer, logs, exit codes, trace; distinguish current execution from reported historical results |
| Oracle adequacy | Would evidence reject a relevant broken implementation? | Fault injection, mutation, negative control, distinguishing assertion |
| Correspondence | Does the test/model/fixture represent the production mechanism claimed? | Mapping of paths, events, state, environment and assumptions |
| Provenance | Which artifacts and environment produced the evidence? | SHA, loaded module/binary, command, dependency versions, workload |

For a material finding: claim; scope; authority; source-backed mechanism; legal trigger/counterexample; applicable evidence dimensions; limitations; confidence; disposition. Static proof can establish a defect without runtime reproduction if the argument is sufficient; do not invent a witness. A failing harness may be a test defect rather than a production bug. For a claim of absence or completeness, define the examined universe and excluded cases. Negative findings are bounded by their scope.

Use verdicts CONFIRMED, SUPPORTED, CANDIDATE, REFUTED, INCONCLUSIVE as appropriate, with rationale. Classification (product defect, test gap, model drift, misuse, environment, design boundary) is separate from verdict. A historic confirmed defect is not automatically a current defect.

A quoted issue, green CI or maintainer statement is reported evidence, not an execution performed in this session. Preserve version, uncertainty and authorization. Do not make historical remediation a current PR blocker unless the current scope and evidence justify it.

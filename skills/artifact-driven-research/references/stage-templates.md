# Stage templates

All artifacts carry the header and stable IDs defined in artifact-contract.md. Use these headings as a minimum, not as prose to fill mechanically. Each artifact ends with Review verdict, Limitations/open questions, Revision notes, and Next action. Provide a compact explanatory example, diagram or table when it helps the reader understand a model or choice; label synthetic examples.

## P0 — Brief

- Motivation and originating question (Q IDs)
- Stakeholders, goals, non-goals, constraints, existing materials
- User-confirmed versus assumed decisions
- Expected outputs, scope and workspace authority

## P1 — Problem map

- Domain inventory and task/object/lifecycle map
- Coverage matrix: dimension | why it matters | example/counterexample | state | source or next inquiry
- Adjacent fields and competing framings
- GAP records: consequence, uncertainty, priority and resolution/deferral
- Search questions handed to P2; stopping rationale

## P2 — Evidence review

- Search questions, date, sources/databases, exact queries, filters and selection limits
- Evidence ledger: E ID | bibliographic identifier/URL/version | locator/access | finding | relevance | limitations/conflicting evidence
- Thematic map: established knowledge, alternatives, contradictions, plausible gaps
- Implications for P1/P3 and unsearched areas
- Do not call a targeted scan a systematic review unless the protocol and execution support that claim.

## P3 — Problem formulation

- Domain entities, task abstraction, boundaries and definitions
- AS records: assumption | justification | consequence if false | test/owner
- RQ records: question | motivation | evidence | observable/falsifier
- Requirements and invariants versus hypotheses, non-goals
- Minimal running example and adverse example

## P4 — Design space

- Questions with O options (including baseline), C criteria and hard constraints
- Comparable option matrix: mechanism | benefits | costs | constraints | evidence | uncertainty
- Tradeoffs, failure cases, dominance only where defensible
- Experiments that would change the ranking; candidate recommendation, not approval

## P5 — Decisions and review

- Independent challenge or explicitly labeled self-review
- D records: question | alternatives | chosen/proposed option | criteria | evidence/assumptions | rationale | decision owner | status | reversal conditions
- Rejected alternatives and retained dissent
- Decision statuses: proposed, user-approved, rejected, deferred, superseded
- Items requiring explicit user authorization

## P6 — Specification

- Scope, use cases, boundaries and architecture/model
- R records: requirement | origin Q/D | normative condition | acceptance test | dependency
- Interfaces/state/error and edge-case behavior as applicable
- Examples, exclusions, risks and unresolved choices
- Separate engineering acceptance from research evaluation

## P7 — Validation

- Claims and T records: hypothesis/requirement | baseline | fixture/data | procedure | independent oracle | metric | failure threshold | confounders
- V records for performed tests: test ID | actual conditions/version | observed result | reproducibility | limitations | verdict
- Planned/not-run/blocked versus actual pass/fail/inconclusive
- Negative evidence, threat analysis and next experiment

## P8 — Synthesis

- Motivation, problem, evidence, chosen or competing approach
- What was actually produced and demonstrated
- Evaluation results and limits; unresolved questions and decision status
- Claim-to-artifact links, revision snapshot and next action
- Tailor narrative to target (PRD, paper outline, design report), without changing facts.

## Example handoff (synthetic)

A01@1 assumed a monitoring UI mostly displays continuous sensor values. A02@1 found literature on binary matrices, categorical states and event sequences; a synthetic diagnostic task exposed command/feedback distinctions. A01@2 adds discrete and temporal state as open dimensions. Mark A03@1 and descendants relying on the old framing stale. Re-formulate the problem before changing a previously accepted spec. This is an example of revision behavior, not evidence of an actual study.

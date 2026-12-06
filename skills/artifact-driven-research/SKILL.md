---
name: artifact-driven-research
description: Explore, formulate, and evaluate complex research or design problems across sessions using persistent, linked Markdown artifacts. Use for open-ended research, design-space exploration, literature-grounded PRDs, architecture investigations, or when a discussion keeps revealing missing dimensions. Produces a reviewable document at each stage and a traceable synthesis; not for routine questions or implementation-only tasks.
metadata:
  origin: hoooo.org
  version: "0.1.0"
---

# Artifact-driven research

Turn an evolving question into a coherent, reviewable chain of research artifacts. Optimize for discovering important omissions and making justified decisions, not for filling templates or maximizing document count. Keep product decisions separate from unvalidated research claims.

## 1. Establish the workspace and mode

- Identify the user's goal, deliverable, existing documents, permitted workspace, and evidence-access limits. Inspect existing artifacts before creating new ones. Never expose private project material to external search, public repositories, or other services without permission.
- Use the user's existing research directory; otherwise default to `docs/research/<topic-slug>/` in the authorized project. Do not overwrite unrelated files. If there is no writable workspace, provide complete, named Markdown artifacts and state that they were not persisted.
- On a new project create a living `README.md` and `00-brief.md`. On resume read the README, the current artifact and its declared inputs; check for changed upstream versions before relying on conclusions.
- Read [artifact contract](references/artifact-contract.md) before writing. Read [stage templates](references/stage-templates.md) for the active stage. Use [method notes](references/methods.md) when choosing an exploration or evaluation technique.
- Default to one substantive stage per discussion, persisting its output and updating the mainline before offering the next step. If the user requests an end-to-end pass, execute as many stages as evidence and authorization allow, in dependency order. Do not silently approve a decision for the user. For a narrow question, combine stages into one artifact with explicit section-level IDs and gates; retain the trace chain. For retrospective work, recover known decisions and evidence rather than pretending earlier stages were performed.

## 2. Work through the artifact graph

Stages are dependencies, not a mandatory waterfall. The P1/P2 loop is bidirectional; publish a new revision when discoveries change the framing. P7 planning can precede P6; actual evaluation requires the specified candidate. P8 can be a provisional synthesis at any point.

| Stage | Artifact | Required work and exit gate |
| --- | --- | --- |
| P0 | 00-brief.md | State context, desired outcome, stakeholders, boundaries, existing assumptions, constraints and unresolved choices. Distinguish user requirements from agent defaults. Gate: goal and scope identifiable. |
| P1 | 01-problem-map.md | Independently scan domain, neighboring disciplines, data/objects, tasks, lifecycle, constraints, uncertainty, human factors, failure modes and evaluation. Record discovered dimensions, not just a generic checklist. Gate: exclusions and remaining blind spots visible; no claim of exhaustive coverage. |
| P2 | 02-evidence-review.md | Search for surveys, taxonomies, standards, primary studies, counterexamples and established alternatives. Log queries, dates, scope, inclusion/exclusion, exact source identifiers, access level and claim-specific evidence. Feed missing dimensions back to P1. Gate: material claims sourced or explicitly unsupported; limitations visible. |
| P3 | 03-problem-formulation.md | Define objects, tasks, boundaries, assumptions, research questions or engineering objectives, invariants, observables and falsifiers. Distinguish requirements from hypotheses. Gate: problem testable or explicitly blocked; no unearned novelty claim. |
| P4 | 04-design-space.md | Generate materially different options including status quo and simpler alternatives. Compare via question/options/criteria; separate hard constraints from objectives and preferences. Include counterexamples, tradeoffs and uncertainty. Gate: alternatives comparable against the same tasks and evidence; no manufactured scores. |
| P5 | 05-decisions.md | Challenge the formulation and candidates; record rejected options, dissent, evidence and reversal conditions. Separate agent recommendation from user approval. Gate: explicit decision status; unresolved consequential choices remain proposed or blocked. |
| P6 | 06-specification.md | Derive requirements, interfaces, constraints, scenarios and acceptance criteria from decisions; document out-of-scope items. Gate: each material requirement traces to a decision or original requirement; proposals stay labeled. |
| P7 | 07-validation.md | Define baselines, fixtures, independent oracles, measures, failure criteria and confounders before tests. Record actual runs separately from plans; include negative and inconclusive outcomes. Gate: verification claims backed by results, otherwise planned/not-run/blocked. |
| P8 | 08-synthesis.md | Compose a coherent report/PRD/research narrative from current upstream records; reconcile contradictions and expose open questions. Gate: no new unsupported conclusions; upstream revisions, decision status and validation limits explicit. |

## 3. Explore without anchoring on the initial answer

For P1/P2/P4, start with separate lenses before merging results: domain practitioner and user tasks; data/state and system boundaries; adjacent disciplines and competing abstractions; failure, safety and uncertainty; measurement and implementation economics. Adapt lenses to the domain. If independent agents are available, give them separate questions and independent starting assumptions, then reconcile. Otherwise perform separate passes and label them as such; do not claim independent agent review.

For each lens ask what changes the problem definition, not just how to improve the current solution. Seek examples where the proposed abstraction breaks, overlooked populations or workload regimes, missing categories, and null/simple alternatives. When sources are unavailable, record search gaps and avoid asserting literature coverage. Reopen P1/P3 if evidence changes the problem; do not merely append contradictory paragraphs to the final report.

Use coverage states: supported, discussed-unverified, open, excluded-with-reason. Prioritize omissions by consequence, uncertainty and cost to resolve; state why further exploration is deferred. Never equate a long list with completeness.

## 4. Persist, review, and hand off

After every completed discussion stage:

1. Write or revise its Markdown artifact, including evidence, assumptions, stable IDs, upstream revisions, review verdict and next questions. Save even if the verdict is blocked or inconclusive.
2. Check the artifact against its exit gate and the artifact contract. Update the README index, narrative and dependency status. If an upstream semantic change occurs, mark affected transitive dependents stale until reviewed; keep prior content and approval history visible. Do not silently propagate changes to approved specifications.
3. Report saved paths, one-paragraph conclusion, gate verdict, important blind spots and recommended next stage. A blocked upstream gate permits explicitly provisional drafts, not accepted downstream claims.
4. Ask for a consequential decision when needed, or proceed within the scope already authorized. Never treat a request to explore as approval to implement, publish, or claim validated results.

For review, inspect the actual saved artifacts and trace links rather than judging prose length. The mainline must be reconstructible from the source documents without relying on chat memory. Do not claim automated graph validation unless an actual validator ran; the default contract is a manual, portable check.

## 5. Optional capability routing

If installed and relevant, use `grill-me` for focused clarification/challenge, `semantic-extraction` for extracting domain models, or `interactive-technical-explainer` for a testable demonstration. Other literature, architecture, or evaluation skills may supply a stage's content. Their output still needs the artifact contract. Do not install dependencies, assume skill availability, or delegate away ownership of the mainline.

Finish with the smallest next useful action; no requirement to finish a paper, PRD, or implementation in one turn.

# Artifact contract

## Workspace and authority

The project README is a derived navigation and narrative document, not a second authority for research facts. The stage artifacts own the records they introduce. Existing user-approved specifications and original evidence retain their authority. Imported documents may be indexed rather than duplicated; record their path, revision and scope.

Default layout:

    README.md
    00-brief.md
    01-problem-map.md
    02-evidence-review.md
    03-problem-formulation.md
    04-design-space.md
    05-decisions.md
    06-specification.md
    07-validation.md
    08-synthesis.md

Create only artifacts needed for the current work. Split a large stage into subdocuments with distinct artifact IDs and explicit inputs. Combine small stages with explicit sections and separate gate verdicts. The README indexes existing and planned artifacts; planned files are not claimed to exist.

## Header and lifecycle

Use this Markdown header or equivalent YAML frontmatter; the field semantics are normative, not the serialization:

    Artifact: A03
    Revision: 2
    Stage: P3
    Status: proposed
    Inputs: A00@1, A01@2, A02@1
    Review: conditional — missing operational evidence
    Updated: YYYY-MM-DD

Artifact IDs are stable, scoped to the workspace. Increment the revision on semantic changes (including evidence, assumptions, conclusions, or decision status); record a short change note. Formatting-only edits may keep revision. Use Git history if available; otherwise preserve superseded decision text and revision notes in the artifact. Never fabricate a prior revision or commit.

Status values: draft, proposed, accepted, blocked, stale, superseded. "Accepted" means reviewed against the applicable gate and any required user authorization, not scientifically proven. Review verdict: pass, conditional, fail, not-reviewed, with reason. Use conditional for material missing evidence and label downstream work provisional. A user's approval and empirical verification are different fields.

Dependencies point from consumer to exact input revisions. The graph of current accepted inputs must be acyclic. P1/P2 iteration uses prior revisions or sequential updates: do not create a mutual dependency on the same current revisions. When an upstream semantic change occurs, walk all transitive dependents, flag stale ones in the README and (where writable) their headers, and preserve the old input versions. Revalidate against the new input, record impact and gate verdict, then update the dependency revision. A change judged irrelevant still needs a short reason. Do not silently mark stale work accepted. Distinguish status of a historical artifact from current usability.

## Record IDs and evidence

Keep IDs stable when meaning is unchanged; retire rather than reuse IDs when a record is replaced. Suggested prefixes:

| ID | Record | Owner |
| --- | --- | --- |
| Q | question or user need | P0/P1 |
| GAP | coverage gap | P1 |
| E | evidence source and claim locator | P2 |
| AS | assumption | P0/P3 |
| RQ | research question/objective | P3 |
| O | design option | P4 |
| C | evaluation criterion or constraint | P4 |
| D | decision | P5 |
| R | requirement | P6 |
| T | test/validation case | P7 |
| V | observed result | P7 |

For material claims record supporting/contradicting IDs and the source locator (section/page/table, code commit/path, experiment run, or user statement). Distinguish direct evidence, inference, hypothesis, user requirement and synthetic example. State access level (full text, abstract only, metadata only, unavailable) and what it supports; no invented citation or full-text claim based on a snippet. Evidence about feasibility or existence does not establish comparative effectiveness or novelty.

Example trace: Q-01 -> RQ-01 -> O-02 + C-01 -> D-01 -> R-01 -> T-01 -> V-01. E-01 may support RQ-01 and contradict O-02. Missing V-01 means R-01 is not empirically verified. Keep unresolved contradictions instead of choosing convenient evidence.

## README minimum

- One paragraph: motivation -> question -> evidence -> candidate/decision -> validation -> current outcome (omit conclusions not yet reached, mark proposals).
- Artifact index: ID, path, revision, status, input revisions, gate verdict.
- Major claim/decision trace (IDs and links), open questions, blocked or stale artifacts, latest changes, next action.
- Link to the original record; do not duplicate its entire body.

## Manual consistency audit (before reporting a stage complete)

- Every referenced ID resolves in an existing artifact or is explicitly planned; no duplicate live IDs.
- Existing files and input revisions match the index; no current accepted dependency cycles or silently stale conclusions.
- Material decisions trace to evidence, constraints and alternatives, or openly state a judgment/assumption.
- Requirements trace to decisions or user requirements; actual validation traces to a case and run result.
- Synthesis distinguishes verified, proposed, rejected, blocked, not run. No new evidence introduced only in the README.
- Evidence is scoped to what was actually accessed; confidential content remains inside its permitted boundary.

Record failures and their consequence. This is a manual protocol, not an implemented graph engine.

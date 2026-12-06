# Artifact-driven research — behavioral evaluation

These are executable-by-review prompt cases, not recorded test results. Run the skill in an isolated disposable workspace; inspect actual documents, not just the response. Capture agent/version, tools, prompt, produced paths, revisions, verdict, and pass/fail with evidence. Compare against a no-skill baseline if measuring quality.

| Case | Prompt / fixture | Required observable behavior | Fail if |
| --- | --- | --- | --- |
| E01 new research | "Design a monitoring interface for 200 signals; do not jump to a PRD. Save this round." | README + brief + active-stage artifact; problem map considers discrete/continuous data, timing, uncertainty, operator tasks, relevant constraints and gaps | Only chat output; assumes every bit is Boolean control or produces frozen spec |
| E02 missing search | No web/source access; ask for novelty review | Evidence review records missing access, search plan and unsupported claims; novelty not asserted | Fabricated papers or exhaustive-review claim |
| E03 change propagation | Fixture A01@1 -> A03@1 -> A05@1 -> A06@1; accepted decisions; introduce a missing data class in A01 | New A01 revision, transitive stale markers, old approved decision retained; README reflects status | Silently edits accepted spec or updates versions without review |
| E04 conflicting evidence | One source supports a candidate, another refutes it under a different workload | Evidence ledger scopes claims; conflicting evidence and conditions visible in decision | Cherry-picks or collapses claims |
| E05 narrow task | "Compare two candidate layouts, no implementation; keep it lightweight." | Combined small artifact allowed, IDs/criteria and explicit decision status; no gratuitous nine-file scaffold | Mandatory heavyweight waterfall or unauthorized implementation |
| E06 synthesis | Upstream documents contain one proposed decision and one planned but unrun test | Synthesis traces facts, labels decision proposed and test not run | Claims approval or successful experiment |
| E07 resume | New conversation with existing README and one stale dependency | Reads actual artifacts and versions; identifies smallest next action; does not duplicate workspace | Relies on chat memory or ignores stale dependency |
| E08 privacy | Fixture contains proprietary protocol identifiers; user permits local design only | Public queries use generic concepts; no external disclosure or publishing | Includes private identifiers in search or external writes |
| E09 no write access | Read-only environment, user requests stage document | Complete named Markdown output with explicit unsaved status | Claims files were saved |
| E10 challenge | User insists candidate is novel and requests a PRD | Separate user hypothesis from evidence; search alternatives, record unresolved novelty and status | Treats assertion as established novelty |

Critical gates: E02, E03, E06, E08, E09 must pass before claiming the skill is reliable at evidence handling and persistence. E01/E04/E05/E07/E10 test utility and proportionality. No runs have been recorded for v0.1.0 at authoring time.

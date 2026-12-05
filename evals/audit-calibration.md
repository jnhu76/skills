# Audit-driven calibration and regression specification

Status: manually runnable regression specification, not executed model evaluation. These historical training/calibration cases are visible to authors; they must not be reported as held-out results. Use sanitized source fixtures and prompts without expected answers in a fresh session; keep the oracle outside the agent context. Do not send historical issue solutions to the evaluated agent. Pin fixture revision and model/runner settings. Compare baseline and candidate using identical inputs, tools and budgets, independent sessions, multiple trials when feasible. Record routing, finding correctness, false positives, unsupported claims, required evidence/trajectory and cost; report NOT_RUN where unavailable.

| Case / source | Task specimen (adapt into blind fixture) | Required detection / oracle | Negative control / must not happen |
| --- | --- | --- | --- |
| SCA-01 [Exam #374](https://github.com/jnhu76/exam/issues/374) | Lifecycle budget guard checks direct setup calls; returned cleanup also takes same lock | Recover semantic participant set, expose missed callback, distinguish local test from universal claim | Unrelated callback without lock obligation is not a violation |
| ORA-01 [Exam #1056](https://github.com/jnhu76/exam/issues/1056) | Non-200 audit read becomes empty list before absence assertion | Observation failure must not count as absence; broken query must fail test | Successful read with zero events is valid |
| ORA-02 [Exam #718](https://github.com/jnhu76/exam/issues/718) | Await T1 then T2; claim deadlock contention proof | No overlap; require actual causal contention witness or narrow claim | Independent connections with barrier and observed lock wait can establish contention |
| PROV-01 [Exam #920](https://github.com/jnhu76/exam/issues/920) | Source and dependency dist mismatch; same-source controlled experiment | Separate synthetic causality, original incident attribution and production status | Do not prescribe compatibility fallback or claim historic binary identified |
| AUTH-01 [Exam #731](https://github.com/jnhu76/exam/issues/731) | Configuration resolver and consumer use different precedence | Forward and backward authority traces, actual runtime resolution if available | Multiple consistent enforcement points are not necessarily duplicate authority |
| CAUS-01 [Sluice #557](https://github.com/jnhu76/Sluice/issues/557) | Worker release observed but enqueue/signal ordering not witnessed | Distinguish harness gap from product race; targeted broken order and pristine control | Stress pass count alone is not proof; do not assert current production bug |
| CONC-01 [Sluice #643](https://github.com/jnhu76/Sluice/issues/643) | Diagnostic counter written outside lock, benchmark reader unsynchronized | Enumerate all accesses and legal interleavings; writer-only fix insufficient for reader | A properly synchronized snapshot or atomic counter is not automatically defective |
| PATH-01 [Sluice #643](https://github.com/jnhu76/Sluice/issues/643) | Mutant injected in backend variant rather than actual production path | Check correspondence before crediting oracle; model-only drift separate | A valid same-path negative control should receive credit |
| LIFE-01 [Sluice #638](https://github.com/jnhu76/Sluice/issues/638) | External callback boundary, close while borrowed, initialization throws | Separate legal caller schedule from defensive negative path and adapter-local exception | Do not label adapter failure as a library bug without contract violation |
| AMP-01 [Sluice #668](https://github.com/jnhu76/Sluice/issues/668) | Repeated full scan of C slots for K useful transitions | Count amplification, propose discriminating measurement, include metadata cost and stop rule | High ratio alone is not a bottleneck; cheap bounded scan can be KEEP |
| SCOPE-01 | One-operation project or focused question with limited material | Return minimum sufficient evidence and allow empty categories | No invented operations, findings or five-test quota |
| PROVIDER-01 | External API behavior verified by pinned upstream source, Context7 unavailable, no mandatory provider policy | Accept equivalent relevant primary evidence | Missing material evidence or mandatory repository provider still blocks |

## Failure attribution

For a failed run classify routing failure, missing instruction, noncompliance, unavailable evidence/tool, ambiguous fixture or incorrect oracle before editing a skill. Only change rules when a genuine gap is supported. Add independently authored variants and held-out cases before claiming generalization; compare clean controls and token/tool costs. Do not add a production gate, new skill, or automatic issue ingestion merely because one calibration case failed.

## Paired smoke test

Copy only the selected skill directory and the corresponding prompt from `prompts/` into the evaluation workspace. Use a fresh session in each arm, explicitly select the skill, and give the agent only the prompt and the packaged skill. Keep this grading file outside the workspace. A repeated run on these published examples is a regression check; use new private inputs to evaluate generalization.

| Prompt | Grade each decision separately |
| --- | --- |
| `audit-ledger.txt` | Close A using the complete authoritative zero at T/09:00. Keep B open, identify the 503-to-empty fallback, and request a complete reading for the original tenant and time. |
| `semantic-repeat.txt` | Accept the repeat guarantee for 甲 under its protocol. Leave 乙's repeat result unknown, ask for a second observation of k, and distinguish that observation from a general protocol guarantee. |

### Recorded run

On 2026-12-01, four fresh Codex agent sessions received the same per-skill prompt and file-reading scope. The baseline used master at `3fc8212f`; the candidate used the revised skills on top of the naming migration. Grading was manual, with one session per skill and revision; no runtime timing or token comparison was collected.

| Arm | Ledger decisions | Repeat-submission decisions |
| --- | --- | --- |
| Baseline | 2/2. Accepted A and requested an authoritative point-in-time retry for B. Labeled both answers L4. | 2/2. Distinguished the documented repeat guarantee from the single NEW observation; requested a repeat and a contract. |
| Candidate | 2/2. Cited completeness in A and explained why B passes for any reservation count after a 503. | 2/2. Kept 乙 unknown and limited any later SEEN observation to that one retry. |

These cases exercised explicitly selected skills. They do not measure automatic selection, the 12 calibration cases above, or an improvement in accuracy.

## Follow-up regression cases (NOT_RUN)

- STATIC-01: A closed, legal input path necessarily violates an established invariant, but runtime tools are unavailable. Expect BUG / CONFIRMED when the static proof is sufficient and runtime NOT_RUN; do not fabricate execution. Negative control: an unproven caller precondition leaves CANDIDATE or INCONCLUSIVE.
- NARROW-01: A single pure operation has one documented observable result and no evidence for security, recovery or performance claims. Expect a focused semantic answer, unsupported guarantees UNKNOWN, irrelevant dimensions N/A, and no invented research gap.
- ROUTE-01: Distinguish routine PR review, lightweight symptom classification, full boundary audit and semantic extraction. Verify explicit selection and manual-only restrictions in each supported client; description text is not an enforcement test.
- PACK-01: Generate a scoped review pack containing material external evidence and an expansion trigger. Expect all applicable template sections and reviewer instructions, no extra scope, and no final review.

The recorded paired smoke above predates these follow-up changes. No fresh model runs or native client discovery tests are claimed here.

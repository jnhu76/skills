# Test reduction and portfolio reference

Read only for explicit `tests` / `test-portfolio` focus or a material test-removal decision. The parent SKILL.md owns authorization and overall workflow.

## Test reduction and portfolio review (`focus tests` / `focus test-portfolio`)

Activate `tests` for evidence-backed removal of redundant tests/fixtures. Activate `test-portfolio` when the user asks whether **even correct, uniquely detecting tests** deserve permanent maintenance. These are different decisions: **redundant detection can be removed with equivalence evidence; unique detection can be dropped only by explicit risk acceptance**. A passing test is not inherently valuable, and line coverage is not a retention mandate. The goal is a smaller *necessary detection portfolio*, not a target deletion count.

### 1. Inventory and assign detection ownership

- Scope to the named suites, including relevant files unchanged by the PR. Inventory test files/scenarios, expensive fixtures, and overlapping unit/property/component/API/DB/E2E checks. Review bounded clusters by contract, input/state partition, failure mechanism, oracle, layer, and execution cost. State what was **not** examined; never generalize a sampled result to the whole suite.
- For each meaningful candidate, map `test → supported contract → state partition → plausible fault → oracle → detection layer/owner`. Review actual assertions and production call paths, not titles, comments, coverage numbers, or similarity scores.
- Identify the **minimum sufficient layer** for the fault. Pure domain behavior belongs near the domain; wire validation needs at least a wiring witness; SQL/transactions require real DB semantics; browser timing, navigation, session, and rendering mechanics need their real boundary when material. One authority does not erase independent enforcement points.

### 2. Challenge the reason to keep a test

Ask in order:
1. **Contract:** Is this an accepted/current requirement, an actual past regression, an independent boundary, or merely an implementation branch, speculative fallback, obsolete compatibility promise, or historical test name? An obsolete label alone does not prove the behavior is obsolete.
2. **Distinct fault:** What plausible defect can *this* test catch that retained tests cannot? Compare setup, state partition, act, oracle, environment, and timing; do not infer domination from similar code or narrower assert count alone.
3. **Impact:** Would failure cause security/authorization bypass, wrong state transition, lost/corrupted data, race, transaction violation, persistence drift, recovery failure, deployment failure, or material user harm? These typically require owned detection even when rare.
4. **Cost and placement:** Does a cheap, deterministic lower-layer test already own the logic? Is a slower integration/browser check justified by its unique composition? Does the fixture/setup create more cost than the assertion? Could parameterization or fixture consolidation remove cost without dropping detection?
5. **Maintenance value:** For *low-impact* unique detections, compare concrete maintenance/flakiness/runtime cost against likely defect detection and available upstream or broader checks. Do not pretend the detection is redundant just because it is low-value.

Apply by layer, not by universal test-count targets:
- **Unit:** Keep nontrivial transformations, state machines, decision partitions, and invariants; challenge getters, trivial forwarding/mapping, call-count mirrors, and repeated happy paths that prove only implementation.
- **Property-based:** Keep meaningful general laws, state-space/sequence invariants, and counterexamples not cheaply owned by examples; challenge generators with no actual breadth and redundant example assertions. Never require a new property-test framework merely to reduce tests.
- **Smoke:** Keep a small number of real composition/deployment/boot witnesses; challenge per-page/per-route success-only checks already owned by focused tests. A self-registered test route is not a production integration witness.
- **Component/API/DB/E2E:** Own the distinct wire, authorization, persistence, browser, or distributed mechanism. Avoid retaining the same deterministic business rule in every layer without an independently named failure mode.

### 3. Classify; do not disguise policy choices as equivalence

- `DELETE_REDUNDANT`: No **unique required** detection; identify the retained owner and show it detects the same defect/partition at a sufficient layer. Can apply with test-edit authorization.
- `CONSOLIDATE`: Merge cases/assertions or remove repeated fixture/setup while retaining every required input partition and oracle. Verify test ownership, isolation, cleanup, and concurrency before sharing state. Can apply with test-edit authorization.
- `DROP_OBSOLETE`: The behavior is demonstrably outside the **authoritative current** contract (removed or superseded). Show the contract/history evidence and assess whether the corresponding production fallback must also be removed. Do not silently change an accepted contract; product changes need separate authorization.
- `DROP_LOW_VALUE`: **There is unique detection, but retaining it may cost more than its low-impact fault risk.** Record exactly what will no longer be detected, affected boundary, maintenance/runtime cost, remaining partial signals, and risk owner. This is a **proposal, not an executable deletion** until the user specifically accepts that lost detection and repository policy permits it. Do not use for an unowned high-impact boundary.
- `KEEP_CRITICAL`: Required contract or distinct high-impact failure owner; keep even if a strict code-shape duplicate looks tempting. Tests at distinct independent boundaries may both be necessary.
- `UNPROVEN`: Contract, call graph, fault equivalence, or risk acceptance uncertain; retain pending evidence.

Classifications are about the **test asset**, not permission to weaken production behavior. Removing a non-contractual production guard and deleting its test is a separate code+test change with the Step 3 proof obligation. No unsupported state is "impossible" solely because of a TypeScript type. Do not silently drop rejection tests for public inputs, authz/tenant boundaries, time and concurrency protocols, transactions, or persistence integrity.

### 4. Apply, verify, and stop

- Apply `DELETE_REDUNDANT`/`CONSOLIDATE` incrementally when authorized. For `DROP_OBSOLETE`, first confirm contract authority; for `DROP_LOW_VALUE`, request **specific risk acceptance** separate from general edit permission. Otherwise leave the candidate unchanged and report it.
- Remove actual `it/test` cases, data rows, mock layers, and redundant fixture work; do not present turning off coverage instrumentation, renaming CI, using `skip`, broad mocks, retries, or weakened assertions as test simplification.
- Run targeted tests and proportionate cross-boundary gates. Where material, use an existing regression, deterministic negative test, or focused counterfactual to check detection ownership; no mandatory mutation campaign. Record before/after case counts, test/support-code change, comparable runtime, affected contract owners, and tests not run. Never claim the whole CI critical path improved from single-suite timing.
- **Stopping rule:** No deletion quota; stop when remaining candidates either own important faults, are not cost-effective to assess, or lack proof/authorization. For a suite-wide `NO_CHANGE`, show examined clusters and concrete comparisons; a CI-only change or superficial spot-check is not a full portfolio review.

**Review output:** For material candidates, show `file/test | contract + fault mechanism | classification | retained owner or explicit detection loss | evidence | action/approval needed`. Distinguish **safe subtraction**, **proposed risk-budget removal**, and **product-contract changes** in separate groups.


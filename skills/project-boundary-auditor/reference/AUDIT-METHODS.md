# Optional audit methods

Select by claim; do not execute every probe on every task. All are read-only by default. Any mutations, fault injection or expensive tests require authorized isolated resources; record NOT_RUN otherwise.

## Semantic closure

When a rule claims all participants, recover the semantic obligation independently of its syntax. Enumerate direct calls, wrappers, aliases, delegates, returned callbacks, error/cleanup paths and other legal entry points where relevant. Map obligation to participant to enforcement and oracle. Find a representation-changing case that preserves the obligation but evades the guard. Compare valid unrelated paths as negative controls. Report uncovered, covered, and unknown participants; never claim universal closure from one killed mutant.

## Test evidence

For each claimed proof, map contract, production path, setup/preconditions, legal fault, witness, oracle, layer and cost. Negative assertions require successful observation; a failed query or skipped test cannot establish absence. Check that actual product path and injected mutation match the stated mechanism. For concurrency, establish relevant overlap/happens-before or lock contention, not merely Promise.all, repeated loops or sleep. For formal models, map transitions and assumptions to as-built code; model-only defects are separate. Use a targeted broken arm and pristine control when proportionate; verify the broken arm fails for the intended reason. Choose the minimum sufficient layer, not the cheapest layer regardless of fidelity. For test deletion and retention policy use the simplify skill where available; unique detection loss needs explicit risk acceptance.

## Authority and provenance

Trace authority forward from inputs, precedence and resolution to semantic fact; trace consumers backward to their actual source. Distinguish configuration intent from runtime resolution. Freeze source, build artifact/module identity and actual execution command when a claim depends on runtime code; use clean and controlled mismatched artifacts only if authorized. Do not treat a synthetic reproduction as attribution of a historical incident without matching original provenance.

## Lifecycle and adjacent state

Recover owner, borrow, transfer, terminal authority, publication/observation and release. Include diagnostics, counters, logging, health and external adapter observers in the shared-state census when they share a lifecycle or synchronization boundary. Enumerate readers and writers, including indirect and benchmark callers; trace actual protection and legal interleavings. Separate adapter-local defects, unsupported input, missing contract and product defects.

## Algorithm amplification

For repeated discovery or redundant work, count inspected items per useful item, probes per relevant transition, lock acquisitions per useful operation, allocations/copies/queries per operation where applicable. State workload, denominators and zero-work handling. High amplification is a candidate, not a measured bottleneck. Compare a scan baseline against incremental state, batching or another minimal alternative only after measuring material exposure; include metadata maintenance, memory/coherence, correctness, tail latency and noise. Keep NO_CHANGE when savings do not justify extra state.

## Sources

- [Exam #374](https://github.com/jnhu76/exam/issues/374): semantic closure research proposal.
- [Exam #1056](https://github.com/jnhu76/exam/issues/1056), [#718](https://github.com/jnhu76/exam/issues/718): vacuous assertion and physical-proof calibration.
- [Exam #920](https://github.com/jnhu76/exam/issues/920), [#731](https://github.com/jnhu76/exam/issues/731): artifact and configuration authority.
- [Sluice #557](https://github.com/jnhu76/Sluice/issues/557), [#643](https://github.com/jnhu76/Sluice/issues/643), [#638](https://github.com/jnhu76/Sluice/issues/638): causal witness, adjacent state, adapter boundary.
- [Sluice #668](https://github.com/jnhu76/Sluice/issues/668): amplification research candidate, not a proven performance win.

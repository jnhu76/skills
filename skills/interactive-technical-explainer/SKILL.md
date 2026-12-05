---
name: interactive-technical-explainer
description: >
  Build verifiable interactive explanations of systems, algorithms, workflows, and physical models
  using parameter changes, state transitions, or event replay. Use when interaction reveals
  observable behavior or invariants, not for ordinary static diagrams or routine UI development.
  Prefer semantic 2D views; add 3D only when spatial reasoning benefits. Verify one vertical
  slice with independent expectations and applicable boundary cases before expanding.
metadata:
  origin: hoooo.org
---

# Build a verifiable interactive explainer

## 1. Plan the explanation

- State what the reader should be able to predict after one interaction. Pick a representative scenario, one meaningful control, a reproducible input, and an observation that can distinguish two outcomes. Write the expected outcomes before looking at implementation output. When two legal traces converge, distinguish their intermediate states or their current blocking conditions.
- Record the source, version, and scope. Label the scenario as a model, synthetic trace, recorded trace, or analytical calculation. Use specifications for intended behavior, code for behavior at a commit, and measurements for recorded conditions. Label assumptions and limitations where they affect the reading.
- Choose the visual form from the question. Use a timeline or sequence view for order, a state diagram for legal transitions, a topology or spatial view for placement, and a chart or table for quantities. Give each panel one reading task. Put the control, current outcome, and short reason where they can be read together. Keep data, relationships, status labels, and units independent of color tokens and theme.
- Reuse the project's stack and conventions. For a fresh static prototype, prefer a small TypeScript and HTML/SVG baseline. Add 3D when position or motion helps answer the question. Keep semantic controls and the main explanation usable without enhanced rendering.

## 2. Define domain, replay, and view boundaries

A stateless interactive calculation can use `solve(params) -> snapshot`; do not introduce a reducer, event log, or clock without stateful semantics. Use an event reducer or this shape for a stateful scenario:

```text
initial(params)                   -> state
step(state, params, input, dt)    -> nextState
solve(state, params)              -> snapshot
```

- Keep the public domain functions browser-independent and deterministic. Leave all caller inputs intact, including nested state. A reducer may mutate private working data after taking ownership of a copy. Supply logical time, event order, and randomness explicitly. Use seeded RNG state or precomputed draws. Document equal-timestamp ordering.
- Specify whether parameter changes preserve state, reset it, or replay it. Keep frame time, interpolation, camera, and animation speed outside the domain. Share one read-only snapshot across projections, with stable IDs and machine-readable values and units. Identify a logical position within its scenario, trace, and parameter configuration. Include the parameter configuration when matching snapshots across views or caching projections.
- For a transition enabled by several independent conditions, define one eligibility predicate. Evaluate it whenever any modeled prerequisite can change. State which other conditions are fixture assumptions. For reused storage, distinguish entity identity from slot or position and validate event identity through reuse. Derive historical labels from historical facts or a matching incarnation.
- Keep scenario-specific drawing adapters near their scenarios. Stabilize the shared interface after a second scenario exercises it.

## 3. Verify one vertical slice

1. Write a small domain test with a hand-derived result, an independent reference, or an explicit contract assertion. Exercise the normal path and the boundary exposed by the control. For a stateless calculation, use contrasting parameter inputs and boundary values rather than artificial event sequences. For time-driven models, state time advancement, event ordering and applicable numerical tolerances. Treat any demonstration trace as one example.
2. For a stateful rule with more than one legal ordering, add one constraint-preserving alternate trace that can distinguish a general rule from the demonstrated order. Assert the relevant invariant at intermediate steps, then check the stable final facts while allowing the histories to differ. For a stateful rule with one allowed order, use a meaningful boundary input and an invalid transition. If the model handles reuse or rejection, test one stale or misdirected event and verify the live entity and input state stay intact. Call the exported transition directly to test determinism and input immutability.
3. Wire the control to the domain and the snapshot to the views. Exercise the actual application controls and visible output. Correct failures and record the command, case, oracle, measured result, and limits. Expand scenarios and polish the renderer after the checks below pass for this slice.

| Check | Evidence |
| --- | --- |
| Domain | Repeat identical inputs, retain a copy of caller inputs, and verify outputs and inputs independently. Run the contrasting case and any applicable alternate sequence. Declare numerical units and tolerances before execution. |
| Cross-view | Use a real control to change the outcome. Check actual semantic labels, values, and relevant visual entity state at the matching logical position and parameters. For a spatial view inspect the rendered entity, transform, visibility, or actual render input. Capture page exceptions and console errors. |
| Visual invariance | For animation, change one view-only setting and compare domain outputs at equal logical positions. Measure the visual effect independently. For a speed multiplier, use controlled time and a path segment away from wraps, clamps, and changes in easing. |
| Visual readability | Inspect the decisive states at the default and a narrow viewport. Check that labels, legends, and controls fit, keyboard focus is visible, and the decision remains legible without relying on color alone. |
| Idle | If on-demand rendering is in scope, measure idle frame-count delta over a declared window after animations settle. |
| Dependencies | If offline delivery is in scope, test the production build in a fresh context while blocking remote resources. Exercise a parameter change and, once available, a second scenario. Report cache and runtime assumptions. |

## 4. Add rendering techniques when needed

- Prefer SVG/HTML for crisp labels and logical relationships. Use an orthographic scene for position and occupancy when useful. Separate surface meshes, selection targets, and flow markers. Use instancing for many repeated markers and define what the movement represents.
- Start with a readable default renderer. For post-processing, check color and normal/depth targets, alpha conventions, resize behavior, and browser fallback. Render when invalidated or while animation is active. Keep thumbnail work independent of initial readiness and dispose of render targets and blob URLs when replaced or removed.
- Ship runnable source, the scenario fixture, and exact replay and test commands, including from a fresh checkout. Report passed, inapplicable, and unverified checks separately. Scope model claims to the exercised rules and assumptions. A screenshot documents appearance. Runtime assertions establish behavior within the cases they exercise.

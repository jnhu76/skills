---
name: project-boundary-auditor
description: >
  Audit a software project or subsystem against actual contracts, implementation boundaries,
  and architectural fit. Use for evidence-backed boundary investigations, adoption decisions,
  or upstream contribution planning; not routine PR review or lightweight classification of isolated symptoms.
metadata:
  origin: hoooo.org
disable-model-invocation: true
---

# Project Boundary Auditor

## Purpose

This skill helps determine whether an observed behavior in a software project is a bug, design boundary, feature gap, documentation gap, environment issue, misuse, technical debt, architectural mismatch, contribution opportunity, or security-sensitive issue.

The goal is not to summarize the project, but to understand its real contract, failure modes, extension boundary, and contribution path.

---

## When to Use

Use for project/subsystem boundary investigations, including a concrete symptom when resolving it requires contract or implementation investigation. For lightweight classification of an isolated symptom, prefer `bug-or-boundary` if available; ordinary PR review is out of scope.

---

## Core Principle

```
违反已有契约 = bug
超出现有契约 = 设计边界
合理但未实现 = 功能缺口
实现了但没写清楚 = 文档缺失
能跑但抽象别扭 = 设计债
OS/权限/依赖/版本失败 = 环境问题
调用方式不符合项目设计 = 误用
```

Separate: user expectation, docs commitment, config/schema hints, code support, test coverage, runtime behavior, maintainer intent.

Do not treat README claims as verified facts.

---

## Evidence and scope

Default to read-only analysis; an audit is not permission to repair, publish, or change the project's contract. Respect repository authority and the user's scope. Pin the revision and distinguish historical reports from current observations.

For each material judgment, record applicable dimensions independently (see [Evidence Model](reference/EVIDENCE-MODEL.md)): normative authority, implementation path, runtime witness, oracle adequacy, correspondence, and provenance. Separate confidence from evidence type; distinguish observed, inferred, reported, and not checked. No numeric evidence hierarchy: maintainer intent cannot prove implementation, and a passing test cannot prove its own sensitivity.

Choose the smallest workflow that answers the question. A focused issue does not require a full project census. If the claim is universal or concerns verification, use the applicable probe in [Audit Methods](reference/AUDIT-METHODS.md). Load only the relevant subsection.

## Classification Rules

### Bug

A bug is a violation of a supported contract or established invariant under a legal input, state, or execution schedule. Establish the violation with sufficient static reasoning, runtime evidence, or both; runtime reproduction is not universally required. Record NOT_RUN when not executed. When evidence is insufficient, report CANDIDATE or INCONCLUSIVE rather than a confirmed defect.

Internal contradictions (for example a broken invariant, unsafe fallback, or mismatched serialization) are candidates; show the actual violated obligation and legal trigger before confirming.

### Design Boundary

The project clearly does not attempt to support the behavior. The absence is intentional or follows naturally from the project model.

### Feature Gap

Reasonable need that the project does not currently implement. Does not automatically mean bug.

### Documentation Gap

Code supports something but docs do not explain it.

### Environment Issue

Failure depends on OS, filesystem, shell, permissions, dependency version, runtime, container, network, or database behavior.

### Misuse

User is using the project against its documented model.

### Technical Debt / Design Smell

Behavior works but abstraction is unstable, overly coupled, hard to extend, under-tested, or hard to reason about.

### Security-Sensitive Issue

Involves secrets, encryption keys, auth, permissions, sandbox escape, RCE, unsafe deserialization, sensitive data exposure, credential leakage. Must be disclosed privately first.

---

## Analysis Workflow

Select only the steps needed for the user's question. The full workflow is for broad project audits; skip irrelevant steps without inventing entries.

### Step 1: One-Sentence Positioning

Write: 这个项目本质上是 ______，不是 ______。

**Completion criterion**: A single sentence that distinguishes the project from nearby but incorrect categories.

### Step 2: Extract Core Abstractions

Identify main concepts. Classify as: core abstraction / secondary / missing / accidental.

**Completion criterion**: Table with abstraction, status, supporting evidence, and notes.

### Step 3: Contract Map

Create: Explicitly promised / Implicitly supported / Not promised / Ambiguous.

**Completion criterion**: Classify applicable commitments; an empty or unknown category is valid. Never invent an entry.

### Step 4: Capability Map

Table: Capability | Docs | Config | Code | Tests | Runtime | Judgment.

**Completion criterion**: Each material judgment identifies its supporting evidence and missing evidence; independent corroboration is required only where the claim or risk warrants it.

### Step 5: Trace the Main Flow

Describe the main operation as a trace. Then ask where missing abstractions would fit.

**Completion criterion**: A diagram of the main flow, with fit analysis for each missing abstraction.

### Step 6: Boundary Tests

Suggest tests that reveal real boundaries. See `reference/BOUNDARY-TESTS.md` for template lists.

**Completion criterion**: Identify the smallest set of tests that distinguishes the material boundary claims, or explain why none is needed or feasible.

### Step 7: Classify Observed Issues

For each issue: claim, scope, observed or inferred behavior, expected behavior, classification, verdict, applicable and missing evidence, confidence, reasoning, next action.

**Completion criterion**: Every user-reported issue classified where supported, with a separate verdict, supporting evidence, confidence, and explicit unknowns.

### Step 8: Fit for User's Goal

State user's goal explicitly. Map requirements to fit (yes/partial/no).

**Completion criterion**: Requirements table complete with what's missing.

### Step 9: Extension Judgment

Classify extension strategy: use as-is / configure / patch / wrap / fork / redesign.

Rule: Missing option = configure/patch. Missing module = patch/wrap. Missing abstraction = fork/redesign. Conflicting worldview = redesign.

**Completion criterion**: Recommend a strategy with rationale, or report INCONCLUSIVE when the required evidence is unavailable.

### Step 10: Contribution Plan

Use when the user wants to contribute upstream. For every issue, decide disclosure classification, PR slicing, first PR recommendation. See `reference/CONTRIBUTION-PLANNING.md`.

**Completion criterion**: Recommend a first PR only if contribution is requested and justified; otherwise stop with NO_CHANGE or an evidence-gathering action.

---

## Important Rules

- Do not confirm a bug without evidence of the violated contract or established invariant and a sufficient argument for the violation.
- Do not treat README claims as verified facts.
- Separate user expectation from project commitment.
- Prefer concrete reproduction steps over opinions.
- Do not recommend public disclosure for security-sensitive issues.
- Do not claim runtime verification unless actually reproduced.
- Prefer small, reviewable, reversible PRs for upstream contribution.

---

## Reference Files

| File | Content |
|---|---|
| `reference/CONTRIBUTION-PLANNING.md` | Security disclosure, patchability, first PR rules |
| `reference/BOUNDARY-TESTS.md` | Generic and domain-specific boundary test lists |
| `reference/OUTPUT-FORMAT.md` | Full report template with all sections |
| `reference/EVIDENCE-MODEL.md` | Independent evidence dimensions and verdict rules |
| `reference/AUDIT-METHODS.md` | Optional semantic closure, test evidence, authority, concurrency and amplification probes |

---
name: semantic-extraction
description: >
  Extract semantic models of technical systems, papers, protocols, and APIs through operations,
  objects, states, observable effects, and guarantees. Use for explicit semantic modeling,
  invariant analysis, or research-gap discovery; not ordinary summaries, general Q&A, or routine implementation.
metadata:
  origin: hoooo.org
disable-model-invocation: true
---

# Semantic Extraction Skill

## Purpose

This skill helps transform a vague technical topic, feature-rich system, paper idea, benchmark, or engineering design into a clear semantic model.

The goal is to identify:

```text
operation × condition/state × object/context → observable behavior / guarantee / cost / violation
```

---

## Core Principle

A feature answers: "What can the system do?"
A semantic model answers: "Under what conditions, when this operation is applied to this object, what behavior is guaranteed, allowed, denied, persisted, rolled back, observed, or violated?"

A research gap appears when a claimed feature has hidden preconditions, a guarantee changes under different workloads, an operation has ambiguous behavior, a trade-off is not measured, or a semantic dimension is not captured by existing APIs/benchmarks.

---

## Required Output Style

Produce structured analysis in Chinese unless the user asks otherwise. Choose a focused answer for a narrow question; use the following sections only as applicable for a full semantic model. Empty dimensions are valid; never manufacture primitives, states or gaps to meet a quota.

1. 第一性目标
2. 基本操作
3. 操作对象
4. 状态 / 阶段 / 条件
5. 可观察效果
6. 语义分类
7. 规则 / 不变量 / 保证
8. 权衡面
9. 敏感变量与非敏感变量
10. 科研缝隙 / 研发缝隙
11. 可执行实验
12. 最小结论

---

## The Six-Step Semantic Extraction Method

### Step 1: Identify First Principles

Ask: Why does this system/mechanism need to exist? What value does it provide that the simpler baseline does not? What would happen if we removed it?

Common first-principle forms:

| Domain | First-principle goal |
|---|---|
| Sandbox | 最小权限下保留最大任务能力 |
| Database index | 在更新成本与查询效率之间压缩搜索空间 |
| PMem | 在持久性语义与内存式访问之间做权衡 |
| Runtime | 把资源调度、并发、等待、错误恢复变成可控抽象 |
| IO API | 把阻塞/异步/backend 差异隐藏或显式化 |
| Benchmark | 隔离变量，测出机制对行为的影响 |

Convert generic words ("performance", "security") into observable questions.

**Completion criterion**: State the goal or baseline distinction when supported and relevant; for a narrow behavior, do not invent a broader purpose.

### Step 2: Identify Basic Operations

Find the smallest repeated actions. Operations should be verbs. If an operation hides many actions, split it.

Examples: read/write/execute for sandbox; point lookup/range scan for database; spawn/await/block for runtime.

**Completion criterion**: Identify all relevant primitive operations at the chosen scope; justify the decomposition, not a count.

### Step 3: Identify Objects and Resources

The same operation has different meaning on different objects. Build a table: Operation | Object | Semantic meaning.

**Completion criterion**: Identify operation-object pairs that change semantics; one or none is valid if supported.

### Step 4: Identify States, Stages, and Conditions

Semantic differences appear under state changes. Ask: When does the same operation become legal, illegal, expensive, unsafe, or meaningless?

**Completion criterion**: Identify relevant state-dependent distinctions, or explain why the operation is state-independent or unknown.

### Step 5: Identify Observable Effects

Semantics must land on evidence. Ask: What can we observe from outside the mechanism?

If no observable effect can be defined, the semantic claim is probably too vague.

**Completion criterion**: For each operation, cite its observed or specified effect. When the evidence gives no outcome, identify what observation would resolve it.

### Step 6: Define Rules, Guarantees, and Violations

Describe applicable behavior (for example allowed, denied, persisted, ordered, or retried). Distinguish a specified guarantee from an isolated observation; missing or irrelevant dimensions are valid.

**Completion criterion**: State supported conditional guarantees where identifiable; mark unestablished guarantees rather than inventing them.

---

## Semantic Classification Table

Load [TAXONOMY.md](reference/TAXONOMY.md) when examples of operations, objects, states, effects, or semantic categories help classification. Treat examples as prompts, not required dimensions.

---

## Research Gap Patterns

See `reference/GAP-PATTERNS.md` for common patterns (feature exists but semantics unclear, API exists but guidance missing, strong claim depends on hidden substrate, benchmark measures outcome not mechanism, learning from traces, cross-backend equivalence).

---

## Output Templates

For a structured report, see [OUTPUT-TEMPLATES.md](reference/OUTPUT-TEMPLATES.md). For a full analysis or material uncertainty, use [CHECKLIST.md](reference/CHECKLIST.md) as a pre-delivery self-check; a narrow question does not require every dimension.

---

## Quality Bar

A good semantic extraction should:
- Distinguish feature from semantic guarantee.
- Identify operations, objects, states, and effects.
- Express supported rules as `condition → behavior`. When the material establishes no rule, report the unknown and the observation needed to resolve it.
- Identify hidden assumptions and substrate dependencies. For a universal rule or guard, trace semantic participants across direct calls, wrappers, callbacks, cleanup, aliases and independent entry points; distinguish actual coverage from examples and seek a representation-changing counterexample. A locally passing test does not establish semantic closure.
- Separate safety, performance, compatibility, and recovery semantics.
- Report research or engineering gaps when supported.
- Suggest experiments with controlled variables.

A weak semantic extraction usually:
- Lists features only.
- Uses vague words ("secure", "fast", "robust") without observable metrics.
- Does not distinguish object types.
- Ignores state/stage.
- Has no failure or violation cases.
- Cannot produce an experiment.

---

## Reference Files

| File | Content |
|---|---|
| [TAXONOMY.md](reference/TAXONOMY.md) | Operations, objects, conditions, effects and semantic classification |
| [CHECKLIST.md](reference/CHECKLIST.md) | Applicable-dimension and evidence self-check |
| `reference/GAP-PATTERNS.md` | Research gap patterns + trade-off/sensitivity analysis |
| `reference/OUTPUT-TEMPLATES.md` | Short and full report templates |

# semantic-extraction skill

This Claude skill extracts semantics from technical systems, papers, benchmarks, APIs, runtimes, databases, storage systems, sandboxes, and agent workflows.

## Install

For Claude Code, copy this directory to one of the following locations. The packaged `disable-model-invocation: true` preserves manual-only invocation in supporting clients; see [invocation compatibility](../../MIGRATION.md#invocation-compatibility).

```bash
.claude/skills/semantic-extraction/
```

or:

```bash
~/.claude/skills/semantic-extraction/
```

## Use

Ask Claude:

```text
/semantic-extraction Analyze this system and find research gaps.
```

Example:

```text
/semantic-extraction 分析 CubeSandbox：
1. 抽出第一性目标
2. 基本操作
3. 对象/状态/effect
4. 语义规则
5. 权衡面
6. 科研缝隙
7. 最小实验
```

## Core formula

```text
semantic = operation × object × state/condition → observable behavior / guarantee / violation / cost
```

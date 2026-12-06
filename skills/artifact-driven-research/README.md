# Artifact-driven research

面向持续多轮的科研、产品研究与复杂工程设计。每次讨论形成一份可独立审查的 Markdown 产物，所有产物通过依赖、证据、决策和验证记录连接成一条主线。适合反复发现新维度、需要查新或希望从工程实践提炼科研问题的工作；不适合简单问答或已经明确的实现任务。

## 调用示例

> 使用 artifact-driven-research。研究如何表达和操作大量离散设备状态。先进行开放世界问题探索与文献扫描，每轮保存文档；不要急于冻结方案。将工作区放在 docs/research/discrete-state/，保留未解决的问题并维护主线。

> 使用 artifact-driven-research 继续 docs/research/discrete-state/。读取已有文档，检查上游变化，先处理最重要的未覆盖问题。

> 使用 artifact-driven-research 审查当前研究工作区。只检查证据、依赖版本、决策和验证的追溯一致性；不要自动修改已批准的规范。

## 产物

P0 Brief → P1 Problem Map ↔ P2 Evidence Review → P3 Formulation → P4 Design Space → P5 Decisions → P6 Specification → P7 Validation → P8 Synthesis。允许回溯、并行探索、拆分、缩减和提前生成临时综合文档。README 是主线索引，不是另一份事实源。

- [执行说明](SKILL.md)
- [产物契约](references/artifact-contract.md)
- [阶段模板](references/stage-templates.md)
- [方法论及来源](references/methods.md)
- [评估用例](../../evals/artifact-driven-research.md)

默认不需要外部工具、脚本或其他 Skill；文献检索和文件写入依赖运行环境能力。没有工具时应明确说明限制。首版只有人工追溯检查协议，未实现自动依赖图引擎，也未经过真实项目效果实验。

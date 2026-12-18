# Skills Index

## Skill List

| Skill | 用途 | 适合场景 |
|---|---|---|
| `pragmatic-inference-trainer` | 中文语用推理训练：字面含义、语境、交际意图与证据校准 | 每日训练、真实对话解读、职场沟通与自然回应 |
| `artifact-driven-research` | 按阶段生成可追溯的研究和设计文档 | 科研查新、复杂问题探索、持续设计空间分析 |
| `interactive-technical-explainer` | 构建可验证的交互技术图解，按需引入 3D | 需要用参数、状态变化或重放解释系统、算法与不变量时 |
| `bounded-review-context` | 请求代码审查前生成 scoped Review Context Pack | PR/diff 准备进入 code review 前 |
| `construction-kickoff-supervisor` | 实现前把 Job Card 转成 TDD-ready Job Pack | 长计划准备交给 TDD agent 前 |
| `/grill-me` | 路由模糊想法或已有计划到合适的质询流程（来源：[mattpocock/skills - grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)） | 想法模糊（→ clarifying）或已有具体设计待挑战（→ grilling） |
| `project-boundary-auditor` | 分析软件项目真实边界、契约、bug、缺口 | 判断项目能否作为基础、是否适合 patch/wrap/fork |
| `bug-or-boundary` | 快速判断现象是 bug、边界、缺口还是误用 | 判断具体现象是否值得提 issue |
| `company-generation-screener` | 用中国产业代际框架分析公司 | 分析上市公司/非上市公司投资价值 |
| `sandbox-gap-finder` | 从第一性原则审查 sandbox 系统找 R&D 缝隙 | 审查 microVM、Docker、gVisor、Firecracker 等 |
| `semantic-extraction` | 从技术系统、论文、API、运行时提取语义 | 分析系统并发现研发缝隙、设计实验 |
| `english-vocab-card-builder` | 从英文文章生成可复习词卡和 Anki TSV | 阅读文章后整理生词 |
| `english-sentence-pattern-miner` | 从英文文章提炼可迁移句型 | 作文、看图写话前积累句型 |
| `english-listening-chunk-trainer` | 分析听力稿 chunk、弱读、连读、重音 | 听不清自然语速时 |
| `english-output-feedback-coach` | 批改基于生词、词块、句型的英文输出 | 写完作文、看图写话、复述后 |
| `cpp-core-standards` | C++ Core Guidelines 编码标准 | 写、审查、重构 C++ 代码 |
| `cpp-concurrency-guidelines` | 多线程 C++ 正确性指南 | 线程、任务、工作池、同步设计 |
| `cpp-concurrency-performance` | 多线程 C++ 性能优化 | 可扩展性、吞吐量、尾延迟、争用分析 |
| `cpp-lock-free` | 无锁 C++ 与高级原子内存序 | CAS、内存回收、线性化点、弱序推理 |
| `simplify` | 保持行为等价的代码减法审查：减少重复与过度防御 | 功能修复后、PR 评审或已工作代码的局部重构 |
| `pharma30days` | 近 N 天医药/生物科技新闻研究 | 周报监控创新药公司 |
| `writing-coach` | 有状态的写作教学，用 Markdown 工作区做连续训练 | 需要长期写作训练、作业批改、学习记录 |
| `writing-coach-simple` | 轻量分析型写作诊断和修改 | 只需一次性的草稿诊断和修改 |

## 文件约定

```
<skill-name>/
├── SKILL.md       # agent 执行说明
├── README.md      # 人类导航与调用 prompt
└── reference/     # 参考文件（字典、模板、示例，部分 skill 有）
```

## 命名规则

使用小写短横线命名（kebab-case），按能力或工作流命名；目录与 frontmatter `name` 一致。作者归属保留在元数据中，不使用个人前缀。旧调用方式见 [迁移指南](../MIGRATION.md)。

## 索引策略

skill 少的时候靠这个表格就够了。超过 20 个再考虑 registry.yaml、tags 或分类。

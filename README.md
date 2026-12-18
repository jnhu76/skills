# Agent Skill Hub

个人 Agent Skill 仓库。

旧技能调用方式见 [迁移指南](MIGRATION.md)。

## Skills

| Skill | 用途 |
|---|---|
| `pragmatic-inference-trainer` | 中文语用推理训练：言外之意、语境判断、意图识别、证据校准与自然回应 |
| `artifact-driven-research` | 开放世界研究与设计：阶段文档、证据追溯与持续主线 |
| `interactive-technical-explainer` | 构建可验证的交互技术图解，按需引入 3D |
| `bounded-review-context` | 请求代码审查前生成 scoped Review Context Pack |
| `construction-kickoff-supervisor` | 实现前把 Job Card 转成 TDD-ready Job Pack |
| `/grill-me` | 路由模糊想法或已有计划到合适的质询流程（clarifying / grilling） — 来源：[mattpocock/skills - grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) |
| `project-boundary-auditor` | 分析软件项目真实边界：bug、边界、缺口、技术债、贡献策略 |
| `bug-or-boundary` | 快速判断具体现象是 bug、边界、缺口还是误用 |
| `company-generation-screener` | 用中国产业代际框架分析公司，区分真实标的与叙事股 |
| `sandbox-gap-finder` | 从第一性原则审查 AI agent sandbox 系统，找 R&D 缝隙 |
| `semantic-extraction` | 从技术系统、论文、API 提取语义模型 |
| `english-vocab-card-builder` | 从英文文章生成可复习词卡、搭配、例句和 Anki TSV |
| `english-sentence-pattern-miner` | 从英文文章提炼可迁移句型 |
| `english-listening-chunk-trainer` | 分析听力稿 chunk、弱读、连读、重音和 shadowing |
| `english-output-feedback-coach` | 批改基于生词、词块、句型的英文输出 |
| `cpp-core-standards` | C++ Core Guidelines 编码标准 |
| `cpp-concurrency-guidelines` | 多线程 C++ 正确性指南 |
| `cpp-concurrency-performance` | 多线程 C++ 性能优化 |
| `cpp-lock-free` | 无锁 C++ 与高级原子内存序 |
| `simplify` | 证据驱动的代码简化：复用、清晰度、效率与过度防御审查 |
| `pharma30days` | 近 N 天医药/生物科技新闻研究 |
| `writing-coach` | 有状态的写作教学：用 Markdown 工作区做连续训练 |
| `writing-coach-simple` | 轻量分析型写作诊断和修改，无工作区依赖 |

## 目录结构

```
skills/<skill-name>/
├── SKILL.md       # agent 执行说明
├── README.md      # 人类导航
└── reference/     # 参考文件（部分 skill 有）
templates/
├── SKILL_TEMPLATE.md
└── SKILL_README_TEMPLATE.md
```

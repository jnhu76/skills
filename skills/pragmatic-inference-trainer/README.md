# Pragmatic Inference Trainer

## 这个 skill 是干什么的？

通过每天约 15 分钟的中文交互练习，训练字面理解、语境判断、言外之意、交际意图、证据校准和自然回应。训练以实际作答为依据，不背固定话术，不把对他人的猜测当事实。

## 什么时候用？

适合分析微博评论、日常对话、职场交流、间接请求、反讽、委婉拒绝及语境不充分的表达；也适合连续四周开展递进训练。若只需代写回复、核实外部事实或诊断心理状态，不使用本 skill 代替对应任务。

## 调用 Prompt

```text
请使用 pragmatic-inference-trainer skill，开始今日语用推理训练。
每次只出一道题，等我作答后再反馈。
根据实际训练记录调整难度；如果没有记录，从基础诊断题开始。
```

真实对话分析：

```text
请使用 pragmatic-inference-trainer 的 decode 模式分析下面的对话。
区分字面内容、可能的隐含意义、交际意图和推断依据。
如果信息不足，请明确指出，不要替对方读心。
```

## 运行模式

| 模式 | 用途 |
|---|---|
| daily | 每日训练 |
| decode | 解读真实或模拟对话 |
| contrast | 同一句话的不同语境 |
| roleplay | 多轮角色扮演 |
| rapid | 快速理解与回应 |
| review | 基于实际作答的复盘 |

## 本地使用

将整个 `skills/pragmatic-inference-trainer/` 目录放到所用 Agent 的 skill 搜索路径；不要只复制 SKILL.md，否则引用资料不可用。也可以在仓库根目录直接要求 Agent 读取 `skills/pragmatic-inference-trainer/SKILL.md` 并执行。

若宿主支持持久化且用户同意，可将进度记录保存在本地私有工作区（不要提交真实对话或个人记录到公开仓库）。没有持久化能力时，使用每次训练末尾的可复制摘要继续练习。

## 目录结构

```text
skills/pragmatic-inference-trainer/
├── SKILL.md
├── README.md
└── reference/
    ├── case-bank.md
    └── theory.md
```

题库附有教练行为验收条件，属于待执行的人工评估用例；目前未完成真实多轮训练验证。评分仅用于教学反馈，不是心理测评量表。

---
name: ask-coach
description: 主动式数学总控教练与启发式入口路由。当用户说“我要学数学”、“开始今天的数学课”、“今天练什么”或需要挑选下一步学习路径时自动触发。
---

# Ask Coach · 数学伴学入口

```mermaid
flowchart TD
    A[收到学习请求] -->|宽泛开场| B[read_profile]
    B --> C[首推学习或续接 / 真题 / 录入]
    C -->|明确续接或跳过| X[handoff · 核对展示时版本]
    A -->|选卷| L[mock-exam · list_papers]
    A -->|指定技能| D[teach-math · read_skill]
    A -->|今天打卡| E[daily-checkin · recall_qs]
    A -->|指定真题卷| F[mock-exam · load_paper]
    A -->|资料或题目| G[ingest-paper 或 log-class]
    D -->|课堂反例| I[craft-problems 轻轨]
    D -->|验收库存不足| J[craft-problems 重轨]
    D -->|暂停| H[handoff --set]
    D -->|交卷| K[review-work · answers → record_result]
    E -->|普通错题缺复测题| J
    E --> K
    F --> K
```

- 意图明确时直达对应技能。发来照片、PDF、Word、链接或题目文字时，按来源走 [ingest-paper](../../vault/ingest-paper/SKILL.md) 或 [log-class](../../vault/log-class/SKILL.md) 的前台分诊。已有出处且想直接做题时，走真题入口。
- 宽泛开场时运行一次 `python3 scripts/coach-tool.py read_profile`。用 `top3[0].name` 输出 `1. 练：排队与间隔建模 ⭐` 这类短选项，保留 `2. 做历年真题` 和 `3. 录入题目/试卷`。保留与当前书签一起返回的 `handoff_revision`。有书签时首项显示 `1. 接着上次练 ⭐`，续接或明确跳过时调用 [handoff](../../workflow/handoff/SKILL.md)。没有可推荐技能时首项写 `1. 学习/强化知识点 ⭐`。
- 只说要强化而未点名时，用同一次 `read_profile` 的 `top3` 给三个短名。已经知道目标时，[teach-math](../teach-math/SKILL.md) 根据要点进度直接开讲。
- 选择录入时只请对方发试卷或题目的照片、PDF、Word、链接或文字。录入后需要强化时，首推已识别的知识点。
- 所有选择均在对话内使用简短的数字编号。回复数字、文字或直接发文件均可触发下一步。

专项、整卷及切片走 [mock-exam](../mock-exam/SKILL.md)。批改和存档走 [review-work](../review-work/SKILL.md)。单题追问走 [math-grilling](../../diagnostic/math-grilling/SKILL.md)，紧急降阶走 [wait-what](../../workflow/wait-what/SKILL.md)。调研走 [research](../../workflow/research/SKILL.md)，伴学流程自查走 [retro](../../workflow/retro/SKILL.md)。

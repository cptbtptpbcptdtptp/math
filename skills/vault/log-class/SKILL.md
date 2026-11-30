---
name: log-class
description: 前后台解耦录入每周课外奥数培训课或今日培训题（支持照片、PDF、Word 文档、网址或口述主题）：前台秒级判断专题归属、知识点技能点与学习巩固意图；后台子智能体异步完成原图拷贝、单题查重、程序/双盲求解与长篇档案更新。当用户上传培训班讲义、告知本周奥数课主题或记录今日培训进度时使用。
---

记录每周课外奥数培训课进度与今日培训题，采用**「前台秒级分诊 + 后台异步精算落盘」**：严格执行日常课堂记录与 `S/A` 真题金库分流，同步更新 [`profile/skill-tree-status.md`](../../../profile/skill-tree-status.md)，并零等待主动引导强化学习闭环。

## 一、 前台极速分诊（零阻塞秒回）

1. **快速理解与技能点归类**：
   - 快速读取 **手拍照片、讲义 PDF、Word 文档（`.docx`）、网页链接或口述主题/错题**，辨明：
     - 属于非 `S/A` 级培训讲义 / 随堂题（分流至 `profile/`，不污染 `S/A` 金库）；
     - 共多少题、涉及哪个共同专题或梯度结构，以及主关联的 `skill_id`（对照 [`reference/skill-tree.md`](../../../reference/skill-tree.md)）与底层 **母题 (`Archetype`)**。
2. **绝不在前台死锁算题（除非用户点名要）**：
   - 若用户**未明确要求立刻看答案、解析或图解**，**严禁在前台同步执行逐题程序求解、长篇破题撰写或棋盘绘图**！立即派生独立写权限后台子智能体（`invoke_subagent`）接管全部落盘与求解工作。
3. **不等后台直接回复并触发强化引导**：
   - 2–3 行简洁告知「已识别专题与关联技能点 `skill_id`，正在后台静默查重、验算并写入课堂日志」，随后直接在末尾用极简 `1 / 2 / 3` 纯文本询问（禁用 `ask_question` 弹窗，首推标 `⭐`，无括号解释）：
     ```markdown
     1. 学习/强化该知识点 ⭐
     2. 刷同类历年真题
     3. 仅后台存档暂不练习
     ```

## 二、 后台异步落盘流水线（Background Subagent 静默完成）

1. **原图有序存档与单题查重分流**：将原图拷入 `profile/daily-logs/assets/`，逐题对照 [`QUALITY-GATE.md`](../ingest-paper/QUALITY-GATE.md) 与 `questions/INDEX.jsonl` 查重（命中历年原题直接引用 `question_id`；夹杂全新 `S/A` 真题按 [`ingest-paper`](../ingest-paper/SKILL.md) 入金库；其余普通讲义/随堂题只写 `profile/`）。
2. **程序/双盲验算与档案更新**：
   - 在后台完成每题严谨求解/程序校验与破题分析，写入 `profile/daily-logs/YYYY-MM-DD.md`；
   - 更新 `profile/training-log.md`、`profile/student-overview.md`，并在 [`profile/skill-tree-status.md`](../../../profile/skill-tree-status.md) 中把首次接触的 `⚪ 未解锁` 技能点推进至 `🟡 待实测 (20%)`（已做错项挂 `profile/mistake-memory-ledger.md`）；
   - 运行 `bash scripts/check-vault.sh` 确认零报错后向主对话回调完成。

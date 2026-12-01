---
name: ingest-paper
description: 前后台解耦录入高含金量竞赛真卷或单道真题（支持照片、PDF、Word 文档、网页链接与纯文本）：前台秒级判断真题血统、技能点归类与刷题/学习意图推荐；后台子智能体异步完成单题去重、转为干净 md + svg 资产（零原始图片/PDF 冗余）、程序双盲验算与落库（除非用户明确要求立刻看答案或图片）。当用户提供试卷/题目照片、PDF、Word、网址或要求录入真题时使用。
---

`papers/` 与 `questions/` 是全仓库最核心的**真题金库**，严禁混入低质模拟题、日常凑数练习或重复题目。共享分类与星级标尺以 [`reference/taxonomy-and-rubric.md`](../../../reference/taxonomy-and-rubric.md) 为准，原子技能点映射以 [`reference/skill-tree.md`](../../../reference/skill-tree.md) 为准。

> **前后台解耦铁律（零死锁录入）**：当用户发来试卷/题目且**未显式要求立刻看答案、解析或示意图**时，主智能体在前台只做「快速理解、归属判定、技能点归类与意图引导」，将全部重计算与写盘任务交给后台 `invoke_subagent` 异步执行，**不等后台完成即刻秒回用户**！

## 一、 前台极速分诊（约 10–20 秒零阻塞秒回）

1. **多模态接收与金库准入判别**：
   - 接收用户提供的 **照片/截图、PDF、Word 文档（`.docx`）、网页链接（URL）或纯文本**；若尚未附带资料，仅回一句“请直接发送试卷或题目的照片、PDF、Word 文档、网页链接或文字”。
   - 快速对照 [`QUALITY-GATE.md`](./QUALITY-GATE.md) 与 `papers/INDEX.md` 判定：
     - **属于 `S` 级历年正赛真卷或符合 `QUALITY-GATE.md` 白名单的 `A` 级机构阶梯母题**（高思/学而思大白本/秘籍/SAP/按 `C1..CN` 递进的精品讲义专题）：核查是否已整卷/单题入库，统计题数、主要覆盖领域、推理层级与原子 `skill_id`；
     - **属于普通课外日常巩固练习（非 `S/A` 级）**：直接切至 [`log-class`](../log-class/SKILL.md) 前后台解耦流程写入 `profile/`，绝不阻塞在前台。
2. **后台异步派生（除非用户点名要答案/出图，否则不在前台做求解/长篇分析/制图）**：
   - 立即派生带写权限的全新上下文子智能体（`invoke_subagent`，若整卷 $> 5$ 题则按 3–5 题并行分片）执行下述「二、后台异步精算入库流水线」。
3. **意图识别与极简秒回**：
   - **不等后台返回**，2–3 行告知“已识别为何种卷子/涉及哪些知识点 + 已在后台静默查重验算入库”，并按真实意图给出极简 `1 / 2 / 3`（首推标 `⭐`，无括号解释）：
   - **若识别为 `S/A` 级历年真题/整卷**（用户大概率准备开始刷题）：
     ```markdown
     1. 开始刷这套/同类真题 ⭐
     2. 仅后台静默入库
     3. 立刻查看答案与解析
     ```
   - **若识别为同一技能点集中练习**（同类占比 $\ge 60\%$，大概率刚培训完要巩固）：
     ```markdown
     1. 学习/强化该知识点 ⭐
     2. 刷同类历年真题
     3. 仅后台存档暂不练习
     ```
   - *即时响应例外*：仅当用户明确说“把答案发我看看 / 展示图解 / 批改一下”时，才立即给出答案/图解或 `t3`/后台结果。

## 二、 后台异步精算入库流水线（Background Subagent 静默完成）

1. **单题指纹去重**：将每题中/英文核心题干与图形描述对照 `questions/INDEX.jsonl` 及同 `domain/` 下已有单题卡逐一比对（拦截 Felix 重合题、跨国同源题与讲义翻印历年原题）。命中直接复用 `question_id` 并补标签，绝不新建重复单题卡。
2. **标准化 `md + svg` 转化（零原始图片/PDF 冗余）**：读取 [`INGESTION-MODES.md`](./INGESTION-MODES.md) 判定模式 A/B/C/D。原始照片、PDF、整页 `.png/.jpg`、Word 或网页快照**仅作一次性解析输入，绝不保存进 `papers/`、`questions/`、`profile/`**：
   - 所有题干、选项与解析统一转为干净结构化 `.md`；
   - 凡含配图的题目，统一用脚本或手写 1:1 干净白底圆角 `.svg` 存至 `questions/<domain>/assets/` 并目视复核无截断、无重叠、无泄题。
3. **双盲交叉验算、技能点挂载与落库**：
   - 独立上下文双盲验算（涉及网格路径/数阵等必要时可跑 Python 程序验证唯一解），与官方答案一致。
   - 按 [`reference/skill-tree.md`](../../../reference/skill-tree.md) 标注准确 `skill_id`（前缀须与 `domain` 一致），按 [`PAPER-FORMAT.md`](./PAPER-FORMAT.md) 与 [`QUESTION-FORMAT.md`](./QUESTION-FORMAT.md) 归档整卷 `papers/` 与单题 `questions/`，更新 `papers/INDEX.md` 与 `questions/INDEX.jsonl`（互链 `related_archetype_ids`），运行 `bash scripts/check-vault.sh` 确认零报错、零重复后向主对话回调完成摘要。

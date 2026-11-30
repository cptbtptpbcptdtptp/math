---
name: review-work
description: 批改集中真题实战、日常打卡或试卷作答，执行 CR 级错因复盘、整理双层错题集并裁决是否回炉重修。当用户通过语音口述或拍照交卷、核对答案或要求复盘时使用。
---

客观评测小朋友的实战作答（支持话筒语音口述答案/思路或手写照片），深挖错因、沉淀错题集并守住 **$\ge 90\%$ 通关 / 未达标回炉 Loop** 质量门禁。同时**严守真题金库边界**：日常普通散题只记入 `profile/`，绝不混入 `questions/` 金库。错因与稳定度公式以 [`reference/taxonomy-and-rubric.md`](../../../reference/taxonomy-and-rubric.md) 第四节为准。

## 执行步骤

1. **区分题源与证据级批改（防蒙对）**：
   - 自动包容语音识别（ASR）同音错字，但严审推导因果链：**得数对但口述/草稿逻辑错误或纯蒙，一律按未掌握处理**。
   - **金库真题（已有 `question_id`）**：直接对照对应 **单题卡 (`Question card`)** 下半区已固化的标准答案与推导链判卷，统计整组得分率与各梯度表现，将 `date`、`qid`、`skill_id`、`result` 等记录追加至 `profile/practice-history.jsonl`。
   - **日常未入库练习（校内作业、机构普通随堂题）**：派出全新上下文子智能体双盲核准答案后批改，概况记入 `profile/daily-logs/YYYY-MM-DD.md`；**除非符合 [`QUALITY-GATE.md`](../../vault/ingest-paper/QUALITY-GATE.md) 的 `S/A` 级标准且经确认，一律不写入 `questions/`**。
2. **四维错因复盘与双层错题集落库**：
   - 凡做错、空题、蒙对或思路卡壳的题，剥离 `R1`–`R4` **四维错因 (`Error axis`)** 与 `P0/P1/P2` 逃逸根因（分析为何学习阶段未拦住）：
     - 按 [`MISTAKE-FORMAT.md`](./MISTAKE-FORMAT.md) 新建或追加错题详情卡 `profile/mistakes/M-YYYYMMDD-NN.md`（标注 `skill_id`；未入库日常散题将 `first_wrong_question_id` 标为 `inline-daily` 并内联题干，准确挂载 `archetype`）；
     - 同步更新 `profile/mistake-memory-ledger.md` 的 `S_days` 与 `next_review_date`。
   - 凡到期异卷复测独立利落通关且能口述原理的母题，按公式倍增 `S_days` 并在原错题卡追加通关记录。
3. **量化更新技能树与 `C1..CN` 要点进度及回炉裁决**：
   - 严格对照 [`reference/skill-tree.md`](../../../reference/skill-tree.md) 中对应 `skill_id` 的 **`C1..CN` 知识要点清单**与量化标尺，实时更新 [`profile/skill-tree-status.md`](../../../profile/skill-tree-status.md)（逐条标 `✓` / `✗`）与 [`profile/student-overview.md`](../../../profile/student-overview.md)（重算总掌握度与领域均分）：
     - **刚学完同场集中脑暴 $\ge 90\%$**：将当堂覆盖的要点全部标 `✓`，把该技能点升入 `🔧 熟练`（**当场最高封顶 `85%`，防短期记忆假熟**）；
     - **跨日（$\ge 1$ 天）无提示混排打卡/模考独立做对涵盖高阶/跨点融合要点（`CN`）的题目**：补全全部要点 `✓` 并正式解锁 **`🌟 精通 (90%–100%)`**；
     - **准确率 $< 90\%$、单题失手或暴露未收敛 `P0/P1` 漏洞**：在要点条中将失手要点标 `✗`，若仅通过前序基础要点可暂定 `🌱 入门 (30%–59%)`，若原已入门/熟练则挂起 **`⚠️ 需回炉`**，**自动带具体 `Ck✗` 错因切回苏格拉底 + `.svg` 视觉 CR Loop（[`teach-math`](../teach-math/SKILL.md) STAGE 1）** 对症补漏，并标记下次启用新巧题 / **B 组全新真题** 二次复测；
     - **整组准确率 $\ge 90\%$ 且核心要点推导稳健**：宣布正式通关结案，写入 `profile/learning-records/`（若是章节实战）并排入长效复习队列。

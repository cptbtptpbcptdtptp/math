---
name: review-work
description: 批改集中真题实战、日常打卡或试卷作答，执行 CR 级错因复盘、整理双层错题集并裁决是否回炉重修。当用户提交作答、拍照交卷、核对答案或要求复盘时使用。
---

# 批改与循证存档

1. 确认交卷或用户明确要求解析后，调用 `python3 scripts/coach-tool.py answers --qids <已交题号,已交题号>`。按标准推导判卷，包容错别字与同音误写。思路说明暴露蒙猜或看过完整解析时，归为 `fail_or_guessed`。普通校内未入库题按 `inline-daily` 处理，必要时独立验算，再按 [四维错因与稳定度规则](../../../reference/taxonomy-and-rubric.md) 给出判断。
2. 收集真实的独立作答、提示层数、已证明要点、失手要点及 `R1..R4`。只有作答说明或草稿给出对应推理时才填 `demonstrated_cks`。到期复测携带原 `mistake_id`，先核对召回的合格候选。
3. 把整批证据传给 `python3 scripts/coach-tool.py record_result --stdin`。保留稳定 `event_id` 和同一原始 payload 供重试。CLI 在 `profile/.write.lock` 下提交日志并更新历史、两层错题与技能档案。收到结果后，从 `skill_updates`、`mistake_updates` 和整卷的 `exam_score` 给孩子反馈。重试返回同一份首次回执，带 `replayed: true`。对失败要点先回到微课补洞，再用未见题验收。

## 提交字段

- 事件必填 `event_id`、上海日期 `date`、`mode`、`attempts`。使用 `daily_checkin`、`micro_quiz`、`topic_exam`、`full_paper`、`retest`、`teaching` 或 `inline-daily`。按证据给出布尔 `p0_p1_p2_clear` 和 `is_mixed_blind`。当这次交卷已完成当前书签时传 `consume_handoff: true` 和当时展示的 `expected_handoff_revision`。以回执 `handoff_cleared` 判断是否清除。
- 每次作答提供 `qid`、权威 `skill_id` 与整数 `star`、`result`、`independent`、整数 `hints_used`、`recall_quality`。金库和正式变式的技能及星级来自召回结果。普通题用 `qid: inline-daily`，技能和星级可省略，可补 `stem_md`。普通首错的正式变式用 `source_mistake_id` 绑定该次生成的错题卡。G2 预览只记作答历史。首次精通使用跨日混排中未见的 2★–4★ 高阶要点证据。
- `result` 使用 `pass`、`fail`、`hinted`、`unanswered`。独立做对用 `pass_fluent` 或 `pass_slow`，1–2 层提示后自解用 `hinted_self_solved`，做错、蒙对、看完解析或未答用 `fail_or_guessed`。
- 可选字段 `demonstrated_cks`、`failed_cks`、`error_axes` 为字符串数组，`given_answer`、`note` 为文字。复测填原 `mistake_id`。辅助说明见 [MISTAKE-FORMAT.md](./MISTAKE-FORMAT.md)。

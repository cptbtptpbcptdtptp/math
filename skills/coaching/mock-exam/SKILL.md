---
name: mock-exam
description: 在对话流中一次性下发专项梯度真题组、分层拆卷或历年整卷进行集中闭卷实战（严格过滤已做原题并支持 AB 池切换）。当用户选择“做历年真题 / 专项脑暴闯关”、要求“考张奥数卷子”或章节达标验收时使用。
---

# 专项与历年真卷闭卷

- 专项用 `python3 scripts/coach-tool.py recall_qs --purpose topic --skill-id <ID> --limit 10` 召回，选 4–6 道未见题做梯度组合。回炉复测绑定 `mistake_id`，从 `recall_qs --purpose retest` 的合格候选中选择。近邻可用于练习。
- 用户已指定原卷时直接运行 `load_paper <paper_id> --slice all`；指定分层时用 `--slice first60`。只给筛选条件时用 `--competition` 与 `--grade`。选卷用 `list_papers`，按需加 `--status ready|first60|partial|empty`，分别筛选整卷可用、仅前段完整、部分可用或无可用题的卷。`--full` 返回完整诊断。
- 默认只下发干净可用的整卷或切片。收到空 `slots` 时说清缺失、变式和已做题号，再用 `alternatives` 提议替代卷。用户明确选择残卷练习时加 `--allow-partial`。Bebras 与袋鼠官方样题严选合集可按合集练习。
- 长卷可用 `--start-slot N --end-slot M` 按切片内从 1 起算的槽位序号分段取题，含两端。分页保留原题号，完整度、底分和核分范围均以所选切片为准。需要完整题卡元数据时加 `--full`。原生对话中展示 `slots[].question.stem_md`、`display_no`、建议时长与分值；专项若需说明同款程度，在开考前只介绍整体范围。原卷分值用 `original_full_score`，切片用 `slice_question_points` 加 `base_points`。题分为 `null` 表示卷面依据不足。
- 交卷后走 [review-work](../review-work/SKILL.md)。整卷记录 `mode: full_paper`、`paper_id` 和 `slice`，用返回的 `exam_score` 计入底分与扣分。仅核分时可用 `load_paper --outcomes '<display_no 到 correct/wrong/unanswered 的 JSON>'`。

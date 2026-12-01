---
name: teach-math
description: 围绕指定知识点或薄弱母题，定位首个未过要点，开展对话视觉追问和多题闭卷验收。当用户要求学习、强化知识点或录入同类习题后接续学练时使用。
---

# 知识点微课与闭卷验收

## Stage 0 · 找到第一问

指定主题时调用一次 `python3 scripts/coach-tool.py read_skill '<技能 ID 或中文关键词>'`。有多个匹配时只确认技能。仅在用户未指定主题时使用 `read_profile` 的 Top 3 推荐。

- 优先使用 `first_unpassed_ck` 及相同要点的 `starter_probe`；已有熟悉的要点直接略过。教练根据证据选择初学或强化，并直接给第一问。
- 要点全过时用历史错因选择复习探针。没有登记探针时，用 [craft-problems](../craft-problems/SKILL.md) 的轻轨小数字场景。
- G2 预览节点直接从定义或例子起步，记录作答历史即可。

## Stage 1 · 逐要点对话追问

一次只问一件事。包容错别字与同音误写，按 [CR-RUBRIC.md](./CR-RUBRIC.md) 检查因果链，并在对话中记录每个 `Ck` 的证据。从具体模型到边界、不变量、逆推与融合，跟着孩子当轮表现推进。普通追问在本阶段全程零工具调用。用已返回的空白图或轻轨反例帮助指认。需要暂停时，用 [handoff](../../workflow/handoff/SKILL.md) 保存已过要点、待问问题与题目指针。

## Stage 2 · 集中闭卷

阶段一的 `P0/P1/P2` 清零且变式表现达 90% 后，用 `recall_qs --purpose topic --skill-id <ID> --limit 10` 召回候选。按实际目标要点和梯度优先选 4 道，直接发 `stem_md`，全程集中独立作答。现有题覆盖不足时，按 [craft-problems](../craft-problems/SKILL.md) 的重轨登记正式变式。关联旧错题时，先用 `recall_qs --purpose retest --mistake-id <ID>` 查合格异卷题。

## Stage 3 · 根据证据更新

交卷后调用 [review-work](../review-work/SKILL.md)，以 `micro_quiz` 提交每题作答思路证据和 `Ck`。按 CLI 返回段位反馈，熟练时自动生成学习记录。对失手要点先追问定位，再回 Stage 1，用未做过的同要点题复验。

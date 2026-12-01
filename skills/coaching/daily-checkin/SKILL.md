---
name: daily-checkin
description: 在对话流中直接组装并发起今日 15 分钟数学日常真题打卡（100% 已做去重 + 到期母题异卷换测）。当用户说“今天打卡”、“每日一练”或选择做 15 分钟心流真题打卡时使用。
---

# 15 分钟真题打卡

1. 直接运行 `python3 scripts/coach-tool.py recall_qs --purpose checkin`。用 `buckets` 的 3 道稳态巩固、1 道跨模块盲盒、1 道迁移挑战组织一次性作答。题面仅用 `stem_md`，打卡中维持无提示闭卷。
2. 到期错题已配对的题带 `mistake_id`，批改时保留绑定。对 `due_retest_shortages` 用 `recall_qs --purpose retest --mistake-id <ID>` 查看覆盖，再按需使用 [craft-problems](../craft-problems/SKILL.md) 重轨。只有 `eligible_retest_candidates` 或已登记同母题同要点的重轨变式可以推进原错题。
3. 依据 `bucket_shortages` 如实呈现题量。需要补题时从难度适合的未见题中补充，保留题型与目标边界。
4. 交卷后走 [review-work](../review-work/SKILL.md)，用 `daily_checkin` 提交证据。实际完成跨模块无提示盲测时填写 `is_mixed_blind: true`。

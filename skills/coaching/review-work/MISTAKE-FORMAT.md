# 错题详情卡格式 (Mistake Detail Card Format)

路径：`profile/mistakes/M-YYYYMMDD-NN.md`。录入首错或经核验的异卷复测时调用 `record_result`。普通首错以本卡 `mistake_id` 作为对应正式变式的 `source_mistake_id`，原题来源组为 `SRC-INLINE-<mistake_id>`。复测用原 `mistake_id`，CLI 在详情卡第 4 节追加流水并更新总账。

```markdown
---
mistake_id: M-20261130-01
domain: 02-word-problems
skill_id: G1-02-02
archetype: 排队问题-已知左右序数求之间人数
first_wrong_question_id: Q-2025-IHC-G1-R1-13 # 若源于不入真题金库的日常普通作业/散题，填 inline-daily 并在第 1 节直接内联抄录原题
failed_cks: [C2]
fluent_streak: 0
error_axes: [R2]               # R1(审题漏词) | R2(未画图建模) | R3(枚举无序漏解) | R4(计算失误)
mastery_stage: 待突破          # 待突破 | 看提示会 | 初次掌握 | 稳固 | 内化归档
stability_days: 1
last_practiced: 2026-11-30
next_review_date: 2026-12-01
---

# 错题档案：排队问题-已知左右序数求之间人数

## 1. 关联原题
- **来源单题卡**：[Q-2025-IHC-G1-R1-13](../../questions/02-word-problems/Q-2025-IHC-G1-R1-13.md)
- **题干摘要**：全队12人，小明从前数第4，小红从后数第5，求两人之间有几人？（正解：`3`）

## 2. 错误案发现场（首错快照）
- **孩子当时作答**：填了 `4`（作答说明或草稿关键步骤）
- **错误脑回路还原**：未动笔画圆圈，套用背混的口诀算成 `12 - 4 - 5 + 1 = 4`。
- **错因归类**：`R2` 干想未画图硬套口诀

## 3. 当场开窍点
- 引导画出 `○○○●○○○▲○○○○` 后自己数出中间 3 个空心圆，明白 `-4` 与 `-5` 已恰好请走两端所有人。

## 4. 历次换题复测流水
- `2026-11-30 [首错]`：`Q-2025-IHC-G1-R1-13` 错填 `4` $\rightarrow$ `S_days=1`，预约 `2026-12-01` 换同母题异卷真题复测。
```

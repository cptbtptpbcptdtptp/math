---
question_id: Q-2019-KANG-G1-CA-06
paper_id: PAPER-2019-KANG-G1-CA
question_no: 6
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第6题(3分)
source_label: 2019加拿大袋鼠数学G1-2·第6题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 维恩图差集区域精准计数(长方形内且三角形外)
knowledge_points: [在图形A内且在图形B外的差集区域辨识, 忽略无关干扰图形(红圆)分层点数]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 中
cognitive_traps: [只数长方形上半部分的6朵花而漏掉三角形底边下面长方形里的3朵花(错选A), 受到红色大圆干扰误以为必须在圆里面]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2019-KANG-G1-CA-06-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分压轴, 维恩图差集, 防漏区域]
---

## 题干
小蜜蜂玛雅采集了**所有**长在**绿色长方形里面**、但在**蓝色三角形外面**的花朵的花粉。请问它一共从多少朵花上采集了花粉？

（英文原题：*Maya Bee was gathering pollen from all of the flowers that lie inside the rectangle, but are outside the triangle. From how many flowers did she collect pollen?*）

![红圆、绿长方形与蓝三角形重叠花丛](./assets/Q-2019-KANG-G1-CA-06-fig1.svg)

- (A) 6
- (B) 9
- (C) 13
- (D) 17
- (E) 20

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（9）
- **严谨验算**：先只盯紧**绿色长方形**，完全无视干扰用的红色大圆！
  绿色长方形被蓝色三角形分成了 **3 块区域**：
  1. **长方形内、三角形上方（在三角形外）**：有 **6 朵**橙色小花；
  2. **长方形内、三角形里面（不符合“在三角形外”）**：全部排除不数；
  3. **长方形内、三角形底边下方（仍在长方形里且在三角形外！）**：还有 **3 朵**蓝紫色小花！
  把上下两块符合条件的区域合起来：$6 + 3 = 9$（朵），选 `(B)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q6): **B**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：题目压根没提红圆，先把红色大圆当成“隐身空气”！只用手指描出**绿色长方形**的四个边！
2. **锦囊 2（画图破案）**：长方形就像一座高楼，蓝色三角形从中间斜着切过——**不仅楼顶（三角形上面）在三角形外面，最底下地下室（三角形底边下面）也在长方形里面、三角形外面哦**！
3. **锦囊 3（列式总结）**：楼顶数出 `6` 朵橙花，地下室数出 `3` 朵蓝花，$6 + 3 = 9$ 朵，躲过选 (A) 的大陷阱，稳选 (B)！

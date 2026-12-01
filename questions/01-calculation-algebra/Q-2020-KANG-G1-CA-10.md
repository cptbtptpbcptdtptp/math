---
question_id: Q-2020-KANG-G1-CA-10
paper_id: PAPER-2020-KANG-G1-CA
question_no: 10
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第10题(4分)
source_label: 2020加拿大袋鼠数学G1-G2·第10题
domain: 01-calculation-algebra
skill_id: G1-01-01
archetype: 两组连加凑十等和求未知数
knowledge_points: [连加凑十速算, 两朵花等和差量求解]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1030
reading_load: 低
cognitive_traps: [误把夹在两花中间的2算成前面那朵花的第6片花瓣, 连加时漏加1或漏加8]
has_figure: true
figure_paths: [questions/01-calculation-algebra/assets/Q-2020-KANG-G1-CA-10-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分题, 凑十巧算, 花瓣求和]
---

## 题干
两朵五瓣花的每一片花瓣上都写着一个数字，其中后面那朵花有 **1 片花瓣被挡住了**。已知这两朵花所有花瓣上的**数字之和相等**。请问被挡住的那片花瓣上写着数字几？

（英文原题：*A number is written on each petal of two flowers. One petal is hidden. The sums of the numbers on the two flowers are equal. What number is written on the hidden petal?*）

![两朵五瓣花等和求隐藏花瓣](./assets/Q-2020-KANG-G1-CA-10-fig1.svg)

- (A) 0
- (B) 3
- (C) 5
- (D) 7
- (E) 1

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)（5）`
- **严谨验算**：**方法一（连加凑十法）**：
  - 前面完整花朵的 5 片花瓣为 `1, 3, 5, 7, 9`，凑十求和：`(1 + 9) + (3 + 7) + 5 = 10 + 10 + 5 = 25`；
  - 后面花朵可见的 4 片花瓣为 `2, 4, 6, 8`，凑十求和：`(2 + 8) + (4 + 6) = 10 + 10 = 20`；
  - 两朵花数字和相等，故被挡住的花瓣 = `25 - 20 = 5`。
  **方法二（一对一比多法）**：`3-2=1`, `5-4=1`, `7-6=1`, `9-8=1`，再加上多出的 `1`，共多 `1+1+1+1+1 = 5`，故选 `(C)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q10): C (5)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先认准两朵花的**黄色花心**！每朵花都只有 **5 片**花瓣：前面花有 `1, 3, 5, 7, 9`，后面花露出了 `2, 4, 6, 8`，第 5 片藏在前花后面。
2. **锦囊 2（画图破案）**：用“好朋友凑十”连线！前花：`1+9=10`、`3+7=10`，加 `5` 得 `25`；后花：`2+8=10`、`4+6=10`，合起来是 `20`！
3. **锦囊 3（列式总结）**：`25 - 20 = 5`，被挡住的花瓣写着 `5`，选 (C)！

---
question_id: Q-2019-KANG-G1-CA-15
paper_id: PAPER-2019-KANG-G1-CA
question_no: 15
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第15题(5分)
source_label: 2019加拿大袋鼠数学G1-2·第15题
domain: 06-puzzles-arrays
skill_id: G1-06-02
archetype: 数表2x2方框求和极值与必含公共格查找
knowledge_points: [数表中2x2方框四数求和与大小单调性, 找出所有满足不等式的方框再取公共交集格]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1310
reading_load: 高
cognitive_traps: [只找到和最大的右下角方框(68)而漏掉左边紧挨着和为64的第二个方框(错选B或E), 误以为18也在最大方框里而错选D]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2019-KANG-G1-CA-15-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 数表方框, 公共交集格]
---

## 题干
彼得在下面的数表中框出了一个由 **4 个小方格组成的 $2 \times 2$ 正方形**，使得这 4 个数的总和**大于 63**。请问下面哪一个数**一定**在他选出的这个正方形里面？

（英文原题：*Peter chose a square of four cells in the table so that the sum of the four numbers inside the square is greater than 63. Which of the following numbers must be in the chosen square?*）

![4行5列从1到20的数表](./assets/Q-2019-KANG-G1-CA-15-fig1.svg)

- (A) 14
- (B) 15
- (C) 17
- (D) 18
- (E) 20

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（14）
- **严谨验算**：要让 4 个数的和尽量大（超过 `63`），框出的 $2 \times 2$ 正方形必须靠在数表的最下面两行（第 3、4 行），从最右下角往左逐个试验：
  1. **最右框 `{14, 15, 19, 20}`**：和 $= 14 + 15 + 19 + 20 = 68 > 63$ ✅（符合）；
  2. **左移一格 `{13, 14, 18, 19}`**：每个数比上一框少 1，和 $= 68 - 4 = 64 > 63$ ✅（也符合！）；
  3. **再左移一格 `{12, 13, 17, 18}`**：和 $= 64 - 4 = 60 \le 63$ ❌（不大于 63，后面更小都不用试）；
  4. 若往上移到第 2、3 行，最大框 `{9, 10, 14, 15}` 的和只有 `48` ❌。
  因此，全表**只有两个**符合条件的 $2 \times 2$ 正方形：`{14, 15, 19, 20}` 和 `{13, 14, 18, 19}`！
  它们俩**共同包含（重叠）的数字**只有 **`14` 和 `19`**！对照五个选项，只有 **`14`** 一定在里面，选 `(A)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q15): **A**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：要让 4 个数加起来超过 `63`，肯定得去数表数字最大的**右下角**找！先算最右下角那个框：`14 + 15 + 19 + 20 = 68`，够大！
2. **锦囊 2（画图破案）**：别急着选 `15` 或 `20`！把框往左边轻轻挪一格看看：`13 + 14 + 18 + 19 = 64`，也大于 `63`！再往左挪一格就降到 `60` 不够啦！
3. **锦囊 3（列式总结）**：现在找到唯二的两个合格方框，把它们重叠在一起看：哪几个数字是两个框里**都有**的？只有 `14` 和 `19`！选项里有 `14`，稳稳选 (A)！

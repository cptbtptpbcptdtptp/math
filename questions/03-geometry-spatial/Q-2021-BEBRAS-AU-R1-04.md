---
question_id: Q-2021-BEBRAS-AU-R1-04
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 4
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Flying Bees
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Flying Bees
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 方格曼哈顿距离可达边界判定(小蜜蜂采花)
knowledge_points: [只能上下左右走格子的曼哈顿距离计算, 计算横向格数差与纵向格数差之和判断是否≤3]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1140
reading_load: 低
cognitive_traps: [把斜着跨一格误当成距离1格（实际斜对角1格需要走2步）, 漏数或错算角落1号、5号、8号、11号花的4步距离]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2021-BEBRAS-AU-R1-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 曼哈顿距离, 方格路径]
---

## 题干
小蜜蜂在花园方格里飞，**只能向上、下、左、右飞到相邻的格子**（不能斜着飞）。每天早晨从蜂巢出发时，小蜜蜂飞行的距离**不能超过 3 格**（例如右侧示例图中，蜂巢到 `X` 的距离正好是 3 格）。

请问在左侧的 $4 \times 6$ 花园方格图中，小蜜蜂能够飞到**哪几朵花**？（请写出所有能到达的花朵编号）

（英文原题：*Bees can only fly up, down, left, or right from one square to the next (not diagonally). When a bee leaves the hive in the morning, it can fly no more than 3 squares from the hive. Select all the flowers that can be reached by the bees.*）

![小蜜蜂采花方格图与3格距离示例](./assets/Q-2021-BEBRAS-AU-R1-04.svg)


<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`2、3、4、6、7、9、10 号花`（共 7 朵）
- **严谨验算**：把花园方格按（第几行, 第几列）编号（行 1～4 从上到下，列 1～6 从左到右），蜂巢位于 `(2, 4)`。蜜蜂到任意一朵花 `(r, c)` 的最少步数等于**横向差 + 纵向差** $|r - 2| + |c - 4|$，逐朵核对：
- **1 号花** `(1,1)`：$|1-2|+|1-4| = 1+3 = 4 > 3$（不可达）；
- **2 号花** `(1,6)`：$|1-2|+|6-4| = 1+2 = 3 \le 3$（**可达**）；
- **3 号花** `(2,1)`：$|2-2|+|1-4| = 0+3 = 3 \le 3$（**可达**）；
- **4 号花** `(2,6)`：$|2-2|+|6-4| = 0+2 = 2 \le 3$（**可达**）；
- **5 号花** `(3,1)`：$|3-2|+|1-4| = 1+3 = 4 > 3$（不可达）；
- **6 号花** `(3,2)`：$|3-2|+|2-4| = 1+2 = 3 \le 3$（**可达**）；
- **7 号花** `(3,6)`：$|3-2|+|6-4| = 1+2 = 3 \le 3$（**可达**）；
- **8 号花** `(4,2)`：$|4-2|+|2-4| = 2+2 = 4 > 3$（不可达）；
- **9 号花** `(4,3)`：$|4-2|+|3-4| = 2+1 = 3 \le 3$（**可达**）；
- **10 号花** `(4,5)`：$|4-2|+|5-4| = 2+1 = 3 \le 3$（**可达**）；
- **11 号花** `(4,6)`：$|4-2|+|6-4| = 2+2 = 4 > 3$（不可达）。

综上，能够飞到的花是 **`2、3、4、6、7、9、10 号花`**（共 7 朵）。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Flying Bees, Slovakia): 7 flowers at Manhattan distance <= 3 from hive (2,4): (1,6),(2,1),(2,6),(3,2),(3,6),(4,3),(4,5).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：记住规则——**不能走斜线**，只能横着、竖着一格一格走，最多走 **3 步**！
2. **锦囊 2（标步数）**：从蜂巢出发，把紧挨着上下左右的 4 格标成 `1`，再往外扩一圈标 `2`，再扩一圈标 `3`（会形成一个菱形区域）！
3. **锦囊 3（查边界）**：看看哪些花朵落在步数 `≤ 3` 的格子里：右上角 2 号、左右 3/4 号、中下 6/7 号、最底排 9/10 号共 7 朵，四个角的 1、5、8、11 号都要 4 步飞不到！

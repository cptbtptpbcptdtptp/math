---
question_id: Q-2020-KANG-G1-CA-15
paper_id: PAPER-2020-KANG-G1-CA
question_no: 15
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第15题(5分)
source_label: 2020加拿大袋鼠数学G1-G2·第15题
domain: 03-geometry-spatial
skill_id: G1-03-06
archetype: 立方体三对相对面等和与数字互异排除
knowledge_points: [立方体三相邻面必分属三对相对面, 三对相对面等和且1~9互异逐项验证]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1280
reading_load: 中
cognitive_traps: [忽略六个数字必须互不相同误选B(5)或D(7), 忘记检验8或4的对面是否超出1~9范围误选A(3)或E(9)]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-KANG-G1-CA-15-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 立方体相对面, 数理排除验证]
---

## 题干
从 `1` 到 `9` 中选出 **6 个互不相同**的数字，分别写在一个正方体的 6 个面上（每个面写 1 个数字，可见的三个相邻面写着 `5`、`4`、`8`）。已知**每一对相对面**上的两个数字之和都相等。请问数字 **`5` 对面**的那个面上可能是几？

（英文原题：*Six different numbers chosen from 1 to 9 are written on the faces of a cube, one number on each face. The sums of numbers on each pair of opposite faces are equal. What number could be on the face opposite to the face with the number 5?*）

![立方体三相邻面标数5与4与8](./assets/Q-2020-KANG-G1-CA-15-fig1.svg)

- (A) 3
- (B) 5
- (C) 6
- (D) 7
- (E) 9

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)（6）`
- **严谨验算**：可见的 `4, 5, 8` 三个面两两相邻，必分属 3 对不同的相对面。设每对相对面之和为 $S$，则 `5, 4, 8` 的对面分别是 $S-5$、$S-4$、$S-8$，且 6 个数必须在 `1~9` 之间互不相同。逐项检验 `5` 的对面：
  - `(A)` 若为 `3`：$S = 8$，则 `8` 的对面 $= 0$（不在 `1~9` 内，淘汰）；
  - `(B)` 若为 `5`：与可见面 `5` 重复（淘汰）；
  - `(C)` 若为 `6`：$S = 11$，则 `4` 的对面 $= 7$，`8` 的对面 $= 3$；六个数为 `{3, 4, 5, 6, 7, 8}`，全部在 `1~9` 内且互不相同（**唯一成立**）；
  - `(D)` 若为 `7`：$S = 12$，则 `4` 的对面 $= 8$（与可见面 `8` 重复，淘汰）；
  - `(E)` 若为 `9`：$S = 14$，则 `4` 的对面 $= 10$（超过 `9`，淘汰）。
  故 `5` 对面只能是 **6**，选 `(C)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q15): C (6)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出三大铁规：① 只用 **`1~9`**；② 6 个数**不能重复**；③ 三对相对面的**和一样大**！
2. **锦囊 2（画图破案）**：用“试答案检错法”最稳！每试一个 `5` 的对面，马上算出“相对面总和”，再顺手检查 `4` 的对面和 `8` 的对面有没有**撞车（重复）**或者**出界（变成 0 或 10）**！
3. **锦囊 3（列式总结）**：试 `6` 时总和是 `5+6=11`，此时 `4` 对 `7`、`8` 对 `3`，六个数 `3,4,5,6,7,8` 既不重复又不越界，完美过关，选 (C)！

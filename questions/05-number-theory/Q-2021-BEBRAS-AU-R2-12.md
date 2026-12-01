---
question_id: Q-2021-BEBRAS-AU-R2-12
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 12
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Swapping Cats
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Swapping Cats
domain: 05-number-theory
skill_id: G1-05-01
archetype: 四元置换对换次数与奇偶性不变量(小猫交换位置)
knowledge_points: [动手验证2次任意对换能到达的排列, 理解4元轮换需要3次(奇数次)对换不可能由2次对换得到]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1290
reading_load: 低
cognitive_traps: [漏看关键词‘不可能’而选了一个能换出来的选项, 以为只要4只猫都换了位置就不可能2次换出来，忽略了(A)可以分成(1↔3)和(2↔4)两对各自交换]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2021-BEBRAS-AU-R2-12.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 置换奇偶性, 不变量]
---

## 题干
4 只小猫（依次编号为 1、2、3、4）排成一排，初始顺序如图所示。每次“交换”是指**任意两只小猫互换位置**。

如果先后**恰好进行了 2 次交换**，下面哪一种排队顺序是**不可能**出现的？

（英文原题：*Four cats stand in a line as shown. A swap occurs when any two cats exchange positions. If exactly two swaps occur (one after the other), which of the following cannot be the result?*）

![四只编号小猫初始队形与四个候选队形](./assets/Q-2021-BEBRAS-AU-R2-12.svg)

- (A) 顺序 A：`3, 4, 1, 2`
- (B) 顺序 B：`1, 3, 4, 2`
- (C) 顺序 C：`3, 4, 2, 1`
- (D) 顺序 D：`4, 2, 1, 3`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（`3, 4, 2, 1` 不可能恰好交换 2 次得到）
- **严谨验算**：初始顺序为 `[1, 2, 3, 4]`，逐一检验每个选项能否在**恰好 2 次交换**内达成：
- **选项 (A) `[3, 4, 1, 2]`**：第 1 次换 1 号与 3 号得 `[3, 2, 1, 4]`，第 2 次换 2 号与 4 号得 `[3, 4, 1, 2]` $\Rightarrow$ **2 次可达**！
- **选项 (B) `[1, 3, 4, 2]`**：第 1 次换 2 号与 3 号得 `[1, 3, 2, 4]`，第 2 次换 2 号与 4 号得 `[1, 3, 4, 2]` $\Rightarrow$ **2 次可达**！
- **选项 (D) `[4, 2, 1, 3]`**：第 1 次换 1 号与 4 号得 `[4, 2, 3, 1]`，第 2 次换 3 号与 1 号得 `[4, 2, 1, 3]` $\Rightarrow$ **2 次可达**！
- **选项 (C) `[3, 4, 2, 1]`**：
  4 只小猫全部不在原位！要在 2 次交换内让 4 只猫全都动位置，这两次交换**绝不能有重叠的小猫**（必须两两成对互换，就像 A 那样）。
  看第 1 个位置：原本是 1 号，现在去了第 4 位；但如果第 1 次交换把 1 号和 4 号互换，得到 `[4, 2, 3, 1]`，剩下 2、3、4 号这 3 只猫全都还没归位，只剩 1 次交换绝不可能同时摆正 3 只猫！
  （数学本质：`[3, 4, 2, 1]` 是 4-轮换 `(1→4→2→3→1)`，属于**奇置换**，最少需要 3 次对换，且任何**偶数次**交换都永远不可能变成它！）

故唯一不可能出现的是 **`(C)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Swapping Cats, Canada): Answer = C (4-cycle, requires 3 swaps, impossible in 2 swaps).

## CPA 三阶启发锦囊
1. **锦囊 1（用数字代替猫）**：把 4 只猫简写成 `1, 2, 3, 4`，圈出关键词——找 **不可能** 2 次换出来的那一组！
2. **锦囊 2（逐个试 2 步）**：(A) 把 `1↔3`、`2↔4` 两对一换就成了；(B) 1 号不动，动后三只只需 2 次；(D) 2 号不动，动另三只也只需 2 次！
3. **锦囊 3（反证卡死 C）**：看 `(C) 3, 4, 2, 1`：1 号跑到第 4 位去了，如果先把 1 号和 4 号互换变成 `4, 2, 3, 1`，前三位 `4, 2, 3` 还得变成 `3, 4, 2`，3 只全错位只剩 1 次交换绝对换不成，选 `(C)`！

---
question_id: Q-2020-KANG-G1-CA-16
paper_id: PAPER-2020-KANG-G1-CA
question_no: 16
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第16题(5分)
source_label: 2020加拿大袋鼠数学G1-G2·第16题
domain: 02-word-problems
skill_id: G1-02-04
archetype: 两步翻倍互赠逆向还原问题
knowledge_points: [总量守恒下的倒推列表法, 给对方和对方已有一样多转化为对半还原]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1260
reading_load: 高
cognitive_traps: [读不懂给对方和对方已有一样多其实就是让对方翻倍, 算错最后问的是约翰而不是奥利维亚误选D(3)]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 还原问题, 倒推法, 总量守恒]
---

## 题干
约翰和奥利维亚互相交换糖果：
- 第一步，约翰给了奥利维亚一些糖果，数量恰好和**奥利维亚原来有的**一样多；
- 第二步，奥利维亚给了约翰一些糖果，数量恰好和**约翰当时剩下的**一样多；
- 两次交换结束后，他们两人手里**各有 4 颗**糖果。

请问**最开始**时，约翰有几颗糖果？

（英文原题：*John and Olivia exchanged sweets. First, John gave Olivia as many sweets as Olivia had. Then, Olivia gave John as many sweets as John had left. After this exchange, they each had 4 sweets. How many sweets did John have at the beginning?*）

- (A) 6
- (B) 5
- (C) 4
- (D) 3
- (E) 2

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)（5 颗）`
- **严谨验算**：糖果只在两人之间交换，总糖果数恒为 `4 + 4 = 8` 颗。“给对方和对方手里一样多”即让对方数量**翻倍**，倒推即**分成一半并把多出的一半退还给对方**：
  1. **结束后**：约翰 `4` 颗，奥利维亚 `4` 颗；
  2. **还原第二步**（奥利维亚让约翰翻倍成 4）：此前约翰有 `4 ÷ 2 = 2` 颗，退还 2 颗给奥利维亚，奥利维亚有 `4 + 2 = 6` 颗；
  3. **还原第一步**（约翰让奥利维亚翻倍成 6）：最开始奥利维亚有 `6 ÷ 2 = 3` 颗，退还 3 颗给约翰，约翰有 `2 + 3 = 5` 颗！
  **正向检验**：`(约5, 奥3) → (约2, 奥6) → (约4, 奥4)`，完全正确！故选 `(B)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q16): B (5)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：碰到“最后各剩多少、问最开始有多少”，立刻启动**倒放电影（倒推法）**！而且“给他和他手里一样多”，就是**让他翻倍**！
2. **锦囊 2（画图破案）**：画三行小表格从下往上倒着写：最后 `约4, 奥4` → 退回第二步（约翰刚翻倍成 4，之前只有一半）：`约2, 奥6` → 退回第一步（奥利维亚刚翻倍成 6，之前只有一半）：`约5, 奥3`！
3. **锦囊 3（列式总结）**：`4→2`、`4+2=6`；`6→3`、`2+3=5`。正向演一遍 `5-3=2, 3+3=6` 再 `2+2=4, 6-2=4` 完美验算，选 (B)！

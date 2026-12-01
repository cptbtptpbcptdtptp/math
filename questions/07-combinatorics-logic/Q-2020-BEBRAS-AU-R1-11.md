---
question_id: Q-2020-BEBRAS-AU-R1-11
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 11
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Hamburgers
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Hamburgers
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 集合交集与差集逐步消元解码(汉堡配料)
knowledge_points: [找两个集合的唯一公共元素(交集), 已知余一推未知元素(差集消元)]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1280
reading_load: 中
cognitive_traps: [误以为字母顺序就是汉堡从上到下的叠放顺序, 不找公共配料做对比，直接死记硬背导致混色]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 集合交集, 差集消元]
---

## 题干
海狸王汉堡店用 6 种不同的夹心配料（用字母 `A、B、C、D、E、F` 表示）来制作汉堡。上方的表格展示了 4 款汉堡和它们所含的配料代码（**注意：字母顺序并不是夹心的上下顺序**）。

请问下方的 4 个汉堡中，**哪一个**恰好包含配料 **`A、E、F`**？

（英文原题：*BeaverKing uses six fillings (A–F). The fillings are not listed in any particular order. Which of the burgers below has fillings A, E, and F?*）

![海狸王汉堡配料表与4个备选汉堡](./assets/Q-2020-BEBRAS-AU-R1-11.svg)

- (A) 汉堡 A
- (B) 汉堡 B
- (C) 汉堡 C
- (D) 汉堡 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（包含 绿生菜 + 橙色鸡排 + 亮红番茄）
- **严谨验算**：用**两两找共同点（集合交集）+ 扣去已知（差集）**一步步破解 6 个字母：
  1. 对比 `C, F`（生菜、牛肉饼）与 `B, E, F`（芝士、鸡排、生菜）：共同字母只有 **`F`**，共同夹心只有**绿生菜** $\Rightarrow$ **`F` = 绿生菜**；
  2. 回到 `C, F` 去掉 `F`（生菜） $\Rightarrow$ **`C` = 深褐牛肉饼**；
  3. 对比 `A, B, E`（番茄、鸡排、芝士）与 `B, C, D`（洋葱、芝士、牛肉饼）：共同字母只有 **`B`**，共同夹心只有**黄芝士** $\Rightarrow$ **`B` = 黄芝士**；
  4. 回到 `B, E, F` 去掉 `B`（芝士）和 `F`（生菜） $\Rightarrow$ **`E` = 橙色鸡排**；
  5. 回到 `A, B, E` 去掉 `B`（芝士）和 `E`（鸡排） $\Rightarrow$ **`A` = 亮红番茄**（顺手得 `D` = 白色洋葱）。
  因此 **`A, E, F`** = **亮红番茄 + 橙色鸡排 + 绿生菜**，逐一核对选项：
  - **(A)** 绿生菜 + 橙色鸡排 + 亮红番茄 = `{F, E, A}` $\rightarrow$ **完全吻合！**
  - (B) `{A, E, B}`，(C) `{F, C, A}`，(D) `{D, E, F}` 均不符。
  经 Python 穷举 $6!=720$ 种映射，存在唯一解，答案 **`(A)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Hard (Hamburgers, Republic of Korea): First option (lettuce + chicken + tomato = F, E, A).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：千万别按从上到下猜字母！找**最简单、只有 2 种配料**的第 1 个汉堡 `C, F`（绿生菜 + 牛肉饼）当突破口！
2. **锦囊 2（画图破案）**：把 `C, F` 和第 3 个汉堡 `B, E, F` 摆在一起找“**唯一相同的字母**”和“**唯一相同的食材**”：字母都含 `F`，汉堡里都有绿生菜，立刻破案 `F = 绿生菜`！
3. **锦囊 3（列式总结）**：用同样的方法对比 `A, B, E` 和 `B, C, D` 找到 `B = 黄芝士`，再把已知的划掉就能推出 `E = 橙色鸡排`、`A = 亮红番茄`，合起来就是 (A)！

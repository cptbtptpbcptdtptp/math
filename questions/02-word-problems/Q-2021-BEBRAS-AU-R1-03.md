---
question_id: Q-2021-BEBRAS-AU-R1-03
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 3
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Towers of Blocks
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Towers of Blocks
domain: 02-word-problems
skill_id: G1-02-01
archetype: 只增不减补齐等高求最少差量和(积木塔补高)
knowledge_points: [识别只加不搬的约束条件, 对齐最高塔分别求差再相加]
grade_band: [G1上]
difficulty_star: 1★
difficulty_score: 870
reading_load: 低
cognitive_traps: [想把第1座的积木搬到第2座变成平均高度3，忽略了“不移动现有积木”的规则, 只算了最矮的第2座缺2块，忘记第3座也缺1块]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2021-BEBRAS-AU-R1-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 比多比少, 栈补齐]
---

## 题干
小海狸萨姆用大小完全相同的积木搭了 3 座积木塔（如图）。他发现其中一座塔比另外两座高，现在他想给较矮的塔再添上一些积木，让 3 座塔变得**一样高**。

在不移动图中任何已有积木的前提下，萨姆**最少**还需要添上几块积木？

（英文原题：*Without moving any of the blocks shown in the figure, what is the smallest number of blocks Sam needs to add in order to make all towers of the same height?*）

![三座不同高度的积木塔](./assets/Q-2021-BEBRAS-AU-R1-03.svg)

- (A) 1 块
- (B) 2 块
- (C) 3 块
- (D) 4 块

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（3 块）
- **严谨验算**：1. 先数出三座积木塔当前的高度：第 1 座有 **4 块**，第 2 座有 **2 块**，第 3 座有 **3 块**；
2. 因为**不能搬走已有积木**，只能往上添积木，要使添加块数最少，最终统一高度必须等于当前最高塔的高度——**4 块**；
3. 分别计算每座塔还需要补几块：
   - 第 1 座：$4 - 4 = 0$ 块；
   - 第 2 座：$4 - 2 = 2$ 块；
   - 第 3 座：$4 - 3 = 1$ 块；
4. 合计最少需要添 $0 + 2 + 1 = 3$ 块，选 **`(C)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Towers of Blocks, Portugal): Answer = 3 blocks.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出“**不移动已有积木**”和“**最少**”——不能拆高的去补矮的，只能把矮的补到跟最高的那座一样高！
2. **锦囊 2（数高对齐）**：最高的是第 1 座（4 块高）。手指横着比一比，第 2 座上面还空着几块的位置？第 3 座上面还空着几块的位置？
3. **锦囊 3（列式汇总）**：第 2 座补 $4 - 2 = 2$ 块，第 3 座补 $4 - 3 = 1$ 块，一共 $2 + 1 = 3$ 块，选 `(C)`！

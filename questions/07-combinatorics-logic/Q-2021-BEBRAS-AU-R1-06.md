---
question_id: Q-2021-BEBRAS-AU-R1-06
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 6
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Dotted Blocks
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Dotted Blocks
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 四元素循环下移数列规律推理(点点积木小火车)
knowledge_points: [将点数抽象为数字序列, 发现每节车厢整体循环下移1格规律]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 990
reading_load: 低
cognitive_traps: [只看最上面一层从4→3→2猜1，忘记核对底下三层的顺序, 把循环下移方向看反，误选(C)或(D)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 循环移位, 图形规律]
---

## 题干
一列有 4 节拖车的小火车正在运送标有黑点（1～4 个点）的积木块。前 3 节拖车已经按照**同一种固定规律**装好了积木。

请问为了延续这个规律，**第 4 节拖车**上应该装下面哪一组积木？

（英文原题：*A train that has 4 trailers carries blocks that are labelled by dots. The 1st, 2nd, and 3rd trailers are already loaded with blocks. The blocks are arranged according to a certain rule. Select the block pattern you would expect to go on the fourth trailer to follow the rule.*）

![四节车厢点点积木小火车与四个选项](./assets/Q-2021-BEBRAS-AU-R1-06.svg)

- (A) 从上到下依次为 3、4、1、2 点
- (B) 从上到下依次为 1、2、3、4 点
- (C) 从上到下依次为 4、3、2、1 点
- (D) 从上到下依次为 2、3、4、1 点

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（从上到下依次为 1、2、3、4 点）
- **严谨验算**：把每节车厢里从上到下的 4 块积木点数写成数字列：
- **第 1 节**：`4, 1, 2, 3`
- **第 2 节**：`3, 4, 1, 2`
- **第 3 节**：`2, 3, 4, 1`

追踪任意一块积木（比如 `4` 点积木）：第 1 节在第 1 层 $\rightarrow$ 第 2 节在第 2 层 $\rightarrow$ 第 3 节在第 3 层！规律是：**每往后一节车厢，所有积木整体向下移动 1 层，原本在最底层的积木轮换到最顶层**。
因此第 3 节 `[2, 3, 4, 1]` 整体下移 1 层、底层的 `1` 移到最顶层，得到第 4 节为 **`[1, 2, 3, 4]`**，对应选项 **`(B)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Dotted Blocks, Lithuania): Answer = B (top-to-bottom 1, 2, 3, 4).

## CPA 三阶启发锦囊
1. **锦囊 1（数字翻译）**：把黑点换成数字写出来：第 1 节 `4-1-2-3`，第 2 节 `3-4-1-2`，第 3 节 `2-3-4-1`。
2. **锦囊 2（追踪一块）**：只盯住 `1` 点积木：它在第 1 节是第 2 层，第 2 节是第 3 层，第 3 节掉到了最底层，下一节它会跳回哪里呢？
3. **锦囊 3（整体轮转）**：最底层的 `1` 跳回最顶层，上面的 `2、3、4` 顺着往下滑一格，正好排成 `1、2、3、4`，选 `(B)`！

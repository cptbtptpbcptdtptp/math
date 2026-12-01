---
question_id: Q-2024-BEBRAS-AU-R1-09
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 9
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Luggage Check-in
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Luggage Check-in
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多队列先进先出(FIFO)交错合并排伪(机场行李托运)
knowledge_points: [理解传送带先出发的排在前方(最右端), 逐条检验各通道内部先后顺序是否被颠倒]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1310
reading_load: 高
cognitive_traps: [把水平传送带的箭头方向看反，误以为最左边是先出发的行李, 只检查了1号通道没检查2号和3号通道顺序]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 队列FIFO, 约束排伪]
---

## 题干
海狸机场有 3 条竖向行李传送带（1、2、3 号），每条传送带上的行李都会**依次向下**自动滑入底部的水平传送带，并沿着**向右（→）**的方向前进。

三条竖向通道之间可以任意穿插放行，但**同一条竖向通道里，靠下的行李一定比靠上的行李先到达水平传送带（即在水平传送带上排在更靠右的前方）**。

请问下面哪一条水平传送带上的行李排列顺序是**可能出现**的？

（英文原题：*The bags already on the three vertical lanes are shown above. Which picture shows a possible order of the bags on the horizontal lane?*）

![机场三条托运通道行李合并](./assets/Q-2024-BEBRAS-AU-R1-09.svg)

- (A) 传送带 A   (B) 传送带 B   (C) 传送带 C   (D) 传送带 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（唯一同时满足 1、2、3 号三条通道先后顺序的排列）
- **严谨验算**：因为水平传送带向右（`→`）走，**越靠右的行李越先出来**！先写出每条通道的**必守先后规律**（必须“先出者在右，后出者在左”）：
  - **1 号通道**：`绿箱` 必须在 `蓝包` **右边**；
  - **2 号通道**：`红琴` 必须在 `麻袋` **右边**；
  - **3 号通道**：从右到左必须依次是 `棕箱 → 粉箱 → 青箱`。
  逐个检验 4 个选项：
  - **(A)** `[青, 袋, 粉, 棕, 蓝, 绿, 红]`：
    - 1号：`绿` 在 `蓝` 右边 ✓；
    - 2号：`红` 在 `袋` 右边 ✓；
    - 3号：`棕` 在 `粉` 右边，`粉` 在 `青` 右边 ✓！全部合法！
  - **(B)** `绿` 在 `蓝` 左边（1号违例），`红` 在 `袋` 左边（2号违例）$\rightarrow$ 不可能；
  - **(C)** `红` 在 `袋` 左边（2号违例）$\rightarrow$ 不可能；
  - **(D)** `绿` 在 `蓝` 左边（1号违例），且 3 号顺序反成 `棕-粉-青` 从左到右 $\rightarrow$ 不可能。
  因此唯一可能的是 **`(A)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-PK-08 Luggage Check-in): Answer = A (valid FIFO merge of the 3 vertical queues moving right).

## CPA 三阶启发锦囊
1. **锦囊 1（认准排头方向）**：看底部的向右箭头 `→`！越先掉下去的行李走得越远，所以**最右边是排头（最先出来）**！
2. **锦囊 2（三条安检线）**：像安检员一样分别检查三条通道：
- 1 号通道：绿箱必须在蓝包右边；
- 2 号通道：红琴必须在麻袋右边；
- 3 号通道：棕箱必须在粉箱右边，粉箱必须在青箱右边！
3. **锦囊 3（一票否决）**：先用 2 号通道“红琴要在麻袋右边”一扫，B、C 立刻出局；再用 1 号或 3 号一查，D 也出局，只剩完美通关的 (A)！

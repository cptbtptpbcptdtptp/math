---
question_id: Q-2020-BEBRAS-AU-R2-04
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 4
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Arranging Beads
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Arranging Beads
domain: 07-combinatorics-logic
skill_id: G1-07-04
archetype: 三柱栈结构最少步数移珠(整理珠子)
knowledge_points: [后进先出栈结构移位, 避开压住目标珠的借位最值策略]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1160
reading_load: 低
cognitive_traps: [把 A 柱的 2 颗黄珠错挪到 B 柱上，结果压住了马上要用的蓝珠导致多花步骤, 忘了最底层蓝珠必须先腾空 A 柱才能放入]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 栈操作, 最少步数]
---

## 题干
5 颗彩色珠子穿在三根竖立的细绳 `A、B、C` 上（左图是起始状态：`A` 绳上有 2 颗黄珠，`B` 绳上有 2 颗蓝珠，`C` 绳上有 1 颗红珠）。

每次只能把某根细绳**最上面**的 1 颗珠子取下来，放到另一根细绳的最上面，这算作 **1 步**。

请问，要把珠子全部移到 `A` 绳上并排成右图的目标顺序（从下到上依次为：**蓝、黄、黄、蓝、红**），**最少**需要多少步？

（英文原题：*Five beads are threaded onto three threads. Moving one top bead to another thread is one step. What is the smallest number of steps needed to reach the target arrangement?*）

![三根细绳移珠子起始与目标状态](./assets/Q-2020-BEBRAS-AU-R2-04.svg)

- (A) 4 步
- (B) 5 步
- (C) 6 步
- (D) 7 步
- (E) 8 步

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（7 步）
- **严谨验算**：先分析下界，再给出恰好达标的 7 步操作：
  1. **下界证明**：目标中 `A` 绳**最底部**必须是 1 颗蓝珠，而起始时 `A` 绳上已有 2 颗黄珠占位，所以这 2 颗黄珠必须先移出 `A` 绳（至少 **2 步**），之后才能把 5 颗珠子（蓝、黄、黄、蓝、红）依次放入 `A` 绳（至少 **5 步**），因此总步数**至少需要 $2 + 5 = 7$ 步**！
  2. **7 步最优方案**（切记别把黄珠放到 `B` 绳压住蓝珠，要暂存到 `C` 绳！）：
     - 第 1–2 步：`A` 上两颗黄珠依次移到 `C` 绳（此时 `A` 空，`B=[蓝,蓝]`，`C=[红,黄,黄]`）；
     - 第 3 步：`B` 顶蓝珠 $\rightarrow$ `A`（`A=[蓝]`）；
     - 第 4–5 步：`C` 顶两颗黄珠依次 $\rightarrow$ `A`（`A=[蓝,黄,黄]`，同时露出了 `C` 底的红珠！）；
     - 第 6 步：`B` 剩的蓝珠 $\rightarrow$ `A`（`A=[蓝,黄,黄,蓝]`）；
     - 第 7 步：`C` 剩的红珠 $\rightarrow$ `A`（`A=[蓝,黄,黄,蓝,红]`，完成！）。
  经 Python 广度优先搜索（BFS）全状态空间检验，最短路径严格为 **`7` 步**，选 **`(D)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Easy (Arranging Beads, Malaysia): 7 steps (move 2 yellow beads from A to C first, then move blue, yellow, yellow, blue, red onto A).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先看目标 `A` 绳最底下那颗珠子是什么颜色？是**蓝色**！所以原本蹲在 `A` 绳上的 2 颗黄珠，必须先全都请出去腾地方！
2. **锦囊 2（画图破案）**：这 2 颗黄珠该临时借放在 `B` 绳还是 `C` 绳？如果放到 `B` 绳就会把蓝珠压在底下拿不出来；放到 `C` 绳上，等放完第 1 颗蓝珠就能马上顺手把它们拿回 `A` 绳，顺便把红珠解放出来！
3. **锦囊 3（列式总结）**：数一数总步数：2 颗黄珠挪出 `A` 绳（2 步）+ 5 颗珠子按“蓝、黄、黄、蓝、红”依次落回 `A` 绳（5 步）= 7 步，选 (D)！

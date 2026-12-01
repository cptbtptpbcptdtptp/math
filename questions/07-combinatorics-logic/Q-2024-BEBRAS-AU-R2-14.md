---
question_id: Q-2024-BEBRAS-AU-R2-14
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 14
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Robot on the path
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Robot on the path
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 固定周期循环指令网格轨迹优化(公园小路机器人)
knowledge_points: [周期循环执行5步指令并在方格图上画出轨迹, 对比各周期方案踏出小路(白格)的最小数量]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1320
reading_load: 高
cognitive_traps: [只模拟了第1轮5条指令就停下，忘记机器人在到达最右边界前会不断循环重复这5条指令, 看错黄路整体斜率(向右4格才向上1格)误选(A)或(D)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-14.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 周期循环, 编程轨迹模拟]
---

## 题干
我们要给一个小机器人编写程序，让它从左下角出发，尽量沿着**黄色小路**走到公园的**最右边界（第 13 列）**。

机器人只认识 3 个指令：`U`（向上走 1 格）、`R`（向右走 1 格）、`D`（向下走 1 格）。它的内存只能存 **5 条指令**，并且会**不断循环重复**这 5 条指令，直到踏进最右边那一列为止。

请问下面哪一组 5 条指令，能让机器人在到达最右边界的过程中，踩到的**白色草坪格子数最少**？

（英文原题：*The robot's memory holds 5 commands and repeats this sequence until it reaches the right border. Which sequence moves over the fewest number of white squares?*）

![机器人公园小路周期指令图](./assets/Q-2024-BEBRAS-AU-R2-14.svg)

- (A) `RRURR`
- (B) `RRRUR`
- (C) `URRRD`
- (D) `RURRR`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（`RRRUR`，全程仅踩到 **3 个**白色格子，为四个选项中最少）
- **严谨验算**：设网格为 4 行 13 列（行 `0..3` 从上到下，列 `0..12` 从左到右），机器人从左下角 `(3, 0)` 出发，循环执行 5 条指令直到到达 `列 12`。逐个模拟并统计踩到的白色格子：
  - **(A) `RRURR`**：每轮右移 4 格、上移 1 格，先右 2 格再上 1 格再右 2 格。
    踩到的白格：`(2,6), (1,6), (1,10), (0,10)` $\rightarrow$ 共 **4 个**白格；
  - **(B) `RRRUR`**：每轮右移 4 格、上移 1 格，先右 3 格再上 1 格再右 1 格。
    - 第 1 轮：`(3,1)黄 → (3,2)黄 → (3,3)白① → (2,3)黄 → (2,4)黄`
    - 第 2 轮：`(2,5)黄 → (2,6)白② → (2,7)黄 → (1,7)黄 → (1,8)黄`
    - 第 3 轮：`(1,9)黄 → (1,10)白③ → (1,11)黄 → (0,11)黄 → (0,12)黄（到达右边界！）`
    全程仅踩到 **3 个**白格！
  - **(C) `URRRD`**：上下抵消、永远在第 2–3 行水平震荡，踩到 `(2,0),(2,1),(3,3),(2,6),(2,8),(2,10),(2,12)` $\rightarrow$ 共 **7 个**白格；
  - **(D) `RURRR`**：踩到 `(2,1),(1,5),(1,6),(0,9),(0,10)` $\rightarrow$ 共 **5 个**白格。
  比较：`3 < 4 < 5 < 7`，因此最少的是 **`(B)` `RRRUR`**！
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-SK-06 Robot on the path): Answer = B (RRRUR: 3 white squares vs A:4, C:7, D:5).

## CPA 三阶启发锦囊
1. **锦囊 1（先看大方向淘汰 C）**：黄色小路整体是从左下角一路**往右上角爬坡**的！看看 (C) `URRRD`——上 1 下 1 互相抵消，根本爬不上去，肯定踩最多白格，先划掉！
2. **锦囊 2（找清白格缺口）**：剩下 A、B、D 都是“每 5 步包含 4 个 `R` 和 1 个 `U`”，区别只在于**第几步往上拐**！拿铅笔分别画一画，数清每条线穿过几个白格子。
3. **锦囊 3（逐轮对比）**：(D) 一开始走 1 步就上拐，第 2 格就踩白了（共 5 白）；(A) 踩 4 白；只有 (B) `RRRUR` 刚好贴着台阶走，只在 3 个单格缺口踩了 **3 个白格**，选 (B)！

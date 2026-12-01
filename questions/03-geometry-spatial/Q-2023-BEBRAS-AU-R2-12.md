---
question_id: Q-2023-BEBRAS-AU-R2-12
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 12
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Moving Around(Hard)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Moving Around
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 方格往返路径横竖方向抵消不变量
knowledge_points: [理解上与下、左与右互为逆操作抵消, 用统计 U=D 且 L=R 不变量秒判闭环路径]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1170
reading_load: 中
cognitive_traps: [一个字母一个字母在脑子里硬走容易走偏, 只检查了 U 和 D 数量相等却忘了检查 L 和 R 是否相等]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R2-12.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 方向抵消不变量, 程序调试]
---

## 题干
一台机器人在 $5\times 5$ 的方格棋盘上移动，每次都从**正中间的黄色起点格**出发，听从 4 种字母指令：
`U`（向上 1 格）、`D`（向下 1 格）、`L`（向左 1 格）、`R`（向右 1 格）。

例如，执行指令 `URDL` 后，机器人转一圈刚好**回到起点格**（如图所示）。

请问，下面哪一条 8 步指令也能让机器人最终**回到正中间的起点格**？

（英文原题：*Moving Around — A robot starts at the centre of a 5×5 grid using commands L, R, U, D. For example, `URDL` returns to start. Which sequence returns to the starting field as well?*）

![5x5方格机器人URDL指令示例图](./assets/Q-2023-BEBRAS-AU-R2-12.svg)

- (A) `ULDDRRUR`
- (B) `DDRUURUL`
- (C) `ULDDRRUL`
- (D) `LURRRDLD`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（`ULDDRRUL`）
- **严谨验算**：机器人想最终回到起点格，必须满足**横竖位移完全抵消不变量**：`U 的个数 = D 的个数` **且** `L 的个数 = R 的个数`（同时全程不出 $5\times 5$ 边界）。逐项统计：
  - `(A)` `ULDDRRUR`：`U=2, D=2`（平），`L=1, R=3`（净向右 2 格）✗；
  - `(B)` `DDRUURUL`：`U=3, D=2`（净向上 1 格），`L=1, R=2`（净向右 1 格）✗；
  - **`(C)` `ULDDRRUL`**：`U=2, D=2`（上下抵消！），`L=2, R=2`（左右抵消！），且坐标轨迹 `(0,0)→(0,1)→(-1,1)→(-1,0)→(-1,-1)→(0,-1)→(1,-1)→(1,0)→(0,0)` 全程稳居 $5\times 5$ 格内，完美回到起点 ✓；
  - `(D)` `LURRRDLD`：`U=1, D=2`（净向下 1 格），`L=2, R=3`（净向右 1 格）✗。
  - 唯一正确答案为 `(C)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Hard, *Moving Around*, Syria)：`ULDDRRUL`（`#R = #L = 2` 且 `#U = #D = 2`）。

## CPA 三阶启发锦囊
1. **锦囊 1（发现抵消魔法）**：向上走 1 格（`U`）再向下走 1 格（`D`）就互相抵消了；向左走 1 格（`L`）和向右走 1 格（`R`）也会互相抵消！
2. **锦囊 2（用数数代替画迷宫）**：想要最后回到原点，整串字母里 **`U` 和 `D` 必须一样多**，而且 **`L` 和 `R` 也必须一样多**！
3. **锦囊 3（四项点兵）**：数一数 `(C)` `ULDDRRUL`：有几个 `U`、几个 `D`？有几个 `L`、几个 `R`？全部两两配对抵消，最后一步再在方格上走一遍复核！

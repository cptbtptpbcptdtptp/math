---
question_id: Q-2022-BEBRAS-AU-R2-12
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 12
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Arranging Shapes
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Arranging Shapes
domain: 02-word-problems
skill_id: G1-02-04
archetype: 多步两两交换状态追踪与目标定位(图形棋盘交换)
knowledge_points: [抽象过滤无关图形只追踪参与交换的5个对象, 按顺序精确更新每次交换后的坐标位置]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 中
cognitive_traps: [看到16个图形眼花缭乱，没发现只有5个图形参与交换, 第4步把绿色圆圈当成在初始位置(1,3)而不是交换后的新位置(3,2)而误选(A)]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2022-BEBRAS-AU-R2-12.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 状态追踪, 抽象过滤]
---

## 题干
小海狸林奇在玩一个 $4\times 4$ 图形棋盘游戏（初始摆放见左上图）。接下来，她按从上到下的顺序做了 **4 次两两交换**（见右上图，每次让那两个图形互相换格子）。

请问 4 次交换全部结束后，**紫色菱形（中间有黑圆点）**最终停在棋盘的哪一个格子里？

（英文原题：*Rinki makes four swaps in order. What will the position of the purple diamond with a black dot be after the last swap?*）

![4×4图形棋盘与四步两两交换](./assets/Q-2022-BEBRAS-AU-R2-12.svg)

- (A) 棋盘 A（第 1 行第 3 列）
- (B) 棋盘 B（第 2 行第 1 列）
- (C) 棋盘 C（第 3 行第 2 列）
- (D) 棋盘 D（第 3 行第 4 列）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（第 3 行第 2 列）
- **严谨验算**：抽象过滤——16 个图形里只有 5 个参与了交换，其余 11 个纹丝不动！记位置为 `(行, 列)`（行从上到下 1～4，列从左到右 1～4），记录这 5 个图形的初始位置：
  - `绿星` = `(3, 2)`，`黄三角` = `(2, 1)`，`红星` = `(2, 2)`，`绿圆` = `(1, 3)`，`紫菱` = `(3, 4)`。
  逐步追踪交换：
  1. **第 1 步（绿星 ↔ 黄三角）**：`绿星` $\to (2, 1)$，`黄三角` $\to (3, 2)$；
  2. **第 2 步（黄三角 ↔ 红星）**：注意此时 `黄三角` 在 `(3, 2)`！交换后 `黄三角` $\to (2, 2)$，`红星` $\to (3, 2)$；
  3. **第 3 步（红星 ↔ 绿圆）**：此时 `红星` 在 `(3, 2)`！交换后 `红星` $\to (1, 3)$，**`绿圆` $\to (3, 2)$**；
  4. **第 4 步（绿圆 ↔ 紫菱）**：此时 `绿圆` 在 `(3, 2)`！交换后 **`紫菱` $\to (3, 2)$**，`绿圆` $\to (3, 4)$！
  所以紫色菱形最终停在 **`(第 3 行, 第 2 列)`**，即选项 **`(C)`**！（妙悟：这 4 步其实是把 `(3, 2)` 这个格子里的“接力棒”依次从绿星→黄三角→红星→绿圆→紫菱传了一圈！）经 Python 模拟验证无误。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Hard, *Arranging Shapes*, India): Answer = Row 3, Col 2 (Option C).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：千万别被 16 个花花绿绿的图形吓到！先只把右边 4 步里出现过的 **5 个图形**在棋盘里圈出来，其他 11 个根本没动过！
2. **锦囊 2（画图追踪）**：这 4 步交换其实是“**接力赛**”！你看：第 1 步是绿星换黄三角，第 2 步紧接着是黄三角换红星，第 3 步是红星换绿圆，第 4 步是绿圆换紫菱！
3. **锦囊 3（收口检验）**：盯住绿星一开始占着的那个格子（**第 3 行第 2 列**）：第 1 步黄三角搬进来了 $\rightarrow$ 第 2 步红星搬进来了 $\rightarrow$ 第 3 步绿圆搬进来了 $\rightarrow$ 第 4 步紫菱和绿圆一换，紫菱就稳稳坐进了第 3 行第 2 列！

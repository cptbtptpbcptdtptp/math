---
question_id: Q-2023-BEBRAS-AU-R2-06
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 6
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Where Is Beaver?(Medium)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Where Is Beaver?
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 多步绝对方向箭头指令迷宫追踪
knowledge_points: [按顺序逐条执行上下左右移动指令, 注意走过一格即到达相连的下一个房间]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1050
reading_load: 低
cognitive_traps: [中途漏走或重走一个箭头（特别是连续两个 ↓ 或 ← 或 → 时看花眼）, 把走廊长度当成多步而不是一个箭头走一间房]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 指令走位, 路径追踪]
---

## 题干
贝拉想从地图上的**【起点】**房间出发，去寻找好朋友波比的房间。地图上每个房间都画着不同的图形符号。

每个箭头代表贝拉顺着该方向的走廊**移动到相邻的下一个房间**。贝拉从【起点】出发，依次执行下面 **10 个箭头指令**：
**`↑` → `→` → `↓` → `↓` → `↑` → `←` → `←` → `↓` → `→` → `→`**

请问，贝拉最后停下来的波比房间，画着哪一个符号？

（英文原题：*Where Is Beaver? — Bella starts at START and follows the 10-arrow sequence `↑ → ↓ ↓ ↑ ← ← ↓ → →`, moving from one room to the next. Which symbol marks Bobby's room?*）

![河狸迷宫房间地图与10步箭头指令图](./assets/Q-2023-BEBRAS-AU-R2-06.svg)

- (A) 空心圆
- (B) 同心圆
- (C) 闪电
- (D) 爱心

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（同心圆）
- **严谨验算**：从【起点】出发，逐条编号执行 10 步指令（注意每个箭头对应穿过 1 条走廊进入下一间房）：
  1. 第 1 步 `↑`：起点 $\rightarrow$ **空心圆**
  2. 第 2 步 `→`：空心圆 $\rightarrow$ **叉号**
  3. 第 3 步 `↓`：叉号 $\rightarrow$ **三角**
  4. 第 4 步 `↓`：三角 $\rightarrow$ **方块**
  5. 第 5 步 `↑`：方块 $\rightarrow$ **三角**
  6. 第 6 步 `←`：三角 $\rightarrow$ **起点**
  7. 第 7 步 `←`：起点 $\rightarrow$ **半圆**
  8. 第 8 步 `↓`：半圆 $\rightarrow$ **云朵**
  9. 第 9 步 `→`：云朵 $\rightarrow$ **爱心**（注意云朵与同心圆之间夹着爱心房！）
  10. 第 10 步 `→`：爱心 $\rightarrow$ **同心圆**
  - 最终停在**同心圆**房间，选 `(B)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Medium, *Where Is Beaver?*, Japan)：Concentric circles symbol `(B)`.

## CPA 三阶启发锦囊
1. **锦囊 1（走一步划掉一个箭头）**：最容易出错的是连续两个相同箭头（比如 `↓ ↓`、`← ←`、`→ →`）看串行！每走完 1 步就在那个箭头上画个小勾。
2. **锦囊 2（找中途打卡点）**：前 6 步 `↑ → ↓ ↓ ↑ ←` 走完时，看看贝拉是不是正好又回到了**【起点】**！可以用这个“中转站”检查前半段有没有走错！
3. **锦囊 3（走完最后 4 步）**：从【起点】接着走 `← ↓ → →`：先左到半圆，下到云朵，右 1 格到爱心，再右 1 格就落到**同心圆**啦！

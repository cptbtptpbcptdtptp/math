---
question_id: Q-2024-BEBRAS-AU-R2-08
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 8
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Treasure Island
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Treasure Island
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 有向双色图路径可达性排除(乘船去宝藏岛)
knowledge_points: [按乘船种类序列在有向图中追踪所有可达岛屿集合, 逆向观察终点入口约束快速排除]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1220
reading_load: 中
cognitive_traps: [忽略题目问的是“不能到达”(cannot)而误选能到达的A/B/C, 忽略绿叉岛→粉圆岛和粉圆岛→蓝月岛是单向蓝帆船箭头]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 图论路径, 逆向排除]
---

## 题干
比尔在岛屿王国度假，岛屿之间有两种船按箭头方向航行：**蓝帆船**和**红轮船**（双向箭头表示可以往返，单向箭头只能顺着箭头走）。

比尔从左下角的**绿叉岛 ✖** 出发，每次按顺序选一艘船驶向下一个岛。请问下面哪一条乘船方案**不可能**把比尔送到右上角的**宝藏岛 ★**？

（英文原题：*Which of the following trips starting from Island X cannot help Bill to reach Island Star?*）

![岛屿王国双色航线图与选项](./assets/Q-2024-BEBRAS-AU-R2-08.svg)

- (A) 方案 A：红 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红
- (B) 方案 B：蓝 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红
- (C) 方案 C：蓝 $\rightarrow$ 蓝 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红
- (D) 方案 D：红 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 蓝 $\rightarrow$ 红

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（方案 D：红→红→蓝→蓝→红，无论怎么选岔路都无法到达宝藏岛 ★）
- **严谨验算**：从**绿叉岛 ✖** 出发逐一检验四个方案：
  - **(A) 红→红→蓝→红**：`✖ -(红)→ 粉圆 -(红)→ 绿圈 -(蓝)→ 灰山 -(红)→ ★` $\rightarrow$ **能到达**！
  - **(B) 蓝→红→蓝→红→蓝→红**：`✖ -(蓝)→ 粉圆 -(红)→ ✖ -(蓝)→ 粉圆 -(红)→ 绿圈 -(蓝)→ 灰山 -(红)→ ★` $\rightarrow$ **能到达**！
  - **(C) 蓝→蓝→红→蓝→红**：`✖ -(蓝)→ 火山 -(蓝)→ 粉圆 -(红)→ 绿圈 -(蓝)→ 灰山 -(红)→ ★` $\rightarrow$ **能到达**！
  - **(D) 红→红→蓝→蓝→红**：列出每一步可能到达的所有岛屿集合：
    - 起点：`{✖}`
    - 第 1 步（红）：`{粉圆}`
    - 第 2 步（红）：`{✖, 绿圈}`
    - 第 3 步（蓝）：`{火山, 粉圆, 灰山}`
    - 第 4 步（蓝）：`{✖, 粉圆, 蓝月, 绿圈}`（注意：第 4 步结束后**不可能**停在 `灰山`！）
    - 因为进入宝藏岛 `★` 的唯一船只是从 `灰山` 乘红轮船出发，第 4 步到不了 `灰山`，所以第 5 步乘红轮船绝对到不了 `★`（只能停在 `✖、火山、粉圆、绿圈`）！
  因此唯一**不能**到达宝藏岛的是 **`(D)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-CN-03 Treasure Island): Answer = D (cannot reach Treasure Island).

## CPA 三阶启发锦囊
1. **锦囊 1（审题看清“不能”）**：有 3 条路能到达宝藏岛，只有 **1 条**绝对到不了！先从简单的 4 步方案 A 试着找路。
2. **锦囊 2（守住唯一大门）**：倒着看宝藏岛 `★`！只有一条红轮船从**灰山岛 ▲** 驶向宝藏岛！也就是说，**倒数第 1 步之前**必须刚好停在灰山岛才行！
3. **锦囊 3（筛掉 D）**：方案 A、B、C 都能顺顺当当经由 `粉圆→绿圈→灰山→★` 抵达；而方案 D 走完前 4 步 `红→红→蓝→蓝` 后，无论怎么走都落不到灰山岛上，所以绝对到不了宝藏岛！选 (D)！

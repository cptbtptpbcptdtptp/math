---
question_id: Q-2020-BEBRAS-AU-R1-07
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 7
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Space Travel
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Space Travel
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 有向状态机按步追踪排错(太空旅行)
knowledge_points: [有向图箭头方向与标识追踪, 有限状态机逐条验证排除]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1160
reading_load: 中
cognitive_traps: [把单向箭头看反方向走, 漏看题干问的是“哪条路线**不能**回到地球”而误选了能回地球的选项]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 状态机, 有向图追踪]
---

## 题干
宇航员可以乘坐**火箭（橙标 `R`）**或**飞碟（青标 `S`）**沿着箭头方向在星球之间单向飞行。
- 例如：从**金星**出发，依次乘坐 `R → S → S`，会经过 `金星 →(R) 木星 →(S) 海王星 →(S) 土星`。

现在宇航员乔安娜被困在了**海王星**上，她想返回**地球**。请问下面哪一条路线**不能**把她带回地球？

（英文原题：*Joanna is stuck on Neptune and wants to come back home to Earth. Which of these routes will NOT bring Joanna back to Earth?*）

![太空航线图与4条备选路线](./assets/Q-2020-BEBRAS-AU-R1-07.svg)

- (A) `S → S → R`
- (B) `R → S → R → S`
- (C) `R → S → S → S → R`
- (D) `R → R → S`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（`R → S → R → S`）
- **严谨验算**：从起点**海王星**出发，严格按有向箭头与交通工具标记逐条追踪：
  - **(A) `S → S → R`**：`海王星 →(S) 土星 →(S) 天王星 →(R) 地球`（到达地球 ✓）；
  - **(B) `R → S → R → S`**：`海王星 →(R) 木星 →(S) 海王星 →(R) 木星 →(S) 海王星`（在海王星和木星之间来回打转，**最终仍在海王星** ✗）；
  - **(C) `R → S → S → S → R`**：`海王星 →(R) 木星 →(S) 海王星 →(S) 土星 →(S) 天王星 →(R) 地球`（到达地球 ✓）；
  - **(D) `R → R → S`**：`海王星 →(R) 木星 →(R) 水星 →(S) 地球`（到达地球 ✓）。
  因此唯一不能带她回地球的路线是 **`(B)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Medium (Space Travel, Slovenia): Answer is B (Neptune -> Jupiter -> Neptune -> Jupiter -> Neptune).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先在图上圈出起点**海王星**（左下角蓝色星球）和终点**地球**（右上角蓝绿星球），再圈出题目要找“**不能**回到地球”的那一条！
2. **锦囊 2（画图破案）**：把手指放在海王星上，试试 (B) 的前两步 `R → S`：坐火箭 `R` 飞到木星，再坐飞碟 `S` 居然又飞回海王星啦！
3. **锦囊 3（列式总结）**：既然 `R → S` 等于原地绕回海王星，那连续做两次 `R → S → R → S` 肯定还停在海王星上，回不了地球！快速核对 A、C、D 都能到地球，果断选 (B)！

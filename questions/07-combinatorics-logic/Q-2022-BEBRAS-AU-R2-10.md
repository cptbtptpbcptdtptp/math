---
question_id: Q-2022-BEBRAS-AU-R2-10
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 10
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Napping Together
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Napping Together
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 并查集连通性判定与去环连边计数(水獭牵海草午睡)
knowledge_points: [动态维护已连通的水獭小团体(并查集思想), 通过间接链路识别已相连水獭对避免重复连边]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1240
reading_load: 中
cognitive_traps: [只看 A-F 之前没直接遇见过就误以为要绑第4根海草，忽略了 A-E-D-F 已经把 A 和 F 间接地连在了一起, 把和 A 无关的 D-E、D-F 也算进 A 身上的海草数]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R2-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 并查集启蒙, 图连通性]
---

## 题干
水獭王国里，每当两只水獭相遇时，它们就会在彼此身上绑一根海草，防止午睡时飘散。但是为了避免海草打结，**如果两只水獭已经通过一条海草链（直接或间接地）连在一起了，它们就不再绑新的海草**（见下方 `A-B、A-C、B-C` 示例）。

现在有 6 只水獭（A、B、C、D、E、F）按下面的先后顺序相遇：
**`A - B`，`A - C`，`B - C`，`D - E`，`A - E`，`D - F`，`A - F`**

请问全部相遇结束后，**水獭 A 身上**一共绑着几根海草？

（英文原题：*When two otters meet, they wrap seaweed around themselves unless they are already connected through a seaweed chain. Otters meet in the order: A-B, A-C, B-C, D-E, A-E, D-F, A-F. How many seaweeds are wrapped around otter A?*）

![水獭相遇绑海草规则示例图](./assets/Q-2022-BEBRAS-AU-R2-10.svg)

- (A) 2 根
- (B) 3 根
- (C) 4 根
- (D) 5 根

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（**3 根**）
- **严谨验算**：逐步画边并追踪当前的连通水獭群：
  1. `A - B`：未相连 $\rightarrow$ **绑海草 ✓**（团体 `{A, B}`；A 身上 `1` 根）；
  2. `A - C`：未相连 $\rightarrow$ **绑海草 ✓**（团体 `{A, B, C}`；A 身上 `2` 根）；
  3. `B - C`：已在同一团体 `{A, B, C}`（经 `B-A-C` 相连）$\rightarrow$ 不绑 ✗；
  4. `D - E`：未相连 $\rightarrow$ **绑海草 ✓**（新建团体 `{D, E}`；不连 A）；
  5. `A - E`：`{A, B, C}` 与 `{D, E}` 尚未相连 $\rightarrow$ **绑海草 ✓**（合并为 `{A, B, C, D, E}`；A 身上 `3` 根）；
  6. `D - F`：`F` 尚未连入 $\rightarrow$ **绑海草 ✓**（合并为 `{A, B, C, D, E, F}`；不连 A）；
  7. `A - F`：关键陷阱！此时 `A` 和 `F` 已经通过 **`A — E — D — F`** 间接连在同一个大团体里了 $\rightarrow$ **不绑 ✗**！
  因此最后直接绑在 A 身上的海草只有 `A-B`、`A-C`、`A-E` 共 **3 根**！经 Python 并查集模拟验证无误，选 **`(B)`**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Hard, *Napping Together*, Taiwan): Answer = 3.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：在草稿纸上写下 6 个字母 `A, B, C, D, E, F`，按题目顺序一步一步连线！记住规则：连线前先看看能不能顺着已有的线从一只走到另一只！
2. **锦囊 2（画图追踪）**：前 5 步连完后，`A` 连着 `B、C、E`（身上已有 3 根海草），而 `E` 又连着 `D`。接着第 6 步 `D - F` 连上了——现在 6 只水獭是不是已经全连成一大家子了？
3. **锦囊 3（收口检验）**：最后第 7 步 `A` 遇见 `F` 时，顺着海草链找找看：`A → E → D → F` 已经能走通啦！所以 `A - F` **不会**再绑海草，数一数连在 A 上的线正好几根？

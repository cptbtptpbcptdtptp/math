---
question_id: Q-2022-BEBRAS-AU-R2-13
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 13
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Volcanoes
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Volcanoes
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 路网双割点断路连通性排除推理(火山封路)
knowledge_points: [移除指定顶点及其关联边后检验A到B连通性, 利用右端终点B的必经咽喉找出唯一双割点组合]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1290
reading_load: 中
cognitive_traps: [误以为上方顶路直通火山3（实际顶路只通到中间路口，火山3只和火山2及B前路口相连）, 只堵住火山1和2却漏看从中间路口直下火山4再到B的路线]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R2-13.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 图论割点, 连通性推理]
---

## 题干
小恐龙迪诺想沿着石子路从 **A 点**走到 **B 点**。为了安全，每当**某座火山喷发**时，**直接连在这座火山上的所有道路**都会被封闭（直到相邻的路口为止），迪诺不能经过喷发的火山和被封的路。

请问哪**两座火山同时喷发**时，迪诺就**绝对走不到 B 点**了？

（英文原题：*Dino wants to get from point A to point B. If a volcano erupts, all roads connected to the volcano are closed up to the next intersection. Which two volcanoes must erupt at the same time so that Dino can NOT reach point B?*）

![恐龙从A到B的火山石子路网](./assets/Q-2022-BEBRAS-AU-R2-13.svg)

- (A) 火山 1 和火山 2
- (B) 火山 3 和火山 2
- (C) 火山 2 和火山 4
- (D) 火山 1 和火山 4

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（**火山 2 和火山 4**）
- **严谨验算**：从终点 `B` 往回看最省力！仔细观察通往 `B` 前面那个总路口的所有来路：
  - 总路口只连着 3 个点：**火山 3、火山 2、火山 4**；
  - 但是**火山 3** 在左上方并没有连着 A 那边——火山 3 除了通往 B 前路口，**唯一另一条路只能往下连到火山 2**！
  - 因此从 `A` 出发的任何路线，想要到达 `B`，**必经火山 2 或火山 4 中的至少一座**！
  逐项验证其余选项是否仍能通行：
  - `(A)` 封 `1, 2`：可走 `A → 顶路中路口 → 火山 4 → B`（通 ✓）；
  - `(B)` 封 `3, 2`：可走 `A → 顶路中路口 → 火山 4 → B`（通 ✓）；
  - **`(C)` 封 `2, 4`**：火山 2 与火山 4 全部切断，火山 3 也成了孤岛，**A 与 B 彻底断开** ✗！
  - `(D)` 封 `1, 4`：可走 `A → 顶路中路口 → 火山 2 → B`（通 ✓）。
  经 Python 遍历全部 $\binom{4}{2}=6$ 对火山连通性检验，**唯一**能切断 A 到 B 的组合就是 **`(C)` 火山 2 和火山 4**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Hard, *Volcanoes*, Romania): Answer = Volcanoes 2 and 4.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：从起点 A 往右找路岔口太多容易花眼，试试**从终点 B 倒着往回看**！想走进 B 前面那个路口，最后一步只能从哪几座火山过来？
2. **锦囊 2（画图追踪）**：仔细看看最右上角的**火山 3**：它左边是空的、没有路通向 A！想上火山 3 只能先经过火山 2——所以如果火山 2 封了，火山 3 也就过不去了！
3. **锦囊 3（收口检验）**：剩下的出口就只剩**火山 2** 和**火山 4** 两条路啦！把这两座火山同时封住，A 到 B 就一根线也连不通；再检验另外三个选项，都能轻松找到绕过去的路！

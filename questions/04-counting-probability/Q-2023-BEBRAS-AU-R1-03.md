---
question_id: Q-2023-BEBRAS-AU-R1-03
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 3
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Pearls(Easy)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Pearls
domain: 04-counting-probability
skill_id: G1-04-03
archetype: 多重集合前后作差分类计数
knowledge_points: [按颜色形状分类清点前后数量, 差量求缺失元素并排除干扰项]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 980
reading_load: 低
cognitive_traps: [只看总颗数都少了3颗却没按颜色分开数, 误以为取珠必须保持原来顺序而犹豫]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2023-BEBRAS-AU-R1-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 集合减法, 分类统计]
---

## 题干
莫妮卡和迈克尔各自有一条 9 颗珍珠串成的项链。两人分别从自己的项链上取下了一些珍珠，合起来给好朋友安娜串了一条**6 颗珍珠的新项链**。

下图画出了他们**原来**的项链和**现在剩下**的项链。请问下面 `(A)`～`(D)` 中，哪一条才是安娜的新项链？

（英文原题：*Pearls — Monica and Michael each took several pearls from their own necklace to make a new necklace for their friend Anastasia. Comparing before and after, which is Anastasia's necklace?*）

![珍珠项链前后对比图](./assets/Q-2023-BEBRAS-AU-R1-03.svg)

- (A) 项链 A（3 颗橙三角 + 3 颗紫方）
- (B) 项链 B（2 颗橙三角 + 4 颗紫方）
- (C) 项链 C（含绿圆和蓝星）
- (D) 项链 D（含绿圆和蓝星）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`
- **严谨验算**：按珠子的种类（颜色+图案）分别做减法（集合差集）：
  1. **莫妮卡的项链**：
     - 原来：5 颗紫方 + 4 颗绿圆（共 9 颗）；
     - 现在：2 颗紫方 + 4 颗绿圆（共 6 颗）；
     - 取走的珍珠：$5 - 2 = \mathbf{3\text{ 颗紫方}}$，$4 - 4 = 0$ 颗绿圆。
  2. **迈克尔的项链**：
     - 原来：5 颗蓝星 + 4 颗橙三角（共 9 颗）；
     - 现在：5 颗蓝星 + 1 颗橙三角（共 6 颗）；
     - 取走的珍珠：$5 - 5 = 0$ 颗蓝星，$4 - 1 = \mathbf{3\text{ 颗橙三角}}$。
  3. **核对选项**：安娜的新项链必须恰好由 **3 颗紫方 + 3 颗橙三角**组成，绝不能有绿圆或蓝星。排除含绿圆/蓝星的 `(C)(D)`，排除有 4 颗紫方的 `(B)`，唯一正确答案为 `(A)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Easy, *Pearls*, North Macedonia)：缺失 3 颗紫珠与 3 颗橙红珠，对应选项 `(A)`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：珍珠不会凭空变出新颜色！看看莫妮卡和迈克尔各少了什么颜色的珠子，安娜的新项链里就只能有这些少了的珠子。
2. **锦囊 2（分色清点）**：先数绿圆和蓝星——原来各有 4 颗绿圆、5 颗蓝星，现在还是 4 颗绿圆、5 颗蓝星，一颗都没少！立刻就能划掉哪两个选项？
3. **锦囊 3（列式核对）**：紫方从 5 颗变 2 颗（少了 3 颗），橙三角从 4 颗变 1 颗（少了 3 颗）。数一数 `(A)` 和 `(B)` 谁正好是 3 紫 + 3 橙！

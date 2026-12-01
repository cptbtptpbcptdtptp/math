---
question_id: Q-2022-BEBRAS-AU-R2-09
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 9
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Fruit Road
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Fruit Road
domain: 04-counting-probability
skill_id: G1-04-02
archetype: 决策树路径条件枚举与排除计数(水果小路)
knowledge_points: [在树形岔路图中沿根到叶有序枚举全部路径, 同时施加包含条件(有菠萝)与排除条件(无橙子)精准计数]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1080
reading_load: 低
cognitive_traps: [看到上半支第3条路末尾有菠萝却忘了中间踩到了橙子而多算成4条, 没沿着树枝从头到尾看漏掉某条岔路]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2022-BEBRAS-AU-R2-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 树形枚举, 条件计数]
---

## 题干
小海狸妮丽达从**家**出发，一路向右走到**河边**（只能向右走，不能回头），把经过路上的 **3 个水果**全部采下来，到了河边一起吃掉。

她希望这 3 个水果里**一定要有菠萝**，但是**一定不能有橙子**。请问她一共有多少条不同的路线可以走？

（英文原题：*Beaver Nerida walks from her home to the river and collects all three fruits on her path. She wants to eat a pineapple but NOT an orange. How many different paths could she use?*）

![海狸家到河边的水果小路决策树](./assets/Q-2022-BEBRAS-AU-R2-09.svg)

- (A) 2 条
- (B) 3 条
- (C) 4 条
- (D) 5 条

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（**3 条**）
- **严谨验算**：从左到右把树形图全部 8 条“家→河边”路线有序枚举并逐条校验（有菠萝 ✓ 且无橙子 ✓）：
  1. `梨 → 葡萄 → 苹果`：无菠萝 ✗；
  2. `梨 → 葡萄 → 樱桃`：无菠萝 ✗；
  3. `梨 → 橙子 → 菠萝`：虽有菠萝，但**踩到了橙子** ✗；
  4. `梨 → 橙子 → 香蕉`：无菠萝且有橙子 ✗；
  5. `菠萝 → 葡萄 → 橙子`：虽有菠萝，但**末尾有橙子** ✗；
  6. **`菠萝 → 葡萄 → 草莓`**：有菠萝 ✓、无橙子 ✓ $\Rightarrow$ **第 1 条！**
  7. **`菠萝 → 苹果 → 香蕉`**：有菠萝 ✓、无橙子 ✓ $\Rightarrow$ **第 2 条！**
  8. **`菠萝 → 苹果 → 蓝莓`**：有菠萝 ✓、无橙子 ✓ $\Rightarrow$ **第 3 条！**
  经 Python 完整路径枚举，恰好有 **`3` 条**，选 **`(B)`**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Medium, *Fruit Road*, Uruguay): Answer = 3.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：用“**剪枝法**”超快！先把图里所有的**橙子**打个大叉 `×`，只要碰到橙子的路直接封死不能走！
2. **锦囊 2（画图追踪）**：先看上面“梨”那一大分支：走葡萄那两条都没菠萝；走橙子那两条已经被封死了——所以上面大分支 **0 条**符合！
3. **锦囊 3（收口检验）**：再看下面“菠萝”那一大分支：一出门就已经拿到菠萝啦！后面一共有 4 条路通往河边，扣掉末尾踩到橙子的那 1 条，还剩几条？

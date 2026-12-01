---
question_id: Q-2019-KANG-G1-CA-01
paper_id: PAPER-2019-KANG-G1-CA
question_no: 1
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第1题(3分)
source_label: 2019加拿大袋鼠数学G1-2·第1题
domain: 01-calculation-algebra
skill_id: G1-01-01
archetype: 10以内数的大小比较与严格小于判别
knowledge_points: [10以内整数大小比较, 区分“小于7”与“小于等于7”的边界]
grade_band: [G1上]
difficulty_star: 1★
difficulty_score: 830
reading_load: 低
cognitive_traps: [忽略“小于7”不包括7本身而误选含有7的云朵C]
has_figure: true
figure_paths: [questions/01-calculation-algebra/assets/Q-2019-KANG-G1-CA-01-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分基础题, 比大小, 边界审题]
---

## 题干
下面哪一朵云里面**所有**的数字都**小于 7**？

（英文原题：*Which cloud contains only numbers less than 7?*）

![五朵写有数字的云朵](./assets/Q-2019-KANG-G1-CA-01-fig1.svg)

- (A) 云朵 A
- (B) 云朵 B
- (C) 云朵 C
- (D) 云朵 D
- (E) 云朵 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（云朵 D）
- **严谨验算**：逐朵检查每朵云里的数字，只要出现大于或等于 `7` 的数字就排除：
  - **(A)** `6, 1, 7, 8`：含有 `7` 和 `8`（不小于 `7`），排除；
  - **(B)** `5, 2, 9, 3`：含有 `9`（大于 `7`），排除；
  - **(C)** `6, 2, 7, 4`：含有 `7`（`7` 等于 `7`，不是小于 `7`！），排除；
  - **(D)** `1, 3, 5, 2`：全部都严格小于 `7`，**符合条件**！
  - **(E)** `10, 8, 7, 9`：全部大于或等于 `7`，排除。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q1): **D**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出关键词**“所有”**和**“小于 7”**！想一想：`7` 自己算不算小于 `7`？（不算！`7 = 7`，只能找 `1, 2, 3, 4, 5, 6`！）
2. **锦囊 2（画图破案）**：当“数字小警察”逐朵搜查：每朵云只要抓到一个 `7` 或比 `7` 大的“捣蛋鬼”，就立刻给这朵云打个叉！
3. **锦囊 3（列式总结）**：抓完捣蛋鬼后，(A) 有 7、8，(B) 有 9，(C) 有 7，(E) 全都不小于 7，只剩 (D) 里的 `1, 2, 3, 5` 全乖乖小于 7，稳选 (D)！

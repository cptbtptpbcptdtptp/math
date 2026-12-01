---
question_id: Q-2020-IHC-S-T-F08
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: F08
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·F组第8题
source_label: 2020希望数学(HMTC)一年级团体战·F组第8题
domain: 02-word-problems
skill_id: G1-02-03
archetype: 看图点数基础移多补少(移差的一半)
knowledge_points: [准确数出上下两行数量(9株与3株)求相差数6, 理解移多补少只需移动相差数的一半而非全部差值]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 890
reading_load: 低
cognitive_traps: [算出第一行比第二行多6株就直接全移过去错选E(6), 数错第一行9株仙人掌]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2020-IHC-S-T-F08.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战F组, 移多补少, 平分相差数]
---

## 题干
从第一行移（ ）株到第二行后，两行的仙人掌就一样多。

![第一行9株仙人掌、第二行3株仙人掌的两行对比图](./assets/Q-2020-IHC-S-T-F08.svg)

- (A) 1
- (B) 2
- (C) 3
- (D) 4
- (E) 6

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（3 株）
- **严谨验算**：
1. **点数两行原有数量**：第一行有 `9` 株，第二行有 `3` 株；
2. **求相差数并移一半**：
   - 第一行比第二行多出 $9 - 3 = 6$（株）；
   - 把多出来的 `6` 株平均分成两份（每份 `3` 株），把其中 `3` 株移给第二行；
3. **验证**：移动后第一行 $9 - 3 = 6$ 株，第二行 $3 + 3 = 6$ 株，正好一样多！选 **`(C)`**。
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 F 组第 8 题官方答案：`C`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先对齐数一数：第一行有 `9` 株，第二行有 `3` 株，第一行尾巴上多出来几株？（$9 - 3 = 6$ 株！）
2. **锦囊 2（画图破案）**：千万别把多出来的 `6` 株全搬走——全搬走的话第二行反而多 6 株啦！
3. **锦囊 3（列式总结）**：把多出来的 `6` 株**对半分**（$3 + 3 = 6$），只移一半即 **`3`** 株给第二行，两行就都是 6 株啦，选 `(C)`！

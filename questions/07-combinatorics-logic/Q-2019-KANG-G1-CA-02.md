---
question_id: Q-2019-KANG-G1-CA-02
paper_id: PAPER-2019-KANG-G1-CA
question_no: 2
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第2题(3分)
source_label: 2019加拿大袋鼠数学G1-2·第2题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 环形周期珠串局部片段识别
knowledge_points: [环形珠串相邻颜色特征观察, 排除法匹配连续三珠片段]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 910
reading_load: 低
cognitive_traps: [忘记珠串是圆环可以顺时针或逆时针看, 没抓住黑珠两侧必为一白一灰的核心规律]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2019-KANG-G1-CA-02-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分基础题, 找规律珠串, 相邻特征]
---

## 题干
下面哪一个图形是这条项链的**一部分**？

（英文原题：*Which figure shows a part of this necklace?*）

![黑白灰项链与五个三珠片段选项](./assets/Q-2019-KANG-G1-CA-02-fig1.svg)

- (A) 灰—白—黑
- (B) 白—黑—白
- (C) 白—黑—灰
- (D) 灰—黑—灰
- (E) 黑—灰—黑

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（片段 C）
- **严谨验算**：观察整条 12 颗珠子的环形项链，顺时针排列为：`黑-白-白-黑-灰-灰-黑-白-白-黑-灰-灰`（周期为 `6`）。
  - **关键结构**：每两颗白珠连在一起，每两颗灰珠连在一起，**每一颗黑珠都恰好夹在一颗白珠和一颗灰珠中间**，而且白珠与灰珠从不直接相邻！
  - 逐项核对：
    - (A) 灰—白—黑：灰珠和白珠直接挨在一起，项链里不存在；
    - (B) 白—黑—白：黑珠两边都是白珠，不存在；
    - **(C) 白—黑—灰**：黑珠一边白、一边灰，**完全吻合**！
    - (D) 灰—黑—灰：黑珠两边都是灰珠，不存在；
    - (E) 黑—灰—黑：两颗黑珠之间夹着 2 颗灰珠而不是 1 颗，不存在。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q2): **C**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：盯住项链上最显眼的**黑色珠子**看！看看每一颗黑珠子左手边和右手边分别拉着谁？
2. **锦囊 2（画图破案）**：每颗黑珠子就像“小保安”，一边拉着白珠子，另一边拉着灰珠子，把白珠子和灰珠子隔开！
3. **锦囊 3（列式总结）**：对照五个选项，只有 (C) 是黑珠子站在中间，一边白一边灰，稳稳选 (C)！

---
question_id: Q-2023-BEBRAS-AU-R2-03
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 3
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·New Car(Easy)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·New Car
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 逻辑与(AND)三条件全满足筛选
knowledge_points: [拆分复合条件为三条独立判据, 逐车打勾叉检验全部满足项]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [只看到红色和续航长就误选汽油车 IT Car, 把“至少 150 公里”看反误选 120 公里]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R2-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 逻辑AND, 多条件排除]
---

## 题干
克里斯汀想买一辆新车，她的要求必须**同时满足**以下 3 个条件：
1. 车身是**红色**的；
2. 动力是**电动**的；
3. 充一次电**至少**能开 **150 公里**。

请查看下方 4 款汽车的参数表，克里斯汀应该买哪一辆车？

（英文原题：*New Car — Christine wants a red, electric car that can drive at least 150 km without recharging. Which car should she purchase?*）

![四款候选汽车参数表](./assets/Q-2023-BEBRAS-AU-R2-03.svg)

- (A) Shopper
- (B) Comet
- (C) AG12
- (D) IT Car

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（AG12）
- **严谨验算**：用逻辑与（`红 AND 电动 AND 续航 >= 150`）逐车检验：
  - `(A)` **Shopper**：红 ✓、电动 ✓、续航 120 公里（$< 150$）✗；
  - `(B)` **Comet**：黑 ✗、电动 ✓、续航 250 公里 ✓；
  - `(C)` **AG12**：红 ✓、电动 ✓、续航 200 公里（$\ge 150$）✓ $\Rightarrow$ 全部满足！
  - `(D)` **IT Car**：红 ✓、汽油 ✗、续航 350 公里 ✓。
  - 唯一同时满足 3 个条件的是 `(C)` AG12。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Easy, *New Car*, UK)：The AG12 fits all Christine's requirements.

## CPA 三阶启发锦囊
1. **锦囊 1（列三道安检门）**：给 4 辆车设三道安检：① 红色？② 电动？③ 续航 ≥ 150 公里？少过一道门都要淘汰！
2. **锦囊 2（逐个刷掉违规车）**：Comet 是黑色的（踢掉）；IT Car 烧汽油不是电动（踢掉）；只剩 Shopper 和 AG12！
3. **锦囊 3（比续航数字）**：120 和 200 哪一个达到了“至少 150 公里”？选出过关的那一辆！

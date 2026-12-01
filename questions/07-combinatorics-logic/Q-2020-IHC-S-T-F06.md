---
question_id: Q-2020-IHC-S-T-F06
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: F06
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·F组第6题
source_label: 2020希望数学(HMTC)一年级团体战·F组第6题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 4×4方格四圆点顺时针90度旋转周期规律
knowledge_points: [识别4颗蓝点沿方格四条外边依次顺时针旋转90度的规律, 区分最左列E与中间列B及对角线A/D]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 890
reading_load: 低
cognitive_traps: [未看清第4幅应落在最左侧第1列而错选中间列B]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-F06.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战F组, 位置旋转规律, 4×4方格]
---

## 题干
观察下面前三个 $4 	imes 4$ 方格中蓝色圆点的位置变化规律，第四个方格“?”处应选（ ）。

![4乘4网格中4个蓝圆点依次出现在顶行、右列、底行与问号及A到E选项图](./assets/Q-2020-IHC-S-T-F06.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)`
- **严谨验算**：
1. **追踪 4 颗蓝点组成的整排位置**：
   - 第 1 格：在正方形的**最上边**（第 1 行）；
   - 第 2 格：顺时针转 $90^\circ$ 到**最右边**（第 4 列）；
   - 第 3 格：再顺时针转 $90^\circ$ 到**最下边**（第 4 行）；
   - 第 4 格：继续顺时针转 $90^\circ$，应转到**最左边**（第 1 列）。
2. **比对选项**：只有 **`(E)`** 的 4 颗蓝点排在最左侧第 1 列，选 `(E)`。
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 F 组第 6 题官方答案：`E`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：把 4 颗蓝圆点看成一整排小士兵，看看它们依次站在大正方形的哪一条边上？
2. **锦囊 2（画图破案）**：第 1 格站**上边**，第 2 格顺时针转到**右边**，第 3 格顺时针转到**下边**——下一步该转到哪一条边？
3. **锦囊 3（列式总结）**：顺着“上 → 右 → 下 → **左**”转一圈，第 4 格应该排在最左边那一列，选 **`(E)`**！

---
question_id: Q-2020-IHC-S-T-E07
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: E07
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·E组第7题
source_label: 2020希望数学(HMTC)一年级团体战·E组第7题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 三角形三顶点与中心数加减运算规律推理
knowledge_points: [从前三组三角形验证左下加右下减顶等于中心的通用公式, 代入含零顶点计算第四个三角形中心问号]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 低
cognitive_traps: [只试第一个三角形误猜1+3=4未验证后两个三角形, 看到顶部是0时忘记减0不变]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-E07.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战E组, 数图找规律, 加减建模]
---

## 题干
观察下面四个三角形中顶点数字与中心数字之间的规律，第四个三角形中间的“?”是（ ）。

![四个带顶点圆圈数字和中心数字的三角形数图找规律求第四个中心问号](./assets/Q-2020-IHC-S-T-E07.svg)

- (A) 5
- (B) 6
- (C) 7
- (D) 8
- (E) 9

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)`（9）
- **严谨验算**：
1. **观察前三个三角形的四个数字关系**：
   - 第 1 个图：底角 `2` 和 `3`，顶角 `1`，中心 `4` $ightarrow$ $2 + 3 - 1 = 4$；
   - 第 2 个图：底角 `2` 和 `6`，顶角 `3`，中心 `5` $ightarrow$ $2 + 6 - 3 = 5$；
   - 第 3 个图：底角 `2` 和 `8`，顶角 `7`，中心 `3` $ightarrow$ $2 + 8 - 7 = 3$。
2. **确认唯一规律**：**中心数 = 左下角数 + 右下角数 − 顶角数**。
3. **计算第 4 个图**：$4 + 5 - 0 = 9$，选 **`(E)`**。
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 E 组第 7 题官方答案：`E`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：找数图规律要同时照顾好前三个图！看看每个三角形最底下那两个数加起来是多少：`2+3=5`、`2+6=8`、`2+8=10`！
2. **锦囊 2（画图破案）**：把刚才算出的底角和（`5、8、10`）和顶角数字（`1、3、7`）比一比，再看看中间的数（`4、5、3`）——发现了吗？
3. **锦囊 3（列式总结）**：底角相加再减去顶角就等于中间的数！所以第 4 个图：$4 + 5 - 0 = 9$，选 `(E)`！

---
question_id: Q-2020-KANG-G1-CA-07
paper_id: PAPER-2020-KANG-G1-CA
question_no: 7
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第7题(4分)
source_label: 2020加拿大袋鼠数学G1-G2·第7题
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 方格折线路径总长计算与中点定位
knowledge_points: [方格折线逐段数边长求和, 等距相遇转化为求路径总长的一半]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1040
reading_load: 低
cognitive_traps: [数拐点个数代替数格子边数, 目测觉得中间C点最靠中误选C]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-KANG-G1-CA-07-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分题, 方格路径, 中点相遇]
---

## 题干
两只小狗沿着公园里的粗黑折线小路散步。一只小狗从 `P` 点出发走向 `Q` 点，另一只小狗从 `Q` 点出发走向 `P` 点。如果它们走过的**路程一样长**，请问它们会在哪个点相遇？

（英文原题：*Two dogs want to walk along the path in the park (marked by the thick black line). One dog goes from P to Q, and the other from Q to P. If they cover the same distance, where are they going to meet?*）

![公园方格折线路径相遇](./assets/Q-2020-KANG-G1-CA-07-fig1.svg)

- (A) 在 A 点
- (B) 在 B 点
- (C) 在 C 点
- (D) 在 D 点
- (E) 在 E 点

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)（在 D 点）`
- **严谨验算**：将 4×4 方格的每 1 小格边长记为 `1` 步，沿粗黑线从 `P` 走到 `Q` 逐段累加：
  1. `P(0,4) → (0,0)` 上 4 步（累计 4）→ `(1,0)` 右 1 步（5）→ `(1,2)` 下 2 步（7）→ `(2,2)` 右 1 步（8）；
  2. 向上经 `A(2,1)`（第 **9** 步）到 `B(2,0)`（第 **10** 步）→ 右到 `C(3,0)`（第 **11** 步）→ 向下经 **`D(3,1)`（第 12 步）**、`E(3,2)`（第 13 步）到 `(3,3)`（第 14 步）；
  3. 左 2 步到 `(1,3)`（16）→ 下 1 步到 `(1,4)`（17）→ 右 3 步到 `(4,4)`（20）→ 上 4 步到 `Q(4,0)`（总长 **24** 步）。
  两只小狗走同样路程相遇，相遇点在距离 `P` 和 `Q` 各 `24 ÷ 2 = 12` 步处，正好是 **`D` 点**，故选 `(D)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q7): D (at D)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：“走过路程一样长”说明相遇点就是整条黑线的**正中间（一半处）**！千万不能靠眼睛猜，必须数格边！
2. **锦囊 2（画图破案）**：两只手指同时从 `P` 和 `Q` 出发，每次同步走 1 小格边，看最后在哪一点碰头；或者先数清全长 `24` 格，再从 `P` 顺着黑线数到第 `12` 格。
3. **锦囊 3（列式总结）**：总长 `4+1+2+1+2+1+3+2+1+3+4 = 24` 格，一半是 `12` 格；从 `P` 数到 `A` 是 9、`B` 是 10、`C` 是 11、`D` 正好是 `12`，选 (D)！

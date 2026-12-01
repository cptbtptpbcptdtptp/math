---
question_id: Q-2021-KANG-G1-CA-01
paper_id: PAPER-2021-KANG-G1-CA
question_no: 1
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第1题(3分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第1题
domain: 04-counting-probability
skill_id: G1-04-01
archetype: 重叠直小棒根数辨析与端点数法
knowledge_points: [识别完整直线段, 按端点两两配对或顺直延伸数重叠小棒]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 860
reading_load: 低
cognitive_traps: [把交叉点截断误当成多根短棒, 漏看斜着穿过的直小棒]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2021-KANG-G1-CA-01-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分基础题, 重叠计数, 数小棒]
---

## 题干
一只小袋鼠用 **3 根**像下图这样的直小棒来摆图形。摆的时候**不能**把小棒折弯，也**不能**把小棒折断。请问下面哪个图形可能是小袋鼠摆出来的？

（英文原题：*A kangaroo laid out 3 sticks like this to make a shape. It is not allowed to bend or to break the sticks. Which shape could the kangaroo make?*）

![三根小棒摆图形](./assets/Q-2021-KANG-G1-CA-01-fig1.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)`（图 E（3 根直小棒））
- **严谨验算**：每根直小棒不能折弯或折断，因此图形中每一条笔直贯通的线段就是 1 根小棒（每根小棒恰好有 2 个露在外面的端点）：
  1. `(A)` 有横、竖及两条斜线，共 **4 根**直小棒（8 个端点）；
  2. `(B)` 有左右 2 根竖棒 + 中间交叉的 2 根斜棒，共 **4 根**；
  3. `(C)` 与 `(D)` 均由两组平行斜棒围成，各需 **4 根**；
  4. `(E)` 由 1 根竖棒 + 2 根斜棒交于中心（6 个端点），正好是 **3 根**小棒！故唯一选 `(E)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q1 = E。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出“**3 根**”和“**不能折弯或折断**”，说明每根小棒都必须是笔直的一长条。
2. **锦囊 2（画图破案）**：用手指顺着每条直线从一头划到另一头边划边数；也可以数外圈的小棒头，3 根小棒正好有 `3 + 3 = 6` 个头！
3. **锦囊 3（列式总结）**：(A)(B)(C)(D) 都是 4 根小棒，只有 `(E)` 正好是 3 根（6 个头），稳选 `(E)`！

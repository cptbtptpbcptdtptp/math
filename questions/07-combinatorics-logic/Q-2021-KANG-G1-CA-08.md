---
question_id: Q-2021-KANG-G1-CA-08
paper_id: PAPER-2021-KANG-G1-CA
question_no: 8
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第8题(4分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第8题
domain: 07-combinatorics-logic
skill_id: G1-07-03
archetype: 多架跷跷板天平传递链求最重物体
knowledge_points: [天平下沉代表更重, 用大于号串起传递链或淘汰输家找冠军]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1040
reading_load: 低
cognitive_traps: [看反跷跷板高低把翘起当更重, 没把四架天平串起来只看其中一架乱猜]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-KANG-G1-CA-08-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分题, 天平比轻重, 传递推理]
---

## 题干
几个玩具被放在了四架天平上。**较重的玩具在低的一端**，较轻的玩具在高的一端。请问这 5 个玩具中，哪一个**最重**？

（英文原题：*A bunch of toys are placed on weigh scales. A heavier toy is lower than a lighter toy. Which of the 5 toys is the heaviest?*）

![四架天平五种玩具比轻重](./assets/Q-2021-KANG-G1-CA-08-fig1.svg)

- (A) 小企鹅
- (B) 小飞机
- (C) 红苹果
- (D) 小青蛙
- (E) 铅笔

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（红苹果）
- **严谨验算**：下沉表示更重，逐架天平读出轻重关系：
  1. 天平 1：小企鹅 > 小青蛙；
  2. 天平 2：小飞机 > 铅笔；
  3. 天平 3：红苹果 > 小飞机；
  4. 天平 4：铅笔 > 小企鹅。
  串成完整传递链：$\text{红苹果} > \text{小飞机} > \text{铅笔} > \text{小企鹅} > \text{小青蛙}$（或用淘汰法：青蛙、铅笔、飞机、企鹅都曾被翘起过，唯独红苹果从未输过）。故最重的是红苹果 `(C)`！
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q8 = C。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出“**较重的在低的一端**”和“**最重**”。
2. **锦囊 2（画图破案）**：玩“打擂台淘汰法”！只要哪件玩具在天平上被翘高过，它就肯定不是最重的——依次划掉青蛙、铅笔、飞机、企鹅！
3. **锦囊 3（列式总结）**：5 个玩具淘汰 4 个，唯一稳坐低端没输过的重量级冠军就是红苹果 `(C)`！

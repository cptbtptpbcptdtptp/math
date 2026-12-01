---
question_id: Q-2021-KANG-G1-CA-13
paper_id: PAPER-2021-KANG-G1-CA
question_no: 13
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第13题(5分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第13题
domain: 02-word-problems
skill_id: G1-02-04
archetype: 未知数抵消与总量守恒(设具体数检验)
knowledge_points: [理解第二枝吃的等于第一枝剩下的构成一枝总量守恒, 用举具体例子法验证不变结果]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1210
reading_load: 高
cognitive_traps: [因为不知道第一枝具体吃了几片就觉得算不出来而卡住, 误把剩下当成一半的一半错选A(5)]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴区, 总量守恒, 举特例法]
---

## 题干
一只袋鼠午餐有两根树枝，每根树枝上都有 **10 片**叶子。袋鼠先从第一根树枝上吃掉了一些叶子；接着，它从第二根树枝上吃掉的叶子数，**正好等于第一根树枝上剩下的叶子数**。请问最后两根树枝上**一共还剩**多少片叶子？

（英文原题：*A kangaroo had two branches for lunch. Each branch had 10 leaves. The kangaroo first ate some leaves from one branch. Then, from the second branch, it ate as many leaves as were left on the first branch. How many leaves in total were left on the two branches?*）

- (A) 5
- (B) 6
- (C) 8
- (D) 10
- (E) 15

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（10 片）
- **严谨验算**：- **方法一（守恒抵消法）**：设第一根吃了 $x$ 片，则第一根剩 $10 - x$ 片；第二根吃掉了和第一根剩下一样多的 $10 - x$ 片，所以第二根剩 $10 - (10 - x) = x$ 片。两根剩下的总片数 $= (10 - x) + x = \mathbf{10}$ 片！
- **方法二（举特例秒验）**：假设第一根吃了 3 片 $\to$ 第一根剩 7 片 $\to$ 第二根吃 7 片剩 3 片 $\to$ 一共剩 $7 + 3 = \mathbf{10}$ 片！（换成吃 4 片：剩 $6 + 4 = 10$ 片，永远不变！）选 `(D)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q13 = D。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：每根树枝原来都有 `10` 片叶子，重点圈出“第二根吃掉的 = 第一根剩下的”。
2. **锦囊 2（画图破案）**：没告诉你第一根吃了几片，说明不管吃几片答案都一样！当小实验家试一试：假如第一根吃了 2 片剩 8 片，第二根吃 8 片剩 2 片，合起来剩几片？再换吃 4 片试试？
3. **锦囊 3（列式总结）**：第一根剩下的 + 第二根剩下的永远刚好凑满一整根树枝 `10` 片！选 `(D)`！

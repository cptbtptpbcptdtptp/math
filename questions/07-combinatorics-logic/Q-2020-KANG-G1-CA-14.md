---
question_id: Q-2020-KANG-G1-CA-14
paper_id: PAPER-2020-KANG-G1-CA
question_no: 14
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第14题(5分)
source_label: 2020加拿大袋鼠数学G1-G2·第14题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 有向箭头关系链推理找最矮
knowledge_points: [有向图箭头含义转化, 最矮者无射出箭头特征锁定]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 中
cognitive_traps: [把箭头方向看反误选最高的B, 未看清D指向C的箭头误以为D最矮]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-KANG-G1-CA-14-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分题, 逻辑推理, 有向关系链, 高矮排序]
---

## 题干
在下图中，如果有一个箭头从某个人指向另一个人，就表示**第一个人比第二个人高**。例如，箭头从 `B` 指向 `A`，就表示 **`B` 比 `A` 高**。请问这六个人里，**谁最矮**？

（英文原题：*In this figure, an arrow pointing from one person to another means that the first person is taller than the second. For example, person B is taller than person A. Who is the shortest?*）

![六人高矮有向箭头关系图](./assets/Q-2020-KANG-G1-CA-14-fig1.svg)

- (A) A
- (B) B
- (C) C
- (D) D
- (E) E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)（C）`
- **严谨验算**：箭头 `X → Y` 表示 `X 比 Y 高`。最矮的人不可能比其他任何人高，因此**不会有任何箭头从他出发**。
  逐一核对图中全部 7 条箭头：
  - `B → A`、`B → F`（B 不是最矮，且最高）；
  - `A → D`（淘汰 A）；`F → E`、`F → C`（淘汰 F）；
  - `E → D`（淘汰 E）；`D → C`（淘汰 D）。
  完整关系链为 `B > A > D > C` 与 `B > F > E > D > C`，唯独 **`C`** 没有任何射出的箭头且所有人都比 `C` 高，故选 `(C)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q14): C (Person C)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先用题目给的例子定方向——箭头从 `B` 射向 `A`，意思是 `B` 高、`A` 矮，也就是**箭头尖尖扎着的是较矮的那个人**！
2. **锦囊 2（画图破案）**：做一个“淘汰游戏”！只要某个人有箭头**往外射出去**，说明他比别人高，肯定不是最矮的，直接把他划掉！看看谁身上**一根射出去的箭头都没有**！
3. **锦囊 3（列式总结）**：`B, A, F, E, D` 都有往外射出的箭头，只有 `C` 只收箭头不射箭头，稳是最矮，选 (C)！

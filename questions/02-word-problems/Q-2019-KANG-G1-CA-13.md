---
question_id: Q-2019-KANG-G1-CA-13
paper_id: PAPER-2019-KANG-G1-CA
question_no: 13
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第13题(5分)
source_label: 2019加拿大袋鼠数学G1-2·第13题
domain: 02-word-problems
skill_id: G1-02-01
archetype: 和倍差倍启蒙-一半关系与相差数线段图建模
knowledge_points: [把“一半”转化为1份与2份线段图, 由相差1份对应8只推出各自数量并求和]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1210
reading_load: 高
cognitive_traps: [算出羊有16只后直接误选A(16)忘记加上牛的8只, 把8只当成总和的一半算错]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴区, 线段图, 一半与相差数]
---

## 题干
一个农场里只有**羊**和**牛**。已知羊比牛多 **8 只**，而且牛的数量正好是羊的**一半**。请问这个农场里**一共有**多少只动物？

（英文原题：*On a farm, there are only sheep and cows. The number of sheep is 8 more than the number of cows. The number of cows is half the number of sheep. How many animals are on the farm?*）

- (A) 16
- (B) 18
- (C) 20
- (D) 24
- (E) 28

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（24）
- **严谨验算**：用线段图把“牛是羊的一半”画出来：
  - 牛：`[  1 份  ]`
  - 羊：`[  1 份  ][  1 份  ]`（羊正好是 2 份）
  1. 羊比牛多出恰好 **1 份**，题目说羊比牛多 **8 只**，所以 **1 份 = 8 只**！
  2. 因此：牛有 **8 只**，羊有 $8 + 8 = 16$（只）；
  3. 农场里动物总数（共 3 份）：$8 + 16 = 24$（只）！
  检验：$16 - 8 = 8$（羊比牛多 8 只），$8$ 正好是 $16$ 的一半，完美符合！选 `(D)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q13): **D**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出三个关键信息：**羊比牛多 8 只**、**牛是羊的一半**、最后问**一共有多少只动物**（羊和牛加起来！）。
2. **锦囊 2（画图破案）**：画线段图最清楚：牛画 1 段，羊画同样长的 2 段！一眼就能看出：羊比牛多出来的那 1 段，就是 **8 只**！
3. **锦囊 3（列式总结）**：每 1 段都是 8 只：牛 1 段 = 8 只，羊 2 段 = 16 只，农场里一共 3 段：$8 + 8 + 8 = 24$ 只，别落进只算羊的 (A) 陷阱，选 (D)！

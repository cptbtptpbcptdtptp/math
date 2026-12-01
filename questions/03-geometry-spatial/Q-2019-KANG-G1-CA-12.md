---
question_id: Q-2019-KANG-G1-CA-12
paper_id: PAPER-2019-KANG-G1-CA
question_no: 12
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第12题(4分)
source_label: 2019加拿大袋鼠数学G1-2·第12题
domain: 03-geometry-spatial
skill_id: G1-03-06
archetype: 等体小正方体粘合接触面与最小表面积比较
knowledge_points: [粘合1对接触面减少2个外露涂漆面, 闭环粘合(4处粘面)比树状粘合(3处粘面)表面积更小]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1200
reading_load: 中
cognitive_traps: [误以为4块正方体拼成任何形状涂漆面积都一样大, 逐面硬数立体表面积容易漏数背面和底面]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2019-KANG-G1-CA-12-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分压轴, 粘合接触面, 表面积最值]
---

## 题干
下面五个立体图形都是用 **4 块同样大小的小正方体**粘在一起拼成的。现在要给它们的整个外表面涂上油漆。请问哪一个图形需要涂漆的面积**最小**？

（英文原题：*Each of the shapes shown is made by gluing together four cubes of the same size. The shapes are to be painted. Which shape has the smallest area to be painted?*）

![五个由四块小正方体粘成的立体图形](./assets/Q-2019-KANG-G1-CA-12-fig1.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（图形 C）
- **严谨验算**：4 块独立的小正方体总共有 $4 \times 6 = 24$ 个小正方形面。每把两块小正方体面对面**粘住 1 处**，就有 **2 个面**藏进内部不用涂漆！所以：**粘在一起的接触面越多，外面要涂漆的面积就越小！**
  分别数一数五个图形里“涂了胶水粘合的缝”有几处：
  - **(A)** 一字长条：树状连接，共 **3 处**粘合 $\rightarrow$ 涂漆 $24 - 3 \times 2 = 18$ 个面；
  - **(B)** L 形：树状连接，共 **3 处**粘合 $\rightarrow$ 涂漆 $24 - 3 \times 2 = 18$ 个面；
  - **(C)** $2 \times 2$ 田字块：上下 2 处 + 左右 2 处，围成闭环共 **4 处**粘合 $\rightarrow$ 涂漆 $24 - 4 \times 2 = 16$ 个面（**最小！**）；
  - **(D)** Z 形：树状连接，共 **3 处**粘合 $\rightarrow$ 涂漆 $18$ 个面；
  - **(E)** T 形：树状连接，共 **3 处**粘合 $\rightarrow$ 涂漆 $18$ 个面。
  因此涂漆面积最小的是 `(C)`！
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q12): **C**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：千万别一个面一个面地硬数（很容易忘掉底下和背面）！换个超聪明的办法：4 块正方体本来都有 24 个面，**藏在肚子里粘住的面越多，外面要刷油漆的面就越少**！
2. **锦囊 2（画图破案）**：数一数每个图形用了几滴“胶水”把两块正方体面对面粘起来：(A)、(B)、(D)、(E) 都是一块接一块没围成圈，正好都是 **3 处**粘合！
3. **锦囊 3（列式总结）**：再看抱成一团的田字形 **(C)**：横着粘 2 处、竖着粘 2 处，一共 **4 处**粘合，藏掉了 8 个面，只剩 16 个面要刷漆，最少！稳选 (C)！

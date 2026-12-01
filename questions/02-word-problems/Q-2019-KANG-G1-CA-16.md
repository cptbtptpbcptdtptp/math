---
question_id: Q-2019-KANG-G1-CA-16
paper_id: PAPER-2019-KANG-G1-CA
question_no: 16
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第16题(5分)
source_label: 2019加拿大袋鼠数学G1-2·第16题
domain: 02-word-problems
skill_id: G1-02-04
archetype: 两树飞鸟多步逆向还原问题
knowledge_points: [按时间倒序做逆运算(飞走变飞回、飞来变飞走), 利用净变化量速算并正向代入检验]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1270
reading_load: 高
cognitive_traps: [把加减方向搞反算成5+4-7=2或5+7-4=8后把1号树和2号树搞混, 只记得加7忘记减4误得12或漏一步]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2019-KANG-G1-CA-16-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 逆向还原, 火车图倒推]
---

## 题干
两棵树上本来各停着一些麻雀。先有 **7 只**麻雀从 **1 号树**飞到了 **2 号树**；接着又有 **4 只**麻雀从 **2 号树**飞回了 **1 号树**。在这之后，两棵树上现在**各有 5 只**麻雀。请问一开始 **1 号树**上停着多少只麻雀？

（英文原题：*There were sparrows on two trees. At first, seven sparrows flew from Tree 1 to Tree 2. Then, four sparrows flew from Tree 2 to Tree 1. After that, there were five sparrows on each tree. How many sparrows were sitting on Tree 1 to begin with?*）

![1号树与2号树示意图](./assets/Q-2019-KANG-G1-CA-16-fig1.svg)

- (A) 7
- (B) 8
- (C) 9
- (D) 10
- (E) 11

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（8）
- **严谨验算**：**方法一（画火车图倒推还原）**：只盯住 **1 号树** 的麻雀数量变化：
  - 正向流程：`[原来 ? 只]` $\xrightarrow{\text{飞走 }7\text{ 只 }(-7)}$ `[中间]` $\xrightarrow{\text{飞来 }4\text{ 只 }(+4)}$ `[现在 5 只]`；
  - 倒放录像还原：
    1. 让刚飞回来的 `4` 只飞走：$5 - 4 = 1$（只）；
    2. 让先前飞走的 `7` 只飞回来：$1 + 7 = 8$（只）！
  **方法二（净变化法）**：1 号树飞走 `7` 只又飞回 `4` 只，合起来一共少了 $7 - 4 = 3$ 只；现在剩 `5` 只，所以原来有 $5 + 3 = 8$ 只。
  **正向检验**：开始 1 号树 `8` 只、2 号树 `2` 只 $\rightarrow$ 飞走 7 只后为 `1` 只与 `9` 只 $\rightarrow$ 飞回 4 只后为 `5` 只与 `5` 只，完全正确！选 `(B)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q16): **B**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：题目问的是**1 号树**原来有几只，就只给 1 号树拍小电影！第 1 步飞走 `7` 只（`-7`），第 2 步飞来 `4` 只（`+4`），最后变成 `5` 只。
2. **锦囊 2（画图破案）**：按下遥控器的**“倒带键”**：先撤销最后一步——把飞来的 `4` 只赶走（$5 - 4 = 1$）；再撤销第一步——把飞走的 `7` 只喊回来（$1 + 7 = 8$）！
3. **锦囊 3（列式总结）**：把 `8` 代回去顺着演一遍：$8 - 7 = 1$，$1 + 4 = 5$，正好剩 5 只！百分百确定选 (B)！

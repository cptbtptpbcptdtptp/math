---
question_id: Q-2021-KANG-G1-CA-07
paper_id: PAPER-2021-KANG-G1-CA
question_no: 7
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第7题(4分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第7题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 柔性绳珠拓扑结构与珠子数双条件匹配
knowledge_points: [数清总珠子数, 辨认闭环珠数与分叉垂坠吊坠珠的连接拓扑不变性]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1050
reading_load: 低
cognitive_traps: [只看外观像不像而忘了项链是软绳可以向内翻折, 没数清E多了一颗珠子误选E]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-KANG-G1-CA-07-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分题, 拓扑不变性, 项链找同款]
---

## 题干
上面图里是索菲的项链。请问下面哪一条才是索菲的项链？

（英文原题：*In the picture you can see the necklace of Sophie. Which necklace is the necklace of Sophie?*）

![索菲的项链匹配](./assets/Q-2021-KANG-G1-CA-07-fig1.svg)

- (A) 项链 A
- (B) 项链 B
- (C) 项链 C
- (D) 项链 D
- (E) 项链 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（项链 B）
- **严谨验算**：软绳项链可以改变弯曲外形或把小吊坠折进圈里，但**珠子总数**与**连接结构**永远不变！解剖索菲的项链：
  - 共有 **4 颗黑珠子**：**3 颗**穿在封闭大圈上，另有 **1 颗小吊坠珠**用短绳单独挂在其中 1 颗圈珠上。
  逐项核对：
  - `(A)` 4 颗珠全在圈上，无吊坠珠（排除）；
  - `(B)` **3 颗珠在圆圈上 + 1 颗吊坠珠用短绳挂在左珠上（折进圆心）**，共 4 颗，拓扑完全一致（正确！）；
  - `(C)` 5 颗珠全在圈上（排除）；
  - `(D)` 4 颗珠中间拉弦形成两个圈，无悬空吊坠珠（排除）；
  - `(E)` 圈上 4 颗 + 吊坠 1 颗 = **5 颗珠**，多了一颗（排除）。故唯一选 `(B)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q7 = B。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：软绳项链会变弯变圆，但**珠子总颗数**和**谁连着谁**永远不会变！
2. **锦囊 2（画图破案）**：拿两把尺子量：①数珠子总数：索菲的项链只有 `4` 颗黑珠（立刻淘汰 5 颗的 C 和 E）；②找小尾巴：有 1 颗珠像小樱桃一样单独挂在短绳尾巴上！
3. **锦囊 3（列式总结）**：(A) 和 (D) 都没有悬空小尾巴，只有 `(B)` 是“3 颗在圈上 + 1 颗小尾巴（折进了圈里）”，选 `(B)`！

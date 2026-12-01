---
question_id: Q-2021-KANG-G1-CA-14
paper_id: PAPER-2021-KANG-G1-CA
question_no: 14
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第14题(5分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第14题
domain: 01-calculation-algebra
skill_id: G1-01-03
archetype: 图文规则等价替换与多步化简状态追踪
knowledge_points: [按3换1双向规则逐步状态追踪, 识别替换后新凑满3个继续触发链式变换]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1220
reading_load: 中
cognitive_traps: [只换了一轮就停手忘了凑出新的3个还能继续变, 变的过程中漏加或漏减手里原有的水果]
has_figure: true
figure_paths: [questions/01-calculation-algebra/assets/Q-2021-KANG-G1-CA-14-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴区, 等价替换, 链式变换]
---

## 题干
小女巫有一个神奇魔法：每当她有 **3 个苹果**时，就会把它们变成 **1 根香蕉**；每当她有 **3 根香蕉**时，就会把它们变成 **1 个苹果**。如果她一开始有 **4 个苹果和 5 根香蕉**，请问一直变到不能再变为止，最后她手里会剩下什么？

（英文原题：*Every time the witch has 3 apples she turns them into 1 banana. Every time she has 3 bananas she turns them into 1 apple. What will she finish with if she starts with 4 apples and 5 bananas?*）

![女巫苹果香蕉魔法替换规则](./assets/Q-2021-KANG-G1-CA-14-fig1.svg)

- (A) 1 根香蕉
- (B) 1 个苹果
- (C) 1 个苹果和 1 根香蕉
- (D) 2 个苹果
- (E) 2 根香蕉

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（1 根香蕉）
- **严谨验算**：用 `(苹果, 香蕉)` 逐步记录变换（只要任一种数量 $\ge 3$ 就继续变）：
  1. 初始：`(4 苹, 5 蕉)`
  2. 3 苹 $\to$ 1 蕉：`(1 苹, 6 蕉)`
  3. 3 蕉 $\to$ 1 苹：`(2 苹, 3 蕉)`
  4. 3 蕉 $\to$ 1 苹：`(3 苹, 0 蕉)`
  5. 3 苹 $\to$ 1 蕉：**`(0 苹, 1 蕉)`**（均不足 3 个，停止！）。
  （验算先变香蕉：`(4,5) -> (5,2) -> (2,3) -> (3,0) -> (0,1)`，结果唯一不变！）选 `(A)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q14 = A。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：记住两条咒语——“3 苹变 1 蕉”、“3 蕉变 1 苹”，只要任意一种够 3 个就得继续变！
2. **锦囊 2（画图破案）**：画 4 个圆圈和 5 条弯月亮：先圈 3 苹变 1 蕉（1 苹 6 蕉）；再圈 3 蕉变 1 苹（2 苹 3 蕉）；再圈 3 蕉变 1 苹（3 苹 0 蕉）；最后 3 苹变 1 蕉！
3. **锦囊 3（列式总结）**：一步步划掉再添上，最后孤零零剩下 `1 根香蕉`，选 `(A)`！

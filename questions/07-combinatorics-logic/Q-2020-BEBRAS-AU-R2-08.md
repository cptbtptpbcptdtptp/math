---
question_id: Q-2020-BEBRAS-AU-R2-08
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 8
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Let's Decorate
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Let's Decorate
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 布尔AND-OR复合约束筛选(餐桌装饰)
knowledge_points: [相邻异色约束检查, 要么全用要么只用一种(逻辑OR)辨析]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1040
reading_load: 低
cognitive_traps: [没理解“要么 3 种花全用到，要么只用 1 种花”意味着绝对不能恰好用 2 种花，误选了 (C)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 布尔逻辑, 多条件排除]
---

## 题干
戴安娜要为父母的纪念日装饰排成一排的 5 张餐桌。她有**蓝色、橙色**两种桌布，以及**向日葵、紫郁金香、白雏菊** 3 种花。她的装饰必须**同时满足**两条规则：
1. **鲜花规则**：要么 **3 种花全部都用到**，要么 **只用其中 1 种花**（不能恰好只用 2 种花）；
2. **桌布规则**：相邻的两张餐桌，**不能**铺相同颜色的桌布。

请问戴安娜应该选择下面哪一个装饰方案？

（英文原题：*Rules: (1) Either every kind of flower is used, or only one kind of flower is used; (2) Tablecloths of the same colour shouldn't be on two tables next to each other. Which plan should Diana choose?*）

![5张餐桌的4种装饰方案](./assets/Q-2020-BEBRAS-AU-R2-08.svg)

- (A) 方案 A
- (B) 方案 B
- (C) 方案 C
- (D) 方案 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（方案 B）
- **严谨验算**：先用一眼能看出的“桌布规则”快速排除，再用“鲜花规则”定胜负：
  - **(A)** 桌布是 `蓝、蓝、橙、蓝、蓝`，相邻同蓝 $\rightarrow$ 违反规则 2，排除；
  - **(D)** 桌布是 `蓝、橙、橙、橙、蓝`，连续三张橙色 $\rightarrow$ 违反规则 2，排除；
  - **(C)** 桌布 `蓝、橙、蓝、橙、蓝` 合格 ✓；但鲜花是 4 盆紫郁金香 + 1 盆向日葵，没有白雏菊，恰好用了 **2 种花** $\rightarrow$ 违反规则 1，排除；
  - **(B)** 桌布 `橙、蓝、橙、蓝、橙` 交替合格 ✓；鲜花包含紫郁金香、白雏菊、向日葵 **3 种全用到** ✓ $\rightarrow$ **唯一合格**！
  因此选 **`(B)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Medium (Let's Decorate, Hungary): B (alternating tablecloths and all 3 flower types used).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：遇到两条规则，先挑**最容易一眼看出毛病**的“桌布不能挨着同色”来当筛子！
2. **锦囊 2（画图破案）**：扫一眼 4 个方案的桌布：(A) 有挨着的蓝桌布，(D) 有连着 3 张橙桌布，瞬间淘汰 (A) 和 (D)！
3. **锦囊 3（列式总结）**：只剩 (B) 和 (C)，数一数它们各自用了几种花：(C) 只有紫花和向日葵共 2 种（违规），(B) 三种花全齐了，稳选 (B)！

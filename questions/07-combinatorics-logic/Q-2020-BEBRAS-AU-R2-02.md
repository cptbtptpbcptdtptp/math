---
question_id: Q-2020-BEBRAS-AU-R2-02
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 2
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Going to the Pool
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Going to the Pool
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 双条件IF-AND规则判别(去游泳池)
knowledge_points: [比较大小满足不等式条件, 条件分支逻辑AND判断]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 860
reading_load: 低
cognitive_traps: [只看了第一条“满8岁入场”就急着排除6岁的弟弟，没读第二条陪同放行规则]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 条件逻辑, 规则判断]
---

## 题干
夏天到了，**12 岁**的姐姐**安琪拉（Angela）**带着 **6 岁**的弟弟**弗雷德（Fred）**一起去游泳池。门口告示牌写着两条规则：
1. 满 **8 岁**（$\ge 8$ 岁）的人可以独自进入游泳池；
2. 不满 **8 岁**（$< 8$ 岁）的小朋友必须由**超过 10 岁**（$> 10$ 岁）的人陪同才能进入。

请问，他们当中**谁被允许进入游泳池**？

（英文原题：*Angela (12) takes her younger brother Fred (6) to the pool. Individuals need to be at least 8 to enter; those under 8 must be accompanied by someone over 10. Who is allowed to enter the pool?*）

![游泳池入口告示牌与两兄妹](./assets/Q-2020-BEBRAS-AU-R2-02.svg)

- (A) 只有弗雷德可以进
- (B) 只有安琪拉可以进
- (C) 两个人都不能进
- (D) 安琪拉和弗雷德都可以一起进

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（安琪拉和弗雷德都可以一起进）
- **严谨验算**：分别对照两条规则检验两人年龄：
  - **安琪拉（12 岁）**：$12 \ge 8$，完全满足第 1 条，可以入场；
  - **弗雷德（6 岁）**：$6 < 8$，不能独自入场，但看第 2 条——他有姐姐安琪拉陪同，且姐姐年龄 $12 > 10$，**同时满足**“有同伴陪同”和“同伴超过 10 岁”，因此弗雷德也可以入场！
  所以两兄妹可以一起进入游泳池，选 **`(D)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Easy (Going to the Pool, Switzerland): Angela and Fred are allowed to enter together.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先把两个人的岁数标在旁边：姐姐 12 岁，弟弟 6 岁。
2. **锦囊 2（画图破案）**：先检查姐姐 12 岁：比 8 岁大，肯定能进！再检查弟弟 6 岁：虽然不到 8 岁，但别忘了读第 2 条规则！
3. **锦囊 3（列式总结）**：第 2 条说不到 8 岁只要有超过 10 岁的人陪着就能进，姐姐 12 岁超过 10 岁啦，所以两人都能一起进，选 (D)！

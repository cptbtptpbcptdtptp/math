---
question_id: Q-2022-BEBRAS-AU-R1-04
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 4
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Bridge Builder
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Bridge Builder
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 补集需求分析与最少商店集合覆盖(造桥采买清单)
knowledge_points: [先扣除已有物品锁定缺口清单, 按最少数量原则筛选覆盖缺口的商店组合]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 940
reading_load: 低
cognitive_traps: [忘记贝拉家里已经有绳子和锤子而多跑了绿顶商店, 漏看‘去尽量少的商店’这一最优化要求]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 补集思维, 最少覆盖]
---

## 题干
小海狸贝拉要造一座新木桥，一共需要 4 样东西：**锤子、钉子、木板和绳子**。她家里**已经有锤子和绳子**了，所以只需要去买**钉子和木板**。

村里有 3 家商店（红顶商店、蓝顶商店、绿顶商店），每家店卖的东西如下图所示。贝拉想**去尽量少的商店**就把缺少的东西买齐，请问她需要去哪几家商店？

（英文原题：*Bella has a new building project! She needs a hammer, nails, wooden boards and a rope. She already has a hammer and a rope, so she needs to buy some nails and wooden boards. She wants to visit as few shops as possible. Which of the shops does Bella need to visit?*）

![造桥材料与三家商店货架](./assets/Q-2022-BEBRAS-AU-R1-04.svg)

- (A) 红顶商店和蓝顶商店
- (B) 蓝顶商店和绿顶商店
- (C) 红顶商店和绿顶商店
- (D) 三家商店都要去

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（红顶商店和蓝顶商店）
- **严谨验算**：
  1. 明确缺口清单：`需要 {锤子, 钉子, 木板, 绳子} - 已有 {锤子, 绳子} = 缺少 {钉子, 木板}`；
  2. 核对三家商店货架：
     - 红顶商店：`{剪刀, 锤子, 钉子}` $\rightarrow$ 提供**钉子**（且只有红顶商店卖钉子，必去！）；
     - 蓝顶商店：`{砖块, 木板}` $\rightarrow$ 提供**木板**（且只有蓝顶商店卖木板，必去！）；
     - 绿顶商店：`{油漆, 绳子}` $\rightarrow$ 两样都不在缺口清单里，不用去！
  3. 因此最少且唯一的商店组合是 **`(A)` 红顶商店和蓝顶商店**（2 家店）。经 Python 集合覆盖枚举验证无误。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Easy, *Bridge Builder*, Czechia): Answer = Red-roof shop (nails) and Blue-roof shop (wooden boards).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先别急着看商店！圈出贝拉**还缺的两样东西**：只要买**钉子**和**木板**，锤子和绳子家里已经有了！
2. **锦囊 2（画图追踪）**：拿着“钉子、木板”两个名字去三家商店里找一找：哪家店有钉子？哪家店有木板？
3. **锦囊 3（收口检验）**：红顶商店卖钉子，蓝顶商店卖木板，绿顶商店里的油漆和绳子都用不着——所以只去红顶和蓝顶两家店就够了！

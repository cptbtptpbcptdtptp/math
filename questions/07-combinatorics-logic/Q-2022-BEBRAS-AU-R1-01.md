---
question_id: Q-2022-BEBRAS-AU-R1-01
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 1
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Football Uniform
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Football Uniform
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多条件布尔与非筛选(足球队服筛选)
knowledge_points: [同时满足正向条件与否定条件(AND/NOT), 逐项特征核对淘汰法]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [漏看两个‘没有’(非条纹、非黑袖)中的某一个而误选(C)或(D), 把领口颜色和袖子颜色看混]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 多条件筛选, 逻辑与非]
---

## 题干
安妮正在收拾球包准备参加足球赛。她需要带的那件球衣必须同时满足下面三个条件：
1. **没有**条纹；
2. **没有**黑色袖子；
3. 必须有**黑色衣领**。

请问安妮应该带哪一件球衣？

（英文原题：*Anne is packing her bag for a football match. She needs to pack the shirt which does not have stripes and does not have black sleeves. It must have a black collar. Which shirt should Anne pack?*）

![四件候选足球队服](./assets/Q-2022-BEBRAS-AU-R1-01.svg)

- (A) 球衣 A
- (B) 球衣 B
- (C) 球衣 C
- (D) 球衣 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（黄色方点、橙袖、黑色衣领的球衣）
- **严谨验算**：对照“①无条纹、②无黑袖、③有黑领”三个条件逐件检查：
  - `(A)` 蓝底方点球衣：有黑色袖子且是白领 $\Rightarrow$ 淘汰；
  - `(B)` 黄底方点球衣：无条纹 ✓、橙色袖子（非黑袖）✓、黑色衣领 ✓ $\Rightarrow$ **全部满足！**
  - `(C)` 红黑竖条纹球衣：有条纹 $\Rightarrow$ 淘汰；
  - `(D)` 绿色纯色球衣：有黑色袖子且是白领 $\Rightarrow$ 淘汰。
  经 Python 独立布尔校验，唯一解为 **`(B)`**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Easy, *Football Uniform*, Ireland): Answer = Shirt B.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先在题目里圈出三个关键特征：**没条纹**、**没黑袖**、**有黑领**，缺一不可！
2. **锦囊 2（画图追踪）**：先用“必须有黑色衣领”这一条快速筛一轮：看看哪两件球衣的衣领是白色的？把 (A) 和 (D) 直接划掉！
3. **锦囊 3（收口检验）**：只剩 (B) 和 (C) 了，再检查“不能有条纹”，竖条纹的 (C) 出局，稳稳选 (B)！

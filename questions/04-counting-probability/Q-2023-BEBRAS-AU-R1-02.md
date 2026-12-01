---
question_id: Q-2023-BEBRAS-AU-R1-02
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 2
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Most popular book(Easy)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Most popular book
domain: 04-counting-probability
skill_id: G1-04-03
archetype: 数据表分类频次统计找众数
knowledge_points: [逐行读取二维数据表, 按类别打勾统计频次并比较最多]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 890
reading_load: 低
cognitive_traps: [把左边借书卡出现的次数错当成书被借的次数]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2023-BEBRAS-AU-R1-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 数据统计, 频次计数]
---

## 题干
三位小朋友（分别拿着绿星卡、红方卡、蓝三角卡）经常去图书馆借书。图书管理员把最近 7 次借书的情况记在了下面的**借书记录表**里（左列是借书卡，右列是借走的书）。

请问，哪一本书**被借走的次数最多**？

（英文原题：*Most popular book — Three children often borrow books from the library. Based on the borrowing table between the 3 children's library cards and the 4 books, which book was borrowed the most?*）

![图书馆借书记录表](./assets/Q-2023-BEBRAS-AU-R1-02.svg)

- (A) 鳄鱼书
- (B) 小鸡书
- (C) 小猫书
- (D) 河狸书

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（小猫书，共被借走 3 次）
- **严谨验算**：从上往下逐行统计右列“借走的书”出现次数：
  - **小猫书**：第 1 行（红方卡）、第 3 行（绿星卡）、第 6 行（蓝三角卡） $\Rightarrow$ 共 **3 次**；
  - **鳄鱼书**：第 4 行（蓝三角卡）、第 7 行（绿星卡） $\Rightarrow$ 共 **2 次**；
  - **河狸书**：第 2 行（绿星卡） $\Rightarrow$ 共 **1 次**；
  - **小鸡书**：第 5 行（红方卡） $\Rightarrow$ 共 **1 次**。
  - 检验总数：$3 + 2 + 1 + 1 = 7$ 行，不重不漏；次数最多的是**小猫书**，选 `(C)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Easy, *Most popular book*, Germany)：Cat book 被借 3 次最多，Crocodile 2 次，Chicken 1 次，Beaver 1 次。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：题目问的是哪一本**书**被借得最多，所以眼睛要盯紧表格**右边那一列**（借走的书），别被左边的借书卡绕晕！
2. **锦囊 2（分类打勾）**：在草稿纸上写下“鳄鱼、小鸡、小猫、河狸”四个名字，从第 1 行到第 7 行每看到一本就在对应名字下面画 1 根竖线。
3. **锦囊 3（核对总数）**：数一数你画的竖线一共是不是正好 7 根（小猫 3、鳄鱼 2、河狸 1、小鸡 1），最高票的小猫书就是答案 (C)！

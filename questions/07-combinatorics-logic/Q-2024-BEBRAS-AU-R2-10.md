---
question_id: Q-2024-BEBRAS-AU-R2-10
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 10
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Encrypted Message
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Encrypted Message
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 列置换密码规律读取(密钥加密电报)
knowledge_points: [从示例归纳按列号密钥顺序从上往下读表规律, 精确核对4组字母顺序]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1090
reading_load: 中
cognitive_traps: ["把密钥[3,1,2,4]当成按行读而不是按列读", "看错第1列和第2列的先后顺序误选(A)"]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 编码规律, 密码学启蒙]
---

## 题干
阿里用一串数字**密钥**给扎赫拉发送加密消息：他先把句子按行填进 4 列表格（不计空格），再按密钥指定的**列号顺序**把每一列从上往下读出来。

例如左图：消息 `My name is beaver` 用密钥 `[3, 2, 1, 4]` 加密，先读第 3 列 `nia`，再读第 2 列 `yeer`，再读第 1 列 `Mmbe`，最后读第 4 列 `asv`，得到密文 `nia yeer Mmbe asv`。

现在阿里把消息 `I wrote a letter` 填进了右图表格中，并使用密钥 **`[3, 1, 2, 4]`** 加密。请问扎赫拉收到的密文是什么？

（英文原题：*What encrypted message will Zahra receive if Ali sends the message 'I wrote a letter' using the key = [3,1,2,4]?*）

![列置换密码示例与题目表格](./assets/Q-2024-BEBRAS-AU-R2-10.svg)

- (A) `rat wet Iter ole`
- (B) `Iter rat wet ole`
- (C) `rat ole wet Iter`
- (D) `rat Iter wet ole`
- (E) `Iter wet rat ole`
- (F) `rat Iter ole wet`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（`rat Iter wet ole`）
- **严谨验算**：先从右图表格中从上往下读出每一列的字母串：
  - **第 1 列**：`I, t, e, r` $\rightarrow$ `Iter`
  - **第 2 列**：`w, e, t` $\rightarrow$ `wet`
  - **第 3 列**：`r, a, t` $\rightarrow$ `rat`
  - **第 4 列**：`o, l, e` $\rightarrow$ `ole`
  再按题目密钥 **`[3, 1, 2, 4]`** 依次拼接：`第3列(rat)` + `第1列(Iter)` + `第2列(wet)` + `第4列(ole)` = **`rat Iter wet ole`**，对应选项 **`(D)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-AZ-03 Encrypted Message): Answer = D ('rat Iter wet ole').

## CPA 三阶启发锦囊
1. **锦囊 1（读懂秘籍）**：看左边的例子：密钥是 `[3, 2, 1, 4]`，所以先竖着读第 3 列 `nia`，再竖着读第 2 列 `yeer`……密钥就是**竖着读列的排队号码**！
2. **锦囊 2（逐列抄出来）**：在右图表格里，把 1、2、3、4 四列分别竖着念出来：第 1 列 `Iter`，第 2 列 `wet`，第 3 列 `rat`，第 4 列 `ole`。
3. **锦囊 3（按密钥排队）**：按 `[3, 1, 2, 4]` 排好队：`rat` $\rightarrow$ `Iter` $\rightarrow$ `wet` $\rightarrow$ `ole`，稳选 (D)！

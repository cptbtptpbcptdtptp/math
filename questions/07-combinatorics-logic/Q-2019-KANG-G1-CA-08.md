---
question_id: Q-2019-KANG-G1-CA-08
paper_id: PAPER-2019-KANG-G1-CA
question_no: 8
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第8题(4分)
source_label: 2019加拿大袋鼠数学G1-2·第8题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 字母符号一一对应查表编码
knowledge_points: [一一对应查表替换规则, 逐位核对排除相近干扰项]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1010
reading_load: 中
cognitive_traps: [查错相邻列把A(%)看成I(@)或把N(#)和G($)顺序写反(错选A或C)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2019-KANG-G1-CA-08-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分题, 密码替换, 一一对应]
---

## 题干
小克用下面表格里的符号替换每个字母，给好朋友写了一封秘密信。按照这个密码表，单词 **`RANGO`** 应该写成下面哪一串符号？

（英文原题：*Clara wrote a hidden message to her friend by replacing each letter, as shown. How would RANGO be written?*）

![字母与符号对应密码表](./assets/Q-2019-KANG-G1-CA-08-fig1.svg)

- (A) `*#%$+`
- (B) `*%#$+`
- (C) `*%$#+`
- (D) `*@#$+`
- (E) `*+$#+`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（*%#$+）
- **严谨验算**：按照字母表上下对齐，逐个查出 `R A N G O` 五个字母对应的符号：
  - `R` $\rightarrow$ `*`（表里出现两次，都是 `*`）
  - `A` $\rightarrow$ `%`
  - `N` $\rightarrow$ `#`
  - `G` $\rightarrow$ `$`
  - `O` $\rightarrow$ `+`
  按顺序拼起来就是 **`*%#$+`**！
  核对选项：(B) 正好是 `*%#$+`（(A) 把第 2、3 位写反；(C) 把第 3、4 位写反；(D) 把 `A` 看成了 `I`）。选 `(B)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q8): **B**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：拿手指指着表格一竖列一竖列上下对齐读，先把 `R, A, N, G, O` 五个字母分别对应的符号写在字母正下方！
2. **锦囊 2（画图破案）**：先看第 2 个字母 `A` 对应 `%`，一下子就能划掉 (A)、(D)、(E)，只剩下 (B) 和 (C)！
3. **锦囊 3（列式总结）**：再比第 3 个字母 `N` 对应 `#`、第 4 个字母 `G` 对应 `$`，先 `#` 后 `$` 对应 `*%#$+`，稳选 (B)！

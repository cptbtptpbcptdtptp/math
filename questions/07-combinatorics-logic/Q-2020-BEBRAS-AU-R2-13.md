---
question_id: Q-2020-BEBRAS-AU-R2-13
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 13
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Ancient Message
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Ancient Message
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 二维行列组合密码表译码(古老密文)
knowledge_points: [行外框与列内纹双维坐标定位, 利用选项差异位高效核验]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1170
reading_load: 中
cognitive_traps: [把第 1 行三尖皇冠框和第 3 行三方城垛框看混, 没看选项差异而逐个翻译 9 个符号耗时易错]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-13.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 二维编码, 差异排除]
---

## 题干
莉娜发现了一块古老的字母密码石板：表中的每一个英文字母，都可以用它**所在行的外框形状**加上**所在列的内部符号**组合起来表示（例如字母 `H` 在第 1 行第 8 列，就由第 1 行的三尖框套上第 8 列的三竖圆组成）。

请根据石板密码表，帮莉娜破译最下方这串由 9 个符号组成的古老密文！

（英文原题：*Each letter symbol is a combination of its row and column symbols. What is the decoded 9-letter message?*）

![古老石板密码表与待破译密文](./assets/Q-2020-BEBRAS-AU-R2-13.svg)

- (A) `LOVEWATER`
- (B) `SLEEPDAYS`
- (C) `LOVEMYSUN`
- (D) `CAREFORME`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（`LOVEWATER`）
- **严谨验算**：利用**先破首尾与差异位**的快捷策略，再逐字全验：
  1. 看**第 1 个符号**：两角尖底盾（第 2 行 `J–R`）+ 3 条竖线（第 3 列） $\rightarrow$ **`L`**！直接淘汰 `(B) SLEEPDAYS` 和 `(D) CAREFORME`；
  2. 对比剩下的 `(A) LOVEWATER` 和 `(C) LOVEMYSUN`，前 4 个字母都是 `LOVE`，从**第 5 个符号**开始不同：第 5 个符号是三方城垛平底框（第 3 行 `S–Z`）+ 空心圆（第 5 列） $\rightarrow$ **`W`**！立刻锁定 **`(A) LOVEWATER`**；
  3. 完整逐位复核全部 9 个符号：`(行2,列3)L`、`(行2,列6)O`、`(行3,列4)V`、`(行1,列5)E`、`(行3,列5)W`、`(行1,列1)A`、`(行3,列2)T`、`(行1,列5)E`、`(行2,列9)R` $\rightarrow$ 严格拼出 **`LOVEWATER`**！
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Hard (Ancient Message, Switzerland): LOVEWATER.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先分清 3 行的外框秘诀：第 1 行是**尖尖三冠圆底**，第 2 行是**两角尖底**，第 3 行是**平顶城垛方底**！
2. **锦囊 2（画图破案）**：破译不用从头翻译到尾！先破**第 1 个符号**（两角尖底 + 三竖 = `L`），立马排除 B 和 D！
3. **锦囊 3（列式总结）**：剩下的 `LOVEWATER` 和 `LOVEMYSUN` 在**第 5 个字母**分道扬镳：看第 5 个符号是“平顶城垛 + 空心圆” = `W`，再顺手查一下最后一个符号正好是 `R`，100% 锁定 (A)！

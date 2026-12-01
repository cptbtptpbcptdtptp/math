---
question_id: Q-2022-BEBRAS-AU-R2-03
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 3
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Password
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Password
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 字母数字对照表查表译码(海狸ASCII密信)
knowledge_points: [查表将数字密码逐位还原为字母, 利用末尾相同数字70.70快速特征锁定]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 890
reading_load: 低
cognitive_traps: [把开头的 72.73(HI) 误当成朋友名字的一部分, 查表错位把 69 看成 D 或 70 看成 G]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 查表解码, ASCII启蒙]
---

## 题干
海狸们喜欢用下面的密码对照表，把英文字母换成数字来传悄悄话：

| 字母 | A | B | C | D | E | F | G | H | I | J |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **数字** | 65 | 66 | 67 | 68 | 69 | 70 | 71 | 72 | 73 | 74 |

例如，想发 `HI` 给朋友时，它们会发送 `72.73`。

现在一只海狸给朋友发了一条消息：`72.73 74.69.70.70`。请问它这位**朋友的名字**叫什么？

（英文原题：*If a beaver would like to send "HI" to their friend, they will send "72.73". If a beaver sends "72.73 74.69.70.70" to their friend, what is their friend's name?*）

- (A) Jace
- (B) Jeff
- (C) Jada
- (D) Jedi

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（**Jeff**）
- **严谨验算**：按表逐位翻译消息 `72.73 74.69.70.70`：
  - 前半段 `72.73` $\rightarrow$ `H` `I`（打招呼 “HI”）；
  - 后半段 `74.69.70.70`：
    - `74` $\rightarrow$ `J`
    - `69` $\rightarrow$ `E`
    - `70` $\rightarrow$ `F`
    - `70` $\rightarrow$ `F`
  合起来就是 **`HI JEFF`**！
  **巧解秒杀**：末尾是两个相同的数字 `70.70`，说明名字的最后两个字母一定相同——四个选项中只有 `(B) Jeff` 末尾是两个 `f`！经 Python 独立解码验证无误。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Easy, *Password*, Egypt): Answer = JEFF.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先分开看：`72.73` 题目已经告诉你是打招呼的 `HI`，所以朋友的名字就是后面那串 `74.69.70.70`！
2. **锦囊 2（画图追踪）**：教你一个超级快的观察法：看看 `74.69.70.70` 的最后两个数字，它们都是 `70`！这说明朋友名字的最后两个字母怎么样？
3. **锦囊 3（收口检验）**：对啦，最后两个字母必须一模一样！再查表核对一遍：`74=J`、`69=E`、`70=F`、`70=F`，拼出来正是 **Jeff**！

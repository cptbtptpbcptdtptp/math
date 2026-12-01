---
question_id: Q-2020-BEBRAS-AU-R1-08
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 8
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Binary Bulbs
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Binary Bulbs
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 二进制灯泡查表译码与差异位速筛(二进制灯泡)
knowledge_points: [二值符号亮灭转01编码, 对比选项差异位快速定位]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 中
cognitive_traps: [把亮灯和灭灯对应的 1 与 0 记反, 逐行翻译全部 40 个灯泡时看串行，没先看第 3、4、5 行的选项差异]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 二进制编码, 差异位排除]
---

## 题干
小海狸们用一排排灯泡发秘密单词：每个字母对应一行 8 盏灯泡，**熄灭的灯泡代表 `0`，点亮的灯泡代表 `1`**，对照左侧字母密码表就能破译。

右侧是海狸们刚刚发出的 5 行灯泡信号（从上到下依次代表 5 个字母）。请问他们发送的是哪一个英文单词？

（英文原题：*Beavers use binary bulbs (off=0, on=1) and the lookup table to send a 5-letter message. Which message did they send?*）

![二进制灯泡密码表与5行灯泡信号](./assets/Q-2020-BEBRAS-AU-R1-08.svg)

- (A) Happy
- (B) Honey
- (C) Horse
- (D) House

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（`House` / `HOUSE`）
- **严谨验算**：把右侧 5 行灯泡按“灭=`0`、亮=`1`”逐行读出并查表：
  - 第 1 行：`01001000` $\rightarrow$ **`H`**；
  - 第 2 行：`01001111` $\rightarrow$ **`O`**（排除 Happy）；
  - 第 3 行：`01010101` $\rightarrow$ **`U`**（排除 Honey 和 Horse！）；
  - 第 4 行：`01010011` $\rightarrow$ **`S`**；
  - 第 5 行：`01000101` $\rightarrow$ **`E`**。
  合起来正是 **`HOUSE`**（妙招：四个选项第 3 个字母分别是 `p / n / r / u` 全都不同，其实直接破译第 3 行 `01010101 = U` 就能一招锁定答案，再核对第 5 行 `E` 复验！），选 **`(D)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Hard (Binary Bulbs, Russia): HOUSE.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先不用傻傻翻译全部 5 行！观察 4 个选项：`Happy`、`Honey`、`Horse`、`House`，它们第 1 个字母全都是 `H`，那哪一个位置的字母 4 个选项**各不相同**？
2. **锦囊 2（画图破案）**：第 3 个字母分别是 `p`、`n`、`r`、`u`，全都不一样！直接数右侧第 3 行灯泡的亮灭顺序（灭=0，亮=1）。
3. **锦囊 3（列式总结）**：第 3 行是 `01010101`，查左侧表格正好是字母 `U`！再顺手核对第 5 行 `01000101 = E`，100% 锁定 `House`，选 (D)！

---
question_id: Q-2022-BEBRAS-AU-R2-06
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 6
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Longest Sequence
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Longest Sequence
domain: 07-combinatorics-logic
skill_id: G1-07-04
archetype: 限次改色滑动窗口最长连续同色串极值构造(最长珠串)
knowledge_points: [用改色名额打通相邻大段连接求最大长度, 用长度为10的滑动窗口反证不可能达到10]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1140
reading_load: 低
cognitive_traps: [只看到把两颗黑星换蓝珠得到8颗蓝珠，漏掉把第8、12号蓝珠换黑星可连成9颗黑星, 没检查能否连成10颗就凭感觉猜10]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R2-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 最值构造, 滑动窗口]
---

## 题干
好朋友康妮用 16 颗珠子（蓝圆珠和黑星珠）给你串了一条手链（见下图）。现在手链里**连续相同的珠子**最长只有 4 颗（最左边的 4 颗蓝珠，或最右边的 4 颗黑星珠）。

康妮允许你把其中**任意 2 颗珠子**换成另一种颜色的珠子。请问换完之后，手链里**连续相同珠子最长**可以有多少颗？

（英文原题：*Connie allows you to change any two beads in the chain to the colour of the other bead. After changing two beads, what is the longest possible sequence of the same colour beads in a row inside the chain?*）

![16颗双色珠子手链](./assets/Q-2022-BEBRAS-AU-R2-06.svg)

- (A) 7
- (B) 8
- (C) 9
- (D) 10

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（**9** 颗）
- **严谨验算**：16 颗珠子序列为 `B B B B | S S | B B | S S S | B | S S S S`（`B`=蓝圆珠，`S`=黑星珠）：
  1. **构造 9 颗**：看右侧已有的两段大块黑星珠：`9–11 号`（3 颗 `S`）与 `13–16 号`（4 颗 `S`）中间只隔着 **1 颗** `12 号 B`！先把 `12 号 B` 换成 `S`，立刻连成 `9–16 号` 共 8 颗黑星；再把紧挨着左侧的 `8 号 B` 也换成 `S`，就能连成 `8–16 号` 共 **9 颗**连续黑星珠！
  2. **证明不可能达到 10 颗**：想连成 10 颗连续同色珠，由于最多只能改 2 颗，原串里必须存在一段长度为 10 的连续区间，其中原本就**至少有 8 颗同色珠**。
     - 全串蓝色一共只有 7 颗（$<8$），绝不可能拼出 10 颗蓝珠；
     - 检验最右侧 `7–16 号`（共 10 颗）：里面有 `7, 8, 12` 共 3 颗蓝珠、仅 7 颗黑星珠（$<8$）；其他更靠左的 10 连段黑星更少！因此 **10 颗不可能**！
  经 Python 穷举全部 $\binom{16}{2}=120$ 种改法，最大连续长度确为 **`9`**，选 **`(C)`**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Medium, *Longest Sequence*, Ukraine): Answer = 9.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：手里的 2 次“变色魔法”最划算的用法，是**把夹在两段大块同色珠子中间的‘拦路虎’变掉**，把两段连成一大长段！
2. **锦囊 2（画图追踪）**：先试试把蓝珠连起来：前 8 颗里把第 5、6 号两颗黑星变蓝，能连成 8 颗蓝珠；但等等——再看看右半边的**黑星珠**！
3. **锦囊 3（收口检验）**：右半边 `9–11 号` 有 3 颗黑星，`13–16 号` 有 4 颗黑星，中间只夹了 **1 颗** 12 号蓝珠！用第 1 次魔法把 12 号变黑星就连成 8 颗，还有第 2 次魔法把 8 号也变黑星，一共连成 **9 颗**！再数数能不能到 10 颗呢？

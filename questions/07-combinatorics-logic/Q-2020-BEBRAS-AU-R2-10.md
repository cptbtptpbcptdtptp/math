---
question_id: Q-2020-BEBRAS-AU-R2-10
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 10
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Red Riding Hood
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Red Riding Hood
domain: 07-combinatorics-logic
skill_id: G1-07-04
archetype: 阶梯网格最大路径和标数动态规划(小红帽采花)
knowledge_points: [网格方向受限路径求和, 逐格标最大累计值(动态规划思想)]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1280
reading_load: 低
cognitive_traps: [一看见第 2 行右边有 7 朵花就贪心往右拐，结果错过了左下方 8 朵花的大宝藏, 漏加起点或终点的花朵数量]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 动态规划, 最大路径和]
---

## 题干
小红帽要穿过一座阶梯形花园去给外婆采花，花园被分成一块块花圃，每块花圃里种着不同数量的红花。

小红帽从**左上角**花圃出发，最后走到**右下角**花圃。每走一步，她**只能向下（↓）或者向右（→）**走到相邻的下一块花圃，不能走其他方向，且经过的每块花圃里的花都会全部采走（包括起点和终点）。

请问，小红帽一路上**最多**一共能采到多少朵花？

（英文原题：*Little Red Riding Hood starts from the top-left flower bed and walks only down or right to the bottom-right flower bed. What is the maximum number of flowers she can collect?*）

![小红帽花园采花阶梯图](./assets/Q-2020-BEBRAS-AU-R2-10.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`41`（最多能采到 41 朵花）
- **严谨验算**：先数清每块花圃的花数（从上到下第 1–5 行）：
  - 第 1 行：`[5]`
  - 第 2 行：`[4, 7]`
  - 第 3 行：`[3, 2, 1]`
  - 第 4 行：`[8, 3, 4, 5]`
  - 第 5 行：`[2, 2, 6, 3, 5]`

  用**逐格标最大累计值（动态规划）**：若一格只能从上或从左来，就直接相加；若两边都能来，就选**较大**的那个累计值加上本格花数：
  - 第 1 行：`[5]`
  - 第 2 行：`[5+4=9, 9+7=16]`
  - 第 3 行：`[9+3=12, 16+2=18, 18+1=19]`
  - 第 4 行：`[12+8=20, max(20,18)+3=23, max(23,19)+4=27, 27+5=32]`
  - 第 5 行：`[20+2=22, max(22,23)+2=25, max(25,27)+6=33, max(33,32)+3=36, 36+5=41]`。
  经 Python 穷举全部合法路径验证，最大花数严格为 **`41` 朵**，且最优路线唯一：`5 → 4 → 3 → 8 → 3 → 4 → 6 → 3 → 5`。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Hard (Red Riding Hood, Romania): 41 flowers (dynamic programming max path).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：千万别看见第 2 行右边有 `7` 朵花就急着拐过去！那样你就再也拐不回最左边去采第 4 行的 `8` 朵花啦！
2. **锦囊 2（画图破案）**：学会“**步步标最高分**”的绝招：先给每块草坪写上花朵数，再从左上角 `5` 开始，算出走到每一块花圃时**最多能攒下几朵花**写在角落里。
3. **锦囊 3（列式总结）**：遇到能从“上面”或“左边”两条路走到的花圃，就挑**数字更大的那条路**加上自己！一路标到右下角：`5→9→12→20→23→27→33→36→41`，答案是 **41 朵**！

---
question_id: Q-2019-KANG-G1-CA-14
paper_id: PAPER-2019-KANG-G1-CA
question_no: 14
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第14题(5分)
source_label: 2019加拿大袋鼠数学G1-2·第14题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多步骤顺序状态替换追踪(非同时替换)
knowledge_points: [严格按时间先后顺序逐步更新状态, 区分“顺序覆盖替换”与“三色同时轮换”]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1280
reading_load: 高
cognitive_traps: [把三步顺序操作当成同时替换误选B, 以为黑→白→灰→黑转一圈回原样误选A, 在第三步漏改第一步刚由黑变白的新白格]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2019-KANG-G1-CA-14-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 状态转移, 审题陷阱]
---

## 题干
这里有一排 **9 个方格**（如下图所示）。
1. 首先，安德烈把所有的**黑色**方格都换成了**白色**；
2. 接着，鲍勃把所有的**灰色**方格都换成了**黑色**；
3. 最后，克里斯把所有的**白色**方格都换成了**灰色**。

请问最后他们得到的是下面哪一排方格？

（英文原题：*Here are nine squares. First, Andrea replaced all the black squares with white ones. Next, Bob replaced all the grey squares with black ones. Finally, Chris replaced all the white squares with grey ones. What did they get at the end?*）

![九个黑白灰方格与五个结果选项](./assets/Q-2019-KANG-G1-CA-14-fig1.svg)

- (A) 方案 A
- (B) 方案 B
- (C) 方案 C
- (D) 方案 D
- (E) 方案 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（图案 D）
- **严谨验算**：记 `黑=B, 白=W, 灰=G`，初始 9 个方格从左到右为：`B, W, G, W, G, B, W, B, G`。
  **必须严格按“先—再—最后”的顺序逐步刷色**（后面的人看到的是前面的人改完后的新颜色！）：
  - **第 1 步（所有 黑 $\rightarrow$ 白）**：
    `W, W, G, W, G, W, W, W, G`（此时原来的黑格和白格**全部合并成了白色**，没有黑色了！）；
  - **第 2 步（所有 灰 $\rightarrow$ 黑）**：
    `W, W, B, W, B, W, W, W, B`（第 3、5、9 格变成黑色）；
  - **第 3 步（所有 白 $\rightarrow$ 灰）**：
    `G, G, B, G, B, G, G, G, B`（所有白色——包括第 1 步由黑变白的格子——全部变成灰色！）。
  最后只剩下**灰**和**黑**两种颜色（完全没有白色！），且黑色恰好在原来的灰色位置（第 `3, 5, 9` 格），对应选项 `(D)`！
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q14): **D**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：千万别把三个人当成同时换色！这是一个接力变魔术游戏：第 2 个人和第 3 个人只能盯着**上一步刚变好的样子**动手！
2. **锦囊 2（画图破案）**：抓一个超强突破口：最后一步克里斯把**所有白色都变成灰色**，所以最后的结果里**不可能有任何一个白格子**！立刻淘汰含白格的 (A) 和 (B)！
3. **锦囊 3（列式总结）**：再看原来第 1 个黑格子：第 1 步黑→白，第 2 步不动，第 3 步白→灰，所以第 1 格最后是**灰**；而原来第 3 个灰格子在第 2 步变黑后就再也不变了，所以最后是**黑**！既有灰又有黑且第 1 格为灰，只有 (D)！

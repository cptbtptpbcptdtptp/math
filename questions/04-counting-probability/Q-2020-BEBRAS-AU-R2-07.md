---
question_id: Q-2020-BEBRAS-AU-R2-07
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 7
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Movie Theatre Seats
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Movie Theatre Seats
domain: 04-counting-probability
skill_id: G1-04-02
archetype: 多约束条件滑动窗口有序枚举计数(电影院选座)
knowledge_points: [逐条约束缩小候选范围, 连续4空座含2组三连座的滑动窗口计数]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1140
reading_load: 中
cognitive_traps: [把连续 4 个空位（如 H7-H8-H9-H10）只当成 1 种选法，漏数了滑动一格后的第 2 种（H7-8-9 和 H8-9-10）, 没注意 10 号和 11 号之间隔着过道，误算跨过道的组合]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2020-BEBRAS-AU-R2-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 条件枚举, 滑动窗口]
---

## 题干
三位好朋友民俊、素美和智勋一起去电影院选座（图中标 `X` 的座位已被别人选走）。他们各自提出了一个要求：
- **民俊**：“我想坐在电影院的**右侧区域**（7–12 号）。”
- **素美**：“我想咱们三个人**紧挨着坐在一起**（中间不能隔着别人，也不能隔着过道）。”
- **智勋**：“我不想离银幕太近，**不要坐前三排**（不要 A、B、C 排）。”

请问，一共有**多少种**不同的三人选座方案，能同时满足他们三个人的愿望？

（英文原题：*In how many ways can the three friends choose a group of 3 seats so that they all get what they want?*）

![电影院座位图](./assets/Q-2020-BEBRAS-AU-R2-07.svg)

- (A) 3 种
- (B) 4 种
- (C) 5 种
- (D) 6 种

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（6 种）
- **严谨验算**：用**逐条过滤缩小搜索范围**的策略：
  1. 民俊要**右侧（7–12 号）**，智勋排除 **A、B、C 排** $\Rightarrow$ 只需检查 **D–J 排** 的右侧；
  2. 素美要 **3 人紧挨着坐**，而 11–12 号之间靠过道只有 2 个座位，不可能坐下 3 人 $\Rightarrow$ 只需要在 **7、8、9、10 号** 这 4 列里找连续 3 个空位！
  3. 从 D 排到 J 排逐排有序数出 7–10 号中的三连空座：
     - **D 排**（7, X, 9, 10）：0 种；
     - **E 排**（X, X, 9, 10）：0 种；
     - **F 排**（X, 8, 9, 10）：**1 种**（`F8-F9-F10`）；
     - **G 排**（7, X, 9, 10）：0 种；
     - **H 排**（7, 8, 9, 10）：**2 种**（`H7-H8-H9`、`H8-H9-H10`）；
     - **I 排**（7, 8, 9, X）：**1 种**（`I7-I8-I9`）；
     - **J 排**（7, 8, 9, 10）：**2 种**（`J7-J8-J9`、`J8-J9-J10`）。
  合计 $1 + 2 + 1 + 2 = \mathbf{6}$ 种，选 **`(D)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Medium (Movie Theatre Seats, South Korea): 6 ([F8-10], [H7-9], [H8-10], [I7-9], [J7-9], [J8-10]).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：别满屏乱找！先用手把**左侧 1–6 号**盖住，再把**前三排 A、B、C**盖住，而且右边 11–12 号只有 2 个座坐不下 3 人，也可以直接盖住！
2. **锦囊 2（画图破案）**：现在眼里只剩下 D 到 J 排的 `7、8、9、10` 这 4 列啦！一行一行数哪几排有连续 3 个蓝座位。
3. **锦囊 3（列式总结）**：特别小心 H 排和 J 排——它们有 4 个连续空位（7、8、9、10），既可以选 `7-8-9` 也可以选 `8-9-10`，各算 **2 种**！加起来 `1 + 2 + 1 + 2 = 6` 种，选 (D)！

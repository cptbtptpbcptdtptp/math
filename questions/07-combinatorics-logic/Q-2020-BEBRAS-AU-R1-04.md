---
question_id: Q-2020-BEBRAS-AU-R1-04
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 4
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Smoke Signals
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Smoke Signals
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 单错位纠错编码与海明距离匹配(烟雾信号)
knowledge_points: [逐位对比找差异个数, 单错纠错码排除推理]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1000
reading_load: 低
cognitive_traps: [上下顺序看反，导致比错云朵位置, 没有逐个统计不同云朵的数量，凭第一印象误选雷暴（差2朵）]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 纠错码, 逐位排除]
---

## 题干
天气海狸在山顶用“大云朵”和“小云朵”向山谷发送天气预报（见左侧密码表，每条消息从上到下共 5 朵云）。

今天山谷里的海狸收到了右侧这串烟雾信号，但天气海狸不小心**发错了恰好 1 朵云**（把原本的 1 朵小云错发成了大云，或者把 1 朵大云错发成了小云）。

请问天气海狸原本想发送的是哪一条天气消息？

（英文原题：*The Weather Beaver mistakenly sent either one small cloud instead of a large cloud, or one large cloud instead of a small one. Which message did the Weather Beaver mean to send?*）

![烟雾信号密码表与收到的信号](./assets/Q-2020-BEBRAS-AU-R1-04.svg)

- (A) 雷暴 (Thunderstorm)
- (B) 小雨 (Light Rain)
- (C) 多云 (Cloudy)
- (D) 晴天 (Sunny)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（多云 / Cloudy）
- **严谨验算**：把大云记为 `大`、小云记为 `小`，从上到下读出收到的信号：`小、大、大、大、小`。逐一与 4 种天气密码按位比对不同个数（海明距离）：
  - **(A) 雷暴** `大、大、大、大、大`：第 1、5 朵不同（差 **2** 朵）；
  - **(B) 小雨** `大、小、大、小、小`：第 1、2、4 朵不同（差 **3** 朵）；
  - **(C) 多云** `小、大、小、大、小`：只有第 3 朵不同（差 **1** 朵！） $\rightarrow$ **唯一匹配**；
  - **(D) 晴天** `小、小、小、小、大`：第 2、3、4、5 朵都不同（差 **4** 朵）。
  因此原本想发送的一定是 **`(C)` 多云**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Easy (Smoke Signals, Switzerland): Cloudy (changing only the 3rd cloud from large to small gives Cloudy).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：用 `大` 和 `小` 给右侧收到的 5 朵云从上到下做个文字笔记：`小、大、大、大、小`。
2. **锦囊 2（画图破案）**：因为“恰好只错发了 1 朵云”，所以我们去密码表里找和 `小、大、大、大、小` **只有 1 个位置不一样**的那一列！
3. **锦囊 3（列式总结）**：雷暴有 2 处不同，小雨有 3 处不同，晴天有 4 处不同，只有“多云”（小、大、小、大、小）刚好只在第 3 朵差了 1 个，稳稳选 (C)！

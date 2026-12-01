---
question_id: Q-2024-BEBRAS-AU-R1-07
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 7
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·A Day at the Zoo
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·A Day at the Zoo
domain: 08-measurement-life
skill_id: G1-08-03
archetype: 区间不重叠最大活动数时间统筹(动物园的一天)
knowledge_points: [淘汰被完全包含的长耗时活动, 贪心优先选最早结束活动统筹]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1210
reading_load: 中
cognitive_traps: ["一开始就选最先开始的“水族馆灯光秀(10:00-11:15)”挡住了11:00的蜘蛛展演导致少看1场", "误以为11:00结束和11:00开始算冲突"]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R1-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 时间统筹, 区间调度]
---

## 题干
安雅去动物园玩一整天，园里有 10 场不同的动物表演与活动（见下方时间表）。

每场活动都必须**从头看到尾、不能中途离场**，而且安雅同一时间只能参加 1 场活动（上一场刚好结束的时刻可以立刻衔接下一场开始）。

请问安雅这一天**最多**可以完整参加多少场活动？

（英文原题：*Anja wants to attend as many activities as possible, but she can only attend one activity at a time and can't leave in the middle. What is the maximum number of activities Anja can attend during a single day?*）

![动物园全天活动时间表](./assets/Q-2024-BEBRAS-AU-R1-07.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`5` 场（例如：小鸟表演 $\rightarrow$ 蜘蛛展演 $\rightarrow$ 爬行动物表演 $\rightarrow$ 小熊喂食 $\rightarrow$ 猴子表演）
- **严谨验算**：用经典的**“最早结束贪心法”**（或者先删掉完全包住别的短活动的“占坑大块”）：
  1. **先选最早结束的**：`小鸟表演 (10:15–11:00)` 比 `水族馆灯光秀 (10:00–11:15)` 结束得更早，选它！（第 1 场）
  2. **11:00 之后选最早结束的**：`蜘蛛展演 (11:00–11:30)`，刚好无缝接上！（第 2 场）
  3. **11:30 之后选最早结束的**：`爬行动物表演 (11:30–12:15)`（比袋鼠喂食早结束 15 分钟），选它！（第 3 场）
  4. **12:15 之后选最早结束的**：`小熊喂食 (12:30–13:30)`（大象冲澡 12:00 开始已冲突），选它！（第 4 场）
  5. **13:30 之后选最早结束的**：`猴子表演 (13:30–14:45)`，刚好接上！（第 5 场）
  （经穷举全部 $2^{10}=1024$ 种组合程序验算，最大无重叠活动数确为 **`5` 场**。）
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-AT-01 A Day at the Zoo): Answer = 5 (Bird, Spider, Reptile, Bear, Monkey).

## CPA 三阶启发锦囊
1. **锦囊 1（淘汰“大胖子”）**：如果一场长活动把另一场短活动完全包在里面（比如水族馆灯光秀完全包住了小鸟表演），为了多看几场，肯定要优先选**更短、更早结束**的那场！
2. **锦囊 2（最早结束秘诀）**：每次挑活动时，都盯着右端点——优先选**最先结束**的那一场！第 1 场选 `11:00` 结束的小鸟表演，第 2 场刚好无缝接上 `11:00–11:30` 的蜘蛛展演！
3. **锦囊 3（顺藤摸瓜）**：按“最早结束”往后连：`小鸟(10:15-11:00)` $\rightarrow$ `蜘蛛(11:00-11:30)` $\rightarrow$ `爬行动物(11:30-12:15)` $\rightarrow$ `小熊(12:30-13:30)` $\rightarrow$ `猴子(13:30-14:45)`，一共 5 场！

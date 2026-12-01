---
question_id: Q-2021-BEBRAS-AU-R1-11
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 11
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Beaver Salon
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Beaver Salon
domain: 08-measurement-life
skill_id: G1-08-03
archetype: 多服务台并行调度与最先空闲分配(海狸美容院)
knowledge_points: [识别所有服务员全能并行条件, 比较各服务员当前任务耗时找出最先空闲者]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 低
cognitive_traps: [看到奥比想做‘尾巴抛光’，就误以为只有正在做尾巴抛光的阿贾尼能做而误选(B), 忽略‘每位美容师都能做全部3项服务’与‘谁先做完就接待下一位’的核心规则]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2021-BEBRAS-AU-R1-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 并行调度, 时间统筹]
---

## 题干
海狸美容院里有 4 位美容师：伊琳娜、阿贾尼、祖里和皮娅。**每位美容师都会做全部 3 种服务**（毛发蓬松 5 分钟、修磨牙齿 8 分钟、尾巴抛光 15 分钟）。

刚才 4 位美容师**同时**开始为各自面前的客人服务（如图）。只要哪位美容师**最先做完**手头的工作，就会立刻接待等候区的下一位客人。

小海狸奥比（Obi）正在排队等待做“尾巴抛光”。请问**哪一位美容师**会给奥比服务？

（英文原题：*4 stylists work at Beaver Salon: Irina, Ajani, Zuri, and Pia. Each stylist can perform 3 services. Each stylist has just started working on a beaver as shown. As soon as a stylist finishes, they begin work on the next beaver waiting in line. Obi is waiting for a tail polish. Which stylist will work on Obi?*）

![海狸美容院服务耗时表与四位美容师当前工作状态](./assets/Q-2021-BEBRAS-AU-R1-11.svg)

- (A) 伊琳娜 (Irina)
- (B) 阿贾尼 (Ajani)
- (C) 祖里 (Zuri)
- (D) 皮娅 (Pia)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（祖里 / Zuri）
- **严谨验算**：1. 抓住关键规则：**每位美容师都会做全部 3 种服务**，所以奥比想做“尾巴抛光”只是干扰信息——无论谁最先空出来，都能给奥比做尾巴抛光！
2. 因为 4 位美容师是**同时开始**工作的，查表对比各自完成当前客人的耗时：
   - 伊琳娜：正在做修磨牙齿 $\rightarrow$ **8 分钟**后空闲；
   - 祖里：正在做毛发蓬松 $\rightarrow$ **5 分钟**后空闲；
   - 阿贾尼：正在做尾巴抛光 $\rightarrow$ **15 分钟**后空闲；
   - 皮娅：正在做修磨牙齿 $\rightarrow$ **8 分钟**后空闲。
3. $5 < 8 < 15$，**祖里**在 5 分钟后最先完成并空闲下来，立刻接待奥比！选 **`(C)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Beaver Salon, Canada): Answer = Zuri (finishes fur fluff in 5 minutes, earliest among all 4).

## CPA 三阶启发锦囊
1. **锦囊 1（识破干扰）**：圈出“**每位美容师都会做全部 3 种服务**”——奥比不用非得等阿贾尼哦，谁最先忙完谁就能帮奥比抛光尾巴！
2. **锦囊 2（查表标时间）**：把 4 位美容师手头正在干的活分别标上分钟数：伊琳娜 8 分钟、祖里 5 分钟、阿贾尼 15 分钟、皮娅 8 分钟。
3. **锦囊 3（比最小数）**：4 个人同时开工，耗时最短的 **5 分钟**最先结束，所以是**祖里 (Zuri)**，选 `(C)`！

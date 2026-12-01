---
question_id: Q-2023-BEBRAS-AU-R1-05
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 5
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Robot colours(Easy)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Robot colours
domain: 06-puzzles-arrays
skill_id: G1-06-03
archetype: 四色属性拉丁行唯一余色推理
knowledge_points: [逐部位独立排查已用颜色, 四选一唯一余数法确定未知涂色]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1010
reading_load: 低
cognitive_traps: [把同一个机器人的不同部位当成不能同色（实际限制是不同机器人的同一部位不能同色）]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2023-BEBRAS-AU-R1-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 唯一余数, 拉丁方思想]
---

## 题干
塔维克有 4 个机器人好朋友，每个机器人的**帽子、脸部、双臂、身体、双腿**这五个部位，都只用**红、蓝、绿、黄**四种颜色涂色。

涂色有一条严格规则：**任何两个机器人的同一个部位，都不能涂成相同的颜色**（例如 4 个机器人的帽子颜色必须互不相同）。

根据前 3 个机器人的颜色，请问 **4 号机器人**的【帽子、脸部、双臂、身体、双腿】依次应该涂成什么颜色？

（英文原题：*Robot colours — Four robots are painted using red, blue, green and yellow so that never two robots have the same part painted in the same colour. What will the fourth robot look like?*）

![四个机器人的涂色规律图](./assets/Q-2023-BEBRAS-AU-R1-05.svg)

- (A) 帽黄、脸绿、臂红、身黄、腿蓝
- (B) 帽黄、脸绿、臂红、身绿、腿蓝
- (C) 帽绿、脸黄、臂红、身黄、腿蓝
- (D) 帽黄、脸蓝、臂红、身黄、腿绿

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（帽子=黄，脸部=绿，双臂=红，身体=黄，双腿=蓝）
- **严谨验算**：因为每个部位在 4 个机器人中都要各用一次 `{红, 蓝, 绿, 黄}`，逐部位用“四色缺一法”唯一锁定：
  1. **帽子**：前 3 个分别是 绿、红、蓝 $\Rightarrow$ 缺 **黄**；
  2. **脸部**：前 3 个分别是 蓝、黄、红 $\Rightarrow$ 缺 **绿**；
  3. **双臂**：前 3 个分别是 黄、蓝、绿 $\Rightarrow$ 缺 **红**；
  4. **身体**：前 3 个分别是 绿、红、蓝 $\Rightarrow$ 缺 **黄**（注意：规则允许同一个机器人的帽子和身体同色，1、2、3 号也都是帽身同色！）；
  5. **双腿**：前 3 个分别是 红、绿、黄 $\Rightarrow$ 缺 **蓝**。
  - 综合得：帽黄、脸绿、臂红、身黄、腿蓝，选 `(A)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Easy, *Robot colours*, South Africa)：Hat=yellow, Arms=red, Face=green, Body=yellow, Legs=blue。

## CPA 三阶启发锦囊
1. **锦囊 1（审题避坑）**：看前 3 个机器人，1 号的帽子和身体都是绿色，2 号都是红色！所以规则不是“自己身上不能撞色”，而是“4 个兄弟的**同一个部位**必须集齐红蓝绿黄 4 种色”。
2. **锦囊 2（逐部位点名）**：把五个部位拆开一个一个查！先只盯住帽子：1号绿、2号红、3号蓝，4号只能涂什么色？再只盯住脸部、双臂……
3. **锦囊 3（核对检查）**：分别查完帽子(黄)、脸部(绿)、双臂(红)、身体(黄)、双腿(蓝)，核对选项 `(A)` 完美吻合！

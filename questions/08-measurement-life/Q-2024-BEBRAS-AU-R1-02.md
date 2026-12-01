---
question_id: Q-2024-BEBRAS-AU-R1-02
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 2
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Hat Lineup
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Hat Lineup
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 非零起点格线测高与排序(海狸戴帽排队)
knowledge_points: [非零起点数格子测高, 剥离干扰属性(身高)独立排序]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 990
reading_load: 低
cognitive_traps: [被海狸自身高矮迷惑，直接按头顶总高度排序误把矮海狸戴的高黄帽排在前面, 数灰线条数而不是数两条线之间的格数]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R1-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 非零起点测长, 排序思维]
---

## 题干
5 只戴着不同颜色帽子的海狸站在画有均匀水平灰线的墙前。请你把这 5 只海狸按**帽子本身的高度从矮到高**排成一排（左边帽子最矮，右边帽子最高）。

请按**从左到右**的顺序，写出它们帽子的颜色排列。

（英文原题：*Sort the beavers in ascending order according to their hats' heights. The beavers to the right must have taller hats than those to their left.*）

![海狸帽子测高排序](./assets/Q-2024-BEBRAS-AU-R1-02.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`绿、红、蓝、紫、黄`（从矮到高依次为 2格、3格、4格、5格、6格）
- **严谨验算**：题目要求比的是**帽子的高度**，而不是“海狸+帽子”的总高度！利用背景水平灰线，用“帽顶刻度 $-$ 帽底刻度”逐一测量每顶帽子的净高度：
  1. **绿帽**：从第 4 线到第 6 线，高 $6 - 4 = 2$ 格；
  2. **红帽**：从第 7 线到第 10 线，高 $10 - 7 = 3$ 格；
  3. **蓝帽**：从第 5 线到第 9 线，高 $9 - 5 = 4$ 格；
  4. **紫帽**：从第 6 线到第 11 线，高 $11 - 6 = 5$ 格；
  5. **黄帽**：海狸个子最矮，但帽子从第 2 线一直冲到第 8 线，高 $8 - 2 = 6$ 格！
  按帽子高度从小到大排列：`2 < 3 < 4 < 5 < 6`，对应颜色顺序为：**`绿、红、蓝、紫、黄`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-LT-01 Hat Lineup): Correct ascending order = green, red, blue, purple, yellow.

## CPA 三阶启发锦囊
1. **锦囊 1（审题避坑）**：千万别看谁的头顶最高！大个子海狸戴矮帽子也会显得很高，我们要只量**帽子自己占了几格**！
2. **锦囊 2（数格测高）**：盯着墙上的水平灰线，每顶帽子都用“帽尖对齐的数字 $-$ 帽檐对齐的数字”算一算。比如黄帽虽然海狸很矮，但帽子从 2 一直顶到 8，足足有 6 格高哦！
3. **锦囊 3（从小到大）**：把算出的 5 个帽子高度（绿2、红3、蓝4、紫5、黄6）从小到大排队，就是“绿、红、蓝、紫、黄”！

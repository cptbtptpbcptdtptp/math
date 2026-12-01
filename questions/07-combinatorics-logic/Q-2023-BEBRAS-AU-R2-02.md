---
question_id: Q-2023-BEBRAS-AU-R2-02
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 2
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Ski Village(Easy)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Ski Village
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多属性表格线索与视觉特征交叉筛选
knowledge_points: [将表格多条件逐一映射到图像特征, 利用否定条件与第三特征唯一排伪]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [只看窗户数和墙色忘了核对门的颜色, 漏看“不是黄色”的否定条件]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R2-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 多条件筛选, 数据映射]
---

## 题干
三只小河狸**佩特拉、维德、安特**在滑雪村迷路了。村里有 5 座小屋（从左到右编号为 **①～⑤ 号**），每只小河狸都记得自己小屋的一些特征（见下方线索表）。

请问，**佩特拉、维德、安特**住的小屋编号依次是哪三座？

（英文原题：*Ski Village — Petra (4 windows, green, black door), Vid (4 windows, not yellow, red door), Ante (2 windows, yellow, blue door). Match each beaver to their hut among the five huts.*）

![滑雪村五座小屋与记忆线索表](./assets/Q-2023-BEBRAS-AU-R2-02.svg)

- (A) ④号、⑤号、①号
- (B) ⑤号、④号、①号
- (C) ④号、⑤号、②号
- (D) ④号、②号、①号

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（佩特拉=④号，维德=⑤号，安特=①号）
- **严谨验算**：先列出 5 座小屋的特征档案：
  - ①号：2 窗、黄墙、蓝门；
  - ②号：2 窗、黄墙、红门；
  - ③号：2 窗、棕墙、蓝门；
  - ④号：4 窗、绿墙、黑门；
  - ⑤号：4 窗、绿墙、红门。
  - 逐一对照线索表：
    1. **佩特拉**（4 窗、绿墙、黑门） $\Rightarrow$ 4 窗绿墙有 ④、⑤，黑门唯一锁定 **④号**；
    2. **维德**（4 窗、非黄墙、红门） $\Rightarrow$ 4 窗且红门唯一锁定 **⑤号**；
    3. **安特**（2 窗、黄墙、蓝门） $\Rightarrow$ 2 窗黄墙有 ①、②，蓝门唯一锁定 **①号**。
  - 依次为 `④号、⑤号、①号`，选 `(A)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Easy, *Ski Village*, Croatia)：Petra=4th hut (green, 4 windows, black door), Vid=5th hut (green, 4 windows, red door), Ante=1st hut (yellow, 2 windows, blue door).

## CPA 三阶启发锦囊
1. **锦囊 1（先按窗户数分两组）**：数一数每座小屋的窗户：①②③号都是 2 扇窗，只有 ④⑤号是 4 扇窗！
2. **锦囊 2（用门的颜色定胜负）**：佩特拉和维德都是 4 扇窗，所以他俩一定住在 ④号和 ⑤号里——看门的颜色：黑门归谁？红门归谁？
3. **锦囊 3（锁定安特）**：安特住黄墙、蓝门的小屋，①号和 ②号都是黄墙，哪一座是蓝门？把三人编号连起来看选项！

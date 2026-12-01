---
question_id: Q-2021-BEBRAS-AU-R1-09
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 9
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Bowls
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Bowls
domain: 04-counting-probability
skill_id: G1-04-03
archetype: 栈顶依次出栈分类计数最先凑齐3个(叠碗拿早餐碗)
knowledge_points: [按从顶到底顺序逐一分类统计, 定位最早达到数量3的种类并求累计取出总数]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1160
reading_load: 低
cognitive_traps: [数漏或数错同一花纹的碗，误以为黄底螺旋碗或紫红白星碗先凑齐3个, 把第13个碗前面的12个碗当成答案，忘记把第13个碗本身也算进去]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2021-BEBRAS-AU-R1-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 栈结构, 分类统计]
---

## 题干
三兄妹想用 **3 个一模一样花纹的碗**吃早餐。橱柜里有一摞共 16 个不同花纹的碗（如图），而且每次**只能从最上面往下依次拿走**。

请问为了凑齐 **3 个相同花纹的碗**，**最少**要从最上面拿走几个碗？

（英文原题：*3 siblings want to eat breakfast from 3 bowls of the same design. Bowls can only be removed from the top of the stack. What is the smallest number of bowls that need to be removed to get 3 bowls of the same design?*）

![一摞16个不同花纹的碗及图例](./assets/Q-2021-BEBRAS-AU-R1-09.svg)

- (A) 13
- (B) 14
- (C) 15
- (D) 16

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（13 个碗）
- **严谨验算**：从最上面第 1 个碗开始往下编号并分类计数（记橘=纯橘色，蓝=纯天蓝，紫星=紫红白星，深蓝=深蓝星芒，黄=黄底螺旋，绿=绿底白点）：
- 第 1 个：**橘**（橘=1）
- 第 2 个：蓝（蓝=1）
- 第 3 个：蓝（蓝=2）
- 第 4 个：紫星（紫星=1）
- 第 5 个：**橘**（橘=2）
- 第 6 个：深蓝（深蓝=1）
- 第 7 个：黄（黄=1）
- 第 8 个：绿（绿=1）
- 第 9 个：黄（黄=2）
- 第 10 个：绿（绿=2）
- 第 11 个：深蓝（深蓝=2）
- 第 12 个：紫星（紫星=2）
- **第 13 个：橘（橘=3！率先凑齐 3 个！）**
（第 14 个才是第 3 个黄碗，第 15 个才是第 3 个绿碗，第 16 个才是第 3 个紫星碗。）

因此最少要拿走 **`13`** 个碗，选 **`(A)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Bowls, Ireland): Answer = 13 (3 orange bowls at positions 1, 5, 13).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：碗只能**从最上面一个一个往下拿**，想要拿到第 `k` 个碗，它上面压着的碗全都要拿下来，所以一共要拿 `k` 个碗！
2. **锦囊 2（逐色打勾）**：从顶上往下给每种花纹记“正”字，看看 6 种花纹里谁最先凑满 **3 笔**！
3. **锦囊 3（精准点数）**：纯橘色碗出现在第 1 个、第 5 个和第 **13** 个，比黄碗（第14）、绿碗（第15）、紫星碗（第16）都早，所以选 `(A)`！

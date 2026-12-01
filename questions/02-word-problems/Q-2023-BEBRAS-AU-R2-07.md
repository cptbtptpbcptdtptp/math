---
question_id: Q-2023-BEBRAS-AU-R2-07
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 7
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Making A Necklace(Medium)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Making A Necklace
domain: 02-word-problems
skill_id: G1-02-02
archetype: 双端开口线串插入位置两端最少移除计数
knowledge_points: [识别双端均可操作的线性队列结构, 分别数左右两侧珠子数并取较小值]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 990
reading_load: 低
cognitive_traps: [只数了一侧的 6 颗珠子忘了可以从较短的左端取, 把要插入的新星星珠也算进了需要取下的数量]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2023-BEBRAS-AU-R2-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 双端队列Deque, 最少步数]
---

## 题干
莱拉喜欢用一根**不能剪断**的绳子串珠子做项链。绳子的**左端和右端都没有打结**，她可以从左端、也可以从右端把珠子一颗一颗取下来或穿上去。

现在她想把一颗黄色**星星珠**穿到**红色箭头所指的空隙**里，而且希望取下来的珠子数量**越少越好**。请问她**最少**需要取下几颗珠子？

（英文原题：*Making A Necklace — Beads can be removed from either the left or right end of the uncut string. Layla wants to insert a star bead where the arrow points while removing the fewest beads. How many beads should she remove?*）

![双端开口串珠项链插入星星珠图](./assets/Q-2023-BEBRAS-AU-R2-07.svg)

- (A) 3 颗
- (B) 4 颗
- (C) 5 颗
- (D) 6 颗

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（4 颗）
- **严谨验算**：绳子两端均开口（计算机科学中的**双端队列 Deque**），要够到箭头所指的空隙，有两种方案：
  - **方案 1（从左端取）**：数出箭头左边的所有珠子，依次为浅蓝、黄、粉、绿，共 **4 颗**；
  - **方案 2（从右端取）**：数出箭头右边的所有珠子，共 **6 颗**；
  - 题目要求取下珠子**最少**：$\min(4, 6) = \mathbf{4}$ 颗，选 `(B)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Medium, *Making A Necklace*, South Korea)：4 beads from the left vs 6 beads from the right -> answer is 4 beads.

## CPA 三阶启发锦囊
1. **锦囊 1（审题抓关键）**：绳子不能剪断，但是**左端和右端都能打开**！所以你有“从左边拆”和“从右边拆”两种选择！
2. **锦囊 2（分两边点珠子）**：顺着红色箭头把项链分成左右两段：左边一共有几颗珠子？右边一共有几颗珠子？
3. **锦囊 3（比大小选最少）**：左边 4 颗，右边 6 颗，选更省事的那一边，最少只要取下 4 颗！

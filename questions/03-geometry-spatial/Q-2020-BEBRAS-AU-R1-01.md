---
question_id: Q-2020-BEBRAS-AU-R1-01
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 1
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Art Scratch Paper
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Art Scratch Paper
domain: 03-geometry-spatial
skill_id: G1-03-01
archetype: 四象限底色刮画区域叠加辨认(刮画纸)
knowledge_points: [平面四象限区域分割, 图层叠加空间对应]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 900
reading_load: 低
cognitive_traps: [忽略刮画纸正中间的横竖分界线，误以为云朵只占一种颜色, 没看出小人的头和身子跨越了左右和上下四个象限]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R1-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 图层叠加, 空间区域]
---

## 题干
刮画纸表面是深灰色的，下面整齐地藏着 **4 块底色**：左上角是**红色**、右上角是**蓝色**、左下角是**橙色**、右下角是**绿色**。用竹笔把表面刮开后，就会露出对应位置的底色。

如果用这种刮画纸画下面 4 幅画，请问**哪一幅画**刮出来后**恰好会显示 3 种颜色**？

（英文原题：*Art Scratch Paper is dark grey but has four colours hidden below. If using Art Scratch Paper, which of these drawings will show exactly three colours?*）

![刮画纸四色底层与4幅作品](./assets/Q-2020-BEBRAS-AU-R1-01.svg)

- (A) 小人
- (B) 箭头
- (C) 太阳与云朵
- (D) 螺旋线

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（太阳与云朵）
- **严谨验算**：在心里给每张深灰色纸加上“十字中线”，分成左上（红）、右上（蓝）、左下（橙）、右下（绿）4 块区域，逐个检查：
  - **(A) 小人**：头和双臂跨左上（红）和右上（蓝），身体跨左下（橙）和右下（绿） $\rightarrow$ **4 种颜色**；
  - **(B) 箭头**：只画在上半部分，跨左上（红）和右上（蓝） $\rightarrow$ **2 种颜色**；
  - **(C) 太阳与云朵**：太阳完全在左上角（红），云朵在下半部分横跨左下（橙）和右下（绿），右上角（蓝）完全空白 $\rightarrow$ 恰好 **3 种颜色（红、橙、绿）**！
  - **(D) 螺旋线**：围绕正中心盘旋，4 块区域全部经过 $\rightarrow$ **4 种颜色**。
  因此唯一满足恰好显示 3 种颜色的是 **`(C)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Easy (Art Scratch Paper, Republic of Korea): Only the drawing of the sun and cloud touches exactly three colours.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出关键词“**恰好 3 种颜色**”！底层一共有红、蓝、橙、绿 4 块田字格，也就是说，要找**正好有一块角落空着没画到**的那幅图！
2. **锦囊 2（画图破案）**：伸出手指在每张灰纸正中间比划一个大大的“十”字，看看哪一幅图的右上角、左上角、左下角、右下角里，恰好只空出一块！
3. **锦囊 3（列式总结）**：看图 (C)：右上角蓝块干干净净什么也没画，太阳在左上红块，云朵跨左下橙块和右下绿块，正好 3 种颜色，选 (C)！

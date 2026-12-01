---
question_id: Q-2020-BEBRAS-AU-R2-11
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 11
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Well Placed Towers
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Well Placed Towers
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 双侧高矮全序判别与快速排序基准点(位置正好的高塔)
knowledge_points: [参考水平刻度线比高矮, 同时满足左侧全矮与右侧全高双条件排查]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1290
reading_load: 中
cognitive_traps: [只看了紧挨着它的左右两座塔，忘了规则要求的是左侧“所有”塔和右侧“所有”塔, 误把第 1 座（比第 2 座高）或第 11 座（比第 10 座矮）算作位置正好]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R2-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 比高矮, 快排基准点]
---

## 题干
一排立着 11 座高矮各不相同的高塔（从左到右编号为 `1` 到 `11`，可借助背景水平虚线比较高矮）。

如果一座塔**左边所有的塔都比它矮**，并且**右边所有的塔都比它高**，我们就称这座塔“**位置正好**”。

请问这 11 座高塔中，一共有**几座**“位置正好”的高塔？分别是哪几号？

（英文原题：*A tower is 'well placed' if all the towers to the left of it are shorter, and all the towers to its right are taller. How many towers are 'well placed' and which ones are they?*）

![排成一排的11座高塔与水平虚线](./assets/Q-2020-BEBRAS-AU-R2-11.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`3` 座，分别是 **第 3、8、9 座**
- **严谨验算**：借助背景水平虚线读出 11 座塔从左到右的高度格数：`[2, 1, 3, 5, 4, 7, 6, 8, 9, 11, 10]`。分两轮标记：
  1. **第一轮（从左往右扫，左边所有塔都比它矮，即打破左侧最高纪录）**：
     - `1号(2)`（左无塔）、`3号(3)`、`4号(5)`、`6号(7)`、`8号(8)`、`9号(9)`、`10号(11)`；
  2. **第二轮（从右往左扫，右边所有塔都比它高，即打破右侧最矮纪录）**：
     - `11号(10)`（右无塔）、`9号(9)`、`8号(8)`、`7号(6)`、`5号(4)`、`3号(3)`、`2号(1)`；
  3. **同时打上两个勾的塔**：只有 **3 号（高 3）、8 号（高 8）、9 号（高 9）**！
  （检查其余看似接近的塔：1 号右边有更矮的 2 号；4 号右边有更矮的 5 号；6 号右边有更矮的 7 号；10 号右边有更矮的 11 号。）
  因此一共有 **`3` 座**，编号为 **3、8、9**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Hard (Well Placed Towers, Canada): 3 towers (towers #3, #8, #9 — quicksort pivots).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：借助背景的水平虚线，先给 11 座塔从左到右写出高度数字：`2, 1, 3, 5, 4, 7, 6, 8, 9, 11, 10`！写完数字马上清晰十倍！
2. **锦囊 2（画图破案）**：记住“位置正好”要检查**左边全部**和**右边全部**，不只是旁边一座！凡是成对倒过来的两座相邻塔（比如 `2 和 1`、`5 和 4`、`7 和 6`、`11 和 10`），这两座都不可能“位置正好”！
3. **锦囊 3（列式总结）**：把这 4 对倒挂的塔全部划掉，剩下的就只剩孤零零站得稳稳的 **3 号（高 3）、8 号（高 8）、9 号（高 9）**，逐一核对都满足左全矮、右全高，共 **3 座**！

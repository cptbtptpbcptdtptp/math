---
question_id: Q-2020-IHC-S-T-C01
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: C01
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·C组第1题
source_label: 2020希望数学(HMTC)一年级团体战·C组第1题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 蜗牛壳螺旋路径加3减2交替双数列找规律
knowledge_points: [沿螺旋曲线把二维图形拉直成一维数列, +3/-2交替变化或奇偶项隔项递增规律]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1170
reading_load: 低
cognitive_traps: [没沿螺旋顺序抄数而是顺着同心圈乱读找不到规律, 看到12后面错用+3算出15而不是-2得10]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-C01.svg]
verified_status: official_and_verified
answer_source: 官方第11页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战C组, 螺旋数列, 交替双数列]
---

## 题干
观察蜗牛壳上数字按螺旋排列的规律，“？”是________。

![一只蜗牛的螺旋壳从中心1开始逆时针向外依次写着1,4,2,5,3,6,4,7,5,8,6,9,7,10,8,11,9,12,问号](./assets/Q-2020-IHC-S-T-C01.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`10`
- **严谨验算**：
1. **沿螺旋路径拉直抄写数列**：从最中心的 `1` 开始，沿着螺旋通道逆时针向外一格一格读出：
   `1, 4, 2, 5, 3, 6, 4, 7, 5, 8, 6, 9, 7, 10, 8, 11, 9, 12, ?`
2. **方法一（相邻两项交替加减）**：
   $1 \xrightarrow{+3} 4 \xrightarrow{-2} 2 \xrightarrow{+3} 5 \xrightarrow{-2} 3 \xrightarrow{+3} 6 \cdots \xrightarrow{+3} 12 \xrightarrow{-2} 10$！
   因为 `9 → 12` 刚做完 `+3`，下一步轮到 `-2`，所以 $? = 12 - 2 = 10$。
3. **方法二（隔项拆成双数列）**：
   - 第 1, 3, 5, …, 19 项：`1, 2, 3, 4, 5, 6, 7, 8, 9, ?` $\Rightarrow ? = 10$；
   - 第 2, 4, 6, …, 18 项：`4, 5, 6, 7, 8, 9, 10, 11, 12`。
   两种方法均唯一得 `10`！
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 11 页答案表：C 组第 1 题 = `10`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：蜗牛壳是一条卷起来的马路！手指从正中间的 `1` 出发，顺着螺旋往外把前 8 个数排成一排抄下来：`1, 4, 2, 5, 3, 6, 4, 7...`
2. **锦囊 2（画图破案）**：盯住相邻两个数的变化：1 到 4 是 `+3`，4 到 2 是 `-2`，2 到 5 是 `+3`，5 到 3 是 `-2`……（或者跳着看：`1, 2, 3, 4...`）！
3. **锦囊 3（列式总结）**：最后 `9 → 12` 刚加完 3，下一个轮到减 2：$12 - 2 = 10$！

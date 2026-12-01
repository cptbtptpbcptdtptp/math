---
question_id: Q-2020-IHC-S-T-B07
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: B07
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·B组第7题
source_label: 2020希望数学(HMTC)一年级团体战·B组第7题
domain: 04-counting-probability
skill_id: G1-04-03
archetype: 扇形转盘面积占比与事件可能性大小直观比较
knowledge_points: [区域面积越大可能性越大的概率直觉, 半圆50%与两个不等扇形的大小比较]
grade_band: [G1上]
difficulty_star: 1★
difficulty_score: 850
reading_load: 低
cognitive_traps: [把“最大”和“最小”看反误选E, 误以为右侧黄色和橙色两块一样大而选D]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2020-IHC-S-T-B07.svg]
verified_status: official_and_verified
answer_source: 官方第8页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战B组, 可能性直观, 面积占比]
---

## 题干
转动下面这个转盘，关于指针停下来时指向的图案，哪种说法是**正确**的？（ ）

![一个三色圆形转盘：左半圆蓝色画着骨头，右上较小黄色扇形画着小鱼，右下较大橙色扇形画着棒棒糖](./assets/Q-2020-IHC-S-T-B07.svg)

- (A) 转到小鱼的可能性最大。
- (B) 转到棒棒糖的可能性最大。
- (C) 转到骨头的可能性最大。
- (D) 转到小鱼和棒棒糖的可能性一样大。
- (E) 转到骨头的可能性最小。

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（转到骨头的可能性最大）
- **严谨验算**：
1. **比较三个区域的面积大小**：
   - **骨头（蓝色）**：占了整整左半个圆（$\frac{1}{2}$），面积**最大**；
   - **棒棒糖（橙色）**：占了右半圆里较大的一块，面积**第二**；
   - **小鱼（黄色）**：占了右半圆里最小的一块，面积**最小**。
2. **面积越大，转到的可能性越大**：因此转到**骨头**的可能性最大，选 `(C)`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 8 页答案表：B 组第 7 题 = `C`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：转盘上哪种图案占的地盘最大，指针就最容易停在它上面！
2. **锦囊 2（画图破案）**：比一比三块地盘大小：蓝色骨头占了整整一半，橙色棒棒糖比黄色小鱼大，所以 `骨头 > 棒棒糖 > 小鱼`！
3. **锦囊 3（列式总结）**：骨头地盘最大，转到骨头的可能性最大，选 (C)！

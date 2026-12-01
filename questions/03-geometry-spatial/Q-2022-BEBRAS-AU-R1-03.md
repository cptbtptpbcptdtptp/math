---
question_id: Q-2022-BEBRAS-AU-R1-03
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 3
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Stamping
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Stamping
domain: 03-geometry-spatial
skill_id: G1-03-05
archetype: 图层遮挡覆盖关系反推最早印章(印章先后顺序)
knowledge_points: [同一印章连续盖两次视为同一图层, 由局部遮挡链传递推出最底层]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 950
reading_load: 低
cognitive_traps: [看到左上角单独完整的太阳就误以为它是最后盖的，忽略了右边另一枚太阳被树叶压住]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R1-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 图层顺序, 传递推理]
---

## 题干
凯西有 4 枚不同的图案印章（太阳、树叶、郁金香、小房子）。她按某种顺序**依次拿起每枚印章，每拿一枚就连续盖 2 次**，再换下一枚印章，最后盖出了下面这张画。

请问凯西**最先使用**的是哪一枚印章？

（英文原题：*Casey has four stamps which make four different pictures. Casey picks up each stamp just once and uses it to stamp twice. Which stamp did Casey use first?*）

![四枚印章盖出的画纸](./assets/Q-2022-BEBRAS-AU-R1-03.svg)

- (A) 太阳
- (B) 树叶
- (C) 郁金香
- (D) 小房子

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（太阳）
- **严谨验算**：每枚印章只拿起一次并连盖两次，因此任何一对遮挡关系都决定了对应两种印章的全局先后顺序：
  1. 看中间靠右的重叠处：**太阳**被**树叶**压在下面 $\Rightarrow$ `太阳 早于 树叶`；
  2. 看左中重叠处：**树叶**被**郁金香**压在下面 $\Rightarrow$ `树叶 早于 郁金香`；
  3. 看左中与最右侧重叠处：**郁金香**被**小房子**压在下面 $\Rightarrow$ `郁金香 早于 小房子`。
  串成完整先后链：`太阳 → 树叶 → 郁金香 → 小房子`。经 Python 拓扑验算，唯一最先使用的印章是 **`(A)` 太阳**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Easy, *Stamping*, Hungary): Answer = Sun stamp.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：每枚印章只在纸上出现 2 次，而且两次是连着盖的！所以只要找到**有重叠的地方**，就能比出谁先盖、谁后盖！
2. **锦囊 2（画图追踪）**：从中间看起：绿树叶盖在了黄太阳上面，说明太阳比树叶先盖；再往左看，紫色郁金香盖在绿树叶上面，橙色小房子又盖在郁金香上面！
3. **锦囊 3（收口检验）**：把谁压谁排成一队：太阳在最底下，接着树叶、郁金香、小房子在最上面——最先盖的当然是太阳啦！

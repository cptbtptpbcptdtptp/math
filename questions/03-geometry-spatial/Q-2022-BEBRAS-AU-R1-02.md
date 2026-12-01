---
question_id: Q-2022-BEBRAS-AU-R1-02
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 2
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Coin Triangle
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Coin Triangle
domain: 03-geometry-spatial
skill_id: G1-03-05
archetype: 平面叠压层级与先后顺序拓扑推理(硬币三角形)
knowledge_points: [由上下遮挡关系确定先后次序, 从最底层逐枚顺推定位第4枚]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [把压在最上面的第6枚当成第1枚倒着数, 漏看中排左右两枚(水滴与爱心)之间爱心压着水滴的叠压关系]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R1-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 图层遮挡, 拓扑排序]
---

## 题干
艾米莉有 6 枚图案不同的硬币（雪花、水滴、爱心、太阳、五角星、圆点）。她把这 6 枚硬币**一枚接一枚**地摆在桌上，互相叠压成了一个三角形（见右图）。

请问艾米莉**第 4 个**放下去的是哪一枚硬币？

（英文原题：*Emily has six coins. She put the coins on top of each other to make a triangle shape. Which was the fourth coin Emily put down?*）

![六枚硬币叠成的三角形](./assets/Q-2022-BEBRAS-AU-R1-02.svg)

- (A) 爱心硬币
- (B) 太阳硬币
- (C) 五角星硬币
- (D) 圆点硬币

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（太阳硬币）
- **严谨验算**：被别人压在下面的硬币一定先放，压在别人上面的硬币一定后放。观察两两交界处的完整圆边：
  1. **最底层（第 1 枚）**：最顶端的**雪花**被水滴和爱心都压住，且没压住任何硬币 $\Rightarrow$ 第 1 枚 = **雪花**；
  2. 拿走雪花后，**水滴**被爱心、五角星、圆点压住 $\Rightarrow$ 第 2 枚 = **水滴**；
  3. 拿走水滴后，**爱心**被五角星、太阳压住 $\Rightarrow$ 第 3 枚 = **爱心**；
  4. 拿走爱心后，**太阳**被五角星压住 $\Rightarrow$ **第 4 枚 = 太阳**；
  5. 接着**五角星**被圆点压住 $\Rightarrow$ 第 5 枚 = **五角星**；
  6. 完整无遮挡压在最上面的是**圆点** $\Rightarrow$ 第 6 枚 = **圆点**。
  经 Python 拓扑全排列检验，全图存在唯一放置序列：`雪花 → 水滴 → 爱心 → 太阳 → 五角星 → 圆点`，第 4 枚唯一为 **`(B)` 太阳硬币**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Easy, *Coin Triangle*, Czechia): Answer = Sun coin (4th placed).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：记住一条小规律：**后放的硬币会盖住先放的硬币**！所以完整露在最上面的最后放，被别人压在最底下的最早放！
2. **锦囊 2（画图追踪）**：先找被压在最底下的第 1 枚：顶部的雪花谁也没盖住，反被下面两枚盖着，它是第 1 个！接着看剩下的，水滴又被爱心盖住，所以第 2 个是水滴、第 3 个是爱心。
3. **锦囊 3（收口检验）**：最后只剩底排三枚：圆点盖着五角星，五角星又盖着太阳——所以从底往上数第 4 个放下去的就是太阳硬币！

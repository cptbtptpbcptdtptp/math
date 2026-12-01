---
question_id: Q-2020-IHC-S-T-A02
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: A02
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·A组第2题
source_label: 2020希望数学(HMTC)一年级团体战·A组第2题
domain: 03-geometry-spatial
skill_id: G1-03-06
archetype: 正方体向右连续翻滚三次追踪顶面与右面朝向
knowledge_points: [正方体单轴顺时针翻滚四面循环, 平面图案随面翻滚90度的方向追踪]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 低
cognitive_traps: [只认出顶面是三角形但把直角方向看反误选C, 未注意长条从横向翻到右面竖向再到斜向的方向变化]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-IHC-S-T-A02.svg]
verified_status: official_and_verified
answer_source: 官方第4页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战A组, 立体翻滚, 空间想象]
---

## 题干
正方体向右翻滚，第 4 个图是（ ）。

![正方体连续向右翻滚三次的图形序列及A到E五个候选第4图](./assets/Q-2020-IHC-S-T-A02.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`
- **严谨验算**：
1. **识别转动轴与循环面**：整个过程正面一直是圆圈 `○`，说明正方体每次绕前后轴向右（顺时针）翻滚 $90^\circ$；四个侧面按「**左 $\rightarrow$ 上 $\rightarrow$ 右 $\rightarrow$ 下 $\rightarrow$ 左**」的顺序轮流转位。
2. **先定第 4 图的右面**：第 3 图的顶面是一条**前后方向**延伸的窄长条，向右翻滚 $90^\circ$ 到第 4 图的右面时，它仍然沿前后方向延伸（排除 D、E）。
3. **再定第 4 图的顶面（精确追踪直角顶点）**：
   - 第 1 图的**右面**是一个直角三角形，其直角靠在**后下角**（两条直角边分别贴紧后棱和底棱）；
   - 翻滚 1 次（第 2 图）：转到底面；翻滚 2 次（第 3 图）：转到左面；翻滚 3 次（第 4 图）：转到**顶面**；
   - 经三维旋转矩阵 $(x, y, z) \mapsto (y, -x, z)$ 连续作用 3 次验证：原右面后下角 $(1,-1,-1)$ 依次经 $(-1,-1,-1) \rightarrow (-1,1,-1) \rightarrow (1,1,-1)$ 落到顶面的**后右角**，两条直角边贴紧顶面的后棱和右棱，斜边连向后左与前右——与 `(B)` 完全一致（`(C)` 的直角在前左角，方向相反）。
4. 因此选 `(B)`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 4 页答案表：A 组第 2 题 = `B`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：每次向右翻滚 1 次，**上面的图案就会掉到右面**！先看第 3 图上面那条前后方向的长条，滚到第 4 图右面应该长什么样？
2. **锦囊 2（画图破案）**：第 1 图右面的三角形滚 3 次（下 $\rightarrow$ 左 $\rightarrow$ 上）正好回到第 4 图的顶面，所以答案只在 (B) 和 (C) 中间！
3. **锦囊 3（列式总结）**：盯住三角形最尖的直角：第 1 图在后下角，跟着底边连转 3 次就转到了顶面的**后右角**，锁定 (B)！

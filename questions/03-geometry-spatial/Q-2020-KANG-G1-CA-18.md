---
question_id: Q-2020-KANG-G1-CA-18
paper_id: PAPER-2020-KANG-G1-CA
question_no: 18
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第18题(5分)
source_label: 2020加拿大袋鼠数学G1-G2·第18题
domain: 03-geometry-spatial
skill_id: G1-03-02
archetype: 正方形纸两次对折与数字轴对称镜像追踪
knowledge_points: [连续两次对折中追踪单格移动轨迹, 沿竖直折痕翻折产生的水平左右轴对称镜像]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1300
reading_load: 中
cognitive_traps: [误以为对折只是平移不改变数字镜像形状而选C, 把左右镜像混淆成上下翻转或纯旋转90度]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-KANG-G1-CA-18-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 折纸镜像, 轴对称追踪]
---

## 题干
埃洛伊斯有一张写着四个数字的正方形纸片（左上角灰格写着正立的 `1`，右上角白格写着横躺的 `2`，如图所示）。她先按箭头方向把纸**上下对折**一次，再**左右对折**一次，最后得到了上面写着正立数字 **`1`** 的小方格。请问折完以后（保持 `1` 正立，透视看纸的叠层），数字 **`2`** 会变成下面哪一个朝向？

（英文原题：*Eloise has a square piece of paper with four digits written on it. She folds the paper in half, and then, in half again, as shown below. After folding the paper, Eloise gets [1]. In what position will the digit 2 be after having folded the paper?*）

![正方形纸两次对折追踪数字2](./assets/Q-2020-KANG-G1-CA-18-fig1.svg)

- (A) 朝向 A
- (B) 朝向 B
- (C) 朝向 C
- (D) 朝向 D
- (E) 朝向 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)（朝向 D）`
- **严谨验算**：逐步追踪右上格数字 **`2`** 的几何变换：
  1. **第 1 次对折（上下对折，把下半张 `4, 3` 折到上半张 `1, 2` 背面）**：上半张的 `1` 和 `2` 完全没动！此时 `2` 仍保持原朝向（弯弧头在左靠近中间竖折痕，平直底边竖在最右边远离竖折痕）；
  2. **第 2 次对折（左右对折，把右格 `2` 向左折到左格 `1` 背面）**：保持 `1` 正立，右格 `2` 仅以中间竖直折痕为轴做一次**水平左右镜像翻转**；
  3. **对称轴远近不变检验**：折前靠近竖折痕的**弯弧头**折后依然紧靠折痕（移至**右侧**），远离折痕的**平直底竖线**翻至最远离折痕的**左侧**，且上下方向不变！
  核对选项：`(A)` 正立、`(B)` 倒立、`(C)` 未镜像原向、`(E)` 顺时针旋转 $90^\circ$（纯旋转手性不符），唯有 **`(D)`** 为精确水平镜像，故选 `(D)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q18): D。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：别被四个数字吓到！题目只问 **`2`**，而第一次上下对折时 **`2` 根本没动**！真正改变 `2` 的只有第二次“**左右对折**”！
2. **锦囊 2（画图破案）**：用“**贴折痕法**”秒杀一切折纸镜像！盯住 `1` 和 `2` 中间那条竖直折痕：折之前，`2` 的**弯圆头**离竖折痕最近、**平底直边**离竖折痕最远；翻过去之后，**弯圆头必须还在竖折痕旁边（右边）**，**平底直边翻到最左边**，而且上面还是上面、下面还是下面！
3. **锦囊 3（列式总结）**：记住“竖折痕左右翻，上下不变左右换”——对照选项，只有 (D) 满足左直右弯且上下方向完全一致，选 (D)！

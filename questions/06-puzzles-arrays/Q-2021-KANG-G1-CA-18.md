---
question_id: Q-2021-KANG-G1-CA-18
paper_id: PAPER-2021-KANG-G1-CA
question_no: 18
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第18题(5分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第18题
domain: 06-puzzles-arrays
skill_id: G1-06-02
archetype: 2×2印章累加数阵与中心公共格总和守恒
knowledge_points: [识别8格缺角阵仅有3种合法2×2盖章位置, 利用中心公共格等于三类盖章次数总和直接求解]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1340
reading_load: 高
cognitive_traps: [以为不知道每个贴纸的具体数字就没法算和, 算错盖章位置个数误以为能盖在左上缺角处]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2021-KANG-G1-CA-18-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 公共格守恒, 数阵压轴神题]
---

## 题干
小卡有一块由 4 个小正方形拼成的 $2 \times 2$ 紫色图形。他每次把这块图形盖在下面的 8 格图形上，完全盖住其中 4 个方格，并给这 4 个方格里的数**各加 1**。一开始每个方格里都是 `0`，小卡按图中的方式反复盖了很多次，最后他用蓝色圆片和橙色正方形贴纸遮住了一些数。请问**三个橙色正方形贴纸下面的数加起来**一共是多少？

（英文原题：*Carl has a shape made up of four squares. He places the shape on a grid figure so that it completely covers four of the grid cells. Every time Carl does this, he adds 1 to the numbers in the four covered cells. Starting with 0 in every cell of the grid, Carl places his shape several times as shown. In the end, Carl hid some numbers with stickers. What is the sum of the numbers behind the three squares?*）

![2×2印章累加与贴纸数阵](./assets/Q-2021-KANG-G1-CA-18-fig1.svg)

- (A) 32
- (B) 24
- (C) 17
- (D) 15
- (E) 13

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（15）
- **严谨验算**：8 格图形缺少左上角，因此 $2 \times 2$ 印章只能盖在 **3 个位置**：右上区（设盖 $t$ 次）、左下区（设盖 $l$ 次）、右下区（设盖 $r$ 次）。
- **妙解一（公共格守恒，一步秒杀）**：三个橙色方格正好是右上角（$= t$）、左下角（$= l$）、右下角（$= r$），各只被对应 1 种盖法盖到；而正中间的 **`15`** 同时被全部 3 种盖法盖到，即 $t + l + r = \mathbf{15}$！所以三个橙方格之和直接等于 **`15`**！
- **妙解二（逐格求解验证）**：中心 $t + l + r = 15$，右中 `9` $= t + r \Rightarrow l = 15 - 9 = 6$；下中 `8` $= l + r \Rightarrow t = 15 - 8 = 7$；右下 $r = 15 - 7 - 6 = 2$；三橙格之和 $= 7 + 6 + 2 = \mathbf{15}$！故稳选 `(D)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q18 = D。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：8 格图形左上角缺了一块，拿 `2×2` 大印章去盖，其实只有 **右上、左下、右下** 这 3 个地方能放下！
2. **锦囊 2（画图破案）**：看那 3 张**橙色方贴纸**分别躲在右上、左下、右下三个“独门角落”，各只归一种盖法管；而正中间的 **`15`** 每次盖章都会 `+1`！
3. **锦囊 3（列式总结）**：正中间的 `15` 就是总盖章次数，每次都会给 3 个橙角中的某 1 个加 1，所以三橙格之和必为 `15`（逐个算也是 `6 + 7 + 2 = 15`），选 `(D)`！

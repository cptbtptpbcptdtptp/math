---
question_id: Q-2020-KANG-G1-CA-09
paper_id: PAPER-2020-KANG-G1-CA
question_no: 9
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第9题(4分)
source_label: 2020加拿大袋鼠数学G1-G2·第9题
domain: 03-geometry-spatial
skill_id: G1-03-05
archetype: 等轴测立体方块分层计数比多少
knowledge_points: [立体正方体标高法与分层计数, 识别被遮挡的底层支撑方块]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1050
reading_load: 低
cognitive_traps: [漏数高柱子最底下被挡住的支撑块, 仅凭占地宽大误选C或D]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-KANG-G1-CA-09-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分题, 数正方体, 立体分层计数]
---

## 题干
下面五个立体图形都是用同样大小的小正方体**面与面粘在一起**拼成的。请问哪一个图形用到的**小正方体最多**？

（英文原题：*Five shapes are made by gluing cubes together face to face. What shape uses the most cubes?*）

![五组立体小正方体比多少](./assets/Q-2020-KANG-G1-CA-09-fig1.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)（图形 E，共 7 块）`
- **严谨验算**：用“立柱标高法”（把每一竖柱的层数写出来相加，避免漏掉底部支撑块）逐一计数：
  - `(A)` 黄色：右侧 4 层高柱（4）+ 左后 1 + 左前 1 = `6` 块；
  - `(B)` 橙色：中心 3 层高柱（3）+ 左 1 + 右 1 + 前 1 = `6` 块；
  - `(C)` 红色：后排中心 2 层（2）+ 后右 1 + 前排 3 = `6` 块；
  - `(D)` 紫色：后中 2 层（2）+ 前中 2 层（2）+ 前左 1 + 前右 1 = `6` 块；
  - `(E)` 绿色：中心 **4 层**高柱（4）+ 左 1 + 右 1 + 前 1 = **`7` 块**！
  五个图形块数依次为 `6, 6, 6, 6, 7`，`(E)` 最多，故选 `(E)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q9): E。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：注意高柱子下面一定有小正方体稳稳托着，不能只数眼睛看到的露出来的小块！
2. **锦囊 2（画图破案）**：用“**楼层标数法**”给每根柱子标楼高！看 `(B)` 和 `(E)` 长得很像，都是中间一根高塔加上四周 3 个小矮房，但 `(B)` 中间是 3 层楼（`3+1+1+1=6`），`(E)` 中间是 **4 层楼**（`4+1+1+1=7`）！
3. **锦囊 3（列式总结）**：A、B、C、D 全部正好是 `6` 块，只有 E 是 `7` 块，选 (E)！

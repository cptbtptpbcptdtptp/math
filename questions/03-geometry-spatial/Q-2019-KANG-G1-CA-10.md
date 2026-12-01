---
question_id: Q-2019-KANG-G1-CA-10
paper_id: PAPER-2019-KANG-G1-CA
question_no: 10
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第10题(4分)
source_label: 2019加拿大袋鼠数学G1-2·第10题
domain: 03-geometry-spatial
skill_id: G1-03-02
archetype: 编织纸条背面观察(左右镜像+上下遮挡互换)
knowledge_points: [绕到背面看产生的左右镜像翻转, 前后遮挡关系从背面看上下互换]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 中
cognitive_traps: [只做左右镜像却忘记把压在下面的纸条翻到上面来(错选B), 忘记左右会反过来以为特殊交叉仍在右下角]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2019-KANG-G1-CA-10-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分中档题, 背面观察, 遮挡翻转]
---

## 题干
四根纸条（两根竖着的红条、两根横着的灰条）按上面正面的样子编织在一起。如果你绕到**背面（另一面）**去看，会看到下面哪一幅图？

（英文原题：*Four strips are woven into a pattern, as shown. What do you see when you look at it from the other side?*）

![四根红灰编织条的正面与五个背面选项](./assets/Q-2019-KANG-G1-CA-10-fig1.svg)

- (A) 图案 A
- (B) 图案 B
- (C) 图案 C
- (D) 图案 D
- (E) 图案 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（图案 D）
- **严谨验算**：把 4 个交叉点记成 `2 × 2` 的小方格，先读出**正面**每个交叉点是谁压在上面：
  - 第一行（上面那根灰条）：左交叉点 **红在上**，右交叉点 **红在上**；
  - 第二行（下面那根灰条）：左交叉点 **红在上**，右交叉点 **灰在上**（这是唯一“灰压红”的特殊点，在**右下角**）。
  绕到**背面**看会发生**两重变化**：
  1. **谁压谁反转（上变下、下变上）**：原来 3 个“红在上”变成 3 个“**灰在上**”，原来 1 个“灰在上”变成 1 个“**红在上**”；
  2. **左右互换（左变右、右变左）**：原来在**右下角**的那个唯一特殊点，跑到背面后移到了**左下角**！
  因此背面应该是：上面灰条完整压在两根红条上（`灰, 灰`）；下面一行**左下角红压灰、右下角灰压红**（`红, 灰`），正好对应选项 `(D)`！
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q10): **D**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：正面看时，上面那根灰条被两根红条压得严严实实（全在红条后面）。想一想：走到背面看，躲在后面的上面灰条现在会跑到最前面来吗？
2. **锦囊 2（画图破案）**：对啦！背面看**上面灰条会整根完整地盖住两根红条**！只凭这一条，(A)、(B)、(C) 瞬间全淘汰，只剩 (D) 和 (E)！
3. **锦囊 3（列式总结）**：再抓正面右下角唯一“灰压红”的交叉点：转到背面它变成“红压灰”且从右边跳到左边（左下角），所以不是全灰的 (E)，稳选 (D)！

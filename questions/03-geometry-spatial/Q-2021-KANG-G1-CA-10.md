---
question_id: Q-2021-KANG-G1-CA-10
paper_id: PAPER-2021-KANG-G1-CA
question_no: 10
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第10题(4分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第10题
domain: 03-geometry-spatial
skill_id: G1-03-03
archetype: 凹凸图案拼片纯旋转全等拼合4×4方阵
knowledge_points: [U形槽与T形块唯一凹凸咬合, 拼片旋转后的四角与边界图案守恒校验]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 低
cognitive_traps: [没旋转拼片误以为拼不出, 只数总颜色块数而不核对四个角和相邻格子位置]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2021-KANG-G1-CA-10-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分中档题, 凹凸拼图, 旋转匹配]
---

## 题干
请问下面哪一个 $4 \times 4$ 的图案，可以用上面这两块拼片拼出来（拼片可以旋转）？

（英文原题：*Which figure can be made from these two pieces?*）

![两块拼片拼出4×4图案](./assets/Q-2021-KANG-G1-CA-10-fig1.svg)

- (A) 图案 A
- (B) 图案 B
- (C) 图案 C
- (D) 图案 D
- (E) 图案 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（图案 A）
- **严谨验算**：记绿圆格为 `G`、橙叉格为 `O`、白加号格为 `+`。右拼片是 `3×4` 的 U 形槽（内含 `2×2` 凹槽），左拼片是长 4 竖边带 `2×2` 凸块，两者拼成 `4×4` 只有唯一咬合方式（整体可旋转）：
  1. 将**左拼片旋转 180°** 放在最右侧（右列自上而下 `[+, O, +, G]`，中间 `2×2` 为上 `[G, +]`、下 `[O, +]`）；
  2. 将**右拼片顺时针旋转 90°**（U 口朝右）包住左、上、下三边（顶行 `[O, O, G, .]`、左列 `[O, G, +, G]`、底行 `[G, O, +, .]`）；
  3. 拼出完整方阵逐行依次为：`O O G +` / `G G + O` / `+ O + +` / `G O + G`，与 **`(A)`** 全部 16 格完全吻合！
  4. 速排其余四项：合法拼图四角必为 **2 个 `G`、1 个 `O`、1 个 `+`**，`(C)(D)(E)` 四角均不符；`(B)` 底行与中心 `2×2` 均不符。故唯一选 `(A)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q10 = A。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：一块拼片像“小山凸出去”，一块像“U 字凹进去”，它们旋转后正好卡在一起拼成 `4×4` 正方形！
2. **锦囊 2（画图破案）**：先抓**四个大角**！左拼片长边两头是绿和白，右拼片底边两头是橙和绿，所以拼好后的 4 个角一定是 **2 绿 1 橙 1 白**（立刻淘汰 C、D、E）！
3. **锦囊 3（列式总结）**：再看唯一的橙角旁边：右拼片底角橙格两边紧挨着 1 橙 1 绿，只有 `(A)` 左上橙角右边是橙、下边是绿且中间 4 格全对，选 `(A)`！

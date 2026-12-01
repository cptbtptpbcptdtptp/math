---
question_id: Q-2020-KANG-G1-CA-05
paper_id: PAPER-2020-KANG-G1-CA
question_no: 5
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第5题(3分)
source_label: 2020加拿大袋鼠数学G1-G2·第5题
domain: 03-geometry-spatial
skill_id: G1-03-01
archetype: 3x3花色拼图四角拼接补全
knowledge_points: [拼图交点图案完整性补全, 逐角比对排除法]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [只看对角线两个角忽略其余两角, 混淆红心尖角与菱形直边角]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-KANG-G1-CA-05-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分题, 网格补全, 拼图观察]
---

## 题干
下面哪一块小方砖放进右图中间的 `?` 格子里，正好能把整幅图案拼完整？

（英文原题：*What piece completes the picture?*）

![3x3扑克花色拼图补全](./assets/Q-2020-KANG-G1-CA-05-fig1.svg)

- (A) 方砖 A
- (B) 方砖 B
- (C) 方砖 C
- (D) 方砖 D
- (E) 方砖 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)（方砖 C）`
- **严谨验算**：观察 `?` 空格的**四个顶点**各自缺少完整花色的哪 1/4 块：
  1. **左上角**：相邻三格拼出红心 ♥ 的左半和上右弧，缺红心右下 1/4（圆弧渐收向底尖）；
  2. **右上角**：相邻三格拼出菱形 ♦ 的三边，缺菱形左下 1/4（斜直边三角形）；
  3. **左下角**：相邻三格拼出梅花 ♣ 的左上与底柄，缺梅花右上 1/4（圆瓣弧）；
  4. **右下角**：相邻三格拼出黑桃 ♠ 的右半与下左，缺黑桃左上 1/4（向顶尖收敛弧线）。
  逐项核对四个角：`(A)` 左上右上互换；`(B)` 左下右下互换；`(D)` 左上左下互换；`(E)` 三角均不符；仅 `(C)` 四角全部严丝合缝，故选 `(C)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q5): C。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：不需要一次盯满整块砖！聚焦 `?` 格子的**四个角落**，一个角一个角地配对。
2. **锦囊 2（画图破案）**：先抓最尖锐直线的**右上角**——那里是一个菱形 ♦，所以右上角一定是一条直直的斜边（立刻淘汰 A、E）；再看**左下角**——那里是一朵圆圆的梅花 ♣，所以左下角必须有圆圆的花瓣（淘汰 B、D）！
3. **锦囊 3（列式总结）**：四个角依次对接“红心右下、菱形左下、梅花右上、黑桃左上”，唯一全中就是 (C)！

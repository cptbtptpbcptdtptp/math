---
question_id: Q-2021-KANG-G1-CA-02
paper_id: PAPER-2021-KANG-G1-CA
question_no: 2
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第2题(3分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第2题
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 方格路径逐段数边比较最长路线
knowledge_points: [沿格线逐段累加小格边长, 分横竖两向检验防数漏]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [凭感觉看占格面积大而漏数具体边数, 拐弯多处容易重复数或漏数1格]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2021-KANG-G1-CA-02-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分题, 方格路径比长, 数边长]
---

## 题干
下面五条画在方格纸上的路线中，哪一条**最长**？

（英文原题：*Which of these paths is the longest?*）

![五条方格路径比长短](./assets/Q-2021-KANG-G1-CA-02-fig1.svg)

- (A) 路线 A
- (B) 路线 B
- (C) 路线 C
- (D) 路线 D
- (E) 路线 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（路线 A（15 格））
- **严谨验算**：设每个小正方形的边长为 `1`，逐条按“横段 + 竖段”精确数出每条路线包含的格边数：
  - `(A)`：横 `2+1+2+2 = 7`，竖 `2+2+2+2 = 8`，总长 **$7 + 8 = 15$**；
  - `(B)`：横 `3+2+2+3 = 10`，竖 `1+1+1 = 3`，总长 **$10 + 3 = 13$**；
  - `(C)`：横 `1+2+3+2 = 8`，竖 `1+1+2+1 = 5`，总长 **$8 + 5 = 13$**；
  - `(D)`：横 `2+1+1+2+1 = 7`，竖 `1+1+1+2 = 5`，总长 **$7 + 5 = 12$**；
  - `(E)`：横 `1+1+2+1+1 = 6`，竖 `1+2+1+2+1 = 7`，总长 **$6 + 7 = 13$**。
  比较得 `15 > 13 > 12`，故路线 `(A)` 最长！
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q2 = A。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出“**最长**”！别凭眼睛猜，要把每条黑线拆成 1 小格、1 小格来数。
2. **锦囊 2（画图破案）**：先只数横着的小段画横线记数，再只数竖着的小段画竖线记数，就不会拐弯拐晕啦！
3. **锦囊 3（列式总结）**：(A) 是 `7 + 8 = 15` 段，(B)(C)(E) 都是 13 段，(D) 是 12 段，所以 `(A)` 最长！

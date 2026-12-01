---
question_id: Q-2020-KANG-G1-CA-13
paper_id: PAPER-2020-KANG-G1-CA
question_no: 13
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第13题(5分)
source_label: 2020加拿大袋鼠数学G1-G2·第13题
domain: 02-word-problems
skill_id: G1-02-02
archetype: 反向列车对齐车厢编号和守恒与间隔推算
knowledge_points: [相向编号递增递减对应的和守恒不变量, 车厢间隔步数双向推算]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1240
reading_load: 中
cognitive_traps: [误以为12号也正对着12号选B, 只算出间距19-12=7就直接选A(7)]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2020-KANG-G1-CA-13-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 间隔推算, 和守恒不变量, 双列车对齐]
---

## 题干
两列一模一样的火车，每列都有 **31 节**车厢（从车头后面依次编为 1 号到 31 号），正朝着**相反方向**迎面驶过。当其中一列火车的 **19 号**车厢正好对着另一列火车的 **19 号**车厢时，请问 **12 号**车厢正对着另一列火车的**几号**车厢？

（英文原题：*Two identical trains, each with 31 cars, are traveling in opposite directions. When car No. 19 of one train is opposite car No. 19 of the other train, what car is opposite car No. 12?*）

![两列反向行驶的火车](./assets/Q-2020-KANG-G1-CA-13-fig1.svg)

- (A) 7
- (B) 12
- (C) 21
- (D) 26
- (E) 31

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)（26 号）`
- **严谨验算**：**方法一（步数间隔法）**：
  - 上方列车从左到右编号递增（`1, 2, ..., 31`），下方列车从左到右编号递减（`31, ..., 2, 1`）；
  - 当 `19 号` 对齐 `19 号` 时，在上方列车中 `12 号` 在 `19 号` 左边 `19 - 12 = 7` 节处；
  - 在下方列车中，`19 号` 左边第 7 节编号往大数 7 节：`19 + 7 = 26` 号（且 `26 ≤ 31`，合法）。
  **方法二（对齐编号和守恒法）**：每左移 1 节，上车 `-1`、下车 `+1`，故上下正对的两节车厢编号之和永远等于 `19 + 19 = 38`，从而 `12 号` 正对着 `38 - 12 = 26` 号！故选 `(D)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q13): D (26)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：注意两列火车是**头朝相反方向**开！上面那列编号从左往右越变越大（`1,2,3...`），下面那列编号从左往右越变越小（`...5,4,3,2,1`）。
2. **锦囊 2（画图破案）**：画出一小段 `19` 对齐 `19` 的图！往左退 1 格：上面是 `18`，下面是 `20`；再往左退 1 格：上面是 `17`，下面是 `21`……发现规律了吗？上下两个数加起来永远是 **`19 + 19 = 38`**（上面减几、下面加几）！
3. **锦囊 3（列式总结）**：`19 - 12 = 7`（相差 7 节），`19 + 7 = 26`（或 `38 - 12 = 26`），稳选 (D)！

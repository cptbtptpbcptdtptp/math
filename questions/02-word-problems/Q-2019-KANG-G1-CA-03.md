---
question_id: Q-2019-KANG-G1-CA-03
paper_id: PAPER-2019-KANG-G1-CA
question_no: 3
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第3题(3分)
source_label: 2019加拿大袋鼠数学G1-2·第3题
domain: 02-word-problems
skill_id: G1-02-02
archetype: 排队问题-已知前后名次求两人之间人数
knowledge_points: [前数与后数位置统一转换, “之间”不含两端扣减计算]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 980
reading_load: 中
cognitive_traps: [直接算11-7=4忘记“之间”不含两端多算了1人, 把从后往前第2个当成倒数再减2算错位置]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2019-KANG-G1-CA-03-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分题, 排队问题, 之间不含两端]
---

## 题干
有 **12 名**小朋友排成一队。露西（Lucy）是从前往后数**第 7 个**，金（Kim）是从后往前数**第 2 个**。请问露西和金**之间**有多少名小朋友？

（英文原题：*There are 12 children in a line. Lucy is the 7th from the front and Kim is the 2nd from the back. How many children are there between Lucy and Kim?*）

![12名小朋友排成一队](./assets/Q-2019-KANG-G1-CA-03-fig1.svg)

- (A) 2
- (B) 3
- (C) 4
- (D) 5
- (E) 6

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（3）
- **严谨验算**：给 12 名小朋友从队头到队尾依次编号为 `1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12`：
  - **露西**是从前往后第 `7` 个 $\Rightarrow$ 站在 **7 号**位置；
  - **金**是从后往前第 `2` 个 $\Rightarrow$ 12 号是倒数第 1 个，所以金站在 **11 号**位置（$12 - 2 + 1 = 11$）；
  - 两人**之间**（不含露西和金本人）站着 `8 号、9 号、10 号`，一共 **3 名**小朋友！
  - 巧算验证：总人数减去包含露西在内的前 `7` 人，再减去包含金在内的后 `2` 人：$12 - 7 - 2 = 3$（人）。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q3): **B**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出关键词：**总共 12 人**、露西**前数第 7**、金**后数第 2**，问两人**之间**（注意：不算露西，也不算金自己！）。
2. **锦囊 2（画图破案）**：直接在图上 12 个小朋友头顶标号 `1~12`：圈出 `7` 号露西，再从队尾往回数 `12`（倒数第 1）、`11`（倒数第 2）圈出金，数一数中间空出来的 `8, 9, 10` 有几个！
3. **锦囊 3（列式总结）**：列式更痛快：砍掉前面 7 个（含露西），再砍掉后面 2 个（含金），中间剩下 $12 - 7 - 2 = 3$ 人，选 (B)！

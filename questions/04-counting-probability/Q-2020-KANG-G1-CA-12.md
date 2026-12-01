---
question_id: Q-2020-KANG-G1-CA-12
paper_id: PAPER-2020-KANG-G1-CA
question_no: 12
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第12题(4分)
source_label: 2020加拿大袋鼠数学G1-G2·第12题
domain: 04-counting-probability
skill_id: G1-04-01
archetype: 重叠封闭曲线追踪防重漏计数
knowledge_points: [封闭橡皮筋单圈追踪法, 交叉处顺滑直行不转弯与标记去重]
grade_band: [G1上, G1下]
difficulty_star: 3★
difficulty_score: 1100
reading_load: 低
cognitive_traps: [在交叉路口误拐弯把两根橡皮筋数成一根, 同一根绕大圈的橡皮筋从不同位置重复数两次]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2020-KANG-G1-CA-12-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分中档题, 重叠计数, 封闭环追踪]
---

## 题干
仔细看下图，图里一共叠着**多少根**完整的橡皮筋？

（英文原题：*How many elastic bands can be seen in the picture?*）

![重叠橡皮筋计数](./assets/Q-2020-KANG-G1-CA-12-fig1.svg)

- (A) 4
- (B) 5
- (C) 6
- (D) 7
- (E) 8

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)（6 根）`
- **严谨验算**：每根橡皮筋都是一条**首尾闭合的环**。采用“起点标号 + 交叉处顺滑直行不急转”法逐根追踪：
  1. 右侧最外围大环（第 1 根）；
  2. 中上方横扁环（第 2 根）；
  3. 正中央小圆环（第 3 根）；
  4. 左侧弯折环（第 4 根）；
  5. 左下斜长环（第 5 根）；
  6. 中下方横豆环（第 6 根）。
  全部线条均被恰好追踪一次并各自闭合，共 **6 根**橡皮筋，故选 `(C)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q12): C (6)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：每一根橡皮筋都是一个**封闭的圈**，没有断头，也不会在交叉处“黏在一起拐急弯”。
2. **锦囊 2（画图破案）**：拿铅笔在每根最外侧露出的一段标号 `1, 2, 3...`，每认准一根就用指尖**顺着平滑方向滑完一整圈**回到起点，再找下一根没标过号的线！
3. **锦囊 3（列式总结）**：一根一根顺着平滑曲线追完并做记号，不多不少正好 `6` 个独立封闭圈，选 (C)！

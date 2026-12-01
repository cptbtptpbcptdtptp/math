---
question_id: Q-2020-KANG-G1-CA-01
paper_id: PAPER-2020-KANG-G1-CA
question_no: 1
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第1题(3分)
source_label: 2020加拿大袋鼠数学G1-G2·第1题
domain: 02-word-problems
skill_id: G1-02-02
archetype: 阶梯相向跳步相遇模拟
knowledge_points: [阶梯标数定位, 相向固定步长逐步追踪相遇点]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [误把袋鼠起点当成第1级台阶而非地面第0级, 忘记两只小动物每次是同时起跳的]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2020-KANG-G1-CA-01-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分基础题, 台阶跳步, 相向相遇]
---

## 题干
小袋鼠和小白兔在楼梯上做游戏。小袋鼠站在最底下的地面上，小白兔站在最上面的第 10 级台阶上。每当小袋鼠向上跳 **3 级**台阶时，小白兔同时向下跳 **2 级**台阶。请问它们会在**第几级**台阶相遇？

（英文原题：*The kangaroo jumps up 3 steps each time the rabbit hops down 2 steps. On what step do they meet?*）

![袋鼠与兔子楼梯相向跳步](./assets/Q-2020-KANG-G1-CA-01-fig1.svg)

- (A) 3
- (B) 4
- (C) 5
- (D) 6
- (E) 7

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)（第 6 级）`
- **严谨验算**：- 初始位置：小袋鼠在地面（记作第 `0` 级），小白兔在第 `10` 级。
  - 第 1 次同时跳：小袋鼠到 `0 + 3 = 3` 级，小白兔到 `10 - 2 = 8` 级。
  - 第 2 次同时跳：小袋鼠到 `3 + 3 = 6` 级，小白兔到 `8 - 2 = 6` 级。
  - 两者同时落在第 **6** 级台阶，故选 `(D)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q1): D (6)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先看清图里两只小动物的起点：小袋鼠在台阶外面的**平地（0 级）**，小白兔站在**第 10 级**台阶上，而且是“同时跳”。
2. **锦囊 2（画图破案）**：用手指在台阶图上同步点跳——第 1 声“预备跳”：袋鼠 `0 → 3`，兔子 `10 → 8`；第 2 声“预备跳”：袋鼠 `3 → 6`，兔子 `8 → 6`，两根手指正好碰头！
3. **锦囊 3（列式总结）**：袋鼠落点是 `3, 6, 9`，兔子落点是 `8, 6, 4`，第 2 跳都在 `6` 相遇，稳选 (D)！

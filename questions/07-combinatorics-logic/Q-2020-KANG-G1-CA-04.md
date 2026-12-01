---
question_id: Q-2020-KANG-G1-CA-04
paper_id: PAPER-2020-KANG-G1-CA
question_no: 4
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第4题(3分)
source_label: 2020加拿大袋鼠数学G1-G2·第4题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 5元素周期图形数列推后两项
knowledge_points: [周期分组圈画法, 依据末尾位置续推周期后两项]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 890
reading_load: 低
cognitive_traps: [未注意每组里有连续两只小鸟, 看漏第11只已经拉出的老鼠误选D]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-KANG-G1-CA-04-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分基础题, 周期找规律, 动物排队]
---

## 题干
魔术师正在从礼帽里一只一只拉出小动物，每次拉出的顺序都相同（如下图所示）。这些动物**每 5 只为一组**不断重复出现。请问他接下来拉出的**两只**小动物是什么？

（英文原题：*A magician is pulling animals out of his top hat. He always pulls out the animals in the same order as shown in the picture. The pattern repeats every 5 animals. What two animals does he pull out next?*）

![魔术师动物周期排队](./assets/Q-2020-KANG-G1-CA-04-fig1.svg)

- (A) 青蛙、老鼠
- (B) 小鸟、小鸟
- (C) 小鸟、青蛙
- (D) 老鼠、蜗牛
- (E) 蜗牛、小鸟

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)（蜗牛、小鸟）`
- **严谨验算**：将图中 11 只动物按每 5 只一组画竖线切分：
  - 第 1 组（1~5）：`老鼠、蜗牛、小鸟、小鸟、青蛙`
  - 第 2 组（6~10）：`老鼠、蜗牛、小鸟、小鸟、青蛙`
  - 第 3 组已出现（11）：`老鼠`
  第 3 组已经出现了第 1 只“老鼠”，接下来第 12、13 只就是每组的第 2 只和第 3 只：**蜗牛、小鸟**，对应选项 `(E)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q4): E (snail, bird)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：题目已经送了大线索——“**每 5 只重复一次**”，问的是“**接下来两只**”。
2. **锦囊 2（画图破案）**：拿笔每数 5 只动物就画一条竖线分组！`[鼠 蜗 鸟 鸟 蛙] | [鼠 蜗 鸟 鸟 蛙] | [鼠 ? ?]`，一眼就能看到最后一只老鼠后面该排谁！
3. **锦囊 3（列式总结）**：老鼠后面紧跟的是 `蜗牛` 和 `小鸟`，稳选 (E)！

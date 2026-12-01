---
question_id: Q-2020-KANG-G1-CA-11
paper_id: PAPER-2020-KANG-G1-CA
question_no: 11
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第11题(4分)
source_label: 2020加拿大袋鼠数学G1-G2·第11题
domain: 06-puzzles-arrays
skill_id: G1-06-02
archetype: 填数方格总和守恒整体消元
knowledge_points: [固定数字集合总和守恒, 整体打包消元求唯一余格]
grade_band: [G1上, G1下]
difficulty_star: 3★
difficulty_score: 1120
reading_load: 低
cognitive_traps: [盲目尝试逐格凑数浪费时间或凑重数字, 忘记1~6每个数只能用一次且都要用上]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2020-KANG-G1-CA-11-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分中档题, 总和守恒, 整体思维]
---

## 题干
玛丽把数字 **`1, 2, 3, 4, 5, 6`** 分别填入右图的 6 个小方格中，每个方格里填 1 个不同的数字。已知所有**蓝色方格**里的数字之和等于 **10**，所有**黄色方格**里的数字之和也等于 **10**。请问画着 **`?`** 的白色方格里填的是数字几？

（英文原题：*Mary writes the numbers 1, 2, 3, 4, 5 and 6 inside six squares, one number per square. The numbers in the blue squares add up to 10, the numbers in the yellow squares also add up to 10. What number is in the square with the question mark?*）

![2x3彩格填数总和守恒](./assets/Q-2020-KANG-G1-CA-11-fig1.svg)

- (A) 1
- (B) 2
- (C) 3
- (D) 4
- (E) 5

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)（1）`
- **严谨验算**：1. 六个数字 `1, 2, 3, 4, 5, 6` 每个恰好填入一格，全部 6 格的总和固定为：`1 + 2 + 3 + 4 + 5 + 6 = (1+6) + (2+5) + (3+4) = 21`；
  2. 6 个方格不重不漏分成三部分：`3 个蓝格` + `2 个黄格` + `1 个白格(?)`；
  3. 已知 `蓝格之和 = 10`，`黄格之和 = 10`，合计 `10 + 10 = 20`，因此 `? = 21 - 20 = 1`；
  4. （可行性构造：黄格填 `4, 6` 和为 10，蓝格填 `2, 3, 5` 和为 10，白格填 `1`，完全成立！）故选 `(A)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q11): A (1)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：根本不需要猜每个蓝格、黄格具体填什么！先算**这 6 个数字加起来总共是多少**！
2. **锦囊 2（画图破案）**：把 3 个蓝格打包成一个“10 分袋子”，把 2 个黄格打包成另一个“10 分袋子”，两个袋子一共装走了 `10 + 10 = 20`！
3. **锦囊 3（列式总结）**：总和 `1+2+3+4+5+6 = 21`，减去两个袋子的 `20`，只剩 `21 - 20 = 1` 落在 `?` 格里，选 (A)！

---
question_id: Q-2019-KANG-G1-CA-04
paper_id: PAPER-2019-KANG-G1-CA
question_no: 4
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第4题(3分)
source_label: 2019加拿大袋鼠数学G1-2·第4题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 旋转数字辨识与成对消元计数
knowledge_points: [辨认旋转倒置的阿拉伯数字, 按数字大小有序成对消元防重漏]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [没认出倒着放的2、3、7或横着放的1、5导致少配对, 把配出的5对误数成袜子总只数或漏掉旋转配对]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2019-KANG-G1-CA-04-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分题, 成对消元, 旋转数字]
---

## 题干
小乔把**数字相同**的袜子配成一双。请问他最多能配出多少双袜子？

（英文原题：*Jorge pairs his socks so that the numbers match. How many pairs can he make?*）

![12只写有数字的袜子](./assets/Q-2019-KANG-G1-CA-04-fig1.svg)

- (A) 3
- (B) 4
- (C) 5
- (D) 6
- (E) 8

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（5）
- **严谨验算**：图中共有 `12` 只袜子，先把每只旋转或倒放的袜子摆正读出数字，再从小到大依次配对消去：
  - 数字 `1`：左下角倒放的 `1` + 中上方横放的 `1` $\rightarrow$ **第 1 双**；
  - 数字 `2`：左上方倒放的 `2` + 右下方正放的 `2` $\rightarrow$ **第 2 双**；
  - 数字 `3`：左下方正放的 `3` + 右上方倒放的 `3` $\rightarrow$ **第 3 双**；
  - 数字 `5`：左上方正放的 `5` + 右下角横放的 `5` $\rightarrow$ **第 4 双**；
  - 数字 `7`：中下方倒放的 `7` + 右上方横放的 `7` $\rightarrow$ **第 5 双**；
  - 剩下的单只袜子：中间的 `8`（1 只）和右下方的 `6`（1 只），无法配对（验算总数：$5 \times 2 + 2 = 12$ 只）。
  因此一共能配出 **5 双**袜子，选 `(C)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q4): **C**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：小心袜子是东倒西歪乱扔的！歪着头把每只袜子上的数字“扶正”读出来，特别是倒着的 `2`、`3`、`7` 别认错哦！
2. **锦囊 2（画图破案）**：按 `1 → 2 → 3 → 4 → 5 → 6 → 7 → 8` 的顺序玩“连连看”，每找到相同的一双就画线划掉并记 `1` 双！
3. **锦囊 3（列式总结）**：配出 `(1,1)、(2,2)、(3,3)、(5,5)、(7,7)` 共 5 双，剩下 `6` 和 `8` 落单，检查 $5 \times 2 + 2 = 12$ 只一只不漏，选 (C)！

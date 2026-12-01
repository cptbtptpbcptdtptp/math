---
question_id: Q-2021-KANG-G1-CA-15
paper_id: PAPER-2021-KANG-G1-CA
question_no: 15
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第15题(5分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第15题
domain: 05-number-theory
skill_id: G1-05-02
archetype: 总数平分定位目标和与互异整数唯一分拆
knowledge_points: [先算全部数字总和再平分得每盒目标和, 在给定互异数集中有序分拆验证唯一配对]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1230
reading_load: 中
cognitive_traps: [没先求总和平分盲目试凑漏解或错配, 忘了每张卡片只能用一次]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2021-KANG-G1-CA-15-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴区, 数的分拆, 总和平分法]
---

## 题干
把下面这 5 张数字卡片（`2、3、4、5、6`）放进两个盒子里，要求**两个盒子里数字的和相等**。请问和数字 **`4`** 放在同一个盒子里的，**一定**是哪个数（或哪些数）？

（英文原题：*The cards shown (2, 3, 4, 5, 6) are placed into two boxes. The sums of the numbers in each box are the same. Which number must be in the box that contains the number 4?*）

![五张数字卡片23456](./assets/Q-2021-KANG-G1-CA-15-fig1.svg)

- (A) 只有 3
- (B) 只有 5
- (C) 只有 6
- (D) 2 和 3
- (E) 2 和 5

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（只有 6）
- **严谨验算**：1. **先求 5 张卡片总和**：$2 + 3 + 4 + 5 + 6 = 20$；
2. **平分得每盒目标和**：两盒和相等，因此每盒之和必为 $20 \div 2 = \mathbf{10}$；
3. **给 `4` 找凑成 `10` 的伙伴**（需从 `{2, 3, 5, 6}` 中挑出和为 $10 - 4 = 6$ 的卡片）：
   - 挑 1 张：只有 **`6`**（盒 1 为 `{4, 6}` 和 10，盒 2 为 `{2, 3, 5}` 和 10 ✓）；
   - 挑 2 张：最小两张 $2 + 3 = 5 < 6$，次小 $2 + 5 = 7 > 6$，无解；
   - 挑 3 张：最小三张 $2 + 3 + 5 = 10 > 6$，无解。
  故含 `4` 的盒子唯一是 `{4, 6}`，一定是**只有 6**，选 `(C)`！
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q15 = C。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：5 张卡片 `2, 3, 4, 5, 6` 分进两个盒子，关键是“**两盒数字和一样大**”。
2. **锦囊 2（画图破案）**：先算总和：`2+3+4+5+6 = 20`！把 `20` 平均分给两个盒子，每个盒子必须刚好凑成 **`10`**！
3. **锦囊 3（列式总结）**：`4` 离 `10` 还差 `6`！剩下的 `2、3、5、6` 里任意两张都凑不出 6，只能请 **`6`** 一张卡来作伴，选 `(C)`！

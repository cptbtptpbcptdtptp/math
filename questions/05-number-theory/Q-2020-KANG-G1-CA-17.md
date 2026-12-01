---
question_id: Q-2020-KANG-G1-CA-17
paper_id: PAPER-2020-KANG-G1-CA
question_no: 17
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第17题(5分)
source_label: 2020加拿大袋鼠数学G1-G2·第17题
domain: 05-number-theory
skill_id: G1-05-02
archetype: 连续整数拼接按数位奇偶删数找中位数
knowledge_points: [两位数拆分为独立数字位处理, 删去所有奇数位后对称定位正中间数字]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1230
reading_load: 中
cognitive_traps: [误把10当成完整两位数一起保留或一起删掉, 误以为12/14/16/18是双数就保留里面的十位数字1]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 数位拆分, 奇偶删数, 中位数对称]
---

## 题干
黛安娜把从 `1` 到 `18` 的数按顺序紧紧排成一排，中间不留空格，拼成了一个很长的数：`1234...1718`。然后她把里面所有的数字 **`1、3、5、7、9`** 全部划掉。请问剩下的这个新数，**正中间**是哪个数字？

（英文原题：*Diane makes a number by writing the numbers from 1 to 18 in a row, with no spaces in between each numbers (1234...1718). She then removes all the digits 1, 3, 5, 7 and 9. What digit is in the middle of this new number?*）

- (A) 0
- (B) 2
- (C) 4
- (D) 6
- (E) 8

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)（0）`
- **严谨验算**：1. 将 `1` 到 `18` 拼成数字串：`123456789101112131415161718`；
  2. 逐个**数字位（digit）**划掉所有奇数数字 `1, 3, 5, 7, 9`（两位数中的十位 `1` 也要全部划掉），只保留偶数数字 `0, 2, 4, 6, 8`：
     - `1~9` 留下：`2, 4, 6, 8`；
     - `10` 划掉 `1` 留下：`0`；
     - `11~18` 划掉十位的 `1` 和奇数个位，留下：`2, 4, 6, 8`；
  3. 合并得新数字串 **`246802468`**（共 9 位），左 4 位是 `2468`，右 4 位是 `2468`，正中间第 5 位恰好是 **`0`**！故选 `(A)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q17): A (0)。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：超级大陷阱——划掉的是**单个数字（digit）** `1, 3, 5, 7, 9`！像 `10`、`12`、`14` 里面的十位 **`1`** 也必须毫不留情划掉，只留剩下的 `0`、`2`、`4`！
2. **锦囊 2（画图破案）**：老老实实把 `1` 到 `18` 写出来，凡是看到单数字符 `1,3,5,7,9` 就画斜杠划掉，把没被划掉的抄下来：`2 4 6 8 0 2 4 6 8`。
3. **锦囊 3（列式总结）**：左半边 `2468`（4 个），右半边 `2468`（4 个），夹在正中央对称轴上的正是 **`0`**，稳选 (A)！

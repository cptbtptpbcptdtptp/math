---
question_id: Q-2019-KANG-G1-CA-18
paper_id: PAPER-2019-KANG-G1-CA
question_no: 18
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第18题(5分)
source_label: 2019加拿大袋鼠数学G1-2·第18题
domain: 07-combinatorics-logic
skill_id: G1-07-04
archetype: 规则转换操作极值构造与存量约束检验
knowledge_points: [计算每种转换对总数量的净增量(+1 vs +2), 检查操作前提存量约束构造合法最优方案]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1340
reading_load: 高
cognitive_traps: [忘记初始只有1枚白币以为能连续做3次白→2红算出4+3=7(错选A), 没有看清每次转换都会让总币数增加而乱选5或6]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2019-KANG-G1-CA-18-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 极值构造, 存量约束]
---

## 题干
阿玛莉亚有一台神奇的转换机器：放入 **1 枚红币**会变成 **3 枚白币**；放入 **1 枚白币**会变成 **2 枚红币**。
现在她手里有 **3 枚红币和 1 枚白币**（共 4 枚）。她一共使用这台机器 **3 次**（每次放入 1 枚代币转换）。请问最后她手里**最少**可能剩下多少枚代币？

（英文原题：*Amalia's machine converts one red token into three white tokens and one white token into two red tokens. Amalia has three red tokens and one white token. She uses the machine three times to convert three of her tokens. What is the smallest number of tokens she can end up with?*）

![红白代币转换机器与初始代币](./assets/Q-2019-KANG-G1-CA-18-fig1.svg)

- (A) 7
- (B) 6
- (C) 8
- (D) 5
- (E) 9

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（8）
- **严谨验算**：先算清两种操作每次会让手里的**代币总数增加几枚**：
  - 操作 R（`1 红 → 3 白`）：失去 1 枚、得到 3 枚 $\Rightarrow$ 总数 **$+2$ 枚**；
  - 操作 W（`1 白 → 2 红`）：失去 1 枚、得到 2 枚 $\Rightarrow$ 总数 **$+1$ 枚**。
  初始共有 `4` 枚代币（`3 红 1 白`），要让操作 3 次后的总数**最少**，应尽量多做 `$+1$` 的操作 W，尽量少做 `$+2$` 的操作 R：
  1. **能不能做 3 次 W（0 次 R）？** ❌ 不行！开始时只有 **1 枚白币**，做完 1 次 W 后变成 `5 红 0 白`，手里没有白币了，必须先做至少 1 次 R 才能造出新白币！
  2. **能不能做 2 次 W + 1 次 R？** ✅ 可以！例如：
     - 开始：`3 红 1 白`（共 4 枚）
     - 第 1 次（W：`1白→2红`）：`5 红 0 白`（共 5 枚）
     - 第 2 次（R：`1红→3白`）：`4 红 3 白`（共 7 枚）
     - 第 3 次（W：`1白→2红`）：`6 红 2 白`（共 **8 枚**）！
  因此 3 次操作后最少能得到 $4 + 1 + 2 + 1 = 8$ 枚代币，选 `(C)`！（注意选项并非按大小排序，千万别看错字母！）
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q18): **C**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先算每次放进机器“多出几枚币”：放红币 `1 变 3`，总数 **多 2 枚**；放白币 `1 变 2`，总数只 **多 1 枚**！想要最后越少越好，当然越想放**白币**！
2. **锦囊 2（画图破案）**：试试看能不能连放 3 次白币？哎呀！一开始手里只有 **1 枚白币**，放完就没白币了！所以逼不得已，**至少得放 1 次红币**来变出新的白币！
3. **锦囊 3（列式总结）**：最优账本：放 1 次红币（`+2`）、放 2 次白币（`+1, +1`），从原来的 `4` 枚变成 $4 + 2 + 1 + 1 = 8$ 枚！再瞪大眼看清选项字母：8 是 **(C)** 不是 (A)！

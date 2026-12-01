---
question_id: Q-2020-BEBRAS-AU-R2-14
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 14
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Beaver Coins
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Beaver Coins
domain: 05-number-theory
skill_id: G1-05-02
archetype: 二进制幂次硬币最少枚数凑数(海狸币)
knowledge_points: [二进制位权(1,2,4,8,16)唯一分拆, 倍增合并消重求最少硬币数]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 低
cognitive_traps: [凑成 13 时用了重复的小硬币（如 4+4+4+1 用了 4 枚），忘了两枚 4 币可以合成一枚 8 币省下枚数]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2020-BEBRAS-AU-R2-14.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 二进制分拆, 最少硬币]
---

## 题干
海狸国的硬币只有 **`1、2、4、8、16`** 这五种面值（每种面值的硬币都足够多）。小海狸们买东西付钱时，总是习惯用**枚数最少**的硬币刚好凑出精确金额（不找零）。

现在一部新手机售价 **13 海狸币**。请问小海狸应该拿出**哪几枚海狸币**来付钱（一共几枚）？

（英文原题：*Beavers always like to pay for items using the fewest number of beavercoins (1, 2, 4, 8, 16) to make the exact amount. A new phone costs 13 beavercoins. Which beavercoins would a beaver use to pay?*）

![海狸币钱袋与13币手机](./assets/Q-2020-BEBRAS-AU-R2-14.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`8、4、1`（1 枚 8 币 + 1 枚 4 币 + 1 枚 1 币，共 3 枚）
- **严谨验算**：因为面值 `1, 2, 4, 8, 16` 是依次翻倍的 2 的幂次，**只要出现 2 枚相同面值的硬币，就一定可以合成 1 枚更大面值的硬币从而减少枚数**，所以最优方案里**每种面值最多只用 1 枚**（即唯一的二进制表示）：
  1. 先挑不超过 13 的最大面值：`16 > 13` 不能用，选 **`8`**，还差 $13 - 8 = 5$；
  2. 再挑不超过 5 的最大面值：选 **`4`**，还差 $5 - 4 = 1$；
  3. 最后选 **`1`**，刚好凑齐 $8 + 4 + 1 = 13$，共 **3 枚**！
  经 Python 动态规划检验，所有凑法中 3 枚是严格最少，且 **`(8, 4, 1)`** 为唯一最优解。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Hard (Beaver Coins, Switzerland): One 8, one 4, and one 1 beavercoin (8 + 4 + 1 = 13).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：要想拿出的硬币**枚数最少**，就要尽量先挑**面值大、但又不超过 13** 的硬币！
2. **锦囊 2（画图破案）**：`16` 太大了超过 13 不能用，那紧接着最大的就是 **`8`**！先拿 1 枚 8 币，算算还差 $13 - 8 = 5$ 币。
3. **锦囊 3（列式总结）**：剩下的 5 币怎么用最少硬币凑？挑不超过 5 的最大硬币 **`4`**，再配 1 枚 **`1`**，正好 `8 + 4 + 1 = 13`，只需 **3 枚**，而且每种都没重复！

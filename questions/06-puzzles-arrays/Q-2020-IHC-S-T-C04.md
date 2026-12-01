---
question_id: Q-2020-IHC-S-T-C04
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: C04
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·C组第4题
source_label: 2020希望数学(HMTC)一年级团体战·C组第4题
domain: 06-puzzles-arrays
skill_id: G1-06-01
archetype: 同图形两位减法退位竖式谜(转化加法凑72)
knowledge_points: [同图形代表相同数字, 把退位减法竖式转化为加法竖式求解]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1040
reading_load: 低
cognitive_traps: [只看个位以为♥+♥=2得出♥=1却忘了检验十位7-1≠0, 不会处理十位退位导致无从下手]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2020-IHC-S-T-C04.svg]
verified_status: official_and_verified
answer_source: 官方第11页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战C组, 竖式数字谜, 加减互逆]
---

## 题干
下面的减法竖式中，相同的红心代表相同的数字，那么 `♥ = `________。

![减法竖式72减去红心红心等于红心](./assets/Q-2020-IHC-S-T-C04.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`6`
- **严谨验算**：
1. **减法转加法（化难为易）**：原竖式 `72 - ♥♥ = ♥` 等价于加法 **`♥♥ + ♥ = 72`**。
2. **盯住个位找候选**：两个相同的 `♥` 相加，末位数字是 `2`，只有两种可能：
   - 若 `♥ = 1`：$11 + 1 = 12 \ne 72$（排除）；
   - 若 `♥ = 6`：$66 + 6 = 72$（完美成立！）。
3. **退位竖式反验**：十位被借走 1 后剩下 $7 - 1 = 6$，正好减去 `♥ = 6` 消成 `0`；个位 $12 - 6 = 6$。所以 `♥ = 6`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 11 页答案表：C 组第 4 题 = `6`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：遇到退位减法竖式不好想，立刻把它倒过来写成加法：`♥♥ + ♥ = 72`！
2. **锦囊 2（画图破案）**：看个位：哪两个一样的数加起来，个位是 2？（`1+1=2` 或者 `6+6=12`！）
3. **锦囊 3（列式总结）**：把 `1` 和 `6` 分别代入试试：`11+1=12` 太小，`66+6=72` 刚刚好，所以 `♥ = 6`！

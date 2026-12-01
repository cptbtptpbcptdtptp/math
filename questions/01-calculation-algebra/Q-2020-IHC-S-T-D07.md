---
question_id: Q-2020-IHC-S-T-D07
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: D07
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·D组第7题
source_label: 2020希望数学(HMTC)一年级团体战·D组第7题
domain: 01-calculation-algebra
skill_id: G1-01-03
archetype: 五种巧克力加减图文算式比大小推最贵项
knowledge_points: [把减法算式转化为加法和结构判断整体大于部分, 结合多条图文算式建立完整价格传递大小链]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1060
reading_load: 低
cognitive_traps: [看到减号晕头没转化为加法, 把深色黑巧克力A和坚果巧克力E看混]
has_figure: true
figure_paths: [questions/01-calculation-algebra/assets/Q-2020-IHC-S-T-D07.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战D组, 图文等量代换, 大小传递推理]
---

## 题干
下图表示五种巧克力之间的价格关系，哪个巧克力最贵？（ ）

![五种不同款式巧克力组成的三个加减价格等式与A到E选项图](./assets/Q-2020-IHC-S-T-D07.svg)

- (A) 黑巧克力 A
- (B) 抹茶巧克力 B
- (C) 草莓巧克力 C
- (D) 奶油卷巧克力 D
- (E) 坚果巧克力 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)`（坚果巧克力）
- **严谨验算**：
1. **用字母 `A, B, C, D, E` 分别表示选项中五种巧克力的价格（均为正数），写出三个等式**：
   - 第 1 式：$A + D = C \implies C > A$ 且 $C > D$；
   - 第 2 式：$E - C = B \implies E = C + B \implies E > C$ 且 $E > B$；
   - 第 3 式：$B - A = D \implies B = A + D$（与第 1 式对比还可知 $B = C$）。
2. **串起大小关系链**：
   - 由第 2 式 $E = B + C$ 知，$E$ 既比 $B$ 贵，也比 $C$ 贵；
   - 再由第 1 式 $C = A + D$ 知，$C$ 又比 $A$ 和 $D$ 都贵；
   - 因此 $E > C = B > A, D$，最贵的一定是 **`(E)` 坚果巧克力**！
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 D 组第 7 题官方答案：`E`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：遇到减法先变成加法更好比！比如第 2 行“坚果 − 草莓 = 抹茶”，就说明**坚果 = 草莓 + 抹茶**！
2. **锦囊 2（画图破案）**：想一想：一颗坚果巧克力顶得上草莓和抹茶两颗加起来，所以坚果肯定比草莓和抹茶都贵！那草莓和黑巧克力、奶油卷比谁贵呢？
3. **锦囊 3（列式总结）**：看第 1 行“黑巧克力 + 奶油卷 = 草莓”，说明草莓又比黑巧和奶油卷都贵！所以**坚果巧克力 `(E)`** 是全场最贵的！

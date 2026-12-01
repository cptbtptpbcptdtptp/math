---
question_id: Q-2020-IHC-S-T-B06
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: B06
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·B组第6题
source_label: 2020希望数学(HMTC)一年级团体战·B组第6题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 五人环形循环报数123周期定位第N次报数者
knowledge_points: [定位第k个报某数对应的总序号, 5人一圈带余循环定位]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1040
reading_load: 低
cognitive_traps: [数成顺逆时针反方向误选E, 把第四个3错算成第4个人误选D]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-B06.svg]
verified_status: official_and_verified
answer_source: 官方第8页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战B组, 周期报数, 环形循环]
---

## 题干
5 只青蛙围成一圈，从 A 开始按箭头方向（`A→B→C→D→E→A`）`1，2，3，1，2，3，……` 轮流报数。第四个“3”是哪一只青蛙报的呢？（ ）

![五只青蛙ABCDE围成一圈，红色箭头按A到B到C到D到E到A顺时针方向连接](./assets/Q-2020-IHC-S-T-B06.svg)

- (A) 青蛙 A
- (B) 青蛙 B
- (C) 青蛙 C
- (D) 青蛙 D
- (E) 青蛙 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（青蛙 B）
- **严谨验算**：
1. **方法一（算出总报数次序再 5 个一圈）**：
   - 每 3 次报数出现 1 个“3”，所以第 4 个“3”出现在第 $4 \times 3 = 12$ 次报数；
   - 5 只青蛙按 `A, B, C, D, E` 每 5 次循环一圈：$12 = 5 + 5 + 2$（余 2）；
   - 从 A 起数第 2 只就是 **青蛙 B**！
2. **方法二（顺箭头点名核对）**：
   - 第 1 组 `1, 2, 3`：A(1)、B(2)、**C(3)**；
   - 第 2 组 `1, 2, 3`：D(1)、E(2)、**A(3)**；
   - 第 3 组 `1, 2, 3`：B(1)、C(2)、**D(3)**；
   - 第 4 组 `1, 2, 3`：E(1)、A(2)、**B(3)**！
3. 两种方法一致，选 `(B)`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 8 页答案表：B 组第 6 题 = `B`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：看清箭头方向：`A → B → C → D → E → A`！我们要找的是第 4 个报出“3”的青蛙！
2. **锦囊 2（画图破案）**：每报 3 下出一个“3”，那第 4 个“3”是总共报的第几下？（$3+3+3+3=12$ 下！）
3. **锦囊 3（列式总结）**：5 只青蛙转一圈报 5 下，转两圈报 10 下，再多走 2 下：第 11 下是 A，第 12 下就是**青蛙 B**，选 (B)！

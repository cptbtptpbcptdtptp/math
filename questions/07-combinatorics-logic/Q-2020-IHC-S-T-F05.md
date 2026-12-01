---
question_id: Q-2020-IHC-S-T-F05
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: F05
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·F组第5题
source_label: 2020希望数学(HMTC)一年级团体战·F组第5题
domain: 07-combinatorics-logic
skill_id: G1-07-03
archetype: 五容器倒水实验容积不等式传递链全排序
knowledge_points: [从倒满后有剩余推出源容器更大、倒空仍未满推出目标容器更大, 将四组局部比较合并为E>A>B>C>D完整传递链]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 低
cognitive_traps: [把左下角D倒进C后D空了C只半满看反成D>C, 只凭容器外观高矮胖瘦目测瞎猜不读实验结果]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-F05.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战F组, 传递比较, 容器容积排序]
---

## 题干
观察下面四组倒水实验（每组箭头前上方容器装满水、下方容器为空），五个容器 `A、B、C、D、E` 中，哪个容器装的最多？（ ）

![四格倒水实验图：A倒满B有余、B倒满C有余、D倒空使C半满、E倒满A有余](./assets/Q-2020-IHC-S-T-F05.svg)

- (A) 容器 A
- (B) 容器 B
- (C) 容器 C
- (D) 容器 D
- (E) 容器 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)`（容器 E）
- **严谨验算**：
1. **逐格翻译四组倒水实验的不等式**：
   - **左上格**：满的 `A` 倒满 `B` 后，`A` 里还剩有水 $\implies$ **`A > B`**；
   - **右上格**：满的 `B` 倒满 `C` 后，`B` 里还剩有水 $\implies$ **`B > C`**；
   - **左下格**：满的 `D` 全部倒光进 `C` 后，`C` 还没装满 $\implies$ **`C > D`**；
   - **右下格**：满的 `E` 倒满 `A` 后，`E` 里还剩有水 $\implies$ **`E > A`**。
2. **用传递性串起完整大小链**：
   $$E > A > B > C > D$$
3. **结论**：容积最大、装得最多的是 **`(E)`**！
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 F 组第 5 题官方答案：`E`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：倒水比大小超好懂：**把满杯倒进空杯，如果空杯装满了自己还有剩，说明自己更大；如果自己倒光了对方还没满，说明对方更大**！
2. **锦囊 2（画图破案）**：把四幅图翻译成“打擂台”记录：左上 `A > B`，右上 `B > C`，左下 `C > D`，右下 `E > A`！
3. **锦囊 3（列式总结）**：把这四张成绩单串成一条龙：`E > A > B > C > D`！站在最前面的冠军就是 **`(E)`**！

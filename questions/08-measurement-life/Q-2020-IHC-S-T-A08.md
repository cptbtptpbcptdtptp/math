---
question_id: Q-2020-IHC-S-T-A08
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: A08
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·A组第8题
source_label: 2020希望数学(HMTC)一年级团体战·A组第8题
domain: 08-measurement-life
skill_id: G1-08-02
archetype: 六个钟面整点半点与非整分时刻认读及先后排序
knowledge_points: ["整点半点与5分刻度钟面认读", "区分3:30与3:40的先后顺序"]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 低
cognitive_traps: ["把E钟面的3:40错看成3:35或8:15", "没分清F(3:30)和E(3:40)谁先谁后而误选C"]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2020-IHC-S-T-A08.svg]
verified_status: official_and_verified
answer_source: 官方第4页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战A组, 钟面认读, 时间排序]
---

## 题干
一天下午，小明先后看到了 6 个不同的钟表，请按时间顺序把它们排起来。（ ）

![A到F六个不同颜色边框的指针钟表](./assets/Q-2020-IHC-S-T-A08.svg)

- (A) `A→D→C→E→F→B`
- (B) `B→D→A→C→E→F`
- (C) `A→D→B→C→E→F`
- (D) `B→C→A→D→E→F`
- (E) `A→D→B→C→F→E`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)`（`A→D→B→C→F→E`）
- **严谨验算**：
1. **逐个认读 6 个钟面的下午时刻**（短针是时针，长针是分针）：
   - **A**：时针指 1，分针指 12 $\Rightarrow$ **1:00**；
   - **B**：时针在 2 和 3 正中，分针指 6 $\Rightarrow$ **2:30**；
   - **C**：时针指 3，分针指 12 $\Rightarrow$ **3:00**；
   - **D**：时针指 2，分针指 12 $\Rightarrow$ **2:00**；
   - **E**：时针在 3 和 4 之间（偏近 4），分针指 8 $\Rightarrow$ **3:40**；
   - **F**：时针在 3 和 4 正中，分针指 6 $\Rightarrow$ **3:30**。
2. **按从早到晚排列**：
   `1:00 (A) → 2:00 (D) → 2:30 (B) → 3:00 (C) → 3:30 (F) → 3:40 (E)`
   即 **`A→D→B→C→F→E`**，选 `(E)`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 4 页答案表：A 组第 8 题 = `E`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：认钟表先找**短针（时针）**看是几点，再看**长针（分针）**指着几！
2. **锦囊 2（画图破案）**：写出六个时间：A 是 1:00，D 是 2:00，B 是 2:30，C 是 3:00，F 是 3:30，E 是 3:40！
3. **锦囊 3（列式总结）**：特别小心最后两个：3:30 (F) 比 3:40 (E) 更早，所以结尾是 `F→E`，选 (E)！

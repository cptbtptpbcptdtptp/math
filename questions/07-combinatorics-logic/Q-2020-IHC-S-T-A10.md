---
question_id: Q-2020-IHC-S-T-A10
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: A10
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·A组第10题
source_label: 2020希望数学(HMTC)一年级团体战·A组第10题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 正方形点阵1×1到5×5平方数列找规律
knowledge_points: [图形点阵行列数同步递增规律, 平方数或相邻差+3+5+7+9递增求和]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 950
reading_load: 低
cognitive_traps: [按等差数错以为每次加4或加5误选B(20), 数成5×4=20漏数最后一行]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-A10.svg]
verified_status: official_and_verified
answer_source: 官方第4页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战A组, 平方数点阵, 找规律]
---

## 题干
观察下图方框中蓝点阵的排列规律，“？”处有（ ）个蓝点。

![五个方框依次画有1乘1、2乘2、3乘3、4乘4的蓝点阵与问号](./assets/Q-2020-IHC-S-T-A10.svg)

- (A) 15
- (B) 20
- (C) 25
- (D) 30
- (E) 35

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（`25`）
- **严谨验算**：
1. **从形状（行列方阵）找规律**：
   - 第 1 格：1 行 1 列，共 $1 \times 1 = 1$ 个；
   - 第 2 格：2 行 2 列，共 $2 \times 2 = 4$ 个；
   - 第 3 格：3 行 3 列，共 $3 \times 3 = 9$ 个；
   - 第 4 格：4 行 4 列，共 $4 \times 4 = 16$ 个；
   - 第 5 格（`?`）：5 行 5 列，共 $5 \times 5 = 5+5+5+5+5 = 25$ 个。
2. **用相邻差双检验**：点数依次为 `1, 4, 9, 16, ?`，每次增加 `+3, +5, +7, +9`，所以 $16 + 9 = 25$，选 `(C)`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 4 页答案表：A 组第 10 题 = `C`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：数一数每个格子里有几排、每排有几个点：1排1个、2排2个、3排3个、4排4个……
2. **锦囊 2（画图破案）**：那第 5 个格子的点阵应该有几排、每排几个点呢？
3. **锦囊 3（列式总结）**：5 排、每排 5 个点，$5 + 5 + 5 + 5 + 5 = 25$ 个，选 (C)！

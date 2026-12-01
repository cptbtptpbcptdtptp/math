---
question_id: Q-2023-BEBRAS-AU-R2-05
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 5
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Strange Payment(Medium)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Strange Payment
domain: 08-measurement-life
skill_id: G1-08-03
archetype: 平衡三进制硬币付钱与找零计算
knowledge_points: [理解双向付钱与找零等价于加减组合, 严格遵守每种面值仅有1枚的数量约束]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1160
reading_load: 中
cognitive_traps: [忽略“每种面值只有 1 枚”而误选给两枚 9 元币的 (A), 算错 27 - 3 - 1 误以为等于 21]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 付钱找零, 平衡三进制]
---

## 题干
黛莉拉想买一根绳子加固大坝，店员告诉她一共要付 **21 河狸币**。

河狸国只有面值为 **1、3、9、27** 这四种河狸币。今天**黛莉拉和店员各自都只有每种面值的硬币各 1 枚**（即黛莉拉手里有 `1, 3, 9, 27` 各 1 枚，店员手里也有 `1, 3, 9, 27` 各 1 枚）。

请问，黛莉拉怎样才能**刚好付清 21 河狸币**？

（英文原题：*Strange Payment — Denominations are 1, 3, 9, 27. Both Delilah and the clerk have only one coin of each denomination. How can Delilah pay 21 beavercoins?*）

![面值为1、3、9、27的河狸币图](./assets/Q-2023-BEBRAS-AU-R2-05.svg)

- (A) 给店员两枚 9 元币和一枚 3 元币
- (B) 给店员一枚 27 元币和一枚 3 元币，店员找回一枚 9 元币
- (C) 给店员一枚 27 元币，店员找回一枚 3 元币和一枚 1 元币
- (D) 无法刚好付清 21 河狸币

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（给店员一枚 27 元币和一枚 3 元币，店员找回一枚 9 元币）
- **严谨验算**：对每种面值，黛莉拉可以付出（`+`）、收到找零（`-`）或不用（`0`），且每种最多 1 枚：
  - `(A)` 需要 **2 枚** 9 元币，违反“每人每种只有 1 枚”的条件 ✗；
  - `(B)` 实付金额：$27 + 3 - 9 = 30 - 9 = \mathbf{21}$ 河狸币，且双方硬币均够用 ✓；
  - `(C)` 实付金额：$27 - 3 - 1 = \mathbf{23} \ne 21$ 河狸币 ✗；
  - `(D)` 已有可行方案，错误 ✗。
  - **深度拓展（平衡三进制唯一性）**：用 `1, 3, 9, 27`（即 $3^0, 3^1, 3^2, 3^3$）各自取系数 $\{-1, 0, +1\}$，可以**唯一**表示从 `1` 到 `40` 的每一个整数；经枚举全部 $3^4=81$ 种组合，实付 `21` 的方案有且仅有 $27 - 9 + 3 = 21$ 这一种！
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Medium, *Strange Payment*, Hungary)：27 + 3 - 9 = 21 唯一正确。（注：AMT 原 PDF 解释中误将选项 C 的 27 - 3 - 1 笔误写为 24，经程序复核实为 23，均不等于 21。）

## CPA 三阶启发锦囊
1. **锦囊 1（盯紧限制词）**：圈出“**各自只有每种硬币各 1 枚**”！所以只要哪个选项一下子拿出两枚相同硬币，直接画大叉！
2. **锦囊 2（把“给”算加、把“找回”算减）**：如果我给店员 27 和 3，就是付出了 `27 + 3 = 30`；店员再退给我 9，我净花了多少？
3. **锦囊 3（逐个列算式验算）**：算算 `(B)`：$27 + 3 - 9 = 21$；再算算 `(C)`：$27 - 3 - 1 = 23$，答案立刻水落石出！

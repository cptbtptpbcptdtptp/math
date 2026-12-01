---
question_id: Q-2023-BEBRAS-AU-R1-06
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 6
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Pick up sticks(Medium)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Pick up sticks
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 木棒叠压关系图唯一拓扑剥离
knowledge_points: [识别交叉点上下遮挡关系, 每次锁定唯一无压覆元素逐步剥离]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 中
cognitive_traps: [漏看某一个交叉点导致先拿了被压住的木棒, 没有在拿走木棒后把它从脑海里划掉]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 拓扑排序, 层叠剥离]
---

## 题干
小阮正在玩“挑木棒”游戏，他把 6 根不同颜色、标有字母 **A～F** 的木棒撒在桌上（如下图所示）。拾取规则如下：
- 每次只能拿走 **1 根**木棒；
- 只有当一根木棒**上面没有任何其他木棒压着它**时，才能把它拿走。

请问，小阮应该按照哪一种顺序（从左到右依次拿走）才能把 6 根木棒全部捡起来？

（英文原题：*Pick up sticks — Ruan drops 6 sticks on a table and picks them up one at a time, only picking a stick if no other stick is covering it. In which order should he pick them up?*）

![6根交叉叠放的挑木棒图](./assets/Q-2023-BEBRAS-AU-R1-06.svg)

- (A) B → E → A → D → F → C
- (B) B → A → E → D → F → C
- (C) B → E → A → F → D → C
- (D) E → B → A → D → F → C

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（`B → E → A → D → F → C`）
- **严谨验算**：从最上层开始，每一步寻找**唯一没有被任何剩余木棒压住**的那一根（拓扑排序剥离）：
  1. **第 1 根**：检查所有交叉点，只有**蓝棒 B** 全程完整在最上方（压着 E、A、F），所以第 1 根必拿 **B**（排除 D）；
  2. **第 2 根**：拿走 B 后，**橙棒 E** 上面不再有任何木棒压着它（它压着 A、D、C），所以第 2 根必拿 **E**（排除 B）；
  3. **第 3 根**：拿走 E 后，**黑棒 A** 上面清空（它压着 D、C），所以第 3 根必拿 **A**；
  4. **第 4 根**：拿走 A 后，**绿棒 D** 上面清空（它压着 F），所以第 4 根必拿 **D**（排除 C）；
  5. **第 5 根**：拿走 D 后，**红棒 F** 上面清空（它压着 C），所以第 5 根必拿 **F**；
  6. **第 6 根**：最后剩下最底层的**紫棒 C**。
  - 经独立图论验证，6 根木棒的叠压有向无环图存在**唯一**拓扑顺序 `B → E → A → D → F → C`，选 `(A)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Medium, *Pick up sticks*, Brazil)：每拿走最上面一根，剩余木棒中恰好只有唯一一根未被覆盖（保留原题完全同构的 6 棒交叉拓扑并升级为无色弱歧义彩棒标注）。

## CPA 三阶启发锦囊
1. **锦囊 1（找“一条完整不断线”）**：仔细看图，哪一根木棒从头到尾完全没有被别的木棒“切开”？它就是最上面的第 1 根！
2. **锦囊 2（逐层划掉）**：拿走第 1 根蓝棒 B 后，用手指遮住它再看——现在哪一根变成了完整不断线？（看橙棒 E 和黑棒 A 的交叉点，谁压在谁上面？）
3. **锦囊 3（核对关键交叉）**：只要查清 3 个关键路口：B 压 E、E 压 A、D 压 F，就能瞬间排除 `(B)(C)(D)`，稳稳选 `(A)`！

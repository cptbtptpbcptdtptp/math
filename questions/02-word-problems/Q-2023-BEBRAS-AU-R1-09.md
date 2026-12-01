---
question_id: Q-2023-BEBRAS-AU-R1-09
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 9
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Lila's guessing game(Medium)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Lila's guessing game
domain: 02-word-problems
skill_id: G1-02-04
archetype: 三物连续两两交换状态追踪(置换)
knowledge_points: [按时间步画状态表记录每次交换, 区分固定袋子编号与移动物品]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1040
reading_load: 低
cognitive_traps: [交换时把物品名和袋子编号混在一起, 误以为换了三次正好换回原样]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2023-BEBRAS-AU-R1-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 置换追踪, 流程模拟]
---

## 题干
莉拉和朋友们玩猜宝游戏。游戏开始时，她在 **A 袋**放入一颗**弹珠**，在 **B 袋**放入一颗**宝石**，在 **C 袋**放入一张**纸条**。

接着朋友们闭上眼睛，莉拉按顺序进行了 **3 次交换**：
1. 第 1 次：交换 **A 袋和 B 袋**里的物品；
2. 第 2 次：交换 **A 袋和 C 袋**里的物品；
3. 第 3 次：交换 **B 袋和 C 袋**里的物品。

请问 3 次交换结束后，**A 袋、B 袋、C 袋**里现在依次装着什么？

（英文原题：*Lila's guessing game — Start: A=marble, B=gem, C=paper. Swap(A,B), then Swap(A,C), then Swap(B,C). Where are Lila's items now?*）

![莉拉的三个布袋与三次交换图](./assets/Q-2023-BEBRAS-AU-R1-09.svg)

- (A) A 袋-纸条，B 袋-宝石，C 袋-弹珠
- (B) A 袋-宝石，B 袋-纸条，C 袋-弹珠
- (C) A 袋-纸条，B 袋-弹珠，C 袋-宝石
- (D) A 袋-弹珠，B 袋-纸条，C 袋-宝石

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（A 袋=纸条，B 袋=宝石，C 袋=弹珠）
- **严谨验算**：用三列状态表按步追踪每个袋子里的物品：
  - **初始**：`A=弹珠`，`B=宝石`，`C=纸条`
  - **第 1 步（A ↔ B）**：`A=宝石`，`B=弹珠`，`C=纸条`
  - **第 2 步（A ↔ C）**：`A=纸条`，`B=弹珠`，`C=宝石`
  - **第 3 步（B ↔ C）**：`A=纸条`，`B=宝石`，`C=弹珠`
  - 最终结果为 `A=纸条、B=宝石、C=弹珠`，唯一对应选项 `(A)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Medium, *Lila's guessing game*, Switzerland)：paper in A, gem in B, marble in C。

## CPA 三阶启发锦囊
1. **锦囊 1（写三列小表）**：千万不要在脑子里硬记！在纸上写好 `A   B   C` 三列，第一行写上 `弹、宝、纸`。
2. **锦囊 2（逐行照搬）**：每次只交换指定的两个袋子，没参与交换的第 3 个袋子原封不动抄下来！第 1 步换完后是 `宝、弹、纸`。
3. **锦囊 3（完成最后两行）**：第 2 步把 A 和 C 对调变成 `纸、弹、宝`；第 3 步把 B 和 C 对调，看看最后一行是不是 `纸、宝、弹`！

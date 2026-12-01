---
question_id: Q-2024-BEBRAS-AU-R2-04
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 4
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Hidden treasure
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Hidden treasure
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 方格地图东南西北方向指令走位(寻找隐藏宝藏)
knowledge_points: [上北下南左西右东方向辨析, 网格步数计数(不含起点格)]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 900
reading_load: 低
cognitive_traps: [把起点五角星自己当成第1步少走了1格, 把东西方向看反或漏走最后向南1格误选树林]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R2-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 指令走位, 方向与位置]
---

## 题干
一群小探险家拿到了一张海岛寻宝图和 3 条寻宝指令（地图上**上北、下南、左西、右东**）：
1. 从左上角的**金色五角星 ★** 出发；
2. **向南走 4 格**；
3. **向东走 4 格**；
4. **向南走 1 格**。

请问藏宝的终点在哪里？

（英文原题：*Start at the star. Go 4 squares South. Go 4 squares East. Go 1 square South. Where is the hidden treasure?*）

![海岛网格寻宝地图](./assets/Q-2024-BEBRAS-AU-R2-04.svg)

- (A) 漂流瓶   (B) 椰子树   (C) 螃蟹   (D) 灰山   (E) 树林   (F) 五角星

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（灰山）
- **严谨验算**：给 $6 \times 6$ 网格标上坐标 `(行 0..5, 列 0..5)`，起点五角星在 `(0, 0)`：
  1. **向南（向下）走 4 格**：从 `(0, 0)` 向下数 4 格到达 `(4, 0)`（正好是**漂流瓶**）；
  2. **向东（向右）走 4 格**：从 `(4, 0)` 向右数 4 格到达 `(4, 4)`（正好是**树林**）；
  3. **向南（向下）走 1 格**：从 `(4, 4)` 再向下走 1 格到达 `(5, 4)`（正好是**灰山**）。
  因此宝藏藏在 **`(D)` 灰山**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-UY-04 Hidden treasure): Answer = Gray mountain (Star -> 4S to bottle -> 4E to forest -> 1S to gray mountain).

## CPA 三阶启发锦囊
1. **锦囊 1（数步不数起点）**：记住走路口诀：**迈出去才算第 1 步**！从五角星往下跳 4 下，刚好踩到漂流瓶！
2. **锦囊 2（接力往东走）**：站在漂流瓶上，向右（东）跳 4 步：1、2、3、4，刚好踩进绿色树林！
3. **锦囊 3（最后一步）**：别忘了还有第 3 条指令！从树林再往下（南）跳 1 格，就是灰山，选 (D)！

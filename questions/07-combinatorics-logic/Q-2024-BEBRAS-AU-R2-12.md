---
question_id: Q-2024-BEBRAS-AU-R2-12
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 12
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Maze game
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Maze game
domain: 07-combinatorics-logic
skill_id: G1-07-04
archetype: 方格网格最小代价路径标数法(鳄鱼省能量闯关)
knowledge_points: [动态规划逐格标最小累计能量(取上格与左格较小值), 识别局部贪心陷阱(第一步向下虽小但后续代价更大)]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1310
reading_load: 低
cognitive_traps: [用局部贪心走1→3→1→4→5→2→1→2→0或1→3→1→5→2→1→1→0误得17或18, 忘记把起点格的1算进总能量]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-12.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 最值路径, 动态规划启蒙]
---

## 题干
一只小鳄鱼在 $5 \times 5$ 的棋盘上玩闯关游戏。每个格子里的数字表示鳄鱼走过这一格需要消耗的能量。

鳄鱼从左上角箭头进入（起点格 `1` 也要计入能量消耗），每次**只能向右（→）或向下（↓）**移动 1 格，直到从右下角箭头（终点格 `0`）离开。

请问鳄鱼从起点走到终点，**最少**需要消耗多少点能量？

（英文原题：*Numbers in each square show how much energy the crocodile uses when it goes over the square. The crocodile can only move down and right. Find the least amount of energy used from start to end.*）

![鳄鱼能量网格地图](./assets/Q-2024-BEBRAS-AU-R2-12.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`16`（唯一最优路径：`1 → 4 → 3 → 1 → 3 → 2 → 1 → 1 → 0`，总和 $= 16$）
- **严谨验算**：用竞赛中百发百中的**“逐格标数法（动态规划）”**！因为只能向右或向下走，到达任何一格的最少累计能量 $=$ `min(上面一格最少能量, 左边一格最少能量) + 本格数字`。
  从左上到右下逐行标出每格的最少累计能量矩阵：
  - 第 1 行：`1, 5, 8, 9, 11`
  - 第 2 行：`4, 5, 10, 12, 14`（注意 `(2,2)=min(5,4)+1=5`，`(2,4)=min(9,10)+3=12`）
  - 第 3 行：`9, 9, 15, 14, 20`（注意 `(3,4)=min(12,15)+2=14`）
  - 第 4 行：`12, 14, 16, 15, 16`（注意 `(4,4)=min(14,16)+1=15`，`(4,5)=min(20,15)+1=16`）
  - 第 5 行：`17, 19, 22, 17, 16`（终点 `(5,5)=min(16,17)+0=16`！）
  反推唯一最优路线：`(1,1)1 → (1,2)4 → (1,3)3 → (1,4)1 → (2,4)3 → (3,4)2 → (4,4)1 → (4,5)1 → (5,5)0`，总能量 $1+4+3+1+3+2+1+1+0 = \mathbf{16}$！（经 Python 穷举验证，最小值为 `16` 且最优路径唯一。）
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-AZ-04a Maze game): Answer = 16 (unique optimal path 1+4+3+1+3+2+1+1+0 = 16).

## CPA 三阶启发锦囊
1. **锦囊 1（避开贪心陷阱）**：千万别只看眼前哪格小就往哪格走！一开局虽然往下走 `3` 比往右走 `4` 小，但往右走过 `4→3→1` 后可以直通右下角超省油的 `1、1、0` 走廊！
2. **锦囊 2（逐格标最小花费）**：在每个小格角落标出“走到这里最少花多少”：第一行依次是 `1, 5, 8, 9, 11`；第一列依次是 `1, 4, 9, 12, 17`。
3. **锦囊 3（挑小的加自己）**：每个中间格子都有两条路进来（从上面来、或从左边来），挑更小的那个数加上本格数字！一直标到右下角 `0`，你会发现从上面 `16` 下来最省：`16 + 0 = 16`！

---
question_id: Q-2023-BEBRAS-AU-R1-12
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 12
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Robot cleaning up trash(Hard)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Robot cleaning up trash
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 方格曼哈顿距离贪心最近邻路径追踪
knowledge_points: [用横竖格数之和计算方格最短步数, 动态更新起点逐步模拟最近邻贪心路径]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1270
reading_load: 高
cognitive_traps: [误把斜线直线距离当成步数（忘记只能上下左右走格子）, 总是从初始起点算距离而忘了机器人捡完一件垃圾后从新位置出发]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R1-12.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 贪心算法, 方格最短步数]
---

## 题干
丽娜的扫地机器人 **TUX** 正在方格草地上清理 7 件垃圾（图中分别标为 **A～G**）。TUX 每次只能**向上、下、左、右**移动到相邻方格（走 1 格算 1 步）。

TUX 的工作规则如下：
1. 从当前位置自动寻找**步数最少（最近）**的那一件垃圾；
2. 走过去把这件垃圾捡起来；
3. 从**这个新位置**出发，再次寻找剩下垃圾里步数最少的一件并捡起，不断重复直到全部捡完。

请问，TUX **最后一件**捡起的垃圾是哪一件？

（英文原题：*Robot cleaning up trash — TUX moves up/down/left/right on a grid, always moving to the nearest remaining piece of garbage and picking it up. Which piece of garbage will TUX pick up last?*）

![扫地机器人TUX草地网格垃圾清理图](./assets/Q-2023-BEBRAS-AU-R1-12.svg)

- (A) 左上角的包装纸 A
- (B) 右上角的纸杯 B
- (C) 右下角的包装纸 F
- (D) 左下角的苹果核 G

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（左下角的苹果核 **G**）
- **严谨验算**：建立方格坐标 `(行, 列)`（从上到下第 1–7 行，从左到右第 1–9 列），两点间方格步数为曼哈顿距离 $|r_1-r_2|+|c_1-c_2|$。起点 TUX 在 `(4, 2)`，7 件垃圾坐标为：`A(2,3), B(2,7), C(4,4), D(4,6), E(6,6), F(6,7), G(7,3)`：
  1. 从 **TUX `(4,2)`** 出发：到 `C` 2 步（到 `A` 3 步、到 `G` 4 步、到 `D` 4 步…） $\Rightarrow$ 第 1 件捡 **C `(4,4)`**（2 步）；
  2. 从 **C `(4,4)`** 出发：到 `D` 2 步（到 `A` 3 步、到 `E` 4 步、到 `G` 4 步…） $\Rightarrow$ 第 2 件捡 **D `(4,6)`**（2 步）；
  3. 从 **D `(4,6)`** 出发：到 `E` 2 步（到 `B` 3 步、到 `F` 3 步、到 `A` 5 步、到 `G` 6 步） $\Rightarrow$ 第 3 件捡 **E `(6,6)`**（2 步）；
  4. 从 **E `(6,6)`** 出发：到 `F` 仅 **1 步** $\Rightarrow$ 第 4 件捡 **F `(6,7)`**（1 步）；
  5. 从 **F `(6,7)`** 出发：剩余 `B(2,7)` 距离 **4 步**，`G(7,3)` 距离 $1+4=5$ 步，`A(2,3)` 距离 8 步 $\Rightarrow$ 第 5 件捡 **B `(2,7)`**（4 步）；
  6. 从 **B `(2,7)`** 出发：剩余 `A(2,3)` 距离 **4 步**，`G(7,3)` 距离 $5+4=9$ 步 $\Rightarrow$ 第 6 件捡 **A `(2,3)`**（4 步）；
  7. 从 **A `(2,3)`** 出发：只剩最后一件 **G `(7,3)`**（向下 5 步） $\Rightarrow$ 最后捡起的是 **左下角的苹果核 G**，选 `(D)`！
  - 全程 7 步的最近距离依次为 `2 → 2 → 2 → 1 → 4 → 4 → 5`，每一步最小值均严格唯一、无并列。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Hard, *Robot cleaning up trash*, China)：答案为左下角苹果核（贪心最近邻搜索算法经典题）。

## CPA 三阶启发锦囊
1. **锦囊 1（横竖数格步数）**：记住机器人不能走斜线！比如从 TUX 走到右上方的 A，要“右 1 格 + 上 2 格 = 3 步”；而向右直走到 C 只要 2 步，所以第 1 步先去 C！
2. **锦囊 2（像贪吃蛇一样一路连线）**：每捡完一件就拿铅笔连过去并把原点挪到新位置：`TUX → C(2步) → D(2步) → E(2步) → F(1步)`，机器人被一路“吸”到了右下角！
3. **锦囊 3（关键分叉口 F）**：站在右下角 F 时仔细数：往正上方去 B 要几步（4 步）？往左下角去 G 要几步（左 4 + 下 1 = 5 步）？机器人先冲去 B，接着向左去 A，最后孤零零剩下谁？

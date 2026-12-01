---
question_id: Q-2024-BEBRAS-AU-R1-10
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 10
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Karla's Dream House
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Karla's Dream House
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多图层网格坐标交集筛选(卡拉的梦想小屋)
knowledge_points: [用行列坐标精准对齐多张透明图层, 求“在森林中”与“紧挨河岸”的双条件交集]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 中
cognitive_traps: [只看是否挨着河流而忘了查森林图层，误选中间白色区的房子B或C, 数错行号列号把底部的E或F误判为挨着河流]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 集合交集, 图层叠加]
---

## 题干
卡拉有三张画着**完全同一片 $12 \times 12$ 网格区域**的地图：地图 1 标出了**森林**（绿色方格），地图 2 标出了**河流**（蓝色方格），地图 3 标出了 **6 座房子**（分别标记为 A、B、C、D、E、F）。

卡拉的梦想小屋必须同时满足两个条件：
1. 位于**森林里**（在地图 1 的绿色格子中）；
2. **紧挨着河岸**（与地图 2 的蓝色河格直接相邻）。

请问哪一座房子是卡拉的梦想小屋？

（英文原题：*Karla has three maps that all show exactly the same area. Karla's dream house is in the forest and close to the riverbank. Which is Karla's dream house?*）

![三图层网格地图叠加](./assets/Q-2024-BEBRAS-AU-R1-10.svg)

- (A) 房子 A   (B) 房子 B   (C) 房子 C   (D) 房子 D   (E) 房子 E   (F) 房子 F

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（房子 A 位于第 1 行第 2 列，既在顶部森林里，又紧挨第 1 行第 3 列的河岸）
- **严谨验算**：用“**先筛森林、再查河岸**”的两步交集法（记 `(第几行, 第几列)`，行从上到下 `1..12`，列从左到右 `1..12`）：
  1. **筛选条件 1（在森林里）**：观察地图 1，森林是**第 1–4 行**和**第 9–12 行**（中间第 5–8 行是白色空地）。
     - 房子 B `(6,4)`、C `(6,8)`、D `(7,9)` 都在中间第 5–8 行白区 $\rightarrow$ 全部淘汰！
     - 仅剩森林里的 3 座房子：**A `(1,2)`**、**E `(12,2)`**、**F `(11,11)`**。
  2. **筛选条件 2（紧挨河岸）**：在地图 2 中查看这 3 个坐标周围是否有蓝色河格：
     - **房子 A `(1,2)`**：它右边紧挨着 `(1,3)` 的蓝色河格 $\rightarrow$ **满足**！
     - 房子 E `(12,2)`：第 12 行的河流在第 6 列，离第 2 列很远 $\rightarrow$ 淘汰；
     - 房子 F `(11,11)`：第 11 行的河流在第 6 列，离第 11 列很远 $\rightarrow$ 淘汰。
  因此唯一符合两个条件的是 **`(A)` 房子 A**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-DE-04 Karla's Dream House): Answer = top-left house (House A), the only house both inside a forest band and adjacent to a river.

## CPA 三阶启发锦囊
1. **锦囊 1（分步筛查）**：三张图同时看容易眼花！先只看“地图 1（森林）”，森林只在**最上面 4 排**和**最下面 4 排**，中间 4 排全是白的——先把中间的 B、C、D 划掉！
2. **锦囊 2（数格定坐标）**：剩下森林里的 A、E、F 三座房子。用“第几排、第几格”报坐标：A 在第 1 排左数第 2 格；E 在最底排左数第 2 格；F 在倒数第 2 排最右边。
3. **锦囊 3（查河岸）**：去地图 2 找这三个坐标：底部河流在正中间（第 6 列），离 E、F 都远着呢；只有顶部左河道刚好流过第 1 排第 3 格，紧紧贴着第 1 排第 2 格的 **房子 A**！

---
question_id: Q-2019-KANG-G1-CA-09
paper_id: PAPER-2019-KANG-G1-CA
question_no: 9
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第9题(4分)
source_label: 2019加拿大袋鼠数学G1-2·第9题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 迷宫多路径分析与双关口最小割封堵
knowledge_points: [从终点倒推所有可行通路, 寻找阻断全部通路的必经双关口]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1160
reading_load: 中
cognitive_traps: [只看到经3号门的近路却忽略经4号门向左绕过1号门的大外圈通路(错选D), 漏掉右侧5号门直通奶酪的独立通道(错选A/B/C)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2019-KANG-G1-CA-09-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分中档题, 迷宫封门, 多路排查]
---

## 题干
你必须关上下面 5 道门中的 **2 道门**，让左上角的小老鼠**完全走不到**右下角的奶酪。请问你应该关上哪两道门？

（英文原题：*You have to close two of the five gates so that the mouse cannot reach the cheese. Which gates should you close?*）

![带有1到5号门的老鼠奶酪迷宫](./assets/Q-2019-KANG-G1-CA-09-fig1.svg)

- (A) 1 和 2
- (B) 2 和 3
- (C) 3 和 4
- (D) 3 和 5
- (E) 4 和 5

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(E)`（4 和 5）
- **严谨验算**：从左上角的小老鼠出发，找出所有能通向右下角奶酪的路径与经过的门：
  - **路径 1（右侧直达）**：沿迷宫上半部走到最右侧，直接穿过 **`5` 号门** 下楼吃到奶酪（完全不经过 1、2、3、4 号门！因此 **`5` 号门必关**，立刻排除 A、B、C）；
  - **路径 2（中路内圈）**：沿迷宫中路向下穿过 **`4` 号门**，向右转再穿过 `3` 号门 $\rightarrow$ `2` 号门 $\rightarrow$ 底部通道吃到奶酪；
  - **路径 3（中路左外绕道）**：穿过 **`4` 号门** 后不走 3 号门，而是**向左一路走到最左边墙壁**，下楼穿过 `1` 号门 $\rightarrow$ 底部通道同样吃到奶酪！
  对比剩下的 (D) 和 (E)：如果关 `3 和 5`，老鼠还能走“路径 3（`4 → 1`）”偷吃到奶酪；只有把上半迷宫通往下半迷宫的**唯二总闸口 `4` 号门和 `5` 号门**同时关上，三条路才会全部被锁死！选 `(E)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q9): **E**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先当“小老鼠侦探”，从**奶酪**反着往外找出口！看看奶酪头顶正上方有一条直通电梯——`5` 号门！不关 `5` 号门老鼠直接空降吃掉，所以 `5` 号门非关不可！
2. **锦囊 2（画图破案）**：关掉 `5` 号门后，老鼠只能从奶酪左边长长的底道过来。顺着底道往回追：能从 `2` 号门上去过 `3` 号门到 `4` 号门，还能一直走到最左角爬 `1` 号门绕大圈回到 `4` 号门！
3. **锦囊 3（列式总结）**：发现秘密了吗？左边两条路最后都汇聚到同一个总闸口 **`4` 号门**！一把关上 `4` 和 `5`，所有路全封死，选 (E)！

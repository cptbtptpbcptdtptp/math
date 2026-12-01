---
question_id: Q-2022-BEBRAS-AU-R1-09
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 9
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Tortoise Path
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Tortoise Path
domain: 06-puzzles-arrays
skill_id: G1-06-04
archetype: 网格不重复遍历全部草地格哈密顿路径判别(乌龟吃草路径)
knowledge_points: [单通道必经边强制延伸与局部封闭段拆解, 2×3矩形子网格奇偶染色/穷举证伪无哈密顿路径]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1290
reading_load: 中
cognitive_traps: [没有先画必经的细长通道就盲目乱试, 把 (C) 和 (D) 混淆——两者左边一样，但右边分别是 2×3(6格) 和 3×3(9格) 子块]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2022-BEBRAS-AU-R1-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 哈密顿路径, 奇偶染色反证]
---

## 题干
四只小乌龟分别住在 4 个小花园（A、B、C、D）里。花园里绿色的是**草地格**，灰色带石头的是**石块（不能走）**。乌龟只能上下左右相邻移动，不能斜走。

每只乌龟都想从自己现在站着的格子出发，走出一条**“完美吃草路线”**：**把花园里所有的绿色草地格全部走完，而且每个格子恰好只走 1 次（不能重复走）**。

请问下面哪一个花园里的小乌龟**不可能**走出“完美吃草路线”？

（英文原题：*A perfect feeding path is one where the tortoise can move to all the grass squares, while visiting each grass square only once. Which one of the four tortoises cannot take a perfect feeding path?*）

![四只乌龟的小花园草地格](./assets/Q-2022-BEBRAS-AU-R1-09.svg)

- (A) 花园 A
- (B) 花园 B
- (C) 花园 C
- (D) 花园 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（花园 C）
- **严谨验算**：用“强制单通道 + 黑白棋盘染色”一击破局：
  - **看花园 `(C)`**（3 行 × 6 列，挖去中间 3 块石头 `(2,2),(2,3),(2,4)`，共 15 块草地，乌龟在顶行第 3 格 `(1,3)`）：
    1. 乌龟往右一格 `(1,4)` 只有左右两个出口，因此若要走完左边全部 7 格并绕回右边，乌龟必须先往左沿外圈 `(1,3)→(1,2)→(1,1)→(2,1)→(3,1)→(3,2)→(3,3)→(3,4)` 一直走到右下 2×3 区域的左下角 `(3,5)`，同时 `(1,4)` 只能由右上角 `(1,5)` 接出作为整条路线的终点！（反之从右往左亦完全对称。）
    2. 问题归结为：在右侧的 $3\times 2$（共 6 格）草地矩形中，从左下角 `(3,5)` 进入、走遍全部 6 格、并从左上角 `(1,5)` 出去进入 `(1,4)`！
    3. **黑白棋盘染色一秒秒杀**：把右侧 $3\times 2$ 矩形黑白相间染色，共有 **3 黑 3 白**。注意左下角 `(3,5)` 与左上角 `(1,5)` 中间隔着 2 步，它们是**同色格**（同黑或同白）！而走遍 6 格（偶数个格子）的路径起点与终点必须**异色**，因此**绝对不可能**存在完美路线！
  - 而花园 `(A)`、`(B)`、`(D)` 经 Python 哈密顿路径回溯搜索，**均存在合法完美吃草路线**（其中 `(D)` 右侧为 $3\times 3 = 9$ 格奇数块，起点 `(3,5)` 与终点 `(1,5)` 同色恰好匹配 9 格奇偶性！）。因此唯一不可能的是 **`(C)`**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Hard, *Tortoise Path*, Germany): Answer = Bottom-left garden (Garden C).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先在每个花园里找那些**又窄又只有一条路可走的细通道**——小乌龟想不回头地走完，这些通道必须一口气走穿！
2. **锦囊 2（画图追踪）**：对比长得最像的 (C) 和 (D)：乌龟从顶排出发，往左绕过石头底下走到右边时，右边剩下一块长方形草地，而且顶排石头上面还剩 1 个孤零零的出口格，说明路线必须**从右边草地的左下角进、左上角出**！
3. **锦囊 3（收口检验）**：在 (C) 右边这 $3\times 2 = 6$ 个格子里试试看：左下角和左上角如果像国际象棋一样涂成黑白格，它们颜色竟然一样！每走一步换一次颜色，走 6 格（5 步）终点颜色必须和起点不同——所以 (C) 怎么都走不出来！

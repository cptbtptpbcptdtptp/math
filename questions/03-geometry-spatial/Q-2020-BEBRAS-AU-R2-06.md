---
question_id: Q-2020-BEBRAS-AU-R2-06
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 6
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Golfer Bebras
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Golfer Bebras
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 带障碍方格网分段最短路径(高尔夫海狸)
knowledge_points: [方格白线绕障最短路计算, 按目标顺序分段累加步数]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 中
cognitive_traps: [没注意起点到 1 号洞之间的竖线被水池挡住，直接按直线算成 200 步而漏加绕路, 没有严格按 1→2→3→4 顺序走，先顺路去了 4 号洞]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R2-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 方格最短路, 绕障碍]
---

## 题干
高尔夫海狸想从**发球起点**出发，严格按照 **`1 → 2 → 3 → 4`** 的顺序走过四个带旗子的球洞。它只能沿着草地上的**白色方格线**行走，每走 1 格白线算 **100 步**（例如从起点直接向右走到 4 号洞是 200 步）。

注意：被**水池、沙坑或灌木丛**挡住的白线不能穿过！请问它按顺序打卡 4 个球洞，**最少**一共要走多少步？

（英文原题：*Golfer Bebras wants to walk from his tee to holes 1, 2, 3, 4 in order along the white grid lines (100 steps per segment) avoiding all obstacles. What is the minimum number of steps?*）

![高尔夫球场地图与障碍图例](./assets/Q-2020-BEBRAS-AU-R2-06.svg)

- (A) 1200 步
- (B) 1000 步
- (C) 800 步
- (D) 600 步

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（1200 步）
- **严谨验算**：给白色方格线的 4×4 交叉点标坐标 `(列x, 行y)`（`x,y ∈ {1,2,3,4}`，左上为 `(1,1)`）：起点 `(1,1)`，1 号洞 `(1,3)`，2 号洞 `(2,4)`，3 号洞 `(4,3)`，4 号洞 `(3,1)`。被障碍挡断的白线段为 `(1,1)-(1,2)`（水池）、`(1,3)-(1,4)`（沙坑）与 `(4,1)-(4,2)`（沙坑）。分段求最短步数：
  1. **起点 `(1,1)` $\rightarrow$ 1 号洞 `(1,3)`**：正下方被水池挡住，必须向右绕道 `(1,1)→(2,1)→(2,2)→(2,3)→(1,3)`，共 **4 格 = 400 步**；
  2. **1 号洞 `(1,3)` $\rightarrow$ 2 号洞 `(2,4)`**：下方被沙坑挡住，走 `(1,3)→(2,3)→(2,4)`，共 **2 格 = 200 步**；
  3. **2 号洞 `(2,4)` $\rightarrow$ 3 号洞 `(4,3)`**：向右 2 格、向上 1 格（如 `(2,4)→(3,4)→(3,3)→(4,3)`，中间无障碍挡线），共 **3 格 = 300 步**；
  4. **3 号洞 `(4,3)` $\rightarrow$ 4 号洞 `(3,1)`**：向上 2 格、向左 1 格（避开右上沙坑，如 `(4,3)→(4,2)→(3,2)→(3,1)`），共 **3 格 = 300 步**。
  经 Python BFS 分段最短路核验，总步数 $= 400 + 200 + 300 + 300 = \mathbf{1200}$ 步，选 **`(A)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Medium (Golfer Bebras, Turkey): A (1200 steps = 400 + 200 + 300 + 300).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先把整段旅程拆成 4 段小任务分别数格数：`起→1`、`1→2`、`2→3`、`3→4`，千万别搞乱顺序！
2. **锦囊 2（画图破案）**：特别小心第一段 `起→1`：虽然 1 号洞就在起点正下方 2 格处，但中间横着一片蓝色水池挡住了白线，必须往右绕 1 格再绕回来，要走 4 格（400 步）！
3. **锦囊 3（列式总结）**：接着数另外三段：`1→2` 要 2 格（200 步），`2→3` 要 3 格（300 步），`3→4` 要 3 格（300 步）。把 4 段加起来：$400+200+300+300=1200$ 步，选 (A)！

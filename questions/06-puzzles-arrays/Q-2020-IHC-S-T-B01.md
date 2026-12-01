---
question_id: Q-2020-IHC-S-T-B01
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: B01
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·B组第1题
source_label: 2020希望数学(HMTC)一年级团体战·B组第1题
domain: 06-puzzles-arrays
skill_id: G1-06-04
archetype: 7×7网格迷宫寻路与无权图最短步数推理
knowledge_points: [网格迷宫死胡同剪枝排除, 起点标0逐层标步数(BFS)求最短路]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1190
reading_load: 低
cognitive_traps: [把格子总数16格误当成步数（忘记起点算第0步，步数=格数-1）, 走错右侧绕远分支导致步数偏多]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2020-IHC-S-T-B01.svg]
verified_status: official_and_verified
answer_source: 官方第8页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战B组, 路径迷宫, 薄弱技能补强]
---

## 题干
小兔子一步跳一格（只能穿过墙壁开口，不能穿墙或斜跳），至少跳________步能吃到胡萝卜。

![7乘7方格墙迷宫，底部第4列有小兔子，第2行第2列有胡萝卜](./assets/Q-2020-IHC-S-T-B01.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`15`（步）
- **严谨验算**：
1. **建立网格坐标**：将 $7 \times 7$ 迷宫按行 $0 \sim 6$（从上到下）、列 $0 \sim 6$（从左到右）编号。小兔子起点在 `(6, 3)`，胡萝卜终点在 `(1, 1)`。
2. **用“倒推 + 死胡同剪枝”锁定通道**：
   - 胡萝卜 `(1, 1)` 四周仅有左侧开口通向 `(1, 0)`，因此必经 `(1, 0) ← (0, 0) ← (0, 1) ← (0, 2) ← (0, 3) ← (1, 3) ← (1, 2) ← (2, 2) ← (2, 3) ← (3, 3) ← (3, 2) ← (4, 2) ← (5, 2) ← (5, 3) ← (6, 3)`！
3. **广度优先搜索（BFS）逐层标数核验**：
   - 起点 `(6,3)` 标 `0`；
   - `1`: `(5,3)` $\rightarrow$ `2`: `(5,2)` $\rightarrow$ `3`: `(4,2)` $\rightarrow$ `4`: `(3,2)` $\rightarrow$ `5`: `(3,3)` $\rightarrow$ `6`: `(2,3)` $\rightarrow$ `7`: `(2,2)` $\rightarrow$ `8`: `(1,2)` $\rightarrow$ `9`: `(1,3)` $\rightarrow$ `10`: `(0,3)` $\rightarrow$ `11`: `(0,2)` $\rightarrow$ `12`: `(0,1)` $\rightarrow$ `13`: `(0,0)` $\rightarrow$ `14`: `(1,0)` $\rightarrow$ **`15`: `(1,1)`**！
   - 经 Python BFS 遍历全图验证，右侧其他绕行路径均超过 15 步，最短步数为 `15` 步（共经过 16 个格子，切记起点是 0 步）。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 8 页答案表：B 组第 1 题 = `15`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先盯住胡萝卜！看看胡萝卜那个小房间只有哪一边开了门？（只有左边！）
2. **锦囊 2（画图破案）**：从胡萝卜反向往回画路，同时在起点小兔子格子里写 `0`，每跳进下一格就写 `1, 2, 3...`！
3. **锦囊 3（列式总结）**：千万别把小兔子脚下那一格算成第 1 步！从 `0` 顺着唯一主通道标到胡萝卜，正好是 **15 步**！

---
question_id: Q-2020-IHC-S-T-C05
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: C05
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·C组第5题
source_label: 2020希望数学(HMTC)一年级团体战·C组第5题
domain: 03-geometry-spatial
skill_id: G1-03-03
archetype: 2×2方格双黑点整体每次顺时针旋转90度规律
knowledge_points: [整体图形顺时针旋转90度追踪局部点位, 外角点与内角点对角连线方向变化]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1010
reading_load: 低
cognitive_traps: [只注意到黑点移到了左下格却忘了两点连线斜向也要跟着转90度误选D, 把旋转方向看成平移误选A或C]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-IHC-S-T-C05.svg]
verified_status: official_and_verified
answer_source: 官方第11页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战C组, 图形旋转, 局部定位]
---

## 题干
观察下面 $2 \times 2$ 方格中两个黑点的移动规律，“？”处应选哪一个图形？（ ）

![三个2乘2方格依次按顺时针旋转90度排列双黑点接箭头问号及A到E五个选项](./assets/Q-2020-IHC-S-T-C05.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`
- **严谨验算**：
1. **看整体旋转规律**：把整个 $2 \times 2$ 大正方形看作一个风车，每次**顺时针旋转 $90^\circ$**：
   - 第 1 图：两黑点在**左上格**，分别位于该格的**外顶角（左上角）**和**中心角（右下角）**；
   - 第 2 图（顺时针转 $90^\circ$）：到**右上格**，位于**外顶角（右上角）**和**中心角（左下角）**；
   - 第 3 图（顺时针转 $90^\circ$）：到**右下格**，位于**外顶角（右下角）**和**中心角（左上角）**；
   - 第 4 图（再顺时针转 $90^\circ$）：必到**左下格**，且位于左下格的**外顶角（左下角）**和**中心角（右上角）**！
2. **核对选项**：只有 `(B)` 的两颗黑点恰好在左下格的左下角与右上角，选 `(B)`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 11 页答案表：C 组第 5 题 = `B`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：观察带黑点的小格子按什么顺序跑：左上 $\rightarrow$ 右上 $\rightarrow$ 右下 $\rightarrow$ 下一个肯定是**左下格**！
2. **锦囊 2（画图破案）**：盯住两颗黑点的特殊身份：一颗永远贴着大正方形的**中心十字路口**，另一颗永远贴着大正方形最外面的**大墙角**！
3. **锦囊 3（列式总结）**：在左下格里，既贴着中心十字路口（右上角）、又贴着大墙角（左下角）的，只有 (B)！

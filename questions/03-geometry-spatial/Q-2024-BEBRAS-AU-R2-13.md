---
question_id: Q-2024-BEBRAS-AU-R2-13
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 13
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Sprinklers
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Sprinklers
domain: 03-geometry-spatial
skill_id: G1-03-01
archetype: 网格同色区域最大正方形分割极值覆盖(农场喷水头)
knowledge_points: [将复杂网格按作物类别拆分为独立连通块分治, 优先放置最大正方形(4×4→2×2→1×1)求最少个数]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1340
reading_load: 高
cognitive_traps: [漏掉左上角可以放一整块4×4玉米大喷头而拆成4个2×2，多算3个误得28(错选27附近), 把第5-6行中间的2×2玉米或底部的2×2胡萝卜漏合并导致数多]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2024-BEBRAS-AU-R2-13.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 网格分割, 最值覆盖, 四叉树启蒙]
---

## 题干
阿曼达想给自己的 $8 \times 8$ 方格农场安装自动喷水头，农场里种了 4 种作物（玉米、苹果、蘑菇、胡萝卜）。

商店出售三种规格的喷水头，分别可以浇灌 **$4 \times 4$**、**$2 \times 2$** 或 **$1 \times 1$** 的正方形区域。安装规则如下：
1. 同一个喷水头浇灌的正方形内，**所有格子必须是同一种作物**；
2. 每个格子都必须**恰好被 1 个**喷水头浇到（不能漏浇，也不能重叠）。

请问阿曼达**最少**需要买多少个喷水头才能浇灌整个农场？

（英文原题：*The store sells sprinklers that can water 4×4, 2×2, or 1×1 squares of land. All crops on a patch must be of the same type, and each patch is watered by only one sprinkler. What is the minimum number of sprinklers Amanda needs?*）

![8×8农场作物喷水头覆盖](./assets/Q-2024-BEBRAS-AU-R2-13.svg)

- (A) 19   (B) 21   (C) 23   (D) 25   (E) 27

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（25 个：1 个 $4\times 4$ + 8 个 $2\times 2$ + 16 个 $1\times 1$）
- **严谨验算**：因为不同作物绝不能共用喷水头，直接**按 4 种作物分类分治**，每类尽量多圈出 $4\times 4$ 和 $2\times 2$ 大正方形：
  1. **玉米（23 格）**：左上角正好是一个完整的 **$4 \times 4$**（16 格，1 个）；下方还剩 7 格，其中第 5–6 行第 3–4 列可合出一个 **$2 \times 2$**（4 格，1 个），余下 3 个单格（3 个 $1\times 1$）$\Rightarrow$ 玉米共需 $1 + 1 + 3 = \mathbf{5}$ 个；
  2. **苹果（8 格）**：顶部第 1–2 行第 5–6 列合成 1 个 **$2 \times 2$**；第 6 行第 5–6 列（2 格）和第 8 行第 7–8 列（2 格）都是宽 1 格的长条，只能用 4 个 $1\times 1$ $\Rightarrow$ 苹果共需 $1 + 4 = \mathbf{5}$ 个；
  3. **蘑菇（12 格）**：右上角（第 1–2 行第 7–8 列）1 个 **$2 \times 2$**；中上（第 3–4 行第 5–6 列）1 个 **$2 \times 2$**；余下分散 4 格（`(3,8)`、`(5,6)`、`(7,7)`、`(7,8)`）全为 $1\times 1$ $\Rightarrow$ 蘑菇共需 $2 + 4 = \mathbf{6}$ 个；
  4. **胡萝卜（21 格）**：右侧 7 格中第 4–5 行第 7–8 列合出 1 个 **$2 \times 2$** + 3 个 $1\times 1$（共 4 个）；左下 14 格中第 7–8 行 6 列可切出 3 个 **$2 \times 2$** + 第 6 行 2 个 $1\times 1$（共 5 个）$\Rightarrow$ 胡萝卜共需 $4 + 5 = \mathbf{9}$ 个。
  汇总：$5 + 5 + 6 + 9 = \mathbf{25}$ 个（$1$ 个 $4\times 4$ + $8$ 个 $2\times 2$ + $16$ 个 $1\times 1$，总面积 $16 + 32 + 16 = 64$ 格，经 Python 精确状压 DP 验证确为全局最小值），选 **`(D)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-PH-03 Sprinklers): Answer = D (25: one 4x4, eight 2x2, sixteen 1x1).

## CPA 三阶启发锦囊
1. **锦囊 1（分类各管各）**：4 种作物不能混浇，那就一种一种分开算，每种都像切蛋糕一样**尽量先切出最大的 $4\times 4$ 和 $2\times 2$ 正方形**！
2. **锦囊 2（逐类点数）**：
- 玉米：左上角一眼看到一个大大的 $4\times 4$！底下还能凑出 1 个 $2\times 2$ 和 3 个单格 $\rightarrow$ `5` 个；
- 苹果：上面 1 个 $2\times 2$ + 下面 4 个单格 $\rightarrow$ `5` 个；
- 蘑菇：2 个 $2\times 2$ + 4 个单格 $\rightarrow$ `6` 个！
3. **锦囊 3（拿下胡萝卜加总）**：胡萝卜右边能凑 1 个 $2\times 2$ + 3 单格（4 个），左下两整排能凑 3 个 $2\times 2$ + 2 单格（5 个），共 `9` 个！总计 `5 + 5 + 6 + 9 = 25` 个，选 (D)！

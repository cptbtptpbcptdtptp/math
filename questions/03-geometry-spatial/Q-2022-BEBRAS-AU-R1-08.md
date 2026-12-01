---
question_id: Q-2022-BEBRAS-AU-R1-08
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 8
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Do They Meet?
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Do They Meet?
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 有向箭头网格可达集交集与回溯避环(荷叶相会)
knowledge_points: [严格顺着有向箭头探索所有分叉路径, 识别死胡同与兜圈环路并找两只海狸可达荷叶的唯一交集]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1260
reading_load: 中
cognitive_traps: [不小心逆着箭头方向走, 一头扎进 A4-B4-B5-A5 或 D3-C3-C2-D2 环路里忘了退回岔路口换路走]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R1-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 有向图搜索, 回溯避环]
---

## 题干
小海狸**利姆（红标“利”，在 A1 荷叶）**和**安妮卡（橙标“安”，在 H3 荷叶）**想在池塘的某一片荷叶上见面。

两只海狸都**只能严格顺着黑色箭头的方向**，一片接一片地跳到相邻荷叶上（不能逆着箭头跳）。请问它们俩**唯一能够相遇**的是哪一片荷叶（请写出坐标，如 `B2`）？

（英文原题：*Beavers Liem and Anika would like to meet on one of the lily pads. They start on different lily pads. The two beavers can only move from one lily pad to the next by following the arrows. On which lily pad can they meet?*）

![8×5荷叶池塘有向箭头图](./assets/Q-2022-BEBRAS-AU-R1-08.svg)

- (A) B4
- (B) C5
- (C) E5
- (D) F4

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（**`C5`**）
- **严谨验算**：分别从 `A1` 和 `H3` 顺着箭头追踪所有可达荷叶（遇到死胡同或绕回已走过的环路就退回岔路口）：
  1. **利姆（从 `A1` 出发）**：
     - 往上走 `A1→A2`：可到 `A3`（死胡同），或走 `A2→B2→B3→B4→B5→A5→A4→B4`（陷入 4 格环路，无法往右穿出）；
     - 往右走 `A1→B1→C1→C2→D2→D1→E1→F1→F2→E2→E3→D3`：在 `D3` 往左 `C3→C2` 会兜回环路；往上走 `D3→D4→C4→C5`（死胡同），抵达 **`C5`**！
  2. **安妮卡（从 `H3` 出发）**：
     - 往下走 `H3→H2→G2`（死胡同）；
     - 往上走 `H3→H4→H5→G5→G4→G3`：往下到 `G2` 是死胡同；往左走 `G3→F3→F4→E4→E5`：在 `E5` 往右 `F5→F4` 会兜回环路；往左走 `E5→D5→C5`，抵达 **`C5`**！
  3. 经 Python 有向图 BFS 完整校验：利姆可达 21 片荷叶，安妮卡可达 18 片荷叶，两集合的交集**唯一只有 `{"C5"}`**！选 **`(B)`**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Hard, *Do They Meet?*, Lithuania): Answer = C5.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：遇到岔路口别慌，记住一个小窍门：**如果走着走着绕回了自己走过的荷叶，或者走到没箭头的死胡同，就退回上一个岔路口换条路！**
2. **锦囊 2（画图追踪）**：先帮左下角的利姆（A1）探路：往上面走会被困在左上角的 A4-B4-B5-A5 圈圈里出不去，必须先往右走 `A1→B1→C1` 绕到中间，一直爬到最上面那排！
3. **锦囊 3（收口检验）**：再帮右边的安妮卡（H3）探路：往下是死胡同，只能先往上绕到顶排 `H5→G5→G4→G3`，再往左一直滑到顶排的 **`C5`**——两人在 `C5` 刚好碰头！

---
question_id: Q-2020-BEBRAS-AU-R1-06
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 6
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Double Parked
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Double Parked
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 一维车道挡路挪车约束分析(双排停车)
knowledge_points: [空间占位与空隙移动检查, 逐一枚举排除找唯一约束解]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 中
cognitive_traps: [忽略横向挡路车占 2 个车位宽度，误以为 N 车往右移 1 格就能放行 I 车（其实会撞上 M 车）, 漏看 F 车前面有 D、E 两个连续空位，误以为 F 也需要挪两辆车]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 空间约束, 枚举排查]
---

## 题干
在下面的停车场里，13 辆车（`A` 到 `L` 和 `Q`）停在上方竖向车位里，还有 4 辆车（`P`、`O`、`N`、`M`）横向双排停在车道上，每辆横向车恰好占 **2 个车位宽度**。

当上方某辆车想开出车位时，挡在它正前方的横向车必须沿着车道**向左或向右挪开**（不能开出停车场围墙，也不能撞到别的横向车）。
- 例如：`A` 车前面没车，可以直接开出；`L` 车被 `M` 车挡住，只需要把 `M` 车向左挪 1 格，`L` 车就能开出。

请问上方 13 辆车里，**哪一辆车必须挪动 2 辆横向挡路车**才能开出车位？

（英文原题：*Find the one car that can only get out if two cars move (either forward or backwards).*）

![停车场双排停车示意图](./assets/Q-2020-BEBRAS-AU-R1-06.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`I`（I 号车）
- **严谨验算**：给 13 个车位依次编号 `1..13`（对应 `A..L, Q`），4 辆横向车占据的车道区间分别是：`P=[2,3]`、`O=[6,7]`、`N=[8,9]`、`M=[11,12]`，车道空位为 `1, 4, 5, 10, 13`。
  - **不用挪车（0 辆）**：`A(1), D(4), E(5), J(10), Q(13)`；
  - **只需挪 1 辆车**：
    - `B(2)`：`P` 往右挪 1 格到 `[3,4]`；`C(3)`：`P` 往左挪 1 格到 `[1,2]`；
    - `F(6)`：`O` 往左挪 2 格到 `[4,5]`；`G(7)`：`O` 往左挪 1 格到 `[5,6]`；
    - `H(8)`：`N` 往右挪 1 格到 `[9,10]`（注意 `10` 是空位！）；
    - `K(11)`：`M` 往右挪 1 格到 `[12,13]`；`L(12)`：`M` 往左挪 1 格到 `[10,11]`；
  - **必须挪 2 辆车**：看 **`I(9)`**，它被 `N=[8,9]` 挡住：
    - 想把 `N` 往右移出 9 号位（至少移到 `[10,11]`） $\rightarrow$ `11` 号位被 `M` 占着，必须先挪 `M` 往右！
    - 想把 `N` 往左移出 9 号位（至少移到 `[6,7]`） $\rightarrow$ `6,7` 号位被 `O` 占着，必须先挪 `O` 往左！
  经 Python 穷举验证，全停车场唯一需要挪动 2 辆挡路车才能开出的是 **`I` 号车**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Medium (Double Parked, Germany): Car I (blocked by N; must move O left or M right first to make space for N).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先划掉前面完全没被挡住的 5 辆车（A、D、E、J、Q），重点盯着挤在中间、左右空位都很紧张的 `O` 和 `N` 上方的车！
2. **锦囊 2（画图破案）**：试着把挡在 `H` 和 `I` 前面的 `N` 车往左推或往右推：要放行 `H`，`N` 只要往右滑 **1 格**（占住 J 前面的空位）就够了；那要放行 `I`，`N` 往右滑 1 格够不够？
3. **锦囊 3（列式总结）**：不够！`N` 往右滑 1 格后尾部依然挡在 `I` 前面，再往右就会撞到 `M`；往左又立刻撞到 `O`！所以只有 **`I` 号车**非得先挪走 `M` 或 `O` 再挪 `N`（共 2 辆车）才能出来！

---
question_id: Q-2023-BEBRAS-AU-R2-08
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 8
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Journey to the Hive(Medium)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Journey to the Hive
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 相对视角转向与前进指令编程(海龟绘图)
knowledge_points: [区分原地转向(不移动)与向前走一格, 以机器人自身朝向为准辨析左右转]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 中
cognitive_traps: [把原地左转/右转误当成直接向左/向右平移一格, 转完向后忘记再转正朝向就直接前进]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 相对转向, 指令编程]
---

## 题干
一只机器蜜蜂站在 $3\times 3$ 草地最下面一行正中间，**面朝上方**。最上面一行从左到右分别是**黄色蜂巢（▲）、红色蜂巢（●）、蓝色蜂巢（■）**。

机器蜜蜂能听懂 3 种指令（均以**蜜蜂自己当前面对的方向**为准）：
- 蓝色 `↑`：**前进 1 格**（沿当前朝向走 1 格）；
- 绿色 `↱`：**原地右转** $90^\circ$（站在原地不前进）；
- 紫红 `↰`：**原地左转** $90^\circ$（站在原地不前进）。

请问，下面哪一组 5 步指令能让机器蜜蜂刚好走到**黄色蜂巢（左上角）**？

（英文原题：*Journey to the Hive — Using relative commands forward, turn right, turn left, which command sequence takes the robotic bee to the yellow hive?*）

![机器蜜蜂3x3网格回黄色蜂巢图](./assets/Q-2023-BEBRAS-AU-R2-08.svg)

- (A) 左转 → 前进 → 右转 → 前进 → 前进
- (B) 前进 → 右转 → 左转 → 前进 → 右转
- (C) 前进 → 右转 → 前进 → 左转 → 前进
- (D) 右转 → 前进 → 左转 → 前进 → 左转

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（`↰ → ↑ → ↱ → ↑ → ↑`）
- **严谨验算**：用 `(行, 列, 朝向)` 追踪（行 1–3 从上到下，列 1–3 从左到右，起点 `(3, 2, 上)`，黄色蜂巢在 `(1, 1)`）：
  - **`(A)` `左转 → 前进 → 右转 → 前进 → 前进`**：
    1. 左转：`(3, 2, 左)`；
    2. 前进：`(3, 1, 左)`；
    3. 右转：`(3, 1, 上)`；
    4. 前进：`(2, 1, 上)`；
    5. 前进：**`(1, 1, 上)`（刚好到达黄色蜂巢！）** ✓
  - **`(B)` `前进 → 右转 → 左转 → 前进 → 右转`**：`(3,2,上) → (2,2,上) → (2,2,右) → (2,2,上) → (1,2,上) → (1,2,右)`，停在**红色蜂巢** ✗；
  - **`(C)` `前进 → 右转 → 前进 → 左转 → 前进`**：`(3,2,上) → (2,2,上) → (2,2,右) → (2,3,右) → (2,3,上) → (1,3,上)`，停在**蓝色蜂巢** ✗；
  - **`(D)` `右转 → 前进 → 左转 → 前进 → 左转`**：`(3,2,上) → (3,2,右) → (3,3,右) → (3,3,上) → (2,3,上) → (2,3,左)`，停在**蓝色蜂巢正下方** ✗。
  - 唯一正确答案为 `(A)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Medium, *Journey to the Hive*, Slovakia)：Left, Forward, Right, Forward, Forward takes the bee to the yellow hive.

## CPA 三阶启发锦囊
1. **锦囊 1（先算要走几格）**：起点在第 3 行第 2 列，黄色蜂巢在第 1 行第 1 列——至少要**向左移 1 格**、再**向上移 2 格**，一共需要 **3 次“前进”**！
2. **锦囊 2（数“前进”箭头排错）**：先数一数 4 个选项里各有几个蓝色前进箭头 `↑`：`(B)` 和 `(D)` 都只有 2 个前进，根本走不到左上角！立刻淘汰 `(B)` 和 `(D)`！
3. **锦囊 3（亲身模仿蜜蜂转弯）**：剩下 `(A)` 和 `(C)`，自己当小蜜蜂面朝正前方：黄色蜂巢在你的**左边**还是右边？`(C)` 往右转去了蓝色蜂巢，`(A)` 往左转再去上两格，正好进黄色蜂巢！

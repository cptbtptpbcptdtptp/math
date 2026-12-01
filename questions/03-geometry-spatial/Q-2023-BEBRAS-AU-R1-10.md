---
question_id: Q-2023-BEBRAS-AU-R1-10
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 10
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Building instruction(Medium)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Building instruction
domain: 03-geometry-spatial
skill_id: G1-03-05
archetype: 立体堆叠重力先决依赖检验
knowledge_points: [理解自下而上堆叠的重力支撑依赖, 识别多列可交替建造但同列不可悬空的规则]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1130
reading_load: 中
cognitive_traps: [误以为必须搭完左塔再搭右塔而误判合法交替指令, 忽略灰色三角形必须落在红色方块上方不能凌空放置]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R1-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 堆叠顺序, 前置依赖]
---

## 题干
在河狸王国，起重机按照指令的先后顺序，一次吊起 1 块积木，放到灰色**底座（Base）**上，或者**已经放好的积木正上方**（积木不能凭空悬在半空中）。

左边画出了要建造的**目标积木房子**：底座左边叠着「下红方、上灰三角」；底座右边从下到上叠着「青方、黄方、红方」。

请问，右边的 4 条建造指令中，哪一条**【不能】**搭出左边的房子？

（英文原题：*Building instruction — A crane places blocks in order onto the base or on top of another already-placed block. Which of the building instructions below cannot be used to build the house?*）

![目标积木房子与四条建造指令图](./assets/Q-2023-BEBRAS-AU-R1-10.svg)

- (A) 底座 → 红 → 青 → 黄 → 灰三角 → 红
- (B) 底座 → 青 → 灰三角 → 红 → 黄 → 红
- (C) 底座 → 红 → 青 → 灰三角 → 黄 → 红
- (D) 底座 → 青 → 黄 → 红 → 红 → 灰三角

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`
- **严谨验算**：目标房子的两列从下到上分别为：左列 `[红, 灰三角]`、右列 `[青, 黄, 红]`。建造顺序必须满足两个纵向先决条件：① **至少有 1 块红方先于灰三角**（支撑左列顶部）；② **青 → 黄 → 红**按顺序出现（构成右列）。逐项检验：
  - `(A)` `红(左1) → 青(右1) → 黄(右2) → 灰三角(左2) → 红(右3)`：每块都有底座或下层支撑，合法 ✓；
  - `(B)` `青(右1) → 灰三角(?)`：此时底座上只有青方，**还没有任何红方**，灰三角无法落到红方顶上，必然悬空失败 ✗；
  - `(C)` `红(左1) → 青(右1) → 灰三角(左2) → 黄(右2) → 红(右3)`：合法 ✓；
  - `(D)` `青(右1) → 黄(右2) → 红(右3) → 红(左1) → 灰三角(左2)`：合法 ✓。
  - 因此唯一**不能**搭出目标房子的是 `(B)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Medium, *Building instruction*, Vietnam)：三角形必须在至少一块红方之后放置，故 `底座→青→灰三角→红→黄→红` 不合法。（注：AMT 原版 PDF 印刷时误将该无效选项重复排版了一行，本题严格还原原始 4 选 1 唯一解结构。）

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出题目里加粗的**【不能】**两个字！我们要找的是一条会“把积木挂在半空中”的错误指令。
2. **锦囊 2（找屋顶的靠山）**：看左边的房子——深灰色的**尖顶三角形**坐落在谁的头顶上？如果那块红方块还没放上去，三角形能先放吗？
3. **锦囊 3（逐条扫雷）**：扫一眼 `(A)(B)(C)(D)` 里的灰三角，看看哪一条指令里，**灰三角的前面一块红方块都没有出现**！

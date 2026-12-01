---
question_id: Q-2022-BEBRAS-AU-R2-05
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 5
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Find Animal
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Find Animal
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 二维字母网格固定折线箭头平移匹配(箭头找动物)
knowledge_points: [保持折线箭头形状不变(不旋转)在4×4网格内平移定位, 按箭头起终点及拐点顺次读出5个字母]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 980
reading_load: 低
cognitive_traps: [把箭头旋转或翻转导致误找其他单词, 只看了起终点忽略了拐弯中间经过的字母]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R2-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 二维网格, 图形平移]
---

## 题干
小海狸宾迪喜欢用折线箭头在字母黑板上拼出动物的英文名字。例如在左侧黑板上，把橙色箭头放上去，顺着箭头走过 3 个字母，正好拼出 `FOX`（狐狸）。

现在请把右侧这个**形状固定、不能旋转**的橙色折线箭头（**向右 1 格 → 向下 2 格 → 向右 1 格**，共经过 5 个字母）平移放到右侧 $4\times 4$ 字母黑板上，请问它拼出的是哪一种动物？

（英文原题：*Beaver Bindi can find animal names on the board in class by using arrows. In the picture below, find the name of the animal represented by the arrow next to the table.*）

![字母黑板与折线箭头找动物](./assets/Q-2022-BEBRAS-AU-R2-05.svg)

- (A) MOUSE
- (B) HORSE
- (C) BEAVER
- (D) PANDA
- (E) BEAR

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（**PANDA**，大熊猫）
- **严谨验算**：折线箭头从起点 `(r, c)` 出发依次经过 5 格：`(r, c) → (r, c+1) → (r+1, c+1) → (r+2, c+1) → (r+2, c+2)`，整体高 3 行、宽 3 列。在 $4\times 4$ 字母表（行 `0..3`，列 `0..3`）中只有 **4 个合法放置起点**：
  - 起点 `(0, 0)`：`B → P → A → V → D` = `BPAVD`；
  - 起点 `(0, 1)`：**`P → A → N → D → A` = `PANDA`** ✓！
  - 起点 `(1, 0)`：`E → A → V → E → R` = `EAVER`；
  - 起点 `(1, 1)`：`A → N → D → R → O` = `ANDRO`。
  也可先数长度：箭头恰好经过 5 个字母，立刻淘汰 6 字母的 `BEAVER` 和 4 字母的 `BEAR`，黑板上又没有 `M` 和 `H`，唯一剩下 **`(D) PANDA`**！经 Python 遍历验证无误。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Easy, *Find Animal*, Lithuania): Answer = PANDA.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先数数右侧这个橙色折线箭头一共会踩到几个字母格：起点 1 个、右 1 格、下 2 格、再右 1 格，一共正好 **5 个字母**！（马上就能排除 4 字母和 6 字母的选项哦！）
2. **锦囊 2（画图追踪）**：因为箭头高占 3 排、宽占 3 列，所以箭头的尾巴（起点）只能放在黑板左上角 `2×2` 这 4 个格子（B、P、E、A）里试一试！
3. **锦囊 3（收口检验）**：把箭头尾巴放在第 1 排第 2 个字母 **`P`** 上顺着走一走：`P → 右边 A → 下面 N → 再下面 D → 右边 A`，拼出来正是 **PANDA**！

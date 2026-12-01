---
question_id: Q-2023-BEBRAS-AU-R2-11
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 11
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Pool Party Lockers(Hard)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Pool Party Lockers
domain: 05-number-theory
skill_id: G1-05-02
archetype: 数字前缀树(Trie)位数与位值模糊匹配
knowledge_points: [由树根到叶节点读出完整多位数, 根据位数和已知位值数字锁定唯一匹配钥匙]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1280
reading_load: 高
cognitive_traps: [没数清总位数把 3 位数 791 和 4 位数 7912 混为一谈, 看错顺序把第 1 把和第 3 把钥匙颠倒]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2023-BEBRAS-AU-R2-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 字典树Trie, 多位数位值]
---

## 题干
河狸们去参加泳池派对，把各自储物柜的编号纸和钥匙交给老河狸保管。老河狸把所有柜号拆成一位一位的数字，画成了一棵**钥匙密码树**（从最左边的黑点出发，顺着箭头把经过的数字连起来，就是这把钥匙对应的柜号；例如 `2 → 4 → 3` 连着紫六边形钥匙，说明紫六边形钥匙对应 **243** 号柜）。

晚上编号纸不小心沾了水，有些数字糊掉了（用 `X` 表示模糊看不清的 1 位数字）。已知有三个柜子的模糊编号按顺序是：**`73X`、`24XX`、`7X1X`**。

请问，下面哪一组钥匙按顺序正好对应这三个储物柜？

（英文原题：*Pool Party Lockers — Follow the digit Trie from the black dot to each key. Knowing that the keys for locker numbers `73X`, `24XX`, `7X1X` are arranged in order, which set of keys is correct?*）

![老河狸的储物柜钥匙密码树与四组钥匙选项图](./assets/Q-2023-BEBRAS-AU-R2-11.svg)

- (A) 橙菱形、绿方、青三角
- (B) 蓝五边形、橙菱形、绿方
- (C) 紫六边形、橙菱形、绿方
- (D) 红圆、绿方、青三角

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（橙菱形、绿方、青三角）
- **严谨验算**：先从黑点出发顺箭头完整读出 6 把钥匙对应的柜号（字典树 / 前缀树 Trie）：
  - 红圆钥匙 = `791`（3 位数）
  - 青三角钥匙 = `7912`（4 位数）
  - 橙菱形钥匙 = `733`（3 位数）
  - 蓝五边形钥匙 = `732`（3 位数）
  - 绿方钥匙 = `2451`（4 位数）
  - 紫六边形钥匙 = `243`（3 位数）
- 再按位数和已知数字逐个匹配三个模糊柜号：
  1. 第 3 个柜号 **`7X1X`**（4 位数，第 1 位是 `7`，第 3 位是 `1`）：6 把钥匙里以 7 开头的 4 位数只有 `7912`（**青三角钥匙**）！
  2. 第 2 个柜号 **`24XX`**（4 位数，前两位 `24`）：以 24 开头的 4 位数只有 `2451`（**绿方钥匙**）！
  3. 第 1 个柜号 **`73X`**（3 位数，前两位 `73`）：可以是 `733`（**橙菱形钥匙**）或 `732`（蓝五边形钥匙）。
- 核对四个选项：只有 **`(A)`（橙菱形 733、绿方 2451、青三角 7912）** 三个位置全部匹配（注意 `(D)` 第 1 把是红圆 `791`，第二位是 `9` 不是 `3`，错！），选 `(A)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Hard, *Pool Party Lockers*, Pakistan)：Orange diamond (733), Green square (2451), Teal triangle (7912) -> `(A)`.

## CPA 三阶启发锦囊
1. **锦囊 1（先把 6 把钥匙的号码全写出来）**：从黑点出发顺着箭头一直走到每把钥匙，把 6 个柜号写在钥匙旁边：`791、7912、733、732、2451、243`！
2. **锦囊 2（数清有几个 X = 几位数）**：先看最挑剔的两个 4 位数：`24XX` 是 24 开头的 4 位数，只能是谁？`7X1X` 是 7 开头的 4 位数，只能是谁？
3. **锦囊 3（核对第一把钥匙）**：后两把锁定为「绿方、青三角」后，只剩 `(A)` 和 `(D)`！再查第一把 `73X`（前两位必须是 73）：橙菱形是 733，红圆是 791，答案秒定 `(A)`！

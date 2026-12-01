---
question_id: Q-2024-BEBRAS-AU-R2-09
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 9
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Travel by Coin
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Travel by Coin
domain: 02-word-problems
skill_id: G1-02-04
archetype: 有限状态自动机(DFA)分步流程图追踪(抛硬币跳石头)
knowledge_points: [按输入字符序列逐步追踪状态转移有向图, 识别循环回起点的子序列简化追踪]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1210
reading_load: 中
cognitive_traps: [看到路过终点石头就中途停下，忘记必须把整串硬币全部抛完, 把石头间双向相反箭头看反(如 1→起点 和 起点→1)]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2024-BEBRAS-AU-R2-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 流程图追踪, 自动机DFA]
---

## 题干
小海狸弗利珀站在河里左上角的**起点**石头上，他每抛一次硬币，就按结果顺着对应的箭头跳到下一块石头（正面记作 `H`、反面记作 `T`）。

例如图中蓝色箭头所示：如果他依次抛出 `THHH`，就会沿着 `起点 → 2 → 3 → 终点 → 1` 跳动，最后停在 1 号石头上。

请问下面哪一串硬币结果，能让弗利珀在**抛完所有硬币后正好停在最右边的「终点」石头**上？

（英文原题：*Which coin sequence would result in Flipper ending his journey at the empty stone all the way on the right, assuming he starts at his start stone?*）

![抛硬币跳石头状态转移图](./assets/Q-2024-BEBRAS-AU-R2-09.svg)

- (A) `TTHTHHT`
- (B) `HTHHHT`
- (C) `TTTHTTHH`
- (D) `THTTHTTHT`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（`TTTHTTHH`）
- **严谨验算**：先用**逆向窍门**一眼看清终点入口：只有从 `3` 抛出 **`H`** 才能跳到 `终点`！所以整串的**最后一个字母必须是 `H`**！
  - 观察 4 个选项的末位字母：(A) 末位是 `T`，(B) 末位是 `T`，(D) 末位是 `T`，**只有 `(C)` 末位是 `H`**！
  为了 100% 严谨，我们把 4 个选项全部从 `起点` 顺推验证一遍：
  - **(A) `TTHTHHT`**：`起点 -T→ 2 -T→ 4 -H→ 2 -T→ 4 -H→ 2 -H→ 3 -T→ 起点`（停在起点）；
  - **(B) `HTHHHT`**：`起点 -H→ 1 -T→ 3 -H→ 终点 -H→ 1 -H→ 起点 -T→ 2`（停在 2）；
  - **(C) `TTTHTTHH`**：`起点 -T→ 2 -T→ 4 -T→ 5 -H→ 3 -T→ 起点`（前 5 步回到起点！）` -T→ 2 -H→ 3 -H→ 终点`（**正好停在终点**！）；
  - **(D) `THTTHTTHT`**：每 3 步 `THT` 都把人送回起点（`起点→2→3→起点`），重复 3 次仍停在起点。
  因此唯一正确答案为 **`(C)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-IE-04 Travel by Coin): Answer = C (TTTHTTHH = TTTHT loop back to start + THH to finish).

## CPA 三阶启发锦囊
1. **锦囊 1（神级逆推捷径！）**：先别急着从头一步步跳！直接盯着最右边的**终点石头**，看看哪一条箭头能跳进去？只有从 `3` 出发标着 **`H`** 的箭头！
2. **锦囊 2（一眼锁定末位）**：既然最后一步一定要抛到 `H` 才能跳进终点，那整串字母的**最后一个字母**必须是 `H`！快扫一眼 A、B、C、D 的最后一个字母！
3. **锦囊 3（顺推验算确认）**：只有 (C) `TTTHTTHH` 以 `H` 结尾！用手指跟着跳一遍：`起→2→4→5→3→起→2→3→终点`，稳稳命中！

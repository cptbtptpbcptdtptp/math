---
question_id: Q-2022-BEBRAS-AU-R1-07
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 7
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Necklaces
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Necklaces
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 分隔符拆串与摩斯式双珠编码破译(名字手链密码)
knowledge_points: [用分隔符将编码串按字母切段, 对照已知单词查出每个字母编码再重拼目标词]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1090
reading_load: 中
cognitive_traps: [忘记黄星是分隔符而把它算进字母珠子里, 把 N(圆+三角) 和 A(三角+圆) 的前后顺序看反误选(D)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 密码编码, 分隔符解码]
---

## 题干
小海狸 Anna、Bella 和 Lena 用珠子串手链来拼出自己的英文名字。
每个英文字母都由一小组**紫色三角形（▲）和蓝色圆珠（●）**表示，相邻两个字母之间用一颗**黄色五角星（★）**隔开。

图中上方已经给出了 **Anna** 和 **Bella** 做好的手链。请问下面哪一条是 **Lena** 做的手链？

（英文原题：*Beavers Anna, Bella and Lena made bracelets to spell out their names. They used different patterns of just two types of bead for each letter, and star beads to separate the letters. Which bracelet did Lena make?*）

![Anna和Bella的名字手链与Lena的四个候选手链](./assets/Q-2022-BEBRAS-AU-R1-07.svg)

- (A) 手链 A
- (B) 手链 B
- (C) 手链 C
- (D) 手链 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（`▲●▲▲ ★ ▲ ★ ●▲ ★ ▲●`）
- **严谨验算**：用黄星 `★` 把两条已知手链切分成单个字母：
  - **A - N - N - A** = `▲●` ★ `●▲` ★ `●▲` ★ `▲●` $\Rightarrow$ **`A = ▲●`**，**`N = ●▲`**；
  - **B - E - L - L - A** = `●▲▲▲` ★ `▲` ★ `▲●▲▲` ★ `▲●▲▲` ★ `▲●` $\Rightarrow$ **`B = ●▲▲▲`**，**`E = ▲`**，**`L = ▲●▲▲`**（末尾 `A = ▲●` 吻合验证！）。
  - 拼出 **L - E - N - A**：`▲●▲▲` ★ `▲` ★ `●▲` ★ `▲●`！
  - 核对四个选项：`(A)` 为 `LENA` ✓；`(B)` 开头为 `●▲▲▲` 是 `BENA` ✗；`(C)` 开头为 `●▲` 是 `NENA` ✗；`(D)` 末尾两字母顺序颠倒为 `LEAN` ✗。经 Python 独立解码验证，唯一正确为 **`(A)`**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Medium, *Necklaces*, Slovakia): Answer = top-left bracelet (L-E-N-A).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先把黄色五角星 ★ 当成“小剪刀”，把 Anna 和 Bella 的手链一段一段剪开，正好分别对应 4 个字母和 5 个字母！
2. **锦囊 2（画图追踪）**：从 **Bella** 里的第 2、3 段直接读出 `E = ▲`、`L = ▲●▲▲`；再从 **Anna** 里读出 `A = ▲●`、`N = ●▲`！
3. **锦囊 3（收口检验）**：把 `L-E-N-A` 的四段珠子按顺序拼起来，注意最后两个字母 **N 是圆在前、A 是三角在前**，千万别和 (D) 弄反啦！

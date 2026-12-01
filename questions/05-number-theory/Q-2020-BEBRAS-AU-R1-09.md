---
question_id: Q-2020-BEBRAS-AU-R1-09
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 9
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Gears in Motion
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Gears in Motion
domain: 05-number-theory
skill_id: G1-05-01
archetype: 啮合齿轮转向奇偶不变量推理(转动齿轮)
knowledge_points: [相邻啮合齿轮转向相反, 单双数奇偶不变量快速判别]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1200
reading_load: 低
cognitive_traps: [只凭齿轮大小猜测，以为大齿轮就能改变转向规律, 数转向时把 A 或 B 算重，导致单双数判断相反]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2020-BEBRAS-AU-R1-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 奇偶不变量, 齿轮转向]
---

## 题干
图中绿色齿轮 **A** 沿**顺时针**方向转动，我们希望在 A 和橙色齿轮 **B** 之间放进一组相互咬合的青色齿轮，让 B 沿着与 A **相反（逆时针）**的方向转动。

请问应该把下面**哪一组齿轮**放到 A 和 B 之间？

（英文原题：*When green gear A turns clockwise, orange gear B must turn in the opposite direction. Which set of gears should be inserted between A and B?*）

![齿轮A与B及4组备选中间齿轮](./assets/Q-2020-BEBRAS-AU-R1-09.svg)

- (A) 2 个齿轮组
- (B) 3 个齿轮组
- (C) 5 个齿轮组
- (D) 1 个大齿轮

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（2 个齿轮组）
- **严谨验算**：两个相互咬合的齿轮转动方向**一定相反**（顺 $\leftrightarrow$ 逆交替变化），与齿轮大小无关：
  - 插入 **1** 个大齿轮：`A(顺) → ①(逆) → B(顺)`（同向 ✗）；
  - 插入 **2** 个齿轮：`A(顺) → ①(逆) → ②(顺) → B(逆)`（**反向 ✓**）；
  - 插入 **3** 个齿轮：`A(顺) → 逆 → 顺 → 逆 → B(顺)`（同向 ✗）；
  - 插入 **5** 个齿轮：`A(顺) → 逆 → 顺 → 逆 → 顺 → 逆 → B(顺)`（同向 ✗）。
  **奇偶不变量规律**：中间放入**双数（偶数）**个依次咬合的齿轮时，A 与 B 转向相反；放入**单数（奇数）**个齿轮时，A 与 B 转向相同。四个选项中只有 **`(A)` 2 个齿轮**是双数！
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Hard (Gears in Motion, United Kingdom): The block of two gears is required (all odd numbers of gears turn B in the same direction as A).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：记住齿轮的小秘密：紧紧咬在一起的两个齿轮，一个顺时针转，另一个一定**逆时针**转，而且跟齿轮是大是小完全没关系！
2. **锦囊 2（画图破案）**：把齿轮排成一排，从 A 开始轮流喊“顺、逆、顺、逆……”：A 是“顺”，如果中间只放 1 个大齿轮，那中间是“逆”，轮到 B 就又变成“顺”了！
3. **锦囊 3（列式总结）**：想要 B 喊到“逆”，中间必须放**双数**个齿轮（2 个：`A顺 → 1逆 → 2顺 → B逆`），看看 4 个选项里哪一个是双数，直接选 (A)！

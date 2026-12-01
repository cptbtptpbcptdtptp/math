---
question_id: Q-2022-BEBRAS-AU-R1-05
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 5
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Orange Juice
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Orange Juice
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 左右邻项大小双条件与逻辑筛选(橙汁瓶比多少)
knowledge_points: [理解紧邻左瓶更少且紧邻右瓶更多(左<中<右), 端点1号和10号无左或右邻项直接排除]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 990
reading_load: 低
cognitive_traps: [忽略‘同时满足左右两个条件’把只要左边少或只要右边多的瓶子都算进去, 忘记1号没有左邻、10号没有右邻]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 双条件筛选, 大小比较]
---

## 题干
海狸们在玩一个逻辑小游戏。桌上一字排开 10 瓶橙汁（编号 1 到 10），小海狸卡迈勒只有在一瓶橙汁**同时满足下面两个条件**时，才能喝这一瓶：
1. 紧挨着它**左边**的那一瓶，橙汁比它**少**；
2. 紧挨着它**右边**的那一瓶，橙汁比它**多**。

请问卡迈勒能喝哪几号瓶子里的橙汁？

（英文原题：*Beaver Kamal can drink from a bottle when: A) there is a bottle with less juice immediately to the left of this bottle, and B) there is a bottle with more juice immediately to the right of this bottle. Which bottles can Kamal drink from?*）

![十瓶不同液面高度的橙汁](./assets/Q-2022-BEBRAS-AU-R1-05.svg)

- (A) 4 号和 5 号
- (B) 4 号和 7 号
- (C) 3 号、4 号和 7 号
- (D) 4 号、7 号和 9 号

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（4 号和 7 号）
- **严谨验算**：两条件合起来就是要求该瓶与左右紧邻三瓶呈**严格递增阶梯**（`左瓶 < 自己 < 右瓶`）。读取 1～10 号瓶刻度高度依次为 `[1, 8, 2, 3, 4, 2, 6, 7, 3, 8]`：
  - 1 号无左邻、10 号无右邻 $\Rightarrow$ 均不符合；
  - 2 号（8）：右邻 3 号更少 ✗；
  - 3 号（2）：左邻 2 号更多 ✗；
  - **4 号（3）**：左邻 3 号（2）更少 ✓，右邻 5 号（4）更多 ✓ $\Rightarrow$ **符合！**
  - 5 号（4）：右邻 6 号（2）更少 ✗；
  - 6 号（2）：左邻 5 号（4）更多 ✗；
  - **7 号（6）**：左邻 6 号（2）更少 ✓，右邻 8 号（7）更多 ✓ $\Rightarrow$ **符合！**
  - 8 号（7）：右邻 9 号（3）更少 ✗；
  - 9 号（3）：左邻 8 号（7）更多 ✗。
  经 Python 逐项验算，只有 **4 号和 7 号**符合，选 **`(B)`**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Medium, *Orange Juice*, Uruguay): Answer = Bottles 4 and 7.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：把两个条件合起来想一想：“左边比它低、右边比它高”，说明它和左右邻居刚好排成一个**往上爬的小楼梯**！
2. **锦囊 2（画图追踪）**：先排除两头：1 号左边没瓶子，10 号右边没瓶子，肯定不行！再把剩下的瓶子从 2 号到 9 号挨个看左右邻居。
3. **锦囊 3（收口检验）**：3 号、4 号、5 号像楼梯一样越往右越高，所以中间的 **4 号**行；6 号、7 号、8 号也越往右越高，所以中间的 **7 号**也行！其他瓶子都不是爬楼梯中间那格！

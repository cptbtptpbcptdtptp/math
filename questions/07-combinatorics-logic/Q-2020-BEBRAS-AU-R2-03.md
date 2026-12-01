---
question_id: Q-2020-BEBRAS-AU-R2-03
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 3
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Laughing Beavers
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Laughing Beavers
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 真假话矛盾排除推理(大笑的海狸)
knowledge_points: [枚举真假组合排矛盾, 互补条件等价联动推理]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 低
cognitive_traps: [误以为“至少有一人没说真话”意味着恰好只有一人说假话，其实两人说的刚好是同一件事，同真同假]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 真假话逻辑, 反证排除]
---

## 题干
两只小海狸在树下相遇，其中一只为**男孩**，一只为**女孩**；并且**一人穿着黄色衣服，一人穿着红色衣服**。
- 男孩说：“我穿着**黄色**衣服。”
- 女孩说：“我穿着**红色**衣服。”

说完他们俩都哈哈大笑起来，因为他们之中**至少有 1 个人没有说真话**！

请问，**哪一只海狸穿着红色衣服**？

（英文原题：*One is a boy, one is a girl; one wears yellow, one wears red. Boy: 'I'm wearing yellow.' Girl: 'I'm wearing red.' At least one isn't telling the truth. Which beaver is wearing the red shirt?*）

![树下大笑的两只海狸](./assets/Q-2020-BEBRAS-AU-R2-03.svg)

- (A) 男孩
- (B) 女孩

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（男孩）
- **严谨验算**：因为两人必然**一黄一红**，只有两种穿衣情况，直接检验：
  - **情况 1：男孩穿黄、女孩穿红** $\rightarrow$ 男孩说真话、女孩也说真话（两人全都说了真话！），与“至少有 1 人没说真话”**矛盾**，排除！
  - **情况 2：男孩穿红、女孩穿黄** $\rightarrow$ 男孩说假话、女孩也说假话（两人都没说真话，满足“至少有 1 人没说真话”！），**完全成立**。
  （注：不可能一真一假，否则两人都会穿同一种颜色。）因此穿红色衣服的一定是 **`(A)` 男孩**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Easy (Laughing Beavers, USA): The boy (both statements must be false).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：两个人衣服颜色一定不一样（一红一黄），所以总共就只有 **2 种**可能的穿法，咱们一个个试！
2. **锦囊 2（画图破案）**：先试试“男孩穿黄、女孩穿红”：如果真是这样，那男孩说的和女孩说的就**全都成了真话**，违背了“至少有一人没说真话”！
3. **锦囊 3（列式总结）**：既然这种穿法不行，那就只能是另一种穿法——**男孩穿红、女孩穿黄**（两人都开了玩笑说反话），所以穿红衣的是男孩，选 (A)！

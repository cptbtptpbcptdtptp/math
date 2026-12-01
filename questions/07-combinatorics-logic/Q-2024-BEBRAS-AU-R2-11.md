---
question_id: Q-2024-BEBRAS-AU-R2-11
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 11
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Favourite Drinks
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Favourite Drinks
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 双日集合交集与差集消元逻辑推理(自动售货机饮料)
knowledge_points: [从两天都上班的人锁定两集合的公共交集, 用集合减法(差集)推出其余两人的专属编号]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1190
reading_load: 中
cognitive_traps: [不知道先找两天都上班的公共人物纳比尔而盲目乱猜, 漏掉9个饮料中某一个编号或把周一和周二的人名对应反]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 集合交集, 逻辑消元]
---

## 题干
达米安、纳比尔和茉莉总是在公司的自动售货机里买自己最喜欢的饮料。售货机共有 **1 到 9 号**共 9 种饮料，三个人最喜欢的饮料**互不相同，每人恰好各有 3 种**，而且他们上班那天一定会把自己喜欢的 3 种饮料全买一遍。

- **周一**只有**达米安和纳比尔**上班，两人一共买了：`1, 2, 3, 5, 8, 9` 号饮料；
- **周二**只有**纳比尔和茉莉**上班，两人一共买了：`1, 4, 5, 6, 7, 9` 号饮料。

请问**达米安、纳比尔、茉莉**每人最喜欢的 3 种饮料编号分别是多少？

（英文原题：*Each of them has three favourites from the numbered nine options. Monday (Damian & Nabil): 1,2,3,5,8,9. Tuesday (Nabil & Jasmine): 1,4,5,6,7,9. What drinks are their favourites?*）

![自动售货机饮料推理表](./assets/Q-2024-BEBRAS-AU-R2-11.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`达米安：2, 3, 8`；`纳比尔：1, 5, 9`；`茉莉：4, 6, 7`
- **严谨验算**：**集合交集突破口**：观察周一和周二上班的名单，**只有纳比尔两天都上班了**！
  1. **求交集锁纳比尔**：找出周一 `{1, 2, 3, 5, 8, 9}` 与周二 `{1, 4, 5, 6, 7, 9}` **重复出现**的饮料编号，正好有 3 个：**`1, 5, 9`** $\Rightarrow$ 这就是**纳比尔**最喜欢的 3 种饮料！
  2. **周一扣减得达米安**：从周一的 `{1, 2, 3, 5, 8, 9}` 中去掉纳比尔的 `{1, 5, 9}`，剩下 **`2, 3, 8`** $\Rightarrow$ **达米安**的最爱！
  3. **周二扣减得茉莉**：从周二的 `{1, 4, 5, 6, 7, 9}` 中去掉纳比尔的 `{1, 5, 9}`，剩下 **`4, 6, 7`** $\Rightarrow$ **茉莉**的最爱！
  检验：`{1,5,9} ∪ {2,3,8} ∪ {4,6,7} = {1..9}`，不重不漏，完全唯一！
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-UA-02 Favourite Drinks): Nabil = {1,5,9}, Damian = {2,3,8}, Jasmine = {4,6,7}.

## CPA 三阶启发锦囊
1. **锦囊 1（找“大忙人”）**：看看周一和周二这两天，**哪一个人两天都去上班了**？对，是**纳比尔**！
2. **锦囊 2（圈出重复编号）**：既然纳比尔两天都买了自己喜欢的 3 种饮料，那么在周一和周二的清单里**同时出现两次**的 3 个号码，一定都是纳比尔的！快把它们圈出来！
3. **锦囊 3（划掉已知得其余）**：圈出共同的 `1、5、9` 给纳比尔后，周一剩下的 `2、3、8` 全归达米安，周二剩下的 `4、6、7` 全归茉莉！

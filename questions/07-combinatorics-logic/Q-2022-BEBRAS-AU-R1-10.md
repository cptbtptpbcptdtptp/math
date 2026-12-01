---
question_id: Q-2022-BEBRAS-AU-R1-10
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 10
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Preferences
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Preferences
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 冲突志愿最优化配对分配(海狸选原木)
knowledge_points: [识别第一志愿冲突对并分类讨论, 在全部合法分配中求第一志愿满足数最大解]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1160
reading_load: 中
cognitive_traps: [把斑点木分给蓝框海狸导致粉框和绿框同时抢圆叶木而只剩1个或0个第一志愿, 忘记规则2‘每人分到的必须是自己的第1或第2志愿’]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 最优匹配, 分类讨论]
---

## 题干
三只小海狸（粉框、绿框、蓝框）各想要一根原木（尖叶木、圆叶木、斑点木，每根只能分给 1 只海狸）。它们在右图写下了各自的**第 1 志愿（1:）和第 2 志愿（2:）**。

它们商量好两条分配规则：
1. 尽量让**拿到第 1 志愿的海狸数量最多**；
2. 每只海狸拿到的原木，**必须是它的第 1 志愿或第 2 志愿**（不能拿没写进志愿的木头）。

请问按这两条规则，**粉框、绿框、蓝框**三只海狸分别应该分到哪一根原木？

（英文原题：*Three beavers each want a log. Rules: 1. Get the highest number of first choices possible. 2. No one should get a stick that isn't either their first or second choice. Which beaver gets which log?*）

![三根原木与三只海狸的第一第二志愿](./assets/Q-2022-BEBRAS-AU-R1-10.svg)

- (A) 粉框=斑点木，绿框=圆叶木，蓝框=尖叶木
- (B) 粉框=圆叶木，绿框=斑点木，蓝框=尖叶木
- (C) 粉框=圆叶木，绿框=尖叶木，蓝框=斑点木
- (D) 粉框=尖叶木，绿框=圆叶木，蓝框=斑点木

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（粉框=斑点木，绿框=圆叶木，蓝框=尖叶木）
- **严谨验算**：三只海狸的（第 1 志愿，第 2 志愿）分别是：
  - 粉框海狸：（斑点木，圆叶木）；
  - 绿框海狸：（圆叶木，斑点木）；
  - 蓝框海狸：（斑点木，尖叶木）。
  观察所有 3 根木头的合法分配：
  1. 粉框和蓝框的第 1 志愿都是**斑点木**，不可能同时满足，因此最多只能有 **2 只海狸拿到第 1 志愿**；
  2. 注意**只有蓝框海狸**把**尖叶木**写进了志愿（粉框和绿框的志愿里都没有尖叶木！），根据规则 2，**尖叶木只能分给蓝框海狸**（蓝框拿第 2 志愿）；
  3. 剩下斑点木和圆叶木分给粉框和绿框：粉框拿斑点木（第 1 志愿）、绿框拿圆叶木（第 1 志愿），刚好满足 **2 个第 1 志愿**且全部合规！
  经 Python 穷举全部 $3!=6$ 种分配方案，满足规则 2 的方案共有 2 种（`A` 满足 2 个第 1 志愿，`B` 满足 0 个第 1 志愿），最优解**唯一为 `(A)`**！
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Hard, *Preferences*, Germany): Answer = Pink→Spotted, Green→Round-leaf, Blue→Pointed-leaf (2 first choices + 1 second choice).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：别急着抢斑点木！先找一根**最冷门的木头**：看看“尖叶木”，三只海狸里到底有谁把它写进了志愿单？
2. **锦囊 2（画图追踪）**：只有**蓝框海狸**的第 2 志愿里有尖叶木！粉框和绿框都不要尖叶木，如果尖叶木不给蓝框，就没人能按规则拿它啦！
3. **锦囊 3（收口检验）**：把尖叶木分给蓝框海狸后，剩下的斑点木给粉框、圆叶木给绿框，两只都拿到第 1 志愿，这就是最棒的唯一方案！

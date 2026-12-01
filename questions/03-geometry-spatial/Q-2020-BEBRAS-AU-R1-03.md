---
question_id: Q-2020-BEBRAS-AU-R1-03
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 3
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Rubbish Robot
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Rubbish Robot
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 最近邻贪心路线距离比较(扫地机器人)
knowledge_points: [两点间距离目测与比较, 最近邻贪心算法逐步追踪]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 低
cognitive_traps: [只从机器人初始位置看哪件最远，忘了机器人每捡完一件就会站到新位置再找最近的一件, 漏掉已经捡走的垃圾，重复走回头路]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R1-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 最近邻贪心, 距离比较]
---

## 题干
草地上有一台扫地机器人和 8 件垃圾（苹果核、橙色纸杯、红褐铁罐、白色纸巾各 2 件）。

机器人的工作规则非常简单：每次都直线走向**离自己当前位置最近**的那一件垃圾并捡起来，接着从**新位置**再找剩下垃圾中最近的一件，一直重复直到把 8 件垃圾全部捡完。

请问机器人**最后一件**捡起来的是哪一种垃圾？

（英文原题：*A robot picks up rubbish. The robot moves to the closest piece of rubbish and picks it up. It then moves to the next closest piece of rubbish and picks that up, until all rubbish is picked up. Which type of rubbish will the robot pick up last?*）

![草地上的扫地机器人与8件垃圾](./assets/Q-2020-BEBRAS-AU-R1-03.svg)

- (A) 苹果核
- (B) 橙色纸杯
- (C) 红褐铁罐
- (D) 白色纸巾

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（橙色纸杯）
- **严谨验算**：从机器人起点出发，每一步严格计算到剩余各垃圾的欧氏距离（每一步最近与次近之比均 $\ge 1.41$ 倍，毫无歧义），顺次捡起：
  1. 起点 $\rightarrow$ **中间偏左的橙色纸杯**（第 1 件）；
  2. $\rightarrow$ **中间偏左的红褐铁罐**（第 2 件）；
  3. $\rightarrow$ **正中偏右的苹果核**（第 3 件）；
  4. $\rightarrow$ **右下方白色纸巾**（第 4 件）；
  5. $\rightarrow$ **最右侧红褐铁罐**（第 5 件）；
  6. $\rightarrow$ **最上方中间的苹果核**（第 6 件）；
  7. $\rightarrow$ **左上角白色纸巾**（第 7 件）；
  8. $\rightarrow$ **左下角橙色纸杯**（第 8 件，最后一件！）。
  因此最后捡起的是**橙色纸杯**，对应 **`(B)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Easy (Rubbish Robot, Germany): The type of rubbish picked up last is a paper cup (bottom-left).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：记住机器人不会瞬移回起点！它每捡起一件垃圾，就**站在那件垃圾的位置**，再寻找剩下垃圾里离它最近的一件。
2. **锦囊 2（画图破案）**：拿笔一边连线一边给捡过的垃圾标上 `1、2、3…`：先从左边排成一横排的 纸杯(1) → 铁罐(2) → 苹果核(3) 开始，接着往右下角纸巾(4) 绕一个逆时针大圈！
3. **锦囊 3（列式总结）**：绕到最上面的苹果核(6) 和左上角纸巾(7) 时，草地上就只剩下孤零零蹲在左下角的那一只橙色纸杯啦，稳稳选 (B)！

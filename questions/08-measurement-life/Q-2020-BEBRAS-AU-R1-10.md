---
question_id: Q-2020-BEBRAS-AU-R1-10
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 10
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Meal Planning
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Meal Planning
domain: 08-measurement-life
skill_id: G1-08-03
archetype: 总时间上限约束与假命题排除(午餐盒搭配)
knowledge_points: [两项时间求和对比上限, 条件命题真假判断]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1060
reading_load: 中
cognitive_traps: [漏看题目问的是“哪一句话是**错误**的”, 没理解 (A) 句里“不能带三明治”是真话（因为20+15=35超过30分钟）]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R1-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 时间统筹, 约束判断]
---

## 题干
拉朱每天带两个饭盒去学校：一个装**午饭**，另一个装**课间点心**。他早上只有 **30 分钟**时间准备这两个饭盒（两道食物的准备时间加起来**不能超过 30 分钟**）。每种可选食物的准备时间见下图。

请问下面哪一句话是**错误**的？

（英文原题：*Raju only has 30 minutes to prepare both lunchboxes. Which one of the following statements is false?*）

![6种食物的准备时间表](./assets/Q-2020-BEBRAS-AU-R1-10.svg)

- (A) 如果拉朱午饭带印度烤饼，他就不能再带三明治当点心。
- (B) 如果拉朱午饭带油煎饼，他只能带脆米沙拉当点心。
- (C) 如果拉朱午饭带米饭，他可以带炒米片当点心。
- (D) 如果拉朱午饭带米饭，他可以带三明治或者脆米沙拉当点心。

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（如果拉朱午饭带米饭，他可以带炒米片当点心——这句话是错的）
- **严谨验算**：把每句话对应的两道食物准备时间相加，与上限 **30 分钟**比较：
  - **(A)** 印度烤饼（20）+ 三明治（15）$= 35 > 30$，确实**不能**一起带 $\rightarrow$ 这句话**正确**；
  - **(B)** 油煎饼（20），剩余时间 $30 - 20 = 10$ 分钟，所有食物中只有脆米沙拉恰好是 10 分钟（其余都要 15 或 20 分钟），确实**只能**带脆米沙拉 $\rightarrow$ 这句话**正确**；
  - **(C)** 米饭（15）+ 炒米片（20）$= 35 > 30$，超时了，**不可以**一起带 $\rightarrow$ 这句话**错误**！
  - **(D)** 米饭（15）+ 三明治（15）$= 30 \le 30$，米饭（15）+ 脆米沙拉（10）$= 25 \le 30$，两种都可以 $\rightarrow$ 这句话**正确**。
  因此唯一错误的是 **`(C)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Hard (Meal Planning, India): 'If Raju packs Rice for lunch, he can pack Poha for his snack' is false (15 + 20 = 35 > 30 min).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先圈出总时间红线：**最多 30 分钟**，再圈出问题要抓的是“**错误**”的那一句话！
2. **锦囊 2（画图破案）**：把每句话里提到的两种食物分钟数写出来做加法：注意 (A) 说“不能带”，算出来超时正好说明 (A) 没说谎哦！
3. **锦囊 3（列式总结）**：算一算 (C)：米饭 15 分钟 + 炒米片 20 分钟 = 35 分钟，早就超过 30 分钟啦，所以说“可以带”是错的，选 (C)！

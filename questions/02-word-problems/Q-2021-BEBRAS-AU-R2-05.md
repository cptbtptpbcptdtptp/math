---
question_id: Q-2021-BEBRAS-AU-R2-05
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 5
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Calendar
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Calendar
domain: 02-word-problems
skill_id: G1-02-04
archetype: 嵌套时间偏移量逆推星期几(日历倒推)
knowledge_points: [将多层‘前一天/几天前’转化为数轴偏移量, 先推今天再加1求明天避免答非所问]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 970
reading_load: 低
cognitive_traps: [算出今天是星期三后忘记题目问的是‘明天’而误选(D)星期三, 把‘三天前的前一天’算成2天前或3天前，漏掉还要再往前退1天]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2021-BEBRAS-AU-R2-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 逆向还原, 星期推算]
---

## 题干
已知：**三天前的前一天，是星期日的前一天。**

请问：**明天**是星期几？

（英文原题：*The day before, three days ago, was the day before Sunday. Which day will tomorrow be?*）

![星期循环参考条与题意卡片](./assets/Q-2021-BEBRAS-AU-R2-05.svg)

- (A) 星期一 (Monday)
- (B) 星期日 (Sunday)
- (C) 星期四 (Thursday)
- (D) 星期三 (Wednesday)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（星期四 / Thursday）
- **严谨验算**：把两句绕口的话一步步翻译成清晰的天数：
1. **先翻译后半句**：“星期日的前一天”就是 **星期六**；
2. **再翻译前半句**：“三天前的前一天” = 往前退 3 天，再往前退 1 天 = **4 天前**；
3. 也就是说，**4 天前是星期六**！从星期六往后顺数 4 天找到**今天**：
   - 3 天前：星期日；
   - 2 天前：星期一；
   - 昨天（1 天前）：星期二；
   - **今天：星期三**；
4. 最后看清问题问的是**明天**：星期三的后一天是 **`星期四`**，选 **`(C)`**！
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Calendar, Latvia): Answer = Thursday (4 days ago = Saturday -> today = Wednesday -> tomorrow = Thursday).

## CPA 三阶启发锦囊
1. **锦囊 1（拆开两半句）**：先把“星期日的前一天”换成简单词——那就是**星期六**！再想“三天前的前一天”是几天前？（往前数 3 天再退 1 天 = **4 天前**！）
2. **锦囊 2（顺着往后数）**：既然 4 天前是星期六，掰手指往后数 4 天：星期日、星期一、星期二、**星期三**——原来**今天**是星期三！
3. **锦囊 3（防陷阱复核）**：千万别急着选星期三！再读一遍问题：问的是**明天**是星期几？星期三的明天是**星期四**，选 `(C)`！

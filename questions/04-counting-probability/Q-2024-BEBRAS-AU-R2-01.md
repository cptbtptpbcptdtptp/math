---
question_id: Q-2024-BEBRAS-AU-R2-01
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 1
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Friendly Aliens
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Friendly Aliens
domain: 04-counting-probability
skill_id: G1-04-03
archetype: 双属性交叉筛选统计(数友好的外星人)
knowledge_points: [同时核对“2只手臂”与“2条腿”两个条件, 防漏数举起的手臂与多出的第3条腿]
grade_band: [G1上]
difficulty_star: 1★
difficulty_score: 860
reading_load: 低
cognitive_traps: [漏看4号紫色外星人有3条腿而误选4, 没认出3号绿色外星人举过头顶的是2只手臂而误选2]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2024-BEBRAS-AU-R2-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 分类统计, 双条件筛选]
---

## 题干
爱丽丝看到一艘飞碟降落，走下来 5 个友好的外星人。她想数一数其中有几个长得像人类——只有同时满足下面**两个条件**的外星人才会被她数进去：
- 长着 **2 只手臂**；
- 长着 **2 条腿**。

请问爱丽丝一共会数出几个外星人？

（英文原题：*Alice spots a spaceship that has dropped off five friendly aliens. She counts an alien if they have two arms and two legs. How many aliens would Alice count?*）

![五个外星人特征筛选](./assets/Q-2024-BEBRAS-AU-R2-01.svg)

- (A) 1   (B) 2   (C) 3   (D) 4   (E) 5

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（3 个：1 号、3 号、5 号外星人）
- **严谨验算**：从左到右逐一给 5 个外星人检查“手臂数”和“腿数”：
  - **1 号（粉红）**：2 只手臂、2 条腿 $\rightarrow$ **符合 ✓**；
  - **2 号（蓝绿）**：0 只手臂、0 条腿 $\rightarrow$ 不符合 ✗；
  - **3 号（绿色）**：2 只高举过头顶的手臂、2 条腿 $\rightarrow$ **符合 ✓**；
  - **4 号（紫色）**：右侧有 2 只波浪手臂，但底下有 **3 条腿** $\rightarrow$ 不符合 ✗；
  - **5 号（黄色）**：2 只手臂、2 条腿 $\rightarrow$ **符合 ✓**。
  一共有 **`3` 个**外星人符合条件，选 **`(C)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-TR-02 Friendly Aliens): Answer = 3 (aliens 1, 3, and 5).

## CPA 三阶启发锦囊
1. **锦囊 1（两个条件都要满足）**：每个外星人都必须同时过两关：先数手臂是不是刚好 2 只，再数腿是不是刚好 2 条！
2. **锦囊 2（小心伪装）**：看 3 号绿外星人，头顶围成圈的那两根就是它举起来的两只手臂哦！再仔细盯住 4 号紫外星人的脚底，数数有几条腿？
3. **锦囊 3（打勾汇总）**：1 号 ✓、2 号 ✗（没手没脚）、3 号 ✓、4 号 ✗（3 条腿）、5 号 ✓，一共 3 个，选 (C)！

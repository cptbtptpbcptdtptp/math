---
question_id: Q-2024-BEBRAS-AU-R1-05
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 5
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Riccas
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Riccas
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多特征观察与反例证伪逻辑命题(小怪兽里卡)
knowledge_points: [理解“总是/有时/要么…要么…/如果…那么…”逻辑量词, 利用新增样本证伪唯一假命题]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 高
cognitive_traps: [看到第6只没有翅膀就误以为“有时有翅膀”错(混淆“有时”与“总是”), 没数清第6只怪兽是2只手臂配4条腿]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 逻辑命题, 反例排除]
---

## 题干
伊芙琳想研究外星小怪兽“里卡”长什么样。她先仔细观察了**前 5 张照片**，并写下了 4 条完全符合这 5 张照片的笔记。

接着，有人又给她看了**第 6 张照片**，她立刻发现自己之前写的某一条笔记**肯定是错的**！请问下面哪一条笔记**肯定是错的**？

（英文原题：*Evren studies five photos of Riccas and makes notes that accurately describe what she sees. Evren is then shown this sixth photo of a Ricca and realises one of her notes is definitely wrong. Which one is definitely wrong?*）

![六张里卡小怪兽照片](./assets/Q-2024-BEBRAS-AU-R1-05.svg)

- (A) 里卡**总是**长着牙齿。
- (B) 里卡**有时**长着翅膀。
- (C) 里卡要么长着**犄角**，要么长着**3 只眼睛**，但不会同时都有。
- (D) 如果一只里卡正好有 **2 只手臂**，那么它也正好有 **2 条腿**。

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（第 6 张照片里的里卡有 2 只手臂，却长着 4 条腿，直接推翻了这条笔记）
- **严谨验算**：先读取第 6 张新照片的所有特征：**有牙齿、无翅膀、有犄角、2 只眼睛、2 只手臂、4 条腿**。逐条检验 4 条笔记：
  - (A)“总是长着牙齿”：前 5 张和第 6 张都有牙齿 $\rightarrow$ 仍可能正确；
  - (B)“有时长着翅膀”：照片 2 确实有翅膀，“有时”只要至少 1 只即可，第 6 张没翅膀不能推翻它 $\rightarrow$ 肯定正确；
  - (C)“要么长犄角，要么长 3 只眼（二选一）”：照片 1、2、5、6 有犄角且只有 2 只眼；照片 3、4 有 3 只眼且无犄角 $\rightarrow$ 仍可能正确；
  - (D)“如果正好有 2 只手臂，就正好有 2 条腿”：照片 5 有 4 条腿但没有手臂，不违背前 5 张的规律；但**第 6 张正好有 2 只手臂，却有 4 条腿**，直接构成反例！
  因此肯定是错的是 **`(D)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-CA-02 Riccas): Answer = 'If Riccas have exactly two arms then they also have exactly two legs.' (Photo 6 has 2 arms and 4 legs).

## CPA 三阶启发锦囊
1. **锦囊 1（锁定焦点）**：前 5 张照片都满足这 4 条笔记，所以找出错笔记的秘密武器完全藏在**第 6 张新照片**里！
2. **锦囊 2（逐项体检）**：给第 6 只紫怪兽做全身检查：有牙齿吗？（有！）有翅膀吗？（没有，但“有时有”只要照片2有就算对！）有犄角还是3只眼？（有犄角、2只眼，符合二选一！）那再数数它的**手臂和腿**吧！
3. **锦囊 3（抓住反例）**：第 6 只怪兽有 **2 只手臂**，底下却站着 **4 条腿**，直接把 (D)“2只手臂就一定2条腿”打败啦！

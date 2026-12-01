---
question_id: Q-2024-BEBRAS-AU-R1-01
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 1
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Zoo Walk
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Zoo Walk
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 路径顺序表征与真假命题排除(动物园散步)
knowledge_points: [沿路线提取有序序列, 逐句核对找假命题]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [漏看题目关键词“不正确”(not true)误选了正确的句子, 没有从底部黑色起点箭头顺着路走而直接按左右顺序乱读]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 顺序推理, 真假判断]
---

## 题干
马尔科去动物园散步，他一边走一边画了一张散步路线图（从左下角**黑色箭头**出发，一直走到右上角**蓝色终点门**），并把路上遇到的动物依次画在了地图旁。

请问下面哪一句话是**不正确**的？

（英文原题：*Marko went for a walk in a zoo. As he walked, he drew a map of his walk. On the map he added pictures of the animals he saw, showing where he saw them. Which of these sentences is not true?*）

![动物园散步路线](./assets/Q-2024-BEBRAS-AU-R1-01.svg)

- (A) 马尔科最后看到的动物是猫。
- (B) 马尔科最先看到的动物是大象。
- (C) 马尔科看到的第二只动物是猴子。
- (D) 马尔科看完袋鼠之后，接着看到了熊。

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（马尔科看到的第二只动物是猴子——这句话是错的）
- **严谨验算**：用手指从左下角黑色起点箭头出发，沿着弯曲小路一路走到右上角蓝色终点门，依次看到的 5 只动物顺序为：
  `第 1 只：大象` $\rightarrow$ `第 2 只：袋鼠` $\rightarrow$ `第 3 只：熊` $\rightarrow$ `第 4 只：猴子` $\rightarrow$ `第 5 只（最后）：猫`。
  逐条核对四个选项：
  - (A) 最后看到猫 $\rightarrow$ **正确**；
  - (B) 最先看到大象 $\rightarrow$ **正确**；
  - (C) 第二只看到猴子 $\rightarrow$ **错误**！第二只其实是**袋鼠**，猴子是第 4 只；
  - (D) 看完袋鼠（第 2）后接着看到熊（第 3）$\rightarrow$ **正确**。
  因此唯一不正确的是 **`(C)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-SK-04 Zoo Walk): Answer = 'The second animal Marko saw was a monkey.' (Marko saw the monkey as the fourth animal).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先圈出题干里的两个关键点——① 找“**不正确**”的那一句；② 散步是从左下角**黑色起点箭头**开始走的。
2. **锦囊 2（手指点读）**：用手指顺着土色小路从起点慢慢滑向终点，遇到一只动物就大声报序号：1 大象、2 袋鼠、3 熊、4 猴子、5 猫！
3. **锦囊 3（逐项打勾）**：对照你排出的清单检查 A、B、C、D，马上抓住说谎的 (C)——猴子其实是第 4 只，不是第 2 只！

---
question_id: Q-2023-BEBRAS-AU-R1-07
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 7
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Apples, bananas, broccoli and carrots(Medium)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Apples, bananas, broccoli and carrots
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多步算法流水线(映射与过滤)状态追踪
knowledge_points: [严格按步骤顺序执行状态变换, 区分水果与蔬菜两类属性进行条件筛选]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1060
reading_load: 中
cognitive_traps: [第2步把“少于4样”误读成“4样及以下”错删4号盘, 第3步忘了香蕉也属于水果, 第4步没看清“只有胡萝卜”]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 算法模拟, 映射与过滤]
---

## 题干
桌上的 4 个盘子里放着一些**水果（苹果、香蕉）**和**蔬菜（西兰花、胡萝卜）**（如下图所示）：
- **1 号盘**：1 根香蕉
- **2 号盘**：2 朵西兰花、1 个苹果、1 根香蕉
- **3 号盘**：1 朵西兰花、1 根胡萝卜
- **4 号盘**：1 根胡萝卜、1 个苹果、1 根香蕉

现在严格按顺序执行下面 **4 步操作**：
1. 给**每一个**盘子都添上 **1 根香蕉**；
2. 把食物总数量**少于 4 样**的盘子全部拿走；
3. 把剩下盘子里的**所有水果**全部拿走；
4. 把**只剩下胡萝卜**的盘子拿走。

请问，4 步全部做完后，桌上还剩下几个盘子？

（英文原题：*Apples, bananas, broccoli and carrots — Perform the four mapping/filtering actions in order on the four plates. How many plates remain?*）

![四个装有果蔬的盘子图](./assets/Q-2023-BEBRAS-AU-R1-07.svg)

- (A) 1 个
- (B) 2 个
- (C) 3 个
- (D) 4 个

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（1 个）
- **严谨验算**：逐步追踪 4 个盘子的内容变化：
  - **第 1 步（每盘加 1 根香蕉）**：
    - 1 号盘：2 香蕉（共 2 样）；
    - 2 号盘：2 西兰花 + 1 苹果 + 2 香蕉（共 5 样）；
    - 3 号盘：1 西兰花 + 1 胡萝卜 + 1 香蕉（共 3 样）；
    - 4 号盘：1 胡萝卜 + 1 苹果 + 2 香蕉（共 4 样）。
  - **第 2 步（拿走少于 4 样的盘子）**：
    - 1 号盘（2 样 `< 4`）拿走 ✗；3 号盘（3 样 `< 4`）拿走 ✗；
    - 剩下 **2 号盘（5 样）** 和 **4 号盘（4 样，注意“少于 4”不含 4）**。
  - **第 3 步（拿走剩下盘子里的所有水果：苹果和香蕉）**：
    - 2 号盘剩下：`2 朵西兰花`；
    - 4 号盘剩下：`1 根胡萝卜`。
  - **第 4 步（拿走只有胡萝卜的盘子）**：
    - 4 号盘只有胡萝卜 $\Rightarrow$ 拿走 ✗；
    - 最终只剩下 **2 号盘**这 **1 个**盘子，选 `(A)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Medium, *Apples, bananas, broccoli and carrots*, Canada)：答案 1（演示计算机科学中的 Map 映射与 Filter 过滤流水线）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出两个最容易踩坑的词：第 2 步是**少于 4 样**（4 样不算少于 4 哦！）；第 3 步拿走的是**水果**（苹果和香蕉都是水果，西兰花和胡萝卜是蔬菜）。
2. **锦囊 2（逐盘记数）**：先给每盘数量 `+1`：四个盘子分别变成 `2、5、3、4` 样。第 2 步一过滤，哪两个盘子被拿走了？
3. **锦囊 3（最后两关）**：留下的 2 号盘和 4 号盘把苹果、香蕉全拿走后，2 号盘只剩西兰花，4 号盘只剩胡萝卜——第 4 步再淘汰掉谁，最后剩几盘？

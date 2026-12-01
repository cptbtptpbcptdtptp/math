---
question_id: Q-2021-BEBRAS-AU-R2-11
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 11
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Family Ties
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Family Ties
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 有向关系图路径追踪与传递推理(家族关系图)
knowledge_points: [过滤无关分支节点聚焦目标两人, 沿有向边链条传递推导隔代亲属关系]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 980
reading_load: 低
cognitive_traps: [被图上保罗、多米尼克、哈利、露比等干扰人物绕晕, 把箭头方向读反，弄错谁是谁的长辈]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 关系图, 传递推理]
---

## 题干
下面是一张家族关系图，文字信息如下：
- 莎拉（Sarah）是多米尼克和艾米丽（Emily）的妈妈；
- 多米尼克是哈利的爸爸；哈利是露比的哥哥；
- 罗恩（Ron）是莎拉的爸爸；保罗是多米尼克的爸爸；罗恩是多米尼克的外公。

请问：**罗恩（Ron）和艾米丽（Emily）是什么关系**？

（英文原题：*Sarah is mother to Dominic and Emily. Ron is father to Sarah. How is Ron related to Emily?*）

![七位家庭成员的有向关系图](./assets/Q-2021-BEBRAS-AU-R2-11.svg)

- (A) 罗恩是艾米丽的爸爸
- (B) 罗恩是艾米丽的哥哥
- (C) 罗恩是艾米丽的叔叔/舅舅
- (D) 罗恩是艾米丽的外公（grandfather）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（罗恩是艾米丽的外公）
- **严谨验算**：忽略保罗、哈利、露比等无关分支，直接找出连接**罗恩**和**艾米丽**的最短关系链：
1. 莎拉是艾米丽的**妈妈**（图中 `莎拉 —女儿→ 艾米丽`）；
2. 罗恩是莎拉的**爸爸**（图中 `莎拉 —爸爸→ 罗恩`）；
3. 妈妈的爸爸就是**外公**（英文 `grandfather`）！同时也可由“艾米丽和多米尼克是亲姐弟/兄妹，罗恩是多米尼克的外公”交叉验证。

因此 **`(D)`** 正确。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Family Ties, Australia): Answer = D (Ron is Emily's grandfather).

## CPA 三阶启发锦囊
1. **锦囊 1（屏蔽干扰人）**：题目只问**罗恩**和**艾米丽**（图中标成黄色的两个人），先把旁边其他人盖住不看！
2. **锦囊 2（找中间桥梁）**：罗恩和艾米丽都直接连着中间哪一个人？对了，是**莎拉**！
3. **锦囊 3（连成一句话）**：艾米丽是莎拉的女儿（莎拉是妈妈），罗恩是莎拉的爸爸——妈妈的爸爸就是**外公**，选 `(D)`！

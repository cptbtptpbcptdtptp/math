---
question_id: Q-2022-BEBRAS-AU-R2-01
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 1
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Exam Results
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Exam Results
domain: 05-number-theory
skill_id: G1-05-02
archetype: 四位二进制位权加权编码求值(树石秘密分数)
knowledge_points: [理解8-4-2-1位权加法规则, 按图标存在与否筛选对应位权求和]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [把有石头的格子分值也加进去，算出 8+1=9]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2022-BEBRAS-AU-R2-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 二进制启蒙, 位值加权]
---

## 题干
海狸小学的老师用画着**小树**和**石头**的四格卡片，给同学们发送秘密分数。从左到右，4 个格子分别代表 **8 分、4 分、2 分、1 分**。

同学们只要把**画着小树的格子**对应的分数加起来，就能算出秘密数字（例如上方示例中，第 1 格和第 4 格是小树，所以总分 $= 8 + 1 = 9$）。

现在老师发来一张新卡片（见下方），请问这张卡片代表的秘密数字是多少？

（英文原题：*The students find the number by adding the points of the cells that contain a tree. What is the new secret number?*）

![小树与石头的秘密分数卡片](./assets/Q-2022-BEBRAS-AU-R2-01.svg)

- (A) 3
- (B) 6
- (C) 9
- (D) 12

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（**6**）
- **严谨验算**：规则是只把画有**小树**的格子分数相加（石头计 0 分）：
  - 第 1 格（8 分）：石头 $\rightarrow 0$；
  - 第 2 格（4 分）：小树 $\rightarrow 4$；
  - 第 3 格（2 分）：小树 $\rightarrow 2$；
  - 第 4 格（1 分）：石头 $\rightarrow 0$。
  总分 $= 4 + 2 = 6$（即二进制 `0110`）。经 Python 独立计算验证为 **`(B)` 6**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Easy, *Exam Results*, Egypt): Answer = 6 (4 + 2).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先看上面的例子：第 1 格和第 4 格有小树，就把它们头顶上的 `8` 和 `1` 加起来得到 `9`；画石头的格子不算分！
2. **锦囊 2（画图追踪）**：再看下面新卡片：哪两个格子里画着绿色的**小树**？
3. **锦囊 3（收口检验）**：是第 2 格（4 分）和第 3 格（2 分）！把这两个数加起来：$4 + 2 = 6$！

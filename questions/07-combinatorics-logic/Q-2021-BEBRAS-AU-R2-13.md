---
question_id: Q-2021-BEBRAS-AU-R2-13
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 13
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Scarf Making
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Scarf Making
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 有限状态机有向转移合法性逐段核验(围巾织造机)
knowledge_points: [按有向状态图识别所有合法的相邻花纹转移对, 逐一扫描候选序列找出唯一全程合法的围巾]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 低
cognitive_traps: [漏看绿条纹上方指向自己的小回环箭头，误以为绿条纹不能连续出现多次而排除(B), 没有逐格检查中间相邻两块棋盘格，忽略棋盘格不能直接接棋盘格]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-13.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 状态机, 语法校验]
---

## 题干
有一台自动织围巾的机器，它必须严格按照上方的**箭头规则图**一块接一块地织出花纹：
1. 从左侧**蓝色箭头**进入，织出第 1 块花纹（蓝底白点）；
2. 每次顺着离开当前花纹的一条黑色箭头，织出箭头指向的下一块花纹（绿横条纹上方有绕回自己的箭头，可以连续织多块）；
3. 沿着右侧**橙色箭头**离开时，围巾织造完成。

请问下面 A、B、C、D 四条围巾中，**哪一条**是可以由这台机器织出来的？

（英文原题：*The rules that the machine follows to create the pattern of the scarf is shown in the diagram. Which scarf can be made by following the above rules?*）

![围巾织造机5状态规则图与四条候选围巾](./assets/Q-2021-BEBRAS-AU-R2-13.svg)

- (A) 围巾 A
- (B) 围巾 B
- (C) 围巾 C
- (D) 围巾 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（围巾 B）
- **严谨验算**：先读出规则图中每个花纹后面**唯一允许接什么**：
- `蓝点` $\rightarrow$ `绿横条` 或 `黑白棋盘`
- `绿横条` $\rightarrow$ `绿横条`（可自环重复！）或 `深蓝斜条`
- `深蓝斜条` $\rightarrow$ 只能接 `浅蓝同心圆`
- `黑白棋盘` $\rightarrow$ 只能接 `浅蓝同心圆`
- `浅蓝同心圆` $\rightarrow$ `黑白棋盘` 或 **结束**

逐条检查四条围巾的相邻花纹衔接：
- **围巾 (A)**：第 4、5、6 块连续出现 `黑白棋盘 → 黑白棋盘`（棋盘后面只能接同心圆！）$\Rightarrow$ **违规**；
- **围巾 (B)**：`蓝点 → 绿横条 → 绿横条 → 绿横条 → 绿横条 → 深蓝斜条 → 浅蓝同心圆 → 结束`，每一步都有对应箭头 $\Rightarrow$ **完全合法**！
- **围巾 (C)**：第 5、6 块出现 `黑白棋盘 → 黑白棋盘` $\Rightarrow$ **违规**；
- **围巾 (D)**：第 3、4 块出现 `浅蓝同心圆 → 蓝点`（同心圆后只能结束或回棋盘，不能再回蓝点！）$\Rightarrow$ **违规**。

故唯一能织出的是 **`(B)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Scarf Making, Lithuania): Answer = B.

## CPA 三阶启发锦囊
1. **锦囊 1（盯紧死路箭头）**：在规则图里，**黑白棋盘格**只有一条出路——指向同心圆！所以围巾里绝不能出现两块棋盘格紧挨着！
2. **锦囊 2（快速抓违规）**：用这一条规则秒杀 A 和 C（它们中间都有棋盘紧挨着棋盘！）；再看 D：第 3 块同心圆后面又出现了蓝点，可规则图里没有任何箭头指回蓝点，D 也出局！
3. **锦囊 3（核对自环）**：绿横条上面有一个绕回自己的圈圈，所以可以连织 4 块绿横条，再接深蓝斜条和同心圆结束，稳稳选 `(B)`！

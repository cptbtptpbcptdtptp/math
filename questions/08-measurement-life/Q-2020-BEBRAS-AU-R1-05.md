---
question_id: Q-2020-BEBRAS-AU-R1-05
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 5
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Eddie's Lunch Maze
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Eddie's Lunch Maze
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 循环分支迷宫指令单步排错(艾迪找虫子)
knowledge_points: [自身视角左右转向辨析, IF-ELSE 条件分支程序单步调试]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1140
reading_load: 中
cognitive_traps: [把小鸟自己视角的左右和观察者的左右弄混, 只改 C 或只改 D 导致小鸟永远只会朝一个方向转，无法走完既有左转又有右转的弯道]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R1-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 程序调试, 自身左右]
---

## 题干
到午餐时间啦！小鸟艾迪想顺着迷宫小路走到左上角吃虫子（出发时艾迪在左下角，**面向右方**）。右侧的积木程序原本应该带艾迪走到虫子身边，但其中**恰好有一处（A、B、C、D 中的 1 处）写错了**！

请问哪一处积木有错（只改这一处就能让艾迪顺利吃到虫子）？

（英文原题：*The block code should take Eddie the bird to the worm by the path shown, but there is one mistake in the code. Which part of the block code (A, B, C, or D) contains a mistake?*）

![艾迪的午餐迷宫与积木程序](./assets/Q-2020-BEBRAS-AU-R1-05.svg)

- (A) A 处（向前走一步）
- (B) B 处（如果 右边有路）
- (C) C 处（向左转）
- (D) D 处（向右转）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（把 B 处的“如果 右边有路”改成“如果 左边有路”）
- **严谨验算**：先看整条迷宫弯道：艾迪从左下角面向右出发，遇到的 6 个拐弯依次需要：**左转、左转、右转、右转、左转、左转**（既有左转又有右转，且每个拐角只有一侧有路）。
  - 当前原程序逻辑是：“如果右边有路 $\rightarrow$ 向左转；否则 $\rightarrow$ 向右转”——刚好**全反了**！右边有路却往左转（撞墙），左边有路却往右转（也撞墙）！
  - 逐项检验只改 1 处：
    - 只改 **B**（把“如果 右边有路”改为“如果 左边有路”）：逻辑变成“左边有路就左转，否则右转”，经 Python 模拟全程顺畅到达虫子！
    - 只改 **C**（改成向右转）或只改 **D**（改成向左转）：两条分支都会变成同一个转向，小鸟要么永远不会左转、要么永远不会右转，必卡死；
    - 改 **A** 无法解决转向相反的问题。
  因此唯一只需改一处就能修好程序的是 **`(B)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Medium (Eddie's Lunch Maze, Australia): In answer B, change 'if path to the right' to 'if path to the left'.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先读懂 B、C、D 这三行凑在一起的意思：“如果**右边**有路，就向**左**转；否则向**右**转”——听起来是不是怪怪的？
2. **锦囊 2（画图破案）**：如果小鸟跑到第一个拐角（右下角），路在它的**左边**（上方），按原程序走，右边没路，它就会执行“否则向右转”，一头撞到下边草墙上！
3. **锦囊 3（列式总结）**：要想只改 1 块积木就让“左有路→左转、右有路→右转”同时成立，把 B 处的“右边有路”改成“左边有路”就行啦，选 (B)！

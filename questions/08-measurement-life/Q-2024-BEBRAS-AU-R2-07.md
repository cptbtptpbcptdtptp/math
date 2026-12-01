---
question_id: Q-2024-BEBRAS-AU-R2-07
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 7
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Mazes
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Mazes
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 右手扶墙规则迷宫路径遍历追踪(走遍迷宫每一条路)
knowledge_points: [严格执行“右手贴墙(优先右转→直行→左转→掉头)”走位规则, 追踪是否遗漏内部岔路或环路]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1200
reading_load: 中
cognitive_traps: [碰到分岔口忘记“优先右转”而随意直走, 走进死胡同掉头时把右手墙弄混]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R2-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 右手定则, 迷宫算法]
---

## 题干
本喜欢逛花园迷宫，他学会了一个神奇的**“右手扶墙法”**：走进迷宫后，始终让自己的**右手紧贴着右侧的墙壁**往前走（遇到岔口优先右转，不能右转就直走，再不行就左转，碰到死胡同就贴着墙掉头），直到走出标有 `X` 的出口。

“右手扶墙法”一定能走出迷宫，但**不一定能走遍迷宫里的每一条小路**。请问下面四座迷宫中（从红色箭头进入、从 `X` 离开），**哪一座**能让本用“右手扶墙法”**走遍每一条小路**（一格都不漏）？

（英文原题：*Select the maze where Ben will walk on every path of the maze when following the right hand rule.*）

![右手扶墙法四座迷宫对比](./assets/Q-2024-BEBRAS-AU-R2-07.svg)

- (A) 迷宫 A   (B) 迷宫 B   (C) 迷宫 C   (D) 迷宫 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（只有迷宫 A 顺着右手墙能把全部 25 个方格走廊一格不漏地走完再从左下 X 离开）
- **严谨验算**：用红笔紧贴着右侧墙壁画出“右手扶墙”路线（每座迷宫均为 $5 \times 5 = 25$ 格）：
  - **(A)** 从右下进入沿右侧外墙上行 $\rightarrow$ 拐进右上角死胡同掉头出来 $\rightarrow$ 沿中右竖廊下行到底部左转 $\rightarrow$ 优先右转进入中列直上到顶部 $\rightarrow$ 沿左上与左侧所有拐弯死胡同绕完一圈回到下方，最后向右（西）走到底部出口 `X`！**走遍全部 25/25 格**，一格未漏！
  - **(B)** 右下进入后紧贴右侧短墙很快就拐到右侧出口 `X` 离开了（仅走了 6/25 格），大片左侧与上方小路完全没进去；
  - **(C)** 左下进入后右手贴着下墙 $\rightarrow$ 右墙 $\rightarrow$ 上墙 $\rightarrow$ 左墙直接绕外圈抵达左侧 `X`（仅走了 16/25 格），正中间的通道全部漏掉；
  - **(D)** 左下进入后右手贴着下墙 $\rightarrow$ 右墙 $\rightarrow$ 上墙直达顶部出口 `X`（仅走了 11/25 格），左半边和中间通道全部漏掉。
  因此唯一能走遍每一条小路的是 **`(A)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-NL-04 Mazes): Answer = A (right-hand wall follower visits 100% of corridors before reaching X).

## CPA 三阶启发锦囊
1. **锦囊 1（画红线贴墙走）**：用铅笔尖当成你的右手，紧挨着刚进门时**右手边那面墙**往前滑，只要墙不断，笔尖就不离开它，一直滑到 `X`！
2. **锦囊 2（快速抓出漏网迷宫）**：看 (C) 和 (D)：从左下角一进门，右手边刚好就是光滑的大外墙，贴着下墙→右墙→上墙一路滑过去就直接出门啦，中间好多路根本没进去！同理 (B) 一进门很快贴右墙出门了。
3. **锦囊 3（验证冠军 A）**：(A) 里所有墙壁连成一体且弯弯曲曲，贴着右墙走会把右上、中间、左上的每一条死胡同都钻进去逛一遍，最后才从左下 `X` 出来，选 (A)！

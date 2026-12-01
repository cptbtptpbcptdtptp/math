---
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
title: 2024澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Middle Primary Y3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2024
grade: G1-G2
round: Round 2 低段(Y3-4) 严选14/15题
question_count: 14
full_score: 140
base_points: 0
suggested_minutes: 45
overall_difficulty: 2.7★
difficulty_breakdown: {1★: 2, 2★: 4, 3★: 5, 4★: 3, 5★: 0}
domains_covered:
  - 02-word-problems
  - 03-geometry-spatial
  - 04-counting-probability
  - 05-number-theory
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2024-BEBRAS-AU-R2-01
  - Q-2024-BEBRAS-AU-R2-02
  - Q-2024-BEBRAS-AU-R2-03
  - Q-2024-BEBRAS-AU-R2-04
  - Q-2024-BEBRAS-AU-R2-05
  - Q-2024-BEBRAS-AU-R2-06
  - Q-2024-BEBRAS-AU-R2-07
  - Q-2024-BEBRAS-AU-R2-08
  - Q-2024-BEBRAS-AU-R2-09
  - Q-2024-BEBRAS-AU-R2-10
  - Q-2024-BEBRAS-AU-R2-11
  - Q-2024-BEBRAS-AU-R2-12
  - Q-2024-BEBRAS-AU-R2-13
  - Q-2024-BEBRAS-AU-R2-14
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2024澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Middle Primary Y3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) 官方发布 2024 Bebras Australia Computational Thinking Challenge Solutions Guide（**Middle Primary Year 3 & 4**，澳洲 7–8 岁段，精准对标国内 G1–G2 思维竞赛）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题（严格跳过 Upper Primary Year 5 & 6 及多解/开放拖拽/写实插画题）。
- **建议时长**：45 分钟（可拆分为 Easy/Medium 信心闯关 + Hard 压轴脑暴）。
- **教练使用建议**：本卷将二进制权值分拆（Coded Ages）、LIFO 栈模拟（Hamburger Shop）、转身左右视角（Walking Logs）、右手扶墙迷宫（Mazes）、图论与 DFA 状态机（Treasure Island / Travel by Coin）、集合交集消元（Favourite Drinks）、网格动态规划最小能量（Maze game）、四叉树最小正方形覆盖（Sprinklers）与周期循环轨迹（Robot on the path）一网打尽，堪称低段计算思维天花板套卷。

---

## 严选跳过题目清单（宁缺毋滥留档）

| 原题编号 | 原题名称 | 原难度 | 跳过原因 |
| :--- | :--- | :---: | :--- |
| `2023-HU-03` | Gift selection | Hard | 5 项开放式拖拽配对决策树，且竖笛/耳机/日记本与爱好映射依赖生活常识与物品插画识别，不满足纯数学逻辑严选标准 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `2023-TR-02 Friendly Aliens`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-01`
爱丽丝看到一艘飞碟降落，走下来 5 个友好的外星人。她想数一数其中有几个长得像人类——只有同时满足下面**两个条件**的外星人才会被她数进去：
- 长着 **2 只手臂**；
- 长着 **2 条腿**。

请问爱丽丝一共会数出几个外星人？

（英文原题：*Alice spots a spaceship that has dropped off five friendly aliens. She counts an alien if they have two arms and two legs. How many aliens would Alice count?*）

![五个外星人特征筛选](../../questions/04-counting-probability/assets/Q-2024-BEBRAS-AU-R2-01.svg)

- (A) 1   (B) 2   (C) 3   (D) 4   (E) 5

### 第 2 题（Easy · `2023-IE-05 Coded Ages`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-02`
佐伊教史蒂文用 4 张不同颜色的数字卡片来表示自己的年龄：红色代表 `8`，蓝色代表 `4`，粉色代表 `2`，黄色代表 `1`。

- 佐伊今年 **6 岁**，她亮出「蓝色 + 粉色」两张卡（$4 + 2 = 6$）；
- 史蒂文今年 **7 岁**，他亮出「蓝色 + 粉色 + 黄色」三张卡（$4 + 2 + 1 = 7$）。

姐姐卡莉今年 **9 岁**，请问她应该亮出哪一组颜色的卡片？

（英文原题：*Zoe is 6, so she uses blue+pink (4+2=6). Steven is 7, so he uses blue+pink+yellow (4+2+1=7). Big sister Kali is 9. What cards will she use?*）

![彩色卡片年龄编码](../../questions/05-number-theory/assets/Q-2024-BEBRAS-AU-R2-02.svg)

- (A) 红 + 粉   (B) 红 + 黄   (C) 红 + 粉 + 黄   (D) 红 + 蓝 + 黄

### 第 3 题（Easy · `2023-UY-02 Carnival Masks`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-03`
一台面具制造机能把不同的“眼睛”和“嘴巴”搭配成新面具。下表第 1 行是可选的 4 种眼睛，第 1 列是可选的 4 种嘴巴，表格中间的每个格子就是它对应这一列眼睛和这一行嘴巴拼出来的面具。

请问**蓝色问号格子**里会造出哪一张面具？

（英文原题：*The first row and first column show the eyes and mouths available. The rest of the table shows some of the possible masks. Which mask will be created in the blue square?*）

![面具制造机二维搭配表](../../questions/04-counting-probability/assets/Q-2024-BEBRAS-AU-R2-03.svg)

- (A) 面具 A   (B) 面具 B   (C) 面具 C   (D) 面具 D

### 第 4 题（Easy · `2023-UY-04 Hidden treasure`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-04`
一群小探险家拿到了一张海岛寻宝图和 3 条寻宝指令（地图上**上北、下南、左西、右东**）：
1. 从左上角的**金色五角星 ★** 出发；
2. **向南走 4 格**；
3. **向东走 4 格**；
4. **向南走 1 格**。

请问藏宝的终点在哪里？

（英文原题：*Start at the star. Go 4 squares South. Go 4 squares East. Go 1 square South. Where is the hidden treasure?*）

![海岛网格寻宝地图](../../questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R2-04.svg)

- (A) 漂流瓶   (B) 椰子树   (C) 螃蟹   (D) 灰山   (E) 树林   (F) 五角星

### 第 5 题（Easy · `2023-JP-05 Hamburger Shop`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-05`
小正想给妈妈做一个美味汉堡，由纪在旁边按顺序记下了他每一步往汉堡上**叠放食材**或**拿走食材**的过程（见图上方 12 步操作，从左到右）。其中，**绿色垃圾桶**表示小正把当前汉堡**最上面那 1 层**拿掉扔了。

请问小正最后做出来的是下面哪一个汉堡？

（英文原题：*Yuki recorded the order in which Masahiro added and took away items. The trash icon means Masahiro took away one item from the top of the hamburger. Which hamburger did Masahiro make?*）

![汉堡制作12步栈操作记录](../../questions/02-word-problems/assets/Q-2024-BEBRAS-AU-R2-05.svg)

- (A) 汉堡 A   (B) 汉堡 B   (C) 汉堡 C   (D) 汉堡 D

---

## 第二部分：Medium 核心思维区

### 第 6 题（Medium · `2023-JP-03a Walking Logs`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-06`
温蒂沿着图中的白色小路从箭头处出发一直走到终点，途中在 **3 个红底白圈**的位置停下来，分别面向**正前方**拍了一张照片。

每张照片正好拍下她**正前方那一格小路**以及**紧挨着那一格小路左手边和右手边**的景物（小房子、绿树或空草地）。

请问温蒂按顺序拍下的 3 张照片是哪一组？

（英文原题：*Wendy stopped 3 times (at the white circles) to take photographs of the path ahead. Each photograph shows the square directly in front of Wendy, and the objects to either side of that square. Select which 3 photographs were taken by Wendy.*）

![温蒂散步路线与三张照片选项](../../questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R2-06.svg)

- (A) 照片组 A   (B) 照片组 B   (C) 照片组 C   (D) 照片组 D

### 第 7 题（Medium · `2023-NL-04 Mazes`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-07`
本喜欢逛花园迷宫，他学会了一个神奇的**“右手扶墙法”**：走进迷宫后，始终让自己的**右手紧贴着右侧的墙壁**往前走（遇到岔口优先右转，不能右转就直走，再不行就左转，碰到死胡同就贴着墙掉头），直到走出标有 `X` 的出口。

“右手扶墙法”一定能走出迷宫，但**不一定能走遍迷宫里的每一条小路**。请问下面四座迷宫中（从红色箭头进入、从 `X` 离开），**哪一座**能让本用“右手扶墙法”**走遍每一条小路**（一格都不漏）？

（英文原题：*Select the maze where Ben will walk on every path of the maze when following the right hand rule.*）

![右手扶墙法四座迷宫对比](../../questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R2-07.svg)

- (A) 迷宫 A   (B) 迷宫 B   (C) 迷宫 C   (D) 迷宫 D

### 第 8 题（Medium · `2023-CN-03 Treasure Island`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-08`
比尔在岛屿王国度假，岛屿之间有两种船按箭头方向航行：**蓝帆船**和**红轮船**（双向箭头表示可以往返，单向箭头只能顺着箭头走）。

比尔从左下角的**绿叉岛 ✖** 出发，每次按顺序选一艘船驶向下一个岛。请问下面哪一条乘船方案**不可能**把比尔送到右上角的**宝藏岛 ★**？

（英文原题：*Which of the following trips starting from Island X cannot help Bill to reach Island Star?*）

![岛屿王国双色航线图与选项](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-08.svg)

- (A) 方案 A：红 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红
- (B) 方案 B：蓝 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红
- (C) 方案 C：蓝 $\rightarrow$ 蓝 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 红
- (D) 方案 D：红 $\rightarrow$ 红 $\rightarrow$ 蓝 $\rightarrow$ 蓝 $\rightarrow$ 红

### 第 9 题（Medium · `2023-IE-04 Travel by Coin`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-09`
小海狸弗利珀站在河里左上角的**起点**石头上，他每抛一次硬币，就按结果顺着对应的箭头跳到下一块石头（正面记作 `H`、反面记作 `T`）。

例如图中蓝色箭头所示：如果他依次抛出 `THHH`，就会沿着 `起点 → 2 → 3 → 终点 → 1` 跳动，最后停在 1 号石头上。

请问下面哪一串硬币结果，能让弗利珀在**抛完所有硬币后正好停在最右边的「终点」石头**上？

（英文原题：*Which coin sequence would result in Flipper ending his journey at the empty stone all the way on the right, assuming he starts at his start stone?*）

![抛硬币跳石头状态转移图](../../questions/02-word-problems/assets/Q-2024-BEBRAS-AU-R2-09.svg)

- (A) `TTHTHHT`
- (B) `HTHHHT`
- (C) `TTTHTTHH`
- (D) `THTTHTTHT`

### 第 10 题（Medium · `2023-AZ-03 Encrypted Message`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-10`
阿里用一串数字**密钥**给扎赫拉发送加密消息：他先把句子按行填进 4 列表格（不计空格），再按密钥指定的**列号顺序**把每一列从上往下读出来。

例如左图：消息 `My name is beaver` 用密钥 `[3, 2, 1, 4]` 加密，先读第 3 列 `nia`，再读第 2 列 `yeer`，再读第 1 列 `Mmbe`，最后读第 4 列 `asv`，得到密文 `nia yeer Mmbe asv`。

现在阿里把消息 `I wrote a letter` 填进了右图表格中，并使用密钥 **`[3, 1, 2, 4]`** 加密。请问扎赫拉收到的密文是什么？

（英文原题：*What encrypted message will Zahra receive if Ali sends the message 'I wrote a letter' using the key = [3,1,2,4]?*）

![列置换密码示例与题目表格](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-10.svg)

- (A) `rat wet Iter ole`
- (B) `Iter rat wet ole`
- (C) `rat ole wet Iter`
- (D) `rat Iter wet ole`
- (E) `Iter wet rat ole`
- (F) `rat Iter ole wet`

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 11 题（Hard · `2023-UA-02 Favourite Drinks`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-11`
达米安、纳比尔和茉莉总是在公司的自动售货机里买自己最喜欢的饮料。售货机共有 **1 到 9 号**共 9 种饮料，三个人最喜欢的饮料**互不相同，每人恰好各有 3 种**，而且他们上班那天一定会把自己喜欢的 3 种饮料全买一遍。

- **周一**只有**达米安和纳比尔**上班，两人一共买了：`1, 2, 3, 5, 8, 9` 号饮料；
- **周二**只有**纳比尔和茉莉**上班，两人一共买了：`1, 4, 5, 6, 7, 9` 号饮料。

请问**达米安、纳比尔、茉莉**每人最喜欢的 3 种饮料编号分别是多少？

（英文原题：*Each of them has three favourites from the numbered nine options. Monday (Damian & Nabil): 1,2,3,5,8,9. Tuesday (Nabil & Jasmine): 1,4,5,6,7,9. What drinks are their favourites?*）

![自动售货机饮料推理表](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-11.svg)

### 第 12 题（Hard · `2023-AZ-04a Maze game`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-12`
一只小鳄鱼在 $5 \times 5$ 的棋盘上玩闯关游戏。每个格子里的数字表示鳄鱼走过这一格需要消耗的能量。

鳄鱼从左上角箭头进入（起点格 `1` 也要计入能量消耗），每次**只能向右（→）或向下（↓）**移动 1 格，直到从右下角箭头（终点格 `0`）离开。

请问鳄鱼从起点走到终点，**最少**需要消耗多少点能量？

（英文原题：*Numbers in each square show how much energy the crocodile uses when it goes over the square. The crocodile can only move down and right. Find the least amount of energy used from start to end.*）

![鳄鱼能量网格地图](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-12.svg)

### 第 13 题（Hard · `2023-PH-03 Sprinklers`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-13`
阿曼达想给自己的 $8 \times 8$ 方格农场安装自动喷水头，农场里种了 4 种作物（玉米、苹果、蘑菇、胡萝卜）。

商店出售三种规格的喷水头，分别可以浇灌 **$4 \times 4$**、**$2 \times 2$** 或 **$1 \times 1$** 的正方形区域。安装规则如下：
1. 同一个喷水头浇灌的正方形内，**所有格子必须是同一种作物**；
2. 每个格子都必须**恰好被 1 个**喷水头浇到（不能漏浇，也不能重叠）。

请问阿曼达**最少**需要买多少个喷水头才能浇灌整个农场？

（英文原题：*The store sells sprinklers that can water 4×4, 2×2, or 1×1 squares of land. All crops on a patch must be of the same type, and each patch is watered by only one sprinkler. What is the minimum number of sprinklers Amanda needs?*）

![8×8农场作物喷水头覆盖](../../questions/03-geometry-spatial/assets/Q-2024-BEBRAS-AU-R2-13.svg)

- (A) 19   (B) 21   (C) 23   (D) 25   (E) 27

### 第 14 题（Hard · `2023-SK-06 Robot on the path`） $\rightarrow$ `Q-2024-BEBRAS-AU-R2-14`
我们要给一个小机器人编写程序，让它从左下角出发，尽量沿着**黄色小路**走到公园的**最右边界（第 13 列）**。

机器人只认识 3 个指令：`U`（向上走 1 格）、`R`（向右走 1 格）、`D`（向下走 1 格）。它的内存只能存 **5 条指令**，并且会**不断循环重复**这 5 条指令，直到踏进最右边那一列为止。

请问下面哪一组 5 条指令，能让机器人在到达最右边界的过程中，踩到的**白色草坪格子数最少**？

（英文原题：*The robot's memory holds 5 commands and repeats this sequence until it reaches the right border. Which sequence moves over the fewest number of white squares?*）

![机器人公园小路周期指令图](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R2-14.svg)

- (A) `RRURR`
- (B) `RRRUR`
- (C) `URRRD`
- (D) `RURRR`

---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **C** (3) | `1★` | 计数与概率 | `G1-04-03` | 双属性交叉筛选统计(数友好的外星人) | [Q-2024-BEBRAS-AU-R2-01](../../questions/04-counting-probability/Q-2024-BEBRAS-AU-R2-01.md) |
| 2 | Easy | **B** (红+黄) | `2★` | 数论 | `G1-05-02` | 二进制权值卡片数的分拆编码(彩色卡片报年龄) | [Q-2024-BEBRAS-AU-R2-02](../../questions/05-number-theory/Q-2024-BEBRAS-AU-R2-02.md) |
| 3 | Easy | **D** | `2★` | 计数与概率 | `G1-04-02` | 二维搭配表行列属性交叉组合(狂欢节面具机) | [Q-2024-BEBRAS-AU-R2-03](../../questions/04-counting-probability/Q-2024-BEBRAS-AU-R2-03.md) |
| 4 | Easy | **D** (灰山) | `1★` | 量感与生活数学 | `G1-08-01` | 方格地图东南西北方向指令走位(寻找隐藏宝藏) | [Q-2024-BEBRAS-AU-R2-04](../../questions/08-measurement-life/Q-2024-BEBRAS-AU-R2-04.md) |
| 5 | Easy | **C** | `2★` | 应用题建模 | `G1-02-04` | 后进先出栈(LIFO)加减操作流程模拟(汉堡店实验) | [Q-2024-BEBRAS-AU-R2-05](../../questions/02-word-problems/Q-2024-BEBRAS-AU-R2-05.md) |
| 6 | Medium | **C** | `3★` | 量感与生活数学 | `G1-08-01` | 行进视角转身左右互换与沿途拍景(温蒂散步拍照) | [Q-2024-BEBRAS-AU-R2-06](../../questions/08-measurement-life/Q-2024-BEBRAS-AU-R2-06.md) |
| 7 | Medium | **A** | `3★` | 量感与生活数学 | `G1-08-01` | 右手扶墙规则迷宫路径遍历追踪(走遍迷宫每一条路) | [Q-2024-BEBRAS-AU-R2-07](../../questions/08-measurement-life/Q-2024-BEBRAS-AU-R2-07.md) |
| 8 | Medium | **D** | `3★` | 组合与逻辑推理 | `G1-07-02` | 有向双色图路径可达性排除(乘船去宝藏岛) | [Q-2024-BEBRAS-AU-R2-08](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R2-08.md) |
| 9 | Medium | **C** (`TTTHTTHH`) | `3★` | 应用题建模 | `G1-02-04` | 有限状态自动机(DFA)分步流程图追踪(抛硬币跳石头) | [Q-2024-BEBRAS-AU-R2-09](../../questions/02-word-problems/Q-2024-BEBRAS-AU-R2-09.md) |
| 10 | Medium | **D** (`rat Iter wet ole`) | `2★` | 组合与逻辑推理 | `G1-07-01` | 列置换密码规律读取(密钥加密电报) | [Q-2024-BEBRAS-AU-R2-10](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R2-10.md) |
| 11 | Hard | **达米安 `2,3,8`；纳比尔 `1,5,9`；茉莉 `4,6,7`** | `3★` | 组合与逻辑推理 | `G1-07-02` | 双日集合交集与差集消元逻辑推理(自动售货机饮料) | [Q-2024-BEBRAS-AU-R2-11](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R2-11.md) |
| 12 | Hard | **16** | `4★` | 组合与逻辑推理 | `G1-07-04` | 方格网格最小代价路径标数法(鳄鱼省能量闯关) | [Q-2024-BEBRAS-AU-R2-12](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R2-12.md) |
| 13 | Hard | **D** (25) | `4★` | 几何与空间 | `G1-03-01` | 网格同色区域最大正方形分割极值覆盖(农场喷水头) | [Q-2024-BEBRAS-AU-R2-13](../../questions/03-geometry-spatial/Q-2024-BEBRAS-AU-R2-13.md) |
| 14 | Hard | **B** (`RRRUR`) | `4★` | 组合与逻辑推理 | `G1-07-01` | 固定周期循环指令网格轨迹优化(公园小路机器人) | [Q-2024-BEBRAS-AU-R2-14](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R2-14.md) |

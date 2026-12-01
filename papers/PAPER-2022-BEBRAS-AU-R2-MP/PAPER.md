---
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
title: 2022澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Middle Primary Y3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2022
grade: G1-G2
round: Round 2 低段(Y3-4) 严选13/15题
question_count: 13
full_score: 130
base_points: 0
suggested_minutes: 45
overall_difficulty: 2.5★
difficulty_breakdown: {1★: 3, 2★: 4, 3★: 3, 4★: 3, 5★: 0}
domains_covered:
  - 02-word-problems
  - 03-geometry-spatial
  - 04-counting-probability
  - 05-number-theory
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2022-BEBRAS-AU-R2-01
  - Q-2022-BEBRAS-AU-R2-02
  - Q-2022-BEBRAS-AU-R2-03
  - Q-2022-BEBRAS-AU-R2-04
  - Q-2022-BEBRAS-AU-R2-05
  - Q-2022-BEBRAS-AU-R2-06
  - Q-2022-BEBRAS-AU-R2-07
  - Q-2022-BEBRAS-AU-R2-08
  - Q-2022-BEBRAS-AU-R2-09
  - Q-2022-BEBRAS-AU-R2-10
  - Q-2022-BEBRAS-AU-R2-11
  - Q-2022-BEBRAS-AU-R2-12
  - Q-2022-BEBRAS-AU-R2-13
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2022澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Middle Primary Y3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) 官方发布 2022 Bebras Australia Computational Thinking Challenge Solutions Guide（**Middle Primary Years 3+4**，澳洲 7–8 岁段，精准对标国内 G1–G2 思维竞赛；严格跳过 Upper Primary Years 5+6）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题；凡存在多解、开放拖拽、复杂写实插画或官方原版 PDF 印刷勘误者一律严格剔除并在下方留档。
- **建议时长**：45 分钟（可拆分为 Easy/Medium 信心热身 + Hard 压轴脑暴）。
- **教练使用建议**：本卷堪称小学低段算法启蒙教科书：从二进制编码（Exam Results）、ASCII 查表（Password）、滑动窗口最长连续串（Longest Sequence）、决策树剪枝计数（Fruit Road），一路跃升至压轴三大神题——并查集去环（Napping Together）、置换环最少交换排序（Flower Growth Phases）与图论双割点断路（Volcanoes），强烈推荐作为高阶逻辑思维专项训练卷！

---

## 严选跳过题目清单（宁缺毋滥留档）

| 来源国家 | 原题名称 | 原难度 | 跳过原因 |
| :--- | :--- | :---: | :--- |
| `Taiwan` | Chat Bot | Medium | 多选题（choose more than one）且强依赖英文疑问词前缀（Where/What/How/When）；此外 AMT 2022 原版 PDF P18 将选项 C 误印为与选项 A 完全相同（与 P19 解析不符），按宁缺毋滥原则跳过 |
| `Uzbekistan` | Kangaroo | Hard | 8×6 网格开放点选路径题（允许重复访问岛屿），存在多条不同合法路径（官方解析明示 'A correct path'），无法在不改题的前提下表述为唯一解单选或简答题 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `Egypt · Exam Results`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-01`
海狸小学的老师用画着**小树**和**石头**的四格卡片，给同学们发送秘密分数。从左到右，4 个格子分别代表 **8 分、4 分、2 分、1 分**。

同学们只要把**画着小树的格子**对应的分数加起来，就能算出秘密数字（例如上方示例中，第 1 格和第 4 格是小树，所以总分 $= 8 + 1 = 9$）。

现在老师发来一张新卡片（见下方），请问这张卡片代表的秘密数字是多少？

（英文原题：*The students find the number by adding the points of the cells that contain a tree. What is the new secret number?*）

![小树与石头的秘密分数卡片](../../questions/05-number-theory/assets/Q-2022-BEBRAS-AU-R2-01.svg)

- (A) 3
- (B) 6
- (C) 9
- (D) 12

### 第 2 题（Easy · `Taiwan · Funny Filter`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-02`
一款拍照软件有 4 种趣味滤镜，每种滤镜会改变小海狸照片上的一个特征：**去掉胡须**、**放大门牙**、**涂上腮红**、**变瘦脸型**（见图上方说明）。

小海狸给一张原照片先后用了**【涂上腮红】**和**【变瘦脸型】**这两种滤镜后，照片变成了中间橙框里的样子。请问**原来的照片**可能是下面哪一张？

（英文原题：*After Little Beaver applied the two filters 'apply blush' and 'reshape face' on a photo, the photo looks like the middle image. What might the original photo look like?*）

![四种趣味照片滤镜与原图选项](../../questions/02-word-problems/assets/Q-2022-BEBRAS-AU-R2-02.svg)

- (A) 照片 A
- (B) 照片 B
- (C) 照片 C
- (D) 照片 D

### 第 3 题（Easy · `Egypt · Password`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-03`
海狸们喜欢用下面的密码对照表，把英文字母换成数字来传悄悄话：

| 字母 | A | B | C | D | E | F | G | H | I | J |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **数字** | 65 | 66 | 67 | 68 | 69 | 70 | 71 | 72 | 73 | 74 |

例如，想发 `HI` 给朋友时，它们会发送 `72.73`。

现在一只海狸给朋友发了一条消息：`72.73 74.69.70.70`。请问它这位**朋友的名字**叫什么？

（英文原题：*If a beaver would like to send "HI" to their friend, they will send "72.73". If a beaver sends "72.73 74.69.70.70" to their friend, what is their friend's name?*）

- (A) Jace
- (B) Jeff
- (C) Jada
- (D) Jedi

### 第 4 题（Easy · `Ireland · Dancing Dress`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-04`
祖莉要为舞蹈比赛做一件演出服，她必须买到**粉色布料**、**剪刀**和**金色星星贴纸**这三样东西（袋子里多装了别的小工具也没关系）。

商店里有 4 种已经装好的手工材料袋（A、B、C、D），请问祖莉应该买哪一袋？

（英文原题：*Zuri needs pink fabric, scissors, and gold stars to make the costume. Which of these craft bags should Zuri buy?*）

![四种手工材料袋](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R2-04.svg)

- (A) 手工袋 A
- (B) 手工袋 B
- (C) 手工袋 C
- (D) 手工袋 D

### 第 5 题（Easy · `Lithuania · Find Animal`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-05`
小海狸宾迪喜欢用折线箭头在字母黑板上拼出动物的英文名字。例如在左侧黑板上，把橙色箭头放上去，顺着箭头走过 3 个字母，正好拼出 `FOX`（狐狸）。

现在请把右侧这个**形状固定、不能旋转**的橙色折线箭头（**向右 1 格 → 向下 2 格 → 向右 1 格**，共经过 5 个字母）平移放到右侧 $4\times 4$ 字母黑板上，请问它拼出的是哪一种动物？

（英文原题：*Beaver Bindi can find animal names on the board in class by using arrows. In the picture below, find the name of the animal represented by the arrow next to the table.*）

![字母黑板与折线箭头找动物](../../questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R2-05.svg)

- (A) MOUSE
- (B) HORSE
- (C) BEAVER
- (D) PANDA
- (E) BEAR

---

## 第二部分：Medium 核心思维区

### 第 6 题（Medium · `Ukraine · Longest Sequence`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-06`
好朋友康妮用 16 颗珠子（蓝圆珠和黑星珠）给你串了一条手链（见下图）。现在手链里**连续相同的珠子**最长只有 4 颗（最左边的 4 颗蓝珠，或最右边的 4 颗黑星珠）。

康妮允许你把其中**任意 2 颗珠子**换成另一种颜色的珠子。请问换完之后，手链里**连续相同珠子最长**可以有多少颗？

（英文原题：*Connie allows you to change any two beads in the chain to the colour of the other bead. After changing two beads, what is the longest possible sequence of the same colour beads in a row inside the chain?*）

![16颗双色珠子手链](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R2-06.svg)

- (A) 7
- (B) 8
- (C) 9
- (D) 10

### 第 7 题（Medium · `Pakistan · Birds Song`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-07`
山洞里住着一只小熊，每天早上它都会听树上三只小鸟——**奥利（记作 `O`）**、**桑迪（记作 `S`）**和**菲利克斯（记作 `F`）**的叫声来预测天气。

只有当叫声顺序**同时满足下面 3 条规则**时，小熊才相信今天是好天气并走出山洞：
1. 三只小鸟（`O`、`S`、`F`）**每一只都至少叫了 1 声**；
2. 奥利（`O`）**恰好只叫了 1 声**；
3. 桑迪（`S`）**至少连续叫了 2 声**（也就是序列里出现挨在一起的 `S-S`）。

请问听到下面哪一串鸟叫声时，小熊会走出山洞？

（英文原题：*Conditions for good weather: 1. All three birds sing at least one sound. 2. Ollie (O) sings exactly one sound. 3. Sandy (S) sings at least two sounds in a row. Which sequence of bird sounds will make the bear come out of the cave?*）

- (A) `S-F-O-F-F-S-F`
- (B) `S-S-S-O-S-S-S`
- (C) `F-S-O-S-S-F-F`
- (D) `S-F-O-S-S-O-F`

### 第 8 题（Medium · `Iceland · Between Dots`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-08`
艾玛在玩一款“点阵画图机器人”。她按下方向键，机器人就会从**画着橙色圆圈的点**出发，每按一个键就沿着那个方向走到紧邻的下一个点并画出一条橙线（上方为 5 步示例）。

现在艾玛从下方点阵的橙圈出发，依次按下了这 **10 个方向键**（`↘ ↘ ↗ ↗ ↑ ↖ ↙ ↖ ↙ ↓`），然后按下绿色开始键。请问机器人画出了哪一幅图？

（英文原题：*Emma pushed the buttons in this sequence, and started on the dot with an orange circle around it. What did the robot draw in this grid?*）

![点阵画图机器人指令与四个图形选项](../../questions/08-measurement-life/assets/Q-2022-BEBRAS-AU-R2-08.svg)

- (A) 图 A（钻石）
- (B) 图 B（房子）
- (C) 图 C（小鱼）
- (D) 图 D（爱心）

### 第 9 题（Medium · `Uruguay · Fruit Road`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-09`
小海狸妮丽达从**家**出发，一路向右走到**河边**（只能向右走，不能回头），把经过路上的 **3 个水果**全部采下来，到了河边一起吃掉。

她希望这 3 个水果里**一定要有菠萝**，但是**一定不能有橙子**。请问她一共有多少条不同的路线可以走？

（英文原题：*Beaver Nerida walks from her home to the river and collects all three fruits on her path. She wants to eat a pineapple but NOT an orange. How many different paths could she use?*）

![海狸家到河边的水果小路决策树](../../questions/04-counting-probability/assets/Q-2022-BEBRAS-AU-R2-09.svg)

- (A) 2 条
- (B) 3 条
- (C) 4 条
- (D) 5 条

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 10 题（Hard · `Taiwan · Napping Together`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-10`
水獭王国里，每当两只水獭相遇时，它们就会在彼此身上绑一根海草，防止午睡时飘散。但是为了避免海草打结，**如果两只水獭已经通过一条海草链（直接或间接地）连在一起了，它们就不再绑新的海草**（见下方 `A-B、A-C、B-C` 示例）。

现在有 6 只水獭（A、B、C、D、E、F）按下面的先后顺序相遇：
**`A - B`，`A - C`，`B - C`，`D - E`，`A - E`，`D - F`，`A - F`**

请问全部相遇结束后，**水獭 A 身上**一共绑着几根海草？

（英文原题：*When two otters meet, they wrap seaweed around themselves unless they are already connected through a seaweed chain. Otters meet in the order: A-B, A-C, B-C, D-E, A-E, D-F, A-F. How many seaweeds are wrapped around otter A?*）

![水獭相遇绑海草规则示例图](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R2-10.svg)

- (A) 2 根
- (B) 3 根
- (C) 4 根
- (D) 5 根

### 第 11 题（Hard · `Saudi Arabia · Flower Growth Phases`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-11`
小海狸波波为科学课拍了 5 张花朵从发芽到盛开的生长照片，但洗出来时**顺序全打乱了**（当前排在位置 1～5，见下图）。

波波想把它们按**正确的生长顺序（从小苗到盛开）从左到右**排好。他每次只能**交换任意 2 张照片**的位置。请问**最少**需要交换几次？

（英文原题：*Beaver Bo wants to rearrange his five flower growth pictures in the correct order from left to right. He can only swap any two pictures at a time. What is the minimum number of swaps needed?*）

![五张打乱顺序的花朵生长照片](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R2-11.svg)

- (A) 3 次
- (B) 4 次
- (C) 5 次
- (D) 6 次

### 第 12 题（Hard · `India · Arranging Shapes`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-12`
小海狸林奇在玩一个 $4\times 4$ 图形棋盘游戏（初始摆放见左上图）。接下来，她按从上到下的顺序做了 **4 次两两交换**（见右上图，每次让那两个图形互相换格子）。

请问 4 次交换全部结束后，**紫色菱形（中间有黑圆点）**最终停在棋盘的哪一个格子里？

（英文原题：*Rinki makes four swaps in order. What will the position of the purple diamond with a black dot be after the last swap?*）

![4×4图形棋盘与四步两两交换](../../questions/02-word-problems/assets/Q-2022-BEBRAS-AU-R2-12.svg)

- (A) 棋盘 A（第 1 行第 3 列）
- (B) 棋盘 B（第 2 行第 1 列）
- (C) 棋盘 C（第 3 行第 2 列）
- (D) 棋盘 D（第 3 行第 4 列）

### 第 13 题（Hard · `Romania · Volcanoes`） $\rightarrow$ `Q-2022-BEBRAS-AU-R2-13`
小恐龙迪诺想沿着石子路从 **A 点**走到 **B 点**。为了安全，每当**某座火山喷发**时，**直接连在这座火山上的所有道路**都会被封闭（直到相邻的路口为止），迪诺不能经过喷发的火山和被封的路。

请问哪**两座火山同时喷发**时，迪诺就**绝对走不到 B 点**了？

（英文原题：*Dino wants to get from point A to point B. If a volcano erupts, all roads connected to the volcano are closed up to the next intersection. Which two volcanoes must erupt at the same time so that Dino can NOT reach point B?*）

![恐龙从A到B的火山石子路网](../../questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R2-13.svg)

- (A) 火山 1 和火山 2
- (B) 火山 3 和火山 2
- (C) 火山 2 和火山 4
- (D) 火山 1 和火山 4


---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **B (6)** | `1★` | 数论 | `G1-05-02` | 四位二进制位权加权编码求值(树石秘密分数) | [Q-2022-BEBRAS-AU-R2-01](../../questions/05-number-theory/Q-2022-BEBRAS-AU-R2-01.md) |
| 2 | Easy | **D (照片D)** | `2★` | 应用题建模 | `G1-02-04` | 多特征属性状态逆向还原(趣味照片滤镜) | [Q-2022-BEBRAS-AU-R2-02](../../questions/02-word-problems/Q-2022-BEBRAS-AU-R2-02.md) |
| 3 | Easy | **B (Jeff)** | `1★` | 组合与逻辑推理 | `G1-07-02` | 字母数字对照表查表译码(海狸ASCII密信) | [Q-2022-BEBRAS-AU-R2-03](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R2-03.md) |
| 4 | Easy | **D (手工袋D)** | `1★` | 组合与逻辑推理 | `G1-07-02` | 忽略干扰项的三条件交集筛选(手工材料袋挑选) | [Q-2022-BEBRAS-AU-R2-04](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R2-04.md) |
| 5 | Easy | **D (PANDA)** | `2★` | 几何与空间 | `G1-03-04` | 二维字母网格固定折线箭头平移匹配(箭头找动物) | [Q-2022-BEBRAS-AU-R2-05](../../questions/03-geometry-spatial/Q-2022-BEBRAS-AU-R2-05.md) |
| 6 | Medium | **C (9)** | `3★` | 组合与逻辑推理 | `G1-07-04` | 限次改色滑动窗口最长连续同色串极值构造(最长珠串) | [Q-2022-BEBRAS-AU-R2-06](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R2-06.md) |
| 7 | Medium | **C (F-S-O-S-S-F-F)** | `2★` | 组合与逻辑推理 | `G1-07-02` | 三规则字符串模式匹配与分类筛选(小鸟报天气) | [Q-2022-BEBRAS-AU-R2-07](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R2-07.md) |
| 8 | Medium | **D (图D，爱心)** | `2★` | 量感与生活数学 | `G1-08-01` | 八方向点阵箭头指令序列轨迹追踪(点阵画图机器人) | [Q-2022-BEBRAS-AU-R2-08](../../questions/08-measurement-life/Q-2022-BEBRAS-AU-R2-08.md) |
| 9 | Medium | **B (3条)** | `3★` | 计数与概率 | `G1-04-02` | 决策树路径条件枚举与排除计数(水果小路) | [Q-2022-BEBRAS-AU-R2-09](../../questions/04-counting-probability/Q-2022-BEBRAS-AU-R2-09.md) |
| 10 | Hard | **B (3根)** | `4★` | 组合与逻辑推理 | `G1-07-02` | 并查集连通性判定与去环连边计数(水獭牵海草午睡) | [Q-2022-BEBRAS-AU-R2-10](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R2-10.md) |
| 11 | Hard | **A (3次)** | `4★` | 组合与逻辑推理 | `G1-07-04` | 置换环分解与任意两两交换最少步数排序(花朵生长排序) | [Q-2022-BEBRAS-AU-R2-11](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R2-11.md) |
| 12 | Hard | **C (棋盘C，第3行第2列)** | `3★` | 应用题建模 | `G1-02-04` | 多步两两交换状态追踪与目标定位(图形棋盘交换) | [Q-2022-BEBRAS-AU-R2-12](../../questions/02-word-problems/Q-2022-BEBRAS-AU-R2-12.md) |
| 13 | Hard | **C (火山2和火山4)** | `4★` | 几何与空间 | `G1-03-04` | 路网双割点断路连通性排除推理(火山封路) | [Q-2022-BEBRAS-AU-R2-13](../../questions/03-geometry-spatial/Q-2022-BEBRAS-AU-R2-13.md) |

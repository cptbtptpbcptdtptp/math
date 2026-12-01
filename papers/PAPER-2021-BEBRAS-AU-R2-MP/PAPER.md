---
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
title: 2021澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Middle Primary Y3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2021
grade: G1-G2
round: Round 2 低段(Y3-4) 严选13/15题
question_count: 13
full_score: 130
base_points: 0
suggested_minutes: 40
overall_difficulty: 2.4★
difficulty_breakdown: {1★: 1, 2★: 8, 3★: 2, 4★: 2, 5★: 0}
domains_covered:
  - 01-calculation-algebra
  - 02-word-problems
  - 03-geometry-spatial
  - 05-number-theory
  - 06-puzzles-arrays
  - 07-combinatorics-logic
question_ids:
  - Q-2021-BEBRAS-AU-R2-01
  - Q-2021-BEBRAS-AU-R2-02
  - Q-2021-BEBRAS-AU-R2-03
  - Q-2021-BEBRAS-AU-R2-04
  - Q-2021-BEBRAS-AU-R2-05
  - Q-2021-BEBRAS-AU-R2-06
  - Q-2021-BEBRAS-AU-R2-07
  - Q-2021-BEBRAS-AU-R2-08
  - Q-2021-BEBRAS-AU-R2-09
  - Q-2021-BEBRAS-AU-R2-10
  - Q-2021-BEBRAS-AU-R2-11
  - Q-2021-BEBRAS-AU-R2-12
  - Q-2021-BEBRAS-AU-R2-13
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2021澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Middle Primary Y3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) / CSIRO Digital Careers 官方发布 2021 Bebras Australia Computational Thinking Challenge Solutions Guide（**Middle Primary Years 3+4**，澳洲 7–8 岁段，精准对标国内 G1–G2 思维竞赛；严格排除 Upper Primary Years 5+6）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题（严格跳过多解、开放拖拽配对及依赖写实插画细节的题目）。
- **建议时长**：40 分钟（可拆分为 Easy/Medium 热身闯关 + Hard 压轴脑暴）。
- **教练使用建议**：本卷是少见的算法压轴盛宴，覆盖图层偏序（Drawing A Robot）、布尔筛选（Bear Selection）、对合替换密码（Crypto Keys）、三属性拉丁方（Street）、嵌套日期倒推（Calendar）、多条件选座（Train Ticket Reservation）、哈希碰撞编码（Book Encoding）、特征加权计分（Picking Mushrooms）、LIFO 借还书栈（Library Books）、奇偶循环自动机等价性（Lisa's Lovely Lyrics，`4★`）、有向家谱图（Family Ties）、四元置换奇偶不变量（Swapping Cats，`4★`）与状态机语法校验（Scarf Making）。

---

## 严选跳过题目清单（宁缺毋滥留档）

| 原题名称 | 命题国 | 原难度 | 跳过原因 |
| :--- | :---: | :---: | :--- |
| `Stamp Collecting` | Australia | Medium | 4 槽开放拖拽填空且依赖 4 档细微缩放尺寸辨别，不符合单选/简答严选标准 |
| `Favourite Animals` | United States | Medium | 11 格无序拖拽维恩图（含多余空格与多只写实小动物插画），降维后推理密度偏低 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `Drawing A Robot`, Serbia） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-01`
叶莲娜喜欢用电脑画机器人。她先画好了 4 个独立的部件（头、手臂、身体、轮子），然后按照一定顺序把它们依次叠合在一起，拼成了右侧的完整机器人。

规则是：**每后放上去的新部件，如果和前面的部件有重叠，就会盖在旧部件的上面**。

请问叶莲娜是按照下面哪一种**从先到后**的顺序叠合的？

（英文原题：*Jelena drew the four parts of the robot and merged them into the image shown. Each new robot part in the picture goes above the previous one, if they overlap. Which order of parts did Jelena use?*）

![机器人四个部件与叠合完成图](../../questions/03-geometry-spatial/assets/Q-2021-BEBRAS-AU-R2-01.svg)

- (A) 头、轮子、身体、手臂
- (B) 轮子、身体、头、手臂
- (C) 身体、轮子、手臂、头
- (D) 轮子、头、手臂、身体

### 第 2 题（Easy · `Bear Selection`, Canada） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-02`
小任可以带一只泰迪熊去学校做展示。他要挑一只同时满足下面 **3 个条件**的泰迪熊：
1. **脚上有一颗星星**；
2. 戴着**围巾或者蝴蝶结**（至少有其中一种）；
3. **没有戴眼镜**。

请问小任会选图中的哪一只泰迪熊？

（英文原题：*Ren chooses a bear that has a star on its foot, and is wearing a scarf or a bow, but not glasses. Which bear does Ren choose?*）

![6只特征各异的候选泰迪熊](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-02.svg)

- (A) 泰迪熊 A
- (B) 泰迪熊 B
- (C) 泰迪熊 C
- (D) 泰迪熊 D
- (E) 泰迪熊 E
- (F) 泰迪熊 F

### 第 3 题（Easy · `Crypto Keys`, Canada） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-03`
扬有一把专门写秘密信息的特殊键盘：每当按下一个字母键，屏幕上就会显示出**橙色双箭头另一端**对应的那个字母。

例如：按下 `S`，屏幕上会显示 `E`；反过来按下 `E`，屏幕上就会显示 `S`。

现在扬的屏幕上显示了一串密文：**`NIFMOMB`**。请问扬原来想输入的英文单词是哪一个？

（英文原题：*When a key is pressed, a different letter is displayed on the screen, according to the keyboard map. Jan's screen displays 'NIFMOMB'. What is the original message written by Jan?*）

![带有13对橙色双箭头的密码键盘图](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-03.svg)

- (A) MOLDING
- (B) MERMAID
- (C) MORNING
- (D) MICROBE

### 第 4 题（Easy · `Street`, Hungary） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-04`
苏按照一套严谨的规则画了 3 条街道，每条街道上都排着 **3 座房子**。现在第 3 条街的第 3 座房子空着没画出来。

请你仔细观察第 1 条街和第 2 条街中房子的**屋顶、阁楼小窗、一楼大窗**的变化规律，选出第 3 条街缺少的那座房子！

（英文原题：*Sue draws streets using a system. Can you recognise it? Which house is missing from the 3rd street?*）

![三条街道的房子矩阵与四个候选房子](../../questions/06-puzzles-arrays/assets/Q-2021-BEBRAS-AU-R2-04.svg)

- (A) 房子 A
- (B) 房子 B
- (C) 房子 C
- (D) 房子 D

### 第 5 题（Easy · `Calendar`, Latvia） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-05`
已知：**三天前的前一天，是星期日的前一天。**

请问：**明天**是星期几？

（英文原题：*The day before, three days ago, was the day before Sunday. Which day will tomorrow be?*）

![星期循环参考条与题意卡片](../../questions/02-word-problems/assets/Q-2021-BEBRAS-AU-R2-05.svg)

- (A) 星期一 (Monday)
- (B) 星期日 (Sunday)
- (C) 星期四 (Thursday)
- (D) 星期三 (Wednesday)

---

## 第二部分：Medium 核心思维区

### 第 6 题（Medium · `Train Ticket Reservation`, South Korea） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-06`
亚历克斯和鲍勃周末要坐火车去旅行，打开选座软件后看到了如图所示的车厢座位图（灰色表示**已预订、不可选**，蓝色可选座位分为**朝前**和**朝后**两种，车尾最下方是**零食吧**）。

他们选座必须同时满足 3 个要求：
1. 两人要**紧挨着坐**（同一排、过道同一侧的相邻两座，如 A/B 或 C/D）；
2. 亚历克斯容易晕车，必须坐**朝前**的座位；
3. 鲍勃想坐得**离车尾的零食吧越近越好**。

请问他们应该预订**第几排的哪两个座位**？（例如填写：`第X排 A、B 座`）

（英文原题：*Alex and Bob want to sit next to each other. Alex wants to sit in the forward position. Bob wants to sit as close as possible to the snack bar at the back of the train. Which seats should Alex and Bob book?*）

![火车车厢6排24座选座图与图例](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-06.svg)

### 第 7 题（Medium · `Book Encoding`, Taiwan） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-07`
海狸图书管理员会按照书名上的“海狸字母”，对照上方表格把每个字母依次翻译成数字，拼成这本书的专属编号。

例如：书名如果是 `◎ ◇ ○ ☆ △`，查表依次对应 `5、6、4、3、2`，所以它的编号就是 **`56432`**。

请问下面 A、B、C、D 四本书中，**哪一本的专属编号和中间这本紫色书完全一样**？

（英文原题：*The special number is assigned to each book based on the Bebras letters in the book title according to the table. Which of the following books will have the same special number as the purple book?*）

![海狸字母数字编码对照表与目标紫色书和四本候选书](../../questions/05-number-theory/assets/Q-2021-BEBRAS-AU-R2-07.svg)

- (A) 橘书
- (B) 绿书
- (C) 蓝书
- (D) 黄书

### 第 8 题（Medium · `Picking Mushrooms`, South Korea） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-08`
小海狸苏米去森林里为蘑菇博物馆采集**稀有蘑菇**。每朵蘑菇按它的外观特征累计加分：
- **多层皱褶菌柄**：$+1$ 分；
- **尖角菌盖**：$+2$ 分；
- **白点菌盖**：$+3$ 分；
- **白条纹菌盖**：$+5$ 分。

总分 **0～3 分**是普通蘑菇，总分 **4 分及以上**才是**稀有蘑菇**。请问苏米应该采摘图中的**哪几朵**蘑菇？（请写出所有稀有蘑菇的编号）

（英文原题：*Mushroom total score is 0–3 points = common, 4 points or more = rare. Which rare mushrooms should Somi pick?*）

![蘑菇稀有度评分规则表与森林里的5朵编号蘑菇](../../questions/01-calculation-algebra/assets/Q-2021-BEBRAS-AU-R2-08.svg)

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 9 题（Hard · `Library Books`, Canada） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-09`
海狸镇图书馆里只有一小摞书，借书和还书都严格遵守栈规则：
- **借书**：登记名字，并拿走当前**最上面**的那本书；
- **还书**：登记名字，并把自己借的书放回书堆**最上面**。

周一清晨的书堆顺序（从上到下）和本周 6 条借还记录如图所示。请问最后一位来的**卡托 (Cato)** 借到了哪一本书？

（英文原题：*When a beaver borrows a book, they take the book from the top of the pile. When a beaver returns a book, they place their book back on the top of the pile. Which book did Cato borrow?*）

![海狸镇图书馆书堆初始顺序与本周借还登记簿](../../questions/02-word-problems/assets/Q-2021-BEBRAS-AU-R2-09.svg)

- (A) 《夏洛的网》 (Charlotte's Web)
- (B) 《好奇的乔治》 (Curious George)
- (C) 《狗狗快跑》 (Go, Dog, Go!)
- (D) 《霍比特人》 (The Hobbit)

### 第 10 题（Hard · `Lisa's Lovely Lyrics`, Switzerland） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-10`
小海狸丽莎喜欢按箭头规则图来唱歌：从 **`Start`** 出发，沿着箭头前进并依次唱出箭头上的歌词；走到 **`End`** 时可以结束唱歌，也可以沿着 `Yahoo` 箭头回到 `Start` 继续唱下一段。

图最上方是丽莎的一张**原歌词规则图**。请问下面 **(A)、(B)、(C)** 三张规则图中，**哪一张能唱出的全部歌曲集合和原图完全一模一样**（原图能唱的它都能唱，原图不能唱的它也都不能唱）？

（英文原题：*Consider the diagram which Lisa uses for Lisa's Lovely Lyrics. She begins at Start and follows the arcs; she may finish once she reaches End, or continue via Yahoo. Which of the following three diagrams is for the same songs?*）

![丽莎的原歌词规则图与三个候选规则图A/B/C](../../questions/05-number-theory/assets/Q-2021-BEBRAS-AU-R2-10.svg)

- (A) 规则图 A
- (B) 规则图 B
- (C) 规则图 C

### 第 11 题（Hard · `Family Ties`, Australia） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-11`
下面是一张家族关系图，文字信息如下：
- 莎拉（Sarah）是多米尼克和艾米丽（Emily）的妈妈；
- 多米尼克是哈利的爸爸；哈利是露比的哥哥；
- 罗恩（Ron）是莎拉的爸爸；保罗是多米尼克的爸爸；罗恩是多米尼克的外公。

请问：**罗恩（Ron）和艾米丽（Emily）是什么关系**？

（英文原题：*Sarah is mother to Dominic and Emily. Ron is father to Sarah. How is Ron related to Emily?*）

![七位家庭成员的有向关系图](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-11.svg)

- (A) 罗恩是艾米丽的爸爸
- (B) 罗恩是艾米丽的哥哥
- (C) 罗恩是艾米丽的叔叔/舅舅
- (D) 罗恩是艾米丽的外公（grandfather）

### 第 12 题（Hard · `Swapping Cats`, Canada） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-12`
4 只小猫（依次编号为 1、2、3、4）排成一排，初始顺序如图所示。每次“交换”是指**任意两只小猫互换位置**。

如果先后**恰好进行了 2 次交换**，下面哪一种排队顺序是**不可能**出现的？

（英文原题：*Four cats stand in a line as shown. A swap occurs when any two cats exchange positions. If exactly two swaps occur (one after the other), which of the following cannot be the result?*）

![四只编号小猫初始队形与四个候选队形](../../questions/05-number-theory/assets/Q-2021-BEBRAS-AU-R2-12.svg)

- (A) 顺序 A：`3, 4, 1, 2`
- (B) 顺序 B：`1, 3, 4, 2`
- (C) 顺序 C：`3, 4, 2, 1`
- (D) 顺序 D：`4, 2, 1, 3`

### 第 13 题（Hard · `Scarf Making`, Lithuania） $\rightarrow$ `Q-2021-BEBRAS-AU-R2-13`
有一台自动织围巾的机器，它必须严格按照上方的**箭头规则图**一块接一块地织出花纹：
1. 从左侧**蓝色箭头**进入，织出第 1 块花纹（蓝底白点）；
2. 每次顺着离开当前花纹的一条黑色箭头，织出箭头指向的下一块花纹（绿横条纹上方有绕回自己的箭头，可以连续织多块）；
3. 沿着右侧**橙色箭头**离开时，围巾织造完成。

请问下面 A、B、C、D 四条围巾中，**哪一条**是可以由这台机器织出来的？

（英文原题：*The rules that the machine follows to create the pattern of the scarf is shown in the diagram. Which scarf can be made by following the above rules?*）

![围巾织造机5状态规则图与四条候选围巾](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-13.svg)

- (A) 围巾 A
- (B) 围巾 B
- (C) 围巾 C
- (D) 围巾 D

---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **A** (头、轮子、身体、手臂) | `2★` | 几何与空间 | `G1-03-05` | 图层前后遮挡偏序关系反推绘制顺序(画机器人) | [Q-2021-BEBRAS-AU-R2-01](../../questions/03-geometry-spatial/Q-2021-BEBRAS-AU-R2-01.md) |
| 2 | Easy | **B** (泰迪熊 B) | `1★` | 组合与逻辑推理 | `G1-07-02` | 多条件与或非布尔逻辑筛选(挑选泰迪熊) | [Q-2021-BEBRAS-AU-R2-02](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R2-02.md) |
| 3 | Easy | **C** (MORNING) | `2★` | 组合与逻辑推理 | `G1-07-02` | 成对互换对合密码逐位解码(密码键盘) | [Q-2021-BEBRAS-AU-R2-03](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R2-03.md) |
| 4 | Easy | **A** (房子 A) | `2★` | 数字谜与数阵 | `G1-06-03` | 多属性拉丁方每行全不重复缺项补全(三条街道的房子) | [Q-2021-BEBRAS-AU-R2-04](../../questions/06-puzzles-arrays/Q-2021-BEBRAS-AU-R2-04.md) |
| 5 | Easy | **C** (星期四) | `2★` | 应用题建模 | `G1-02-04` | 嵌套时间偏移量逆推星期几(日历倒推) | [Q-2021-BEBRAS-AU-R2-05](../../questions/02-word-problems/Q-2021-BEBRAS-AU-R2-05.md) |
| 6 | Medium | **第 6 排 C、D 座** | `2★` | 组合与逻辑推理 | `G1-07-02` | 多约束条件逐步筛选与最优化选址(火车选座) | [Q-2021-BEBRAS-AU-R2-06](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R2-06.md) |
| 7 | Medium | **C** (蓝书，编号 6944) | `2★` | 数论 | `G1-05-02` | 多对一符号数字哈希映射与碰撞查找(图书编码) | [Q-2021-BEBRAS-AU-R2-07](../../questions/05-number-theory/Q-2021-BEBRAS-AU-R2-07.md) |
| 8 | Medium | **②、③、④号蘑菇** | `2★` | 计算与代数 | `G1-01-01` | 多特征加权求和与阈值分类判定(采摘稀有蘑菇) | [Q-2021-BEBRAS-AU-R2-08](../../questions/01-calculation-algebra/Q-2021-BEBRAS-AU-R2-08.md) |
| 9 | Hard | **B** (《好奇的乔治》) | `3★` | 应用题建模 | `G1-02-04` | 后进先出(LIFO)栈结构状态演化模拟(图书馆借还书) | [Q-2021-BEBRAS-AU-R2-09](../../questions/02-word-problems/Q-2021-BEBRAS-AU-R2-09.md) |
| 10 | Hard | **A** (规则图 A) | `4★` | 数论 | `G1-05-01` | 有限状态自动机等价性与奇偶次数不变量(丽莎的奇妙歌词) | [Q-2021-BEBRAS-AU-R2-10](../../questions/05-number-theory/Q-2021-BEBRAS-AU-R2-10.md) |
| 11 | Hard | **D** (罗恩是艾米丽的外公) | `2★` | 组合与逻辑推理 | `G1-07-02` | 有向关系图路径追踪与传递推理(家族关系图) | [Q-2021-BEBRAS-AU-R2-11](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R2-11.md) |
| 12 | Hard | **C** (`3, 4, 2, 1`) | `4★` | 数论 | `G1-05-01` | 四元置换对换次数与奇偶性不变量(小猫交换位置) | [Q-2021-BEBRAS-AU-R2-12](../../questions/05-number-theory/Q-2021-BEBRAS-AU-R2-12.md) |
| 13 | Hard | **B** (围巾 B) | `3★` | 组合与逻辑推理 | `G1-07-01` | 有限状态机有向转移合法性逐段核验(围巾织造机) | [Q-2021-BEBRAS-AU-R2-13](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R2-13.md) |

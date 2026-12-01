---
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
title: 2020澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Years 3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2020
grade: G1-G2
round: Round 2 低段(Y3–4) 严选14/15题（跳Birthday Cake）
question_count: 14
full_score: 140
base_points: 0
suggested_minutes: 40
overall_difficulty: 2.8★
difficulty_breakdown: {1★: 2, 2★: 2, 3★: 7, 4★: 3, 5★: 0}
domains_covered:
  - 02-word-problems
  - 03-geometry-spatial
  - 04-counting-probability
  - 05-number-theory
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2020-BEBRAS-AU-R2-01
  - Q-2020-BEBRAS-AU-R2-02
  - Q-2020-BEBRAS-AU-R2-03
  - Q-2020-BEBRAS-AU-R2-04
  - Q-2020-BEBRAS-AU-R2-05
  - Q-2020-BEBRAS-AU-R2-06
  - Q-2020-BEBRAS-AU-R2-07
  - Q-2020-BEBRAS-AU-R2-08
  - Q-2020-BEBRAS-AU-R2-09
  - Q-2020-BEBRAS-AU-R2-10
  - Q-2020-BEBRAS-AU-R2-11
  - Q-2020-BEBRAS-AU-R2-12
  - Q-2020-BEBRAS-AU-R2-13
  - Q-2020-BEBRAS-AU-R2-14
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2020澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Years 3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) / CSIRO Digital Careers 官方发布 2020 Bebras Australia Computational Thinking Challenge Solutions Guide（**仅严选 Years 3+4 Middle Primary 低段**，澳洲 7–8 岁段精准对标国内 G1–G2 思维竞赛；严格跳过 Years 5+6 至 Years 11+12）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题（严格跳过多解、开放式编程/连线拖拽及原版图面矛盾题）。
- **建议时长**：40 分钟（可拆分为 Easy 基础热身 + Medium/Hard 逻辑算法压轴）。
- **教练使用建议**：本卷堪称小学低段算法思维天花板：包含队列匹配（Lolly Shop）、条件逻辑与真假话矛盾法（Going to the Pool / Laughing Beavers）、三柱栈最少移珠（Arranging Beads）、重叠覆盖最值（Stamps）、带障方格最短路（Golfer Bebras）、滑动窗口约束枚举（Movie Theatre Seats）、布尔 AND/OR 筛选（Let's Decorate）、追加式二进制日志（Lockers and Coding）、网格动态规划最大路径和（Red Riding Hood）、快速排序基准点（Well Placed Towers）、最小集合覆盖（Wood Allergies）、二维密码表（Ancient Message）与二进制硬币分拆（Beaver Coins）。

---

## 严选跳过题目清单（宁缺毋滥留档）

| 原题页码 | 原题名称 | 原难度 | 跳过原因 |
| :---: | :--- | :---: | :--- |
| p.13 | `Birthday Cake` | Easy | 原版 PDF 插画与解析文字存在出入（Cake A 四角及 Cake E 底角仅画了 2 颗草莓而非解析所述仅橙片/香蕉违规），且 5 块蛋糕密集细小水果图标冗余，宁缺毋滥跳过 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `Lolly Shop`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-01`
四只小海狸**亚历克斯（Alex）、鲍勃（Bob）、克洛伊（Chloe）、黛博拉（Deborah）**依次排成一队买棒棒糖，每人只拿 1 根。

店员每次都会把**离当前排在最前面那只海狸最近**的一根棒棒糖发给它（例如，最先发给亚历克斯的是最靠近他的绿方形棒棒糖）。

请问，哪一只小海狸会拿到**红三角形**棒棒糖？

（英文原题：*Beavers Alex, Bob, Chloe and Deborah stand in line. The shopkeeper always gives the lollipop closest to the current beaver. Who is going to get the red, triangular lollipop?*）

![棒棒糖商店排队示意图](../../questions/02-word-problems/assets/Q-2020-BEBRAS-AU-R2-01.svg)

- (A) 亚历克斯 (Alex)
- (B) 鲍勃 (Bob)
- (C) 克洛伊 (Chloe)
- (D) 黛博拉 (Deborah)

### 第 2 题（Easy · `Going to the Pool`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-02`
夏天到了，**12 岁**的姐姐**安琪拉（Angela）**带着 **6 岁**的弟弟**弗雷德（Fred）**一起去游泳池。门口告示牌写着两条规则：
1. 满 **8 岁**（$\ge 8$ 岁）的人可以独自进入游泳池；
2. 不满 **8 岁**（$< 8$ 岁）的小朋友必须由**超过 10 岁**（$> 10$ 岁）的人陪同才能进入。

请问，他们当中**谁被允许进入游泳池**？

（英文原题：*Angela (12) takes her younger brother Fred (6) to the pool. Individuals need to be at least 8 to enter; those under 8 must be accompanied by someone over 10. Who is allowed to enter the pool?*）

![游泳池入口告示牌与两兄妹](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-02.svg)

- (A) 只有弗雷德可以进
- (B) 只有安琪拉可以进
- (C) 两个人都不能进
- (D) 安琪拉和弗雷德都可以一起进

### 第 3 题（Easy · `Laughing Beavers`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-03`
两只小海狸在树下相遇，其中一只为**男孩**，一只为**女孩**；并且**一人穿着黄色衣服，一人穿着红色衣服**。
- 男孩说：“我穿着**黄色**衣服。”
- 女孩说：“我穿着**红色**衣服。”

说完他们俩都哈哈大笑起来，因为他们之中**至少有 1 个人没有说真话**！

请问，**哪一只海狸穿着红色衣服**？

（英文原题：*One is a boy, one is a girl; one wears yellow, one wears red. Boy: 'I'm wearing yellow.' Girl: 'I'm wearing red.' At least one isn't telling the truth. Which beaver is wearing the red shirt?*）

![树下大笑的两只海狸](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-03.svg)

- (A) 男孩
- (B) 女孩

### 第 4 题（Easy · `Arranging Beads`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-04`
5 颗彩色珠子穿在三根竖立的细绳 `A、B、C` 上（左图是起始状态：`A` 绳上有 2 颗黄珠，`B` 绳上有 2 颗蓝珠，`C` 绳上有 1 颗红珠）。

每次只能把某根细绳**最上面**的 1 颗珠子取下来，放到另一根细绳的最上面，这算作 **1 步**。

请问，要把珠子全部移到 `A` 绳上并排成右图的目标顺序（从下到上依次为：**蓝、黄、黄、蓝、红**），**最少**需要多少步？

（英文原题：*Five beads are threaded onto three threads. Moving one top bead to another thread is one step. What is the smallest number of steps needed to reach the target arrangement?*）

![三根细绳移珠子起始与目标状态](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-04.svg)

- (A) 4 步
- (B) 5 步
- (C) 6 步
- (D) 7 步
- (E) 8 步

---

## 第二部分：Medium 核心思维区

### 第 5 题（Medium · `Stamps`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-05`
海狸保罗有 4 枚印章（方格纸每小格边长为 `5 cm`）：
- **印章 A**：`10cm × 10cm` 大方框（$2\times 2$ 格）；
- **印章 B**：`5cm × 5cm` 小方框（$1\times 1$ 格）；
- **印章 C**：`10cm` 长直线（2 格）；
- **印章 D**：`5cm` 短直线（1 格）。

他已经盖出了两个示例图案（允许印章线条**重复叠加**，但不能画出图案以外的多余线条）：
- 图案 ①：用印章 B 盖 4 次，总共盖了 **4 次**；
- 图案 ②：用印章 B 盖 1 次 + 印章 D 盖 2 次，总共盖了 **3 次**。

现在保罗想盖出**图案 ③**（高 3 格、宽 2 格，中间有两条横线、没有竖线）。请问**最少**只需要盖**几次**印章？

（英文原题：*What is the smallest number that the Stamp Total can be to make pattern 3?*）

![4枚木头印章与3个目标图案](../../questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R2-05.svg)

### 第 6 题（Medium · `Golfer Bebras`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-06`
高尔夫海狸想从**发球起点**出发，严格按照 **`1 → 2 → 3 → 4`** 的顺序走过四个带旗子的球洞。它只能沿着草地上的**白色方格线**行走，每走 1 格白线算 **100 步**（例如从起点直接向右走到 4 号洞是 200 步）。

注意：被**水池、沙坑或灌木丛**挡住的白线不能穿过！请问它按顺序打卡 4 个球洞，**最少**一共要走多少步？

（英文原题：*Golfer Bebras wants to walk from his tee to holes 1, 2, 3, 4 in order along the white grid lines (100 steps per segment) avoiding all obstacles. What is the minimum number of steps?*）

![高尔夫球场地图与障碍图例](../../questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R2-06.svg)

- (A) 1200 步
- (B) 1000 步
- (C) 800 步
- (D) 600 步

### 第 7 题（Medium · `Movie Theatre Seats`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-07`
三位好朋友民俊、素美和智勋一起去电影院选座（图中标 `X` 的座位已被别人选走）。他们各自提出了一个要求：
- **民俊**：“我想坐在电影院的**右侧区域**（7–12 号）。”
- **素美**：“我想咱们三个人**紧挨着坐在一起**（中间不能隔着别人，也不能隔着过道）。”
- **智勋**：“我不想离银幕太近，**不要坐前三排**（不要 A、B、C 排）。”

请问，一共有**多少种**不同的三人选座方案，能同时满足他们三个人的愿望？

（英文原题：*In how many ways can the three friends choose a group of 3 seats so that they all get what they want?*）

![电影院座位图](../../questions/04-counting-probability/assets/Q-2020-BEBRAS-AU-R2-07.svg)

- (A) 3 种
- (B) 4 种
- (C) 5 种
- (D) 6 种

### 第 8 题（Medium · `Let's Decorate`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-08`
戴安娜要为父母的纪念日装饰排成一排的 5 张餐桌。她有**蓝色、橙色**两种桌布，以及**向日葵、紫郁金香、白雏菊** 3 种花。她的装饰必须**同时满足**两条规则：
1. **鲜花规则**：要么 **3 种花全部都用到**，要么 **只用其中 1 种花**（不能恰好只用 2 种花）；
2. **桌布规则**：相邻的两张餐桌，**不能**铺相同颜色的桌布。

请问戴安娜应该选择下面哪一个装饰方案？

（英文原题：*Rules: (1) Either every kind of flower is used, or only one kind of flower is used; (2) Tablecloths of the same colour shouldn't be on two tables next to each other. Which plan should Diana choose?*）

![5张餐桌的4种装饰方案](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-08.svg)

- (A) 方案 A
- (B) 方案 B
- (C) 方案 C
- (D) 方案 D

### 第 9 题（Medium · `Lockers and Coding`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-09`
健身房有一组 12 个储物柜（4 行 3 列，编号 `11` 到 `43`）。电脑每隔 1 分钟就把当时这 12 个柜子的开/关状态记录成一串 `0` 和 `1`，**直接拼接到原有数据库记录的末尾**。
- **12:30** 时，柜子状态见左上图，数据库记录为：`110000000110`（12 位）；
- **12:31** 时，柜子状态见中上图，数据库记录变成：`110000000110110000011111`（24 位）。

到了 **12:32**，数据库记录变成了：`110000000110110000011111001110000000`（36 位）。
请问 **12:32** 时，储物柜应该是下面哪一张图的样子？

（英文原题：*Data is collected each minute and appended to a database. At 12:32pm the data looks like 110000000110110000011111001110000000. How do the lockers look at 12:32pm?*）

![健身房储物柜状态编码示例与选项](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-09.svg)

- (A) 图 A
- (B) 图 B
- (C) 图 C
- (D) 图 D

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 10 题（Hard · `Red Riding Hood`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-10`
小红帽要穿过一座阶梯形花园去给外婆采花，花园被分成一块块花圃，每块花圃里种着不同数量的红花。

小红帽从**左上角**花圃出发，最后走到**右下角**花圃。每走一步，她**只能向下（↓）或者向右（→）**走到相邻的下一块花圃，不能走其他方向，且经过的每块花圃里的花都会全部采走（包括起点和终点）。

请问，小红帽一路上**最多**一共能采到多少朵花？

（英文原题：*Little Red Riding Hood starts from the top-left flower bed and walks only down or right to the bottom-right flower bed. What is the maximum number of flowers she can collect?*）

![小红帽花园采花阶梯图](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-10.svg)

### 第 11 题（Hard · `Well Placed Towers`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-11`
一排立着 11 座高矮各不相同的高塔（从左到右编号为 `1` 到 `11`，可借助背景水平虚线比较高矮）。

如果一座塔**左边所有的塔都比它矮**，并且**右边所有的塔都比它高**，我们就称这座塔“**位置正好**”。

请问这 11 座高塔中，一共有**几座**“位置正好”的高塔？分别是哪几号？

（英文原题：*A tower is 'well placed' if all the towers to the left of it are shorter, and all the towers to its right are taller. How many towers are 'well placed' and which ones are they?*）

![排成一排的11座高塔与水平虚线](../../questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R2-11.svg)

### 第 12 题（Hard · `Wood Allergies`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-12`
有些小海狸对特定种类的木头过敏。乔治正在为聚会准备木头点心，每种点心只用 1 种木头做成，大家很乐意分享同一种点心。下表列出了参加聚会的 **7 只海狸**各自可以安心食用的木头种类。

为了省时间，乔治想尽量少做几种木头点心，同时保证**每只海狸至少有 1 种点心可以放心吃**。

请问，乔治**最少**需要准备**几种**木头点心？

（英文原题：*What are the fewest types of wood George can use to make snacks so that everyone can eat without getting sick?*）

![6种木头与7只海狸可食用清单](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-12.svg)

- (A) 1 种
- (B) 2 种
- (C) 3 种
- (D) 4 种
- (E) 5 种
- (F) 6 种

### 第 13 题（Hard · `Ancient Message`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-13`
莉娜发现了一块古老的字母密码石板：表中的每一个英文字母，都可以用它**所在行的外框形状**加上**所在列的内部符号**组合起来表示（例如字母 `H` 在第 1 行第 8 列，就由第 1 行的三尖框套上第 8 列的三竖圆组成）。

请根据石板密码表，帮莉娜破译最下方这串由 9 个符号组成的古老密文！

（英文原题：*Each letter symbol is a combination of its row and column symbols. What is the decoded 9-letter message?*）

![古老石板密码表与待破译密文](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-13.svg)

- (A) `LOVEWATER`
- (B) `SLEEPDAYS`
- (C) `LOVEMYSUN`
- (D) `CAREFORME`

### 第 14 题（Hard · `Beaver Coins`） $\rightarrow$ `Q-2020-BEBRAS-AU-R2-14`
海狸国的硬币只有 **`1、2、4、8、16`** 这五种面值（每种面值的硬币都足够多）。小海狸们买东西付钱时，总是习惯用**枚数最少**的硬币刚好凑出精确金额（不找零）。

现在一部新手机售价 **13 海狸币**。请问小海狸应该拿出**哪几枚海狸币**来付钱（一共几枚）？

（英文原题：*Beavers always like to pay for items using the fewest number of beavercoins (1, 2, 4, 8, 16) to make the exact amount. A new phone costs 13 beavercoins. Which beavercoins would a beaver use to pay?*）

![海狸币钱袋与13币手机](../../questions/05-number-theory/assets/Q-2020-BEBRAS-AU-R2-14.svg)

---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **C** (克洛伊) | `1★` | 应用题建模 | `G1-02-02` | 队列与取物顺序一一对应(棒棒糖商店) | [Q-2020-BEBRAS-AU-R2-01](../../questions/02-word-problems/Q-2020-BEBRAS-AU-R2-01.md) |
| 2 | Easy | **D** (两人都可进) | `1★` | 组合与逻辑推理 | `G1-07-02` | 双条件IF-AND规则判别(去游泳池) | [Q-2020-BEBRAS-AU-R2-02](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-02.md) |
| 3 | Easy | **A** (男孩) | `2★` | 组合与逻辑推理 | `G1-07-02` | 真假话矛盾排除推理(大笑的海狸) | [Q-2020-BEBRAS-AU-R2-03](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-03.md) |
| 4 | Easy | **D** (7 步) | `3★` | 组合与逻辑推理 | `G1-07-04` | 三柱栈结构最少步数移珠(整理珠子) | [Q-2020-BEBRAS-AU-R2-04](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-04.md) |
| 5 | Medium | **2** 次 | `3★` | 几何与空间 | `G1-03-01` | 图形重叠覆盖最少盖章次数(木头印章) | [Q-2020-BEBRAS-AU-R2-05](../../questions/03-geometry-spatial/Q-2020-BEBRAS-AU-R2-05.md) |
| 6 | Medium | **A** (1200 步) | `3★` | 几何与空间 | `G1-03-04` | 带障碍方格网分段最短路径(高尔夫海狸) | [Q-2020-BEBRAS-AU-R2-06](../../questions/03-geometry-spatial/Q-2020-BEBRAS-AU-R2-06.md) |
| 7 | Medium | **D** (6 种) | `3★` | 计数与概率 | `G1-04-02` | 多约束条件滑动窗口有序枚举计数(电影院选座) | [Q-2020-BEBRAS-AU-R2-07](../../questions/04-counting-probability/Q-2020-BEBRAS-AU-R2-07.md) |
| 8 | Medium | **B** | `2★` | 组合与逻辑推理 | `G1-07-02` | 布尔AND-OR复合约束筛选(餐桌装饰) | [Q-2020-BEBRAS-AU-R2-08](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-08.md) |
| 9 | Medium | **C** | `3★` | 组合与逻辑推理 | `G1-07-02` | 追加式二进制状态日志解码(储物柜编码) | [Q-2020-BEBRAS-AU-R2-09](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-09.md) |
| 10 | Hard | **41** 朵 | `4★` | 组合与逻辑推理 | `G1-07-04` | 阶梯网格最大路径和标数动态规划(小红帽采花) | [Q-2020-BEBRAS-AU-R2-10](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-10.md) |
| 11 | Hard | **3** 座（第 3、8、9 座） | `4★` | 量感与生活数学 | `G1-08-01` | 双侧高矮全序判别与快速排序基准点(位置正好的高塔) | [Q-2020-BEBRAS-AU-R2-11](../../questions/08-measurement-life/Q-2020-BEBRAS-AU-R2-11.md) |
| 12 | Hard | **C** (3 种) | `4★` | 组合与逻辑推理 | `G1-07-04` | 最小集合覆盖与必选元素突破口(木头过敏) | [Q-2020-BEBRAS-AU-R2-12](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-12.md) |
| 13 | Hard | **A** (`LOVEWATER`) | `3★` | 组合与逻辑推理 | `G1-07-02` | 二维行列组合密码表译码(古老密文) | [Q-2020-BEBRAS-AU-R2-13](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R2-13.md) |
| 14 | Hard | **8、4、1**（共 3 枚） | `3★` | 数论 | `G1-05-02` | 二进制幂次硬币最少枚数凑数(海狸币) | [Q-2020-BEBRAS-AU-R2-14](../../questions/05-number-theory/Q-2020-BEBRAS-AU-R2-14.md) |

---
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
title: 2021澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Middle Primary Y3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2021
grade: G1-G2
round: Round 1 低段(Y3-4) 严选11/15题
question_count: 11
full_score: 110
base_points: 0
suggested_minutes: 35
overall_difficulty: 2.5★
difficulty_breakdown: {1★: 2, 2★: 3, 3★: 4, 4★: 2, 5★: 0}
domains_covered:
  - 02-word-problems
  - 03-geometry-spatial
  - 04-counting-probability
  - 06-puzzles-arrays
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2021-BEBRAS-AU-R1-01
  - Q-2021-BEBRAS-AU-R1-02
  - Q-2021-BEBRAS-AU-R1-03
  - Q-2021-BEBRAS-AU-R1-04
  - Q-2021-BEBRAS-AU-R1-05
  - Q-2021-BEBRAS-AU-R1-06
  - Q-2021-BEBRAS-AU-R1-07
  - Q-2021-BEBRAS-AU-R1-08
  - Q-2021-BEBRAS-AU-R1-09
  - Q-2021-BEBRAS-AU-R1-10
  - Q-2021-BEBRAS-AU-R1-11
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2021澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Middle Primary Y3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) / CSIRO Digital Careers 官方发布 2021 Bebras Australia Computational Thinking Challenge Solutions Guide（**Middle Primary Years 3+4**，澳洲 7–8 岁段，精准对标国内 G1–G2 思维竞赛；严格排除 Upper Primary Years 5+6）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题（严格跳过多解、开放拖拽配对及依赖写实插画细节的题目）。
- **建议时长**：35 分钟（可拆分为 Easy/Medium 热身闯关 + Hard 压轴脑暴）。
- **教练使用建议**：本卷涵盖平面图 4 站闭环推理（Teddy Bear Hunt）、SAT 存在性核查（Creatures Zoo）、曼哈顿距离可达边界（Flying Bees）、德摩根律逻辑否定（Polly's Pets，`4★`）、循环移位规律（Dotted Blocks）、决策树缺项反推（Object Sorter）、二分图唯一匹配（Gifts）、LIFO 栈计数（Bowls）、网格相对转向逆推（Where Do They Live?，`4★`）与多处理器并行调度（Beaver Salon），思维密度极高。

---

## 严选跳过题目清单（宁缺毋滥留档）

| 原题名称 | 命题国 | 原难度 | 跳过原因 |
| :--- | :---: | :---: | :--- |
| `Footprints` | Uruguay | Easy | 依赖卡通机器动物脚掌轮廓细微写实插画比对，算法思维密度偏低 |
| `Bebras Tail` | Lithuania | Easy | 依赖自由手绘不规则曲线海狸尾巴拼块边界比对，不符合简明矢量标准 |
| `Bugs on Branches` | Turkey | Medium | 官方解析明确存在 2 种不同合法解（蜗牛与瓢虫可互换）且为开放连线题，不满足唯一解标准 |
| `Train Tracks` | Portugal | Medium | 官方解析明确存在 2 种不同合法铁轨拼法且为开放拖拽题，不满足唯一解标准 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `Teddy Bear Hunt`, Iceland） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-01`
海狸一家在小镇里玩“寻找泰迪熊”的游戏。他们从标有 **S** 的家出发，沿着绿色的道路散步，**不重复经过同一座房子**，逛完一圈后回到了家。

他们一路上共经过了 **4 只**泰迪熊，原本想给每只遇到的泰迪熊都拍张照，但回到家后发现只拍到了图右侧这 **3 张**照片（紫星熊、橙领结熊、浅棕熊），漏拍了 **1 只**！

请问他们忘记给哪一只泰迪熊拍照了？

（英文原题：*The beaver family went on a teddy bear hunt around their town. They started from their home (marked S). They walked along the roads and went back home. Along the way, they took pictures of the teddy bears that they saw. When they got home, they saw that they only had 3 pictures! Which teddy bear did they forget to take a picture of?*）

![小镇寻熊路线图与已拍照片](../../questions/06-puzzles-arrays/assets/Q-2021-BEBRAS-AU-R1-01.svg)

- (A) 红熊
- (B) 蓝雪花熊
- (C) 深蓝月亮熊
- (D) 深棕熊

### 第 2 题（Easy · `Creatures Zoo`, Ireland） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-02`
奇幻动物园管理员要把不同的小怪兽按每组 3 只分进 4 个园区。图上方标出了两种食性：左边蓝色框里的 **5 种**小怪兽**只吃鱼**，右边绿色框里的 **4 种**小怪兽**只吃植物**。

因为每个园区里的植物长得太茂盛了，规定**每个园区里都必须至少有 1 只吃植物的小怪兽**。

管理员已经按图下方把小怪兽分进了 1 号～4 号园区。请问管理员在**哪几个园区**忘记放吃植物的小怪兽了？（请写出所有漏放的园区编号）

（英文原题：*A zookeeper wants to allocate creatures to different enclosures in groups of three different creatures. Some creatures only eat fish, others only eat plants. Because there is too much vegetation, there has to be at least one plant-eating creature in each enclosure. Select the enclosures where they forgot to put a plant-eating creature.*）

![怪兽食性分类与四个园区安排](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-02.svg)

### 第 3 题（Easy · `Towers of Blocks`, Portugal） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-03`
小海狸萨姆用大小完全相同的积木搭了 3 座积木塔（如图）。他发现其中一座塔比另外两座高，现在他想给较矮的塔再添上一些积木，让 3 座塔变得**一样高**。

在不移动图中任何已有积木的前提下，萨姆**最少**还需要添上几块积木？

（英文原题：*Without moving any of the blocks shown in the figure, what is the smallest number of blocks Sam needs to add in order to make all towers of the same height?*）

![三座不同高度的积木塔](../../questions/02-word-problems/assets/Q-2021-BEBRAS-AU-R1-03.svg)

- (A) 1 块
- (B) 2 块
- (C) 3 块
- (D) 4 块

---

## 第二部分：Medium 核心思维区

### 第 4 题（Medium · `Flying Bees`, Slovakia） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-04`
小蜜蜂在花园方格里飞，**只能向上、下、左、右飞到相邻的格子**（不能斜着飞）。每天早晨从蜂巢出发时，小蜜蜂飞行的距离**不能超过 3 格**（例如右侧示例图中，蜂巢到 `X` 的距离正好是 3 格）。

请问在左侧的 $4 \times 6$ 花园方格图中，小蜜蜂能够飞到**哪几朵花**？（请写出所有能到达的花朵编号）

（英文原题：*Bees can only fly up, down, left, or right from one square to the next (not diagonally). When a bee leaves the hive in the morning, it can fly no more than 3 squares from the hive. Select all the flowers that can be reached by the bees.*）

![小蜜蜂采花方格图与3格距离示例](../../questions/03-geometry-spatial/assets/Q-2021-BEBRAS-AU-R1-04.svg)

### 第 5 题（Medium · `Polly's Pets`, Hungary） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-05`
凯文问波莉：“**果冻是猫，而且泡芙是狗，对吗？**”

波莉回答说：“**不对，那不是真的。**”

根据波莉的回答，下面哪一句话**一定是对的**？

（英文原题：*Kevin asks the following question to Polly, 'Gummy is a cat and Puffy is a dog, right?' Polly responds, 'No, that's not true.' Which of the following statements is true?*）

![凯文与波莉关于宠物的逻辑对话](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-05.svg)

- (A) 果冻不是猫，**而且**泡芙不是狗。
- (B) **要么**果冻不是猫，**要么**泡芙不是狗（两者只占其一，不能同时都不是）。
- (C) 果冻不是猫，**或者**泡芙不是狗（至少有一句是真的）。
- (D) 果冻不是猫，**但是**泡芙是狗。
- (E) 果冻是猫，**但是**泡芙不是狗。
- (F) 关于果冻和泡芙，我们什么结论也得不出来。

### 第 6 题（Medium · `Dotted Blocks`, Lithuania） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-06`
一列有 4 节拖车的小火车正在运送标有黑点（1～4 个点）的积木块。前 3 节拖车已经按照**同一种固定规律**装好了积木。

请问为了延续这个规律，**第 4 节拖车**上应该装下面哪一组积木？

（英文原题：*A train that has 4 trailers carries blocks that are labelled by dots. The 1st, 2nd, and 3rd trailers are already loaded with blocks. The blocks are arranged according to a certain rule. Select the block pattern you would expect to go on the fourth trailer to follow the rule.*）

![四节车厢点点积木小火车与四个选项](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-06.svg)

- (A) 从上到下依次为 3、4、1、2 点
- (B) 从上到下依次为 1、2、3、4 点
- (C) 从上到下依次为 4、3、2、1 点
- (D) 从上到下依次为 2、3、4、1 点

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 7 题（Hard · `Object Sorter`, New Zealand） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-07`
波拉用一张流程图来把衣物整理进 3 个抽屉里。每次她先拿起一件衣物，从最上方出发沿着箭头回答菱形里的问题，根据“是”或“否”顺着箭头往下走，最后放进对应的抽屉里。

整理完成后，3 个抽屉里的衣物如图所示。请问流程图中打着 **“?”** 的菱形里，漏掉的应该是哪一个问题？

（英文原题：*Bora used a flowchart to organise her clothes into 3 different drawers. If her clothes are organised into the drawers as shown, what question is missing from her flowchart?*）

![衣物分类流程图与三个抽屉结果](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-07.svg)

- (A) 它是长袖的吗？（Does it have long sleeves?）
- (B) 它有扣子吗？（Does it have buttons?）
- (C) 它有拉链吗？（Does it have a zipper?）
- (D) 它有口袋吗？（Does it have a pocket?）

### 第 8 题（Hard · `Gifts`, United Kingdom） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-08`
加布里埃拉收到了 5 位好朋友送的 5 份礼物（图中 1～5 号），但礼物卡片都掉了。她记得下面 5 条线索：
- **爱娃 (Ava)** 送的礼物上有**星星**；
- **布莉安娜 (Brianna)** 送的礼物上有**蝴蝶结**；
- **克洛伊 (Chloe)** 送的礼物上有**波浪条纹**；
- **丹尼尔 (Daniel)** 送的礼物是**又长又扁**的；
- **伊森 (Ethan)** 送的礼物**没有蝴蝶结**。

请问 1 号～5 号礼物分别是哪位朋友送的？

（英文原题：*Gabriella received 5 presents but the gift tags have come off. Clues: Ava sent a present with stars; Brianna sent a present with a bow; Chloe sent a present with wavy stripes; Daniel sent a long thin present; Ethan's present did not have a bow. Match the correct present to the friend who sent it.*）

![5份不同包装的编号礼物与5位朋友](../../questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-08.svg)

### 第 9 题（Hard · `Bowls`, Ireland） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-09`
三兄妹想用 **3 个一模一样花纹的碗**吃早餐。橱柜里有一摞共 16 个不同花纹的碗（如图），而且每次**只能从最上面往下依次拿走**。

请问为了凑齐 **3 个相同花纹的碗**，**最少**要从最上面拿走几个碗？

（英文原题：*3 siblings want to eat breakfast from 3 bowls of the same design. Bowls can only be removed from the top of the stack. What is the smallest number of bowls that need to be removed to get 3 bowls of the same design?*）

![一摞16个不同花纹的碗及图例](../../questions/04-counting-probability/assets/Q-2021-BEBRAS-AU-R1-09.svg)

- (A) 13
- (B) 14
- (C) 15
- (D) 16

### 第 10 题（Hard · `Where Do They Live?`, Slovakia） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-10`
亚当（Adam）、埃米尔（Emil）和山姆（Sam）三只小海狸站在学校门口，面对**向右**的箭头方向准备走路回家。他们住在 1～5 号不同的房子里，走路必须遵守以下规则：
- 只能**横着或竖着**走，不能斜着走，也不能穿过深灰色的障碍格；
- **亚当**回家路上恰好**左转 2 次**；
- **山姆**回家路上恰好**先左转 1 次，再右转 1 次**；
- **埃米尔**回家路上恰好**只左转 1 次**。

请问他们三只小海狸分别住在哪一座房子里？

（英文原题：*Adam, Emil and Sam stand in front of their school and face the indicated direction. Adam makes two left turns; Sam makes one left turn followed by one right turn; Emil makes one left turn. Each beaver lives in a different house. They cannot pass through the dark grey squares. Which house does each beaver live in?*）

![海狸小镇网格障碍地图与五座编号房屋](../../questions/08-measurement-life/assets/Q-2021-BEBRAS-AU-R1-10.svg)

- (A) 亚当住 4 号，山姆住 2 号，埃米尔住 5 号
- (B) 亚当住 3 号，山姆住 2 号，埃米尔住 1 号
- (C) 亚当住 4 号，山姆住 2 号，埃米尔住 1 号
- (D) 亚当住 3 号，山姆住 2 号，埃米尔住 4 号

### 第 11 题（Hard · `Beaver Salon`, Canada） $\rightarrow$ `Q-2021-BEBRAS-AU-R1-11`
海狸美容院里有 4 位美容师：伊琳娜、阿贾尼、祖里和皮娅。**每位美容师都会做全部 3 种服务**（毛发蓬松 5 分钟、修磨牙齿 8 分钟、尾巴抛光 15 分钟）。

刚才 4 位美容师**同时**开始为各自面前的客人服务（如图）。只要哪位美容师**最先做完**手头的工作，就会立刻接待等候区的下一位客人。

小海狸奥比（Obi）正在排队等待做“尾巴抛光”。请问**哪一位美容师**会给奥比服务？

（英文原题：*4 stylists work at Beaver Salon: Irina, Ajani, Zuri, and Pia. Each stylist can perform 3 services. Each stylist has just started working on a beaver as shown. As soon as a stylist finishes, they begin work on the next beaver waiting in line. Obi is waiting for a tail polish. Which stylist will work on Obi?*）

![海狸美容院服务耗时表与四位美容师当前工作状态](../../questions/08-measurement-life/assets/Q-2021-BEBRAS-AU-R1-11.svg)

- (A) 伊琳娜 (Irina)
- (B) 阿贾尼 (Ajani)
- (C) 祖里 (Zuri)
- (D) 皮娅 (Pia)

---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **C** (深蓝月亮熊) | `2★` | 数字谜与数阵 | `G1-06-04` | 平面图单连通闭环路径与缺失节点逆推(寻熊散步图) | [Q-2021-BEBRAS-AU-R1-01](../../questions/06-puzzles-arrays/Q-2021-BEBRAS-AU-R1-01.md) |
| 2 | Easy | **1号和3号园区** | `1★` | 组合与逻辑推理 | `G1-07-02` | 集合归类与存在性条件核验(怪兽动物园食性检查) | [Q-2021-BEBRAS-AU-R1-02](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R1-02.md) |
| 3 | Easy | **C** (3 块) | `1★` | 应用题建模 | `G1-02-01` | 只增不减补齐等高求最少差量和(积木塔补高) | [Q-2021-BEBRAS-AU-R1-03](../../questions/02-word-problems/Q-2021-BEBRAS-AU-R1-03.md) |
| 4 | Medium | **2、3、4、6、7、9、10 号花（共 7 朵）** | `3★` | 几何与空间 | `G1-03-04` | 方格曼哈顿距离可达边界判定(小蜜蜂采花) | [Q-2021-BEBRAS-AU-R1-04](../../questions/03-geometry-spatial/Q-2021-BEBRAS-AU-R1-04.md) |
| 5 | Medium | **C** | `4★` | 组合与逻辑推理 | `G1-07-02` | 德摩根律且与或否定推理(波莉的宠物) | [Q-2021-BEBRAS-AU-R1-05](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R1-05.md) |
| 6 | Medium | **B** (1, 2, 3, 4) | `2★` | 组合与逻辑推理 | `G1-07-01` | 四元素循环下移数列规律推理(点点积木小火车) | [Q-2021-BEBRAS-AU-R1-06](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R1-06.md) |
| 7 | Hard | **B** (它有扣子吗？) | `3★` | 组合与逻辑推理 | `G1-07-02` | 决策树流程图缺失分支条件逆推(衣物整理器) | [Q-2021-BEBRAS-AU-R1-07](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R1-07.md) |
| 8 | Hard | **1-伊森，2-爱娃，3-布莉安娜，4-克洛伊，5-丹尼尔** | `3★` | 组合与逻辑推理 | `G1-07-02` | 多线索逐步消元一一对应匹配(五份礼物找主人) | [Q-2021-BEBRAS-AU-R1-08](../../questions/07-combinatorics-logic/Q-2021-BEBRAS-AU-R1-08.md) |
| 9 | Hard | **A** (13) | `3★` | 计数与概率 | `G1-04-03` | 栈顶依次出栈分类计数最先凑齐3个(叠碗拿早餐碗) | [Q-2021-BEBRAS-AU-R1-09](../../questions/04-counting-probability/Q-2021-BEBRAS-AU-R1-09.md) |
| 10 | Hard | **D** (亚当3号、山姆2号、埃米尔4号) | `4★` | 量感与生活数学 | `G1-08-01` | 网格避障与自身视角转向序列逆推目的地(海狸住哪家) | [Q-2021-BEBRAS-AU-R1-10](../../questions/08-measurement-life/Q-2021-BEBRAS-AU-R1-10.md) |
| 11 | Hard | **C** (祖里 Zuri) | `2★` | 量感与生活数学 | `G1-08-03` | 多服务台并行调度与最先空闲分配(海狸美容院) | [Q-2021-BEBRAS-AU-R1-11](../../questions/08-measurement-life/Q-2021-BEBRAS-AU-R1-11.md) |

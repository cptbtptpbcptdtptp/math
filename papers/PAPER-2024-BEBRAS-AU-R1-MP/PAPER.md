---
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
title: 2024澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Middle Primary Y3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2024
grade: G1-G2
round: Round 1 低段(Y3-4) 严选12/15题
question_count: 12
full_score: 120
base_points: 0
suggested_minutes: 40
overall_difficulty: 2.8★
difficulty_breakdown: {1★: 1, 2★: 3, 3★: 5, 4★: 3, 5★: 0}
domains_covered:
  - 02-word-problems
  - 03-geometry-spatial
  - 04-counting-probability
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2024-BEBRAS-AU-R1-01
  - Q-2024-BEBRAS-AU-R1-02
  - Q-2024-BEBRAS-AU-R1-03
  - Q-2024-BEBRAS-AU-R1-04
  - Q-2024-BEBRAS-AU-R1-05
  - Q-2024-BEBRAS-AU-R1-06
  - Q-2024-BEBRAS-AU-R1-07
  - Q-2024-BEBRAS-AU-R1-08
  - Q-2024-BEBRAS-AU-R1-09
  - Q-2024-BEBRAS-AU-R1-10
  - Q-2024-BEBRAS-AU-R1-11
  - Q-2024-BEBRAS-AU-R1-12
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2024澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Middle Primary Y3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) 官方发布 2024 Bebras Australia Computational Thinking Challenge Solutions Guide（**Middle Primary Year 3 & 4**，澳洲 7–8 岁段，精准对标国内 G1–G2 思维竞赛）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题（严格跳过 Upper Primary Year 5 & 6 及多解/开放拖拽/写实插画题）。
- **建议时长**：40 分钟（可拆分为 Easy/Medium 信心闯关 + Hard 压轴脑暴）。
- **教练使用建议**：本卷涵盖非零起点测高（Hat Lineup）、清零重置状态机（Magic Tree）、区间贪心时间统筹（A Day at the Zoo，`G1-08-03`）、三维俯视空间方位（Photo）、多队列 FIFO 交错（Luggage Check-in）与假设反证（Beaverbeard's Gold），逻辑纯度极高，非常适合补强袋鼠/希望杯的高阶逻辑与统筹题型。

---

## 严选跳过题目清单（宁缺毋滥留档）

| 原题编号 | 原题名称 | 原难度 | 跳过原因 |
| :--- | :--- | :---: | :--- |
| `2023-CZ-03` | Sliced Apples | Easy | 4 组开放式拖拽配对，依赖不规则苹果切面籽穴写实细节，不符合单选/简答严选标准 |
| `2023-DE-06` | Tile Land | Medium | 2 槽拖拽拼图且依赖复杂海岸/小船/树木写实插画边界，不符合简明矢量标准 |
| `2023-DE-02` | Flower Shop | Medium | 官方明确存在 2 种不同合法拖拽答案（1 玫瑰+3 绿枝 或 2 雏菊+2 绿枝），不满足唯一解标准 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `2023-SK-04 Zoo Walk`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-01`
马尔科去动物园散步，他一边走一边画了一张散步路线图（从左下角**黑色箭头**出发，一直走到右上角**蓝色终点门**），并把路上遇到的动物依次画在了地图旁。

请问下面哪一句话是**不正确**的？

（英文原题：*Marko went for a walk in a zoo. As he walked, he drew a map of his walk. On the map he added pictures of the animals he saw, showing where he saw them. Which of these sentences is not true?*）

![动物园散步路线](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-01.svg)

- (A) 马尔科最后看到的动物是猫。
- (B) 马尔科最先看到的动物是大象。
- (C) 马尔科看到的第二只动物是猴子。
- (D) 马尔科看完袋鼠之后，接着看到了熊。

### 第 2 题（Easy · `2023-LT-01 Hat Lineup`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-02`
5 只戴着不同颜色帽子的海狸站在画有均匀水平灰线的墙前。请你把这 5 只海狸按**帽子本身的高度从矮到高**排成一排（左边帽子最矮，右边帽子最高）。

请按**从左到右**的顺序，写出它们帽子的颜色排列。

（英文原题：*Sort the beavers in ascending order according to their hats' heights. The beavers to the right must have taller hats than those to their left.*）

![海狸帽子测高排序](../../questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R1-02.svg)

### 第 3 题（Easy · `2023-SA-01 Ball Sort`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-03`
一个大球桶里竖着放了 9 个球，一共有 3 种球（篮球、足球、排球各 3 个）。萨拉想把它们按种类分别装进 3 个小桶里（每个小桶装满 3 个球）。

她每次都从大球桶的**最上面**依次拿出 1 个球，放进对应的小桶中。请问萨拉**最先装满**哪一个小桶？

（英文原题：*There are 9 balls in one big container. There are three different types of ball. Sarah takes the balls, one by one, from the top of the big container and puts them in the container for its type. Which ball container will Sarah fill first?*）

![大球桶分球装桶](../../questions/04-counting-probability/assets/Q-2024-BEBRAS-AU-R1-03.svg)

- (A) 篮球桶
- (B) 足球桶
- (C) 排球桶

### 第 4 题（Easy · `2023-CA-01 Magic Tree`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-04`
小海狸贝恩家门口有一棵魔法苹果树，每当不同动物来访时，树上的苹果数量就会发生变化：
- 每来一只**小鸟**：树上会**长出 2 个**苹果（$+2$）；
- 每来一只**松鼠**：树上会**掉落 1 个**苹果（$-1$，如果树上有苹果的话）；
- 每来一条**小蛇**：树上**所有的苹果瞬间全部消失**（直接变成 $0$）！

这天早晨，树上一共有 **25 个**苹果。贝恩把一整天先后来到树上的 18 只动物画了下来（从左到右按时间顺序）。请问**一天结束时**，树上还剩几个苹果？

（英文原题：*Whenever a bird lands on it, the tree grows 2 apples. Whenever a squirrel climbs up it, the tree drops 1 apple. Whenever a snake visits the tree, all of the apples instantly disappear! One morning the tree contains 25 apples. How many apples are on the tree at the end of the day?*）

![魔法苹果树动物记录](../../questions/02-word-problems/assets/Q-2024-BEBRAS-AU-R1-04.svg)

- (A) 3   (B) 7   (C) 17   (D) 31

---

## 第二部分：Medium 核心思维区

### 第 5 题（Medium · `2023-CA-02 Riccas`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-05`
伊芙琳想研究外星小怪兽“里卡”长什么样。她先仔细观察了**前 5 张照片**，并写下了 4 条完全符合这 5 张照片的笔记。

接着，有人又给她看了**第 6 张照片**，她立刻发现自己之前写的某一条笔记**肯定是错的**！请问下面哪一条笔记**肯定是错的**？

（英文原题：*Evren studies five photos of Riccas and makes notes that accurately describe what she sees. Evren is then shown this sixth photo of a Ricca and realises one of her notes is definitely wrong. Which one is definitely wrong?*）

![六张里卡小怪兽照片](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-05.svg)

- (A) 里卡**总是**长着牙齿。
- (B) 里卡**有时**长着翅膀。
- (C) 里卡要么长着**犄角**，要么长着**3 只眼睛**，但不会同时都有。
- (D) 如果一只里卡正好有 **2 只手臂**，那么它也正好有 **2 条腿**。

### 第 6 题（Medium · `2023-CH-01 Umbrella`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-06`
安娜有一把漂亮的 10 瓣花纹雨伞，每瓣花纹都各不相同（上方是从正上方俯视的样子）。

下面四张从**侧面平视**拍摄的雨伞照片中（每次能看到连续的 5 瓣花纹），请问**哪一张**拍的是安娜的雨伞？

（英文原题：*This is Anna's umbrella. One of the four images below shows Anna's umbrella. Which one?*）

![安娜的花纹雨伞](../../questions/03-geometry-spatial/assets/Q-2024-BEBRAS-AU-R1-06.svg)

- (A) 雨伞 A   (B) 雨伞 B   (C) 雨伞 C   (D) 雨伞 D

### 第 7 题（Medium · `2023-AT-01 A Day at the Zoo`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-07`
安雅去动物园玩一整天，园里有 10 场不同的动物表演与活动（见下方时间表）。

每场活动都必须**从头看到尾、不能中途离场**，而且安雅同一时间只能参加 1 场活动（上一场刚好结束的时刻可以立刻衔接下一场开始）。

请问安雅这一天**最多**可以完整参加多少场活动？

（英文原题：*Anja wants to attend as many activities as possible, but she can only attend one activity at a time and can't leave in the middle. What is the maximum number of activities Anja can attend during a single day?*）

![动物园全天活动时间表](../../questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R1-07.svg)

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 8 题（Hard · `2023-LT-02 Photo`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-08`
小海狸爬上梯子，伸出相机从**正上方往下**给地上靠在一起的 4 根木头拍了一张俯视照片。

请问下面哪一张照片是小海狸刚刚拍出来的？

（英文原题：*The beaver just took a photo. It is one of the four images below. Which one?*）

![海狸从上方俯拍四根木头](../../questions/03-geometry-spatial/assets/Q-2024-BEBRAS-AU-R1-08.svg)

- (A) 照片 A   (B) 照片 B   (C) 照片 C   (D) 照片 D

### 第 9 题（Hard · `2023-PK-08 Luggage Check-in`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-09`
海狸机场有 3 条竖向行李传送带（1、2、3 号），每条传送带上的行李都会**依次向下**自动滑入底部的水平传送带，并沿着**向右（→）**的方向前进。

三条竖向通道之间可以任意穿插放行，但**同一条竖向通道里，靠下的行李一定比靠上的行李先到达水平传送带（即在水平传送带上排在更靠右的前方）**。

请问下面哪一条水平传送带上的行李排列顺序是**可能出现**的？

（英文原题：*The bags already on the three vertical lanes are shown above. Which picture shows a possible order of the bags on the horizontal lane?*）

![机场三条托运通道行李合并](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-09.svg)

- (A) 传送带 A   (B) 传送带 B   (C) 传送带 C   (D) 传送带 D

### 第 10 题（Hard · `2023-DE-04 Karla's Dream House`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-10`
卡拉有三张画着**完全同一片 $12 \times 12$ 网格区域**的地图：地图 1 标出了**森林**（绿色方格），地图 2 标出了**河流**（蓝色方格），地图 3 标出了 **6 座房子**（分别标记为 A、B、C、D、E、F）。

卡拉的梦想小屋必须同时满足两个条件：
1. 位于**森林里**（在地图 1 的绿色格子中）；
2. **紧挨着河岸**（与地图 2 的蓝色河格直接相邻）。

请问哪一座房子是卡拉的梦想小屋？

（英文原题：*Karla has three maps that all show exactly the same area. Karla's dream house is in the forest and close to the riverbank. Which is Karla's dream house?*）

![三图层网格地图叠加](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-10.svg)

- (A) 房子 A   (B) 房子 B   (C) 房子 C   (D) 房子 D   (E) 房子 E   (F) 房子 F

### 第 11 题（Hard · `2023-SK-02 Planting Carrots`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-11`
一只机器兔要在排成一排的 **4 个土堆**上种胡萝卜种子，它能听懂 3 种指令：**向左跳 1 格**、**向右跳 1 格**、**在当前土堆种下 1 颗种子**。

现在机器兔依次执行了图中的 **7 条指令**。我们不知道它最开始站在哪个土堆上，但知道它全程没有跳出这 4 个土堆，并且把 3 颗种子种在了 **3 个不同的土堆**上。

请问执行完所有指令后，胡萝卜种子应该是哪一种分布？

（英文原题：*We don't know which mound the rabbit started on, but we do know that when it followed this sequence, it placed each of the three carrot seeds on different mounds. Which picture shows how the carrot seeds could have been planted?*）

![机器兔种胡萝卜指令与选项](../../questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R1-11.svg)

- (A) 分布 A（第 1、2、4 堆）
- (B) 分布 B（第 1、2、3 堆）
- (C) 分布 C（第 2、3、4 堆）
- (D) 分布 D（第 1、3、4 堆）

### 第 12 题（Hard · `2023-UY-01 Beaverbeard's Gold`） $\rightarrow$ `Q-2024-BEBRAS-AU-R1-12`
一座小岛上有 3 个宝箱：一个在**山洞旁**，一个在**椰子树下**，一个在**海边**。清晨时，3 个宝箱全都是空的。

这一天的某个时刻，海盗大胡子把一袋金子藏进了**其中 1 个宝箱**里。这一天有 3 位游客先后登岛拍照，而且**恰好有 1 位游客是在海盗藏金子之前拍的照片，另外 2 位是在藏金子之后拍的**。幸运的是，3 位游客拍到的宝箱里全都是空的（谁也没发现金子）：
- **爱丽丝**：拍到**海边**的宝箱是空的；
- **鲍勃**：拍到**海边**和**椰子树下**的宝箱都是空的；
- **卡拉**：拍到**山洞旁**和**椰子树下**的宝箱都是空的。

请问海盗把金子藏进了哪一个宝箱里？

（英文原题：*One tourist took their photos before Beaverbeard filled a chest with gold. The other two took their photos after. Luckily no tourist found the gold. Which treasure chest was the gold in?*）

![海盗大胡子的三个宝箱与游客照片](../../questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-12.svg)

- (A) 山洞旁的宝箱
- (B) 椰子树下的宝箱
- (C) 海边的宝箱
- (D) 无法确定

---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **C** | `1★` | 组合与逻辑推理 | `G1-07-02` | 路径顺序表征与真假命题排除(动物园散步) | [Q-2024-BEBRAS-AU-R1-01](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R1-01.md) |
| 2 | Easy | **绿、红、蓝、紫、黄** | `2★` | 量感与生活数学 | `G1-08-01` | 非零起点格线测高与排序(海狸戴帽排队) | [Q-2024-BEBRAS-AU-R1-02](../../questions/08-measurement-life/Q-2024-BEBRAS-AU-R1-02.md) |
| 3 | Easy | **C** (排球桶) | `2★` | 计数与概率 | `G1-04-03` | 栈结构从顶向下分类计数(先装满的小球桶) | [Q-2024-BEBRAS-AU-R1-03](../../questions/04-counting-probability/Q-2024-BEBRAS-AU-R1-03.md) |
| 4 | Easy | **B** (7) | `2★` | 应用题建模 | `G1-02-04` | 识别隐含清零事件与状态机流程图运算(魔法苹果树) | [Q-2024-BEBRAS-AU-R1-04](../../questions/02-word-problems/Q-2024-BEBRAS-AU-R1-04.md) |
| 5 | Medium | **D** | `3★` | 组合与逻辑推理 | `G1-07-02` | 多特征观察与反例证伪逻辑命题(小怪兽里卡) | [Q-2024-BEBRAS-AU-R1-05](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R1-05.md) |
| 6 | Medium | **C** | `3★` | 几何与空间 | `G1-03-03` | 环形花纹顺序旋转不变性与侧视匹配(安娜的雨伞) | [Q-2024-BEBRAS-AU-R1-06](../../questions/03-geometry-spatial/Q-2024-BEBRAS-AU-R1-06.md) |
| 7 | Medium | **5** | `3★` | 量感与生活数学 | `G1-08-03` | 区间不重叠最大活动数时间统筹(动物园的一天) | [Q-2024-BEBRAS-AU-R1-07](../../questions/08-measurement-life/Q-2024-BEBRAS-AU-R1-07.md) |
| 8 | Hard | **D** | `3★` | 几何与空间 | `G1-03-05` | 三维立体俯视图与物体环绕相对方位(海狸拍木头) | [Q-2024-BEBRAS-AU-R1-08](../../questions/03-geometry-spatial/Q-2024-BEBRAS-AU-R1-08.md) |
| 9 | Hard | **A** | `4★` | 组合与逻辑推理 | `G1-07-02` | 多队列先进先出(FIFO)交错合并排伪(机场行李托运) | [Q-2024-BEBRAS-AU-R1-09](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R1-09.md) |
| 10 | Hard | **A** | `3★` | 组合与逻辑推理 | `G1-07-02` | 多图层网格坐标交集筛选(卡拉的梦想小屋) | [Q-2024-BEBRAS-AU-R1-10](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R1-10.md) |
| 11 | Hard | **D** | `4★` | 量感与生活数学 | `G1-08-01` | 指令走位与边界约束逆推起点(机器兔种胡萝卜) | [Q-2024-BEBRAS-AU-R1-11](../../questions/08-measurement-life/Q-2024-BEBRAS-AU-R1-11.md) |
| 12 | Hard | **A** (山洞旁的宝箱) | `4★` | 组合与逻辑推理 | `G1-07-02` | 假设反证法与时间先后矛盾排除(海盗藏宝之谜) | [Q-2024-BEBRAS-AU-R1-12](../../questions/07-combinatorics-logic/Q-2024-BEBRAS-AU-R1-12.md) |

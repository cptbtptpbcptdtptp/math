---
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
title: 2022澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Middle Primary Y3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2022
grade: G1-G2
round: Round 1 低段(Y3-4) 严选11/15题
question_count: 11
full_score: 110
base_points: 0
suggested_minutes: 40
overall_difficulty: 2.7★
difficulty_breakdown: {1★: 1, 2★: 4, 3★: 3, 4★: 3, 5★: 0}
domains_covered:
  - 03-geometry-spatial
  - 06-puzzles-arrays
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2022-BEBRAS-AU-R1-01
  - Q-2022-BEBRAS-AU-R1-02
  - Q-2022-BEBRAS-AU-R1-03
  - Q-2022-BEBRAS-AU-R1-04
  - Q-2022-BEBRAS-AU-R1-05
  - Q-2022-BEBRAS-AU-R1-06
  - Q-2022-BEBRAS-AU-R1-07
  - Q-2022-BEBRAS-AU-R1-08
  - Q-2022-BEBRAS-AU-R1-09
  - Q-2022-BEBRAS-AU-R1-10
  - Q-2022-BEBRAS-AU-R1-11
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2022澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Middle Primary Y3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) 官方发布 2022 Bebras Australia Computational Thinking Challenge Solutions Guide（**Middle Primary Years 3+4**，澳洲 7–8 岁段，精准对标国内 G1–G2 思维竞赛；严格跳过 Upper Primary Years 5+6）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题；凡存在多解、开放拖拽、复杂写实插画或官方原版 PDF 印刷勘误者一律严格剔除并在下方留档。
- **建议时长**：40 分钟（可拆分为 Easy/Medium 信心热身 + Hard 压轴脑暴）。
- **教练使用建议**：本卷含金量极高，覆盖图层遮挡拓扑排序（Coin Triangle、Stamping）、单向只能右转的边界不变量（Dentist）、有向图回溯避环（Do They Meet?）、网格奇偶染色证伪哈密顿路径（Tortoise Path）、志愿冲突最优匹配（Preferences）与串联/并联水渠闸门（Beaver Farmer），非常适合用于提升 G1–G2 逻辑链严谨度。

---

## 严选跳过题目清单（宁缺毋滥留档）

| 来源国家 | 原题名称 | 原难度 | 跳过原因 |
| :--- | :--- | :---: | :--- |
| `India` | Dancing Doll | Easy | 依赖 4 个印度舞者人物与多层细碎服饰花纹写实插画，难以用简明 schematic SVG 忠实呈现且视觉判别易歧义 |
| `Indonesia` | Go to the Market | Easy | 开放拖拽配重题，官方明确存在多种合法装篮方案（'There are actually quite a few possible answers'），不符合单解唯一标准 |
| `Ireland` | Coin Bag | Medium | AMT 2022 官方 PDF 原版存在显著配图印刷勘误（P20 题干 Sam's bag 实为 3 星日+3 红蓝，与选项 1 相同，与 P21 表格 4-2-1-1 矛盾；且选项 3 多画至 9 枚硬币），按宁缺毋滥原则严格剔除 |
| `South Korea` | Moving Balls | Hard | 开放拖拽倒球题，官方明确存在多种不同合法步骤与终局（'There are various solutions'），且 P23 题目仅画 3 球与 P24 解析 6 球不一致 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `Ireland · Football Uniform`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-01`
安妮正在收拾球包准备参加足球赛。她需要带的那件球衣必须同时满足下面三个条件：
1. **没有**条纹；
2. **没有**黑色袖子；
3. 必须有**黑色衣领**。

请问安妮应该带哪一件球衣？

（英文原题：*Anne is packing her bag for a football match. She needs to pack the shirt which does not have stripes and does not have black sleeves. It must have a black collar. Which shirt should Anne pack?*）

![四件候选足球队服](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-01.svg)

- (A) 球衣 A
- (B) 球衣 B
- (C) 球衣 C
- (D) 球衣 D

### 第 2 题（Easy · `Czechia · Coin Triangle`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-02`
艾米莉有 6 枚图案不同的硬币（雪花、水滴、爱心、太阳、五角星、圆点）。她把这 6 枚硬币**一枚接一枚**地摆在桌上，互相叠压成了一个三角形（见右图）。

请问艾米莉**第 4 个**放下去的是哪一枚硬币？

（英文原题：*Emily has six coins. She put the coins on top of each other to make a triangle shape. Which was the fourth coin Emily put down?*）

![六枚硬币叠成的三角形](../../questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R1-02.svg)

- (A) 爱心硬币
- (B) 太阳硬币
- (C) 五角星硬币
- (D) 圆点硬币

### 第 3 题（Easy · `Hungary · Stamping`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-03`
凯西有 4 枚不同的图案印章（太阳、树叶、郁金香、小房子）。她按某种顺序**依次拿起每枚印章，每拿一枚就连续盖 2 次**，再换下一枚印章，最后盖出了下面这张画。

请问凯西**最先使用**的是哪一枚印章？

（英文原题：*Casey has four stamps which make four different pictures. Casey picks up each stamp just once and uses it to stamp twice. Which stamp did Casey use first?*）

![四枚印章盖出的画纸](../../questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R1-03.svg)

- (A) 太阳
- (B) 树叶
- (C) 郁金香
- (D) 小房子

### 第 4 题（Easy · `Czechia · Bridge Builder`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-04`
小海狸贝拉要造一座新木桥，一共需要 4 样东西：**锤子、钉子、木板和绳子**。她家里**已经有锤子和绳子**了，所以只需要去买**钉子和木板**。

村里有 3 家商店（红顶商店、蓝顶商店、绿顶商店），每家店卖的东西如下图所示。贝拉想**去尽量少的商店**就把缺少的东西买齐，请问她需要去哪几家商店？

（英文原题：*Bella has a new building project! She needs a hammer, nails, wooden boards and a rope. She already has a hammer and a rope, so she needs to buy some nails and wooden boards. She wants to visit as few shops as possible. Which of the shops does Bella need to visit?*）

![造桥材料与三家商店货架](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-04.svg)

- (A) 红顶商店和蓝顶商店
- (B) 蓝顶商店和绿顶商店
- (C) 红顶商店和绿顶商店
- (D) 三家商店都要去

---

## 第二部分：Medium 核心思维区

### 第 5 题（Medium · `Uruguay · Orange Juice`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-05`
海狸们在玩一个逻辑小游戏。桌上一字排开 10 瓶橙汁（编号 1 到 10），小海狸卡迈勒只有在一瓶橙汁**同时满足下面两个条件**时，才能喝这一瓶：
1. 紧挨着它**左边**的那一瓶，橙汁比它**少**；
2. 紧挨着它**右边**的那一瓶，橙汁比它**多**。

请问卡迈勒能喝哪几号瓶子里的橙汁？

（英文原题：*Beaver Kamal can drink from a bottle when: A) there is a bottle with less juice immediately to the left of this bottle, and B) there is a bottle with more juice immediately to the right of this bottle. Which bottles can Kamal drink from?*）

![十瓶不同液面高度的橙汁](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-05.svg)

- (A) 4 号和 5 号
- (B) 4 号和 7 号
- (C) 3 号、4 号和 7 号
- (D) 4 号、7 号和 9 号

### 第 6 题（Medium · `Croatia · Dentist`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-06`
小海狸露丝放学后要**先去牙医诊所，再回家**（见左图，露丝从左下角**面朝上方**出发）。为了好玩，她给自己定了行走规则：
1. 每次只能**沿当前朝向直走**到相邻的下一格；
2. 或者停在格子里**向右转 90°**（不能向左转，也不能斜着走）；
3. 以上两种动作可以任意次、任意顺序重复使用。

请问按这个规则，露丝能先到牙医诊所再回家吗？

（英文原题：*Beaver Ruth is heading home from school but first she must go to the dentist. Ruth can only move straight ahead, or turn right. She must NOT go diagonally. Is it possible to go to the dentist first and then home if Ruth follows her rules?*）

![海狸露丝看牙医再回家的方格地图](../../questions/08-measurement-life/assets/Q-2022-BEBRAS-AU-R1-06.svg)

- (A) 不可能同时到达这两个地方
- (B) 可以，需要恰好向右转 2 次
- (C) 可以，需要恰好向右转 4 次
- (D) 可以，需要恰好向右转 6 次

### 第 7 题（Medium · `Slovakia · Necklaces`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-07`
小海狸 Anna、Bella 和 Lena 用珠子串手链来拼出自己的英文名字。
每个英文字母都由一小组**紫色三角形（▲）和蓝色圆珠（●）**表示，相邻两个字母之间用一颗**黄色五角星（★）**隔开。

图中上方已经给出了 **Anna** 和 **Bella** 做好的手链。请问下面哪一条是 **Lena** 做的手链？

（英文原题：*Beavers Anna, Bella and Lena made bracelets to spell out their names. They used different patterns of just two types of bead for each letter, and star beads to separate the letters. Which bracelet did Lena make?*）

![Anna和Bella的名字手链与Lena的四个候选手链](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-07.svg)

- (A) 手链 A
- (B) 手链 B
- (C) 手链 C
- (D) 手链 D

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 8 题（Hard · `Lithuania · Do They Meet?`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-08`
小海狸**利姆（红标“利”，在 A1 荷叶）**和**安妮卡（橙标“安”，在 H3 荷叶）**想在池塘的某一片荷叶上见面。

两只海狸都**只能严格顺着黑色箭头的方向**，一片接一片地跳到相邻荷叶上（不能逆着箭头跳）。请问它们俩**唯一能够相遇**的是哪一片荷叶（请写出坐标，如 `B2`）？

（英文原题：*Beavers Liem and Anika would like to meet on one of the lily pads. They start on different lily pads. The two beavers can only move from one lily pad to the next by following the arrows. On which lily pad can they meet?*）

![8×5荷叶池塘有向箭头图](../../questions/03-geometry-spatial/assets/Q-2022-BEBRAS-AU-R1-08.svg)

- (A) B4
- (B) C5
- (C) E5
- (D) F4

### 第 9 题（Hard · `Germany · Tortoise Path`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-09`
四只小乌龟分别住在 4 个小花园（A、B、C、D）里。花园里绿色的是**草地格**，灰色带石头的是**石块（不能走）**。乌龟只能上下左右相邻移动，不能斜走。

每只乌龟都想从自己现在站着的格子出发，走出一条**“完美吃草路线”**：**把花园里所有的绿色草地格全部走完，而且每个格子恰好只走 1 次（不能重复走）**。

请问下面哪一个花园里的小乌龟**不可能**走出“完美吃草路线”？

（英文原题：*A perfect feeding path is one where the tortoise can move to all the grass squares, while visiting each grass square only once. Which one of the four tortoises cannot take a perfect feeding path?*）

![四只乌龟的小花园草地格](../../questions/06-puzzles-arrays/assets/Q-2022-BEBRAS-AU-R1-09.svg)

- (A) 花园 A
- (B) 花园 B
- (C) 花园 C
- (D) 花园 D

### 第 10 题（Hard · `Germany · Preferences`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-10`
三只小海狸（粉框、绿框、蓝框）各想要一根原木（尖叶木、圆叶木、斑点木，每根只能分给 1 只海狸）。它们在右图写下了各自的**第 1 志愿（1:）和第 2 志愿（2:）**。

它们商量好两条分配规则：
1. 尽量让**拿到第 1 志愿的海狸数量最多**；
2. 每只海狸拿到的原木，**必须是它的第 1 志愿或第 2 志愿**（不能拿没写进志愿的木头）。

请问按这两条规则，**粉框、绿框、蓝框**三只海狸分别应该分到哪一根原木？

（英文原题：*Three beavers each want a log. Rules: 1. Get the highest number of first choices possible. 2. No one should get a stick that isn't either their first or second choice. Which beaver gets which log?*）

![三根原木与三只海狸的第一第二志愿](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-10.svg)

- (A) 粉框=斑点木，绿框=圆叶木，蓝框=尖叶木
- (B) 粉框=圆叶木，绿框=斑点木，蓝框=尖叶木
- (C) 粉框=圆叶木，绿框=尖叶木，蓝框=斑点木
- (D) 粉框=尖叶木，绿框=圆叶木，蓝框=斑点木

### 第 11 题（Hard · `Turkey · Beaver Farmer`） $\rightarrow$ `Q-2022-BEBRAS-AU-R1-11`
农夫默特种了 6 块**麦田**（画着麦穗的黄色田地：1、3、4、7、8、11 号），中间还夹杂着 5 块长不出庄稼的**石头荒地**（棕色田地：2、5、6、9、10 号）。

为了节约用水，默特希望**所有麦田都能浇上水，所有石头荒地都不能进水**。湖水从上方**只能向下流动**（绝不倒流），他可以关闭标有字母 `A` 到 `J` 的任意几个水闸来截断水流。

请问默特应该**关闭哪几个水闸**？

（英文原题：*Farmer Mert only wants to water the wheat fields and block water from flowing to the stony fields. Water only flows downwards. Which gates (A to J) should be closed?*）

![湖泊引水渠与十个闸门A到J](../../questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-11.svg)

- (A) B、F、J
- (B) B、F、H、J
- (C) B、G、H、J
- (D) B、E、F、J


---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **B** | `1★` | 组合与逻辑推理 | `G1-07-02` | 多条件布尔与非筛选(足球队服筛选) | [Q-2022-BEBRAS-AU-R1-01](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R1-01.md) |
| 2 | Easy | **B (太阳硬币)** | `2★` | 几何与空间 | `G1-03-05` | 平面叠压层级与先后顺序拓扑推理(硬币三角形) | [Q-2022-BEBRAS-AU-R1-02](../../questions/03-geometry-spatial/Q-2022-BEBRAS-AU-R1-02.md) |
| 3 | Easy | **A (太阳)** | `2★` | 几何与空间 | `G1-03-05` | 图层遮挡覆盖关系反推最早印章(印章先后顺序) | [Q-2022-BEBRAS-AU-R1-03](../../questions/03-geometry-spatial/Q-2022-BEBRAS-AU-R1-03.md) |
| 4 | Easy | **A (红顶商店和蓝顶商店)** | `2★` | 组合与逻辑推理 | `G1-07-02` | 补集需求分析与最少商店集合覆盖(造桥采买清单) | [Q-2022-BEBRAS-AU-R1-04](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R1-04.md) |
| 5 | Medium | **B (4号和7号)** | `2★` | 组合与逻辑推理 | `G1-07-02` | 左右邻项大小双条件与逻辑筛选(橙汁瓶比多少) | [Q-2022-BEBRAS-AU-R1-05](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R1-05.md) |
| 6 | Medium | **C (可以，需要恰好向右转4次)** | `3★` | 量感与生活数学 | `G1-08-01` | 单向转向指令走位与绕圈右转次数推理(海狸看牙医) | [Q-2022-BEBRAS-AU-R1-06](../../questions/08-measurement-life/Q-2022-BEBRAS-AU-R1-06.md) |
| 7 | Medium | **A (手链A)** | `3★` | 组合与逻辑推理 | `G1-07-02` | 分隔符拆串与摩斯式双珠编码破译(名字手链密码) | [Q-2022-BEBRAS-AU-R1-07](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R1-07.md) |
| 8 | Hard | **B (C5)** | `4★` | 几何与空间 | `G1-03-04` | 有向箭头网格可达集交集与回溯避环(荷叶相会) | [Q-2022-BEBRAS-AU-R1-08](../../questions/03-geometry-spatial/Q-2022-BEBRAS-AU-R1-08.md) |
| 9 | Hard | **C (花园C)** | `4★` | 数字谜与数阵 | `G1-06-04` | 网格不重复遍历全部草地格哈密顿路径判别(乌龟吃草路径) | [Q-2022-BEBRAS-AU-R1-09](../../questions/06-puzzles-arrays/Q-2022-BEBRAS-AU-R1-09.md) |
| 10 | Hard | **A (粉框=斑点木，绿框=圆叶木，蓝框=尖叶木)** | `3★` | 组合与逻辑推理 | `G1-07-02` | 冲突志愿最优化配对分配(海狸选原木) | [Q-2022-BEBRAS-AU-R1-10](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R1-10.md) |
| 11 | Hard | **B (B、F、H、J)** | `4★` | 组合与逻辑推理 | `G1-07-02` | 分支汇流管道布尔与或闸门开关推理(海狸农夫引水) | [Q-2022-BEBRAS-AU-R1-11](../../questions/07-combinatorics-logic/Q-2022-BEBRAS-AU-R1-11.md) |

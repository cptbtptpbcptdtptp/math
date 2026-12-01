---
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
title: 2020澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Years 3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras国际计算思维挑战赛
year: 2020
grade: G1-G2
round: Round 1 低段(Y3–4) 严选11/15题（跳Hats for Snowmen/Plates/Box of Marbles/Animals）
question_count: 11
full_score: 110
base_points: 0
suggested_minutes: 40
overall_difficulty: 2.5★
difficulty_breakdown: {1★: 1, 2★: 4, 3★: 5, 4★: 1, 5★: 0}
domains_covered:
  - 03-geometry-spatial
  - 05-number-theory
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2020-BEBRAS-AU-R1-01
  - Q-2020-BEBRAS-AU-R1-02
  - Q-2020-BEBRAS-AU-R1-03
  - Q-2020-BEBRAS-AU-R1-04
  - Q-2020-BEBRAS-AU-R1-05
  - Q-2020-BEBRAS-AU-R1-06
  - Q-2020-BEBRAS-AU-R1-07
  - Q-2020-BEBRAS-AU-R1-08
  - Q-2020-BEBRAS-AU-R1-09
  - Q-2020-BEBRAS-AU-R1-10
  - Q-2020-BEBRAS-AU-R1-11
recall_tags:
  - S级官方历年正卷
  - 澳大利亚AMT官方解析
  - 计算思维与逻辑推理精选
  - Python独立双盲验算
ingested_at: 2026-11-30
---

# 2020澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Years 3–4) 严选真题卷

- **来源权威性**：Australian Mathematics Trust (AMT) / CSIRO Digital Careers 官方发布 2020 Bebras Australia Computational Thinking Challenge Solutions Guide（**仅严选 Years 3+4 Middle Primary 低段**，澳洲 7–8 岁段精准对标国内 G1–G2 思维竞赛；严格跳过 Years 5+6 至 Years 11+12）。
- **严选标准（宁缺毋滥）**：仅保留单解唯一、题意无歧义且可清晰矢量表达的纯计算思维/逻辑/空间/算法真题（严格跳过多解、开放式编程/连线拖拽及原版图面矛盾题）。
- **建议时长**：40 分钟（可拆分为 Easy 基础热身 + Medium/Hard 逻辑算法压轴）。
- **教练使用建议**：本卷横跨空间四象限图层叠加（Art Scratch Paper）、路标防死循环（Crossroads）、最近邻贪心（Rubbish Robot）、单错海明纠错码（Smoke Signals）、分支循环单步调试（Eddie's Lunch Maze）、一维车道挪车约束（Double Parked）、确定性有限状态机（Space Travel）、ASCII 二进制译码（Binary Bulbs）、齿轮奇偶不变量（Gears in Motion）及集合交差消元（Hamburgers），计算思维与逻辑密度极高。

---

## 严选跳过题目清单（宁缺毋滥留档）

| 原题页码 | 原题名称 | 原难度 | 跳过原因 |
| :---: | :--- | :---: | :--- |
| p.15 | `Hats for Snowmen` | Easy | 4 组互动连线配对题，高度依赖微小雪人与叠帽高度差连线，不适合转单选/简答 |
| p.18 | `Plates` | Medium | 互动拖拽排序题，且原版 PDF 题干槽数（10槽）与解析槽数（9槽）存在图面出入，宁缺毋滥跳过 |
| p.21 | `Box of Marbles` | Medium | 开放式积木拖拽编程题，未限定最短步数时存在多种合法程序，不满足唯一解标准 |
| p.25 | `Animals` | Hard | 开放式围栏拖拽题，且官方解析明确注明存在多种合法解答（multiple correct answers），严格跳过 |

---

## 第一部分：Easy 基础热身区

### 第 1 题（Easy · `Art Scratch Paper`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-01`
刮画纸表面是深灰色的，下面整齐地藏着 **4 块底色**：左上角是**红色**、右上角是**蓝色**、左下角是**橙色**、右下角是**绿色**。用竹笔把表面刮开后，就会露出对应位置的底色。

如果用这种刮画纸画下面 4 幅画，请问**哪一幅画**刮出来后**恰好会显示 3 种颜色**？

（英文原题：*Art Scratch Paper is dark grey but has four colours hidden below. If using Art Scratch Paper, which of these drawings will show exactly three colours?*）

![刮画纸四色底层与4幅作品](../../questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R1-01.svg)

- (A) 小人
- (B) 箭头
- (C) 太阳与云朵
- (D) 螺旋线

### 第 2 题（Easy · `Crossroads`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-02`
小海狸乔丹要按路口箭头路标指示的方向回家（从底部起点走到左上角的家）。可是大风把路口 **①、②、③** 处的 3 块路标吹掉了，现在手里剩下 **`↑`、`→`、`←`** 三块蓝色路标，每个路口恰好放 1 块。

请问把这 3 块路标分别放回 **①、②、③** 处，下面哪一种放法能让乔丹顺利回到家？

（英文原题：*Jordan wants to go home. Normally he follows the directions on the signs, but a strong wind has blown 3 of them away. Place the three blue signs (↑, →, ←) into the three missing spots so Jordan reaches home.*）

![十字路口路标归位图](../../questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R1-02.svg)

- (A) ① `←`，② `→`，③ `↑`
- (B) ① `→`，② `←`，③ `↑`
- (C) ① `↑`，② `←`，③ `→`
- (D) ① `→`，② `↑`，③ `←`

### 第 3 题（Easy · `Rubbish Robot`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-03`
草地上有一台扫地机器人和 8 件垃圾（苹果核、橙色纸杯、红褐铁罐、白色纸巾各 2 件）。

机器人的工作规则非常简单：每次都直线走向**离自己当前位置最近**的那一件垃圾并捡起来，接着从**新位置**再找剩下垃圾中最近的一件，一直重复直到把 8 件垃圾全部捡完。

请问机器人**最后一件**捡起来的是哪一种垃圾？

（英文原题：*A robot picks up rubbish. The robot moves to the closest piece of rubbish and picks it up. It then moves to the next closest piece of rubbish and picks that up, until all rubbish is picked up. Which type of rubbish will the robot pick up last?*）

![草地上的扫地机器人与8件垃圾](../../questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R1-03.svg)

- (A) 苹果核
- (B) 橙色纸杯
- (C) 红褐铁罐
- (D) 白色纸巾

### 第 4 题（Easy · `Smoke Signals`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-04`
天气海狸在山顶用“大云朵”和“小云朵”向山谷发送天气预报（见左侧密码表，每条消息从上到下共 5 朵云）。

今天山谷里的海狸收到了右侧这串烟雾信号，但天气海狸不小心**发错了恰好 1 朵云**（把原本的 1 朵小云错发成了大云，或者把 1 朵大云错发成了小云）。

请问天气海狸原本想发送的是哪一条天气消息？

（英文原题：*The Weather Beaver mistakenly sent either one small cloud instead of a large cloud, or one large cloud instead of a small one. Which message did the Weather Beaver mean to send?*）

![烟雾信号密码表与收到的信号](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-04.svg)

- (A) 雷暴 (Thunderstorm)
- (B) 小雨 (Light Rain)
- (C) 多云 (Cloudy)
- (D) 晴天 (Sunny)

---

## 第二部分：Medium 核心思维区

### 第 5 题（Medium · `Eddie's Lunch Maze`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-05`
到午餐时间啦！小鸟艾迪想顺着迷宫小路走到左上角吃虫子（出发时艾迪在左下角，**面向右方**）。右侧的积木程序原本应该带艾迪走到虫子身边，但其中**恰好有一处（A、B、C、D 中的 1 处）写错了**！

请问哪一处积木有错（只改这一处就能让艾迪顺利吃到虫子）？

（英文原题：*The block code should take Eddie the bird to the worm by the path shown, but there is one mistake in the code. Which part of the block code (A, B, C, or D) contains a mistake?*）

![艾迪的午餐迷宫与积木程序](../../questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R1-05.svg)

- (A) A 处（向前走一步）
- (B) B 处（如果 右边有路）
- (C) C 处（向左转）
- (D) D 处（向右转）

### 第 6 题（Medium · `Double Parked`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-06`
在下面的停车场里，13 辆车（`A` 到 `L` 和 `Q`）停在上方竖向车位里，还有 4 辆车（`P`、`O`、`N`、`M`）横向双排停在车道上，每辆横向车恰好占 **2 个车位宽度**。

当上方某辆车想开出车位时，挡在它正前方的横向车必须沿着车道**向左或向右挪开**（不能开出停车场围墙，也不能撞到别的横向车）。
- 例如：`A` 车前面没车，可以直接开出；`L` 车被 `M` 车挡住，只需要把 `M` 车向左挪 1 格，`L` 车就能开出。

请问上方 13 辆车里，**哪一辆车必须挪动 2 辆横向挡路车**才能开出车位？

（英文原题：*Find the one car that can only get out if two cars move (either forward or backwards).*）

![停车场双排停车示意图](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-06.svg)

### 第 7 题（Medium · `Space Travel`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-07`
宇航员可以乘坐**火箭（橙标 `R`）**或**飞碟（青标 `S`）**沿着箭头方向在星球之间单向飞行。
- 例如：从**金星**出发，依次乘坐 `R → S → S`，会经过 `金星 →(R) 木星 →(S) 海王星 →(S) 土星`。

现在宇航员乔安娜被困在了**海王星**上，她想返回**地球**。请问下面哪一条路线**不能**把她带回地球？

（英文原题：*Joanna is stuck on Neptune and wants to come back home to Earth. Which of these routes will NOT bring Joanna back to Earth?*）

![太空航线图与4条备选路线](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-07.svg)

- (A) `S → S → R`
- (B) `R → S → R → S`
- (C) `R → S → S → S → R`
- (D) `R → R → S`

---

## 第三部分：Hard 逻辑与算法压轴区

### 第 8 题（Hard · `Binary Bulbs`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-08`
小海狸们用一排排灯泡发秘密单词：每个字母对应一行 8 盏灯泡，**熄灭的灯泡代表 `0`，点亮的灯泡代表 `1`**，对照左侧字母密码表就能破译。

右侧是海狸们刚刚发出的 5 行灯泡信号（从上到下依次代表 5 个字母）。请问他们发送的是哪一个英文单词？

（英文原题：*Beavers use binary bulbs (off=0, on=1) and the lookup table to send a 5-letter message. Which message did they send?*）

![二进制灯泡密码表与5行灯泡信号](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-08.svg)

- (A) Happy
- (B) Honey
- (C) Horse
- (D) House

### 第 9 题（Hard · `Gears in Motion`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-09`
图中绿色齿轮 **A** 沿**顺时针**方向转动，我们希望在 A 和橙色齿轮 **B** 之间放进一组相互咬合的青色齿轮，让 B 沿着与 A **相反（逆时针）**的方向转动。

请问应该把下面**哪一组齿轮**放到 A 和 B 之间？

（英文原题：*When green gear A turns clockwise, orange gear B must turn in the opposite direction. Which set of gears should be inserted between A and B?*）

![齿轮A与B及4组备选中间齿轮](../../questions/05-number-theory/assets/Q-2020-BEBRAS-AU-R1-09.svg)

- (A) 2 个齿轮组
- (B) 3 个齿轮组
- (C) 5 个齿轮组
- (D) 1 个大齿轮

### 第 10 题（Hard · `Meal Planning`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-10`
拉朱每天带两个饭盒去学校：一个装**午饭**，另一个装**课间点心**。他早上只有 **30 分钟**时间准备这两个饭盒（两道食物的准备时间加起来**不能超过 30 分钟**）。每种可选食物的准备时间见下图。

请问下面哪一句话是**错误**的？

（英文原题：*Raju only has 30 minutes to prepare both lunchboxes. Which one of the following statements is false?*）

![6种食物的准备时间表](../../questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R1-10.svg)

- (A) 如果拉朱午饭带印度烤饼，他就不能再带三明治当点心。
- (B) 如果拉朱午饭带油煎饼，他只能带脆米沙拉当点心。
- (C) 如果拉朱午饭带米饭，他可以带炒米片当点心。
- (D) 如果拉朱午饭带米饭，他可以带三明治或者脆米沙拉当点心。

### 第 11 题（Hard · `Hamburgers`） $\rightarrow$ `Q-2020-BEBRAS-AU-R1-11`
海狸王汉堡店用 6 种不同的夹心配料（用字母 `A、B、C、D、E、F` 表示）来制作汉堡。上方的表格展示了 4 款汉堡和它们所含的配料代码（**注意：字母顺序并不是夹心的上下顺序**）。

请问下方的 4 个汉堡中，**哪一个**恰好包含配料 **`A、E、F`**？

（英文原题：*BeaverKing uses six fillings (A–F). The fillings are not listed in any particular order. Which of the burgers below has fillings A, E, and F?*）

![海狸王汉堡配料表与4个备选汉堡](../../questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R1-11.svg)

- (A) 汉堡 A
- (B) 汉堡 B
- (C) 汉堡 C
- (D) 汉堡 D

---

## 标准答案速查表

| 题号 | 原档位 | 答案 | 星级 | 所属领域 | 技能点 | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| 1 | Easy | **C** (太阳与云朵) | `1★` | 几何与空间 | `G1-03-01` | 四象限底色刮画区域叠加辨认(刮画纸) | [Q-2020-BEBRAS-AU-R1-01](../../questions/03-geometry-spatial/Q-2020-BEBRAS-AU-R1-01.md) |
| 2 | Easy | **B** (①→, ②←, ③↑) | `2★` | 量感与生活数学 | `G1-08-01` | 路口路标防死循环逆推走位(十字路口) | [Q-2020-BEBRAS-AU-R1-02](../../questions/08-measurement-life/Q-2020-BEBRAS-AU-R1-02.md) |
| 3 | Easy | **B** (橙色纸杯) | `2★` | 几何与空间 | `G1-03-04` | 最近邻贪心路线距离比较(扫地机器人) | [Q-2020-BEBRAS-AU-R1-03](../../questions/03-geometry-spatial/Q-2020-BEBRAS-AU-R1-03.md) |
| 4 | Easy | **C** (多云) | `2★` | 组合与逻辑推理 | `G1-07-02` | 单错位纠错编码与海明距离匹配(烟雾信号) | [Q-2020-BEBRAS-AU-R1-04](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R1-04.md) |
| 5 | Medium | **B** | `3★` | 量感与生活数学 | `G1-08-01` | 循环分支迷宫指令单步排错(艾迪找虫子) | [Q-2020-BEBRAS-AU-R1-05](../../questions/08-measurement-life/Q-2020-BEBRAS-AU-R1-05.md) |
| 6 | Medium | **I** 号车 | `3★` | 组合与逻辑推理 | `G1-07-02` | 一维车道挡路挪车约束分析(双排停车) | [Q-2020-BEBRAS-AU-R1-06](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R1-06.md) |
| 7 | Medium | **B** (`R → S → R → S`) | `3★` | 组合与逻辑推理 | `G1-07-02` | 有向状态机按步追踪排错(太空旅行) | [Q-2020-BEBRAS-AU-R1-07](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R1-07.md) |
| 8 | Hard | **D** (House) | `3★` | 组合与逻辑推理 | `G1-07-02` | 二进制灯泡查表译码与差异位速筛(二进制灯泡) | [Q-2020-BEBRAS-AU-R1-08](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R1-08.md) |
| 9 | Hard | **A** (2 个齿轮组) | `3★` | 数论 | `G1-05-01` | 啮合齿轮转向奇偶不变量推理(转动齿轮) | [Q-2020-BEBRAS-AU-R1-09](../../questions/05-number-theory/Q-2020-BEBRAS-AU-R1-09.md) |
| 10 | Hard | **C** | `2★` | 量感与生活数学 | `G1-08-03` | 总时间上限约束与假命题排除(午餐盒搭配) | [Q-2020-BEBRAS-AU-R1-10](../../questions/08-measurement-life/Q-2020-BEBRAS-AU-R1-10.md) |
| 11 | Hard | **A** | `4★` | 组合与逻辑推理 | `G1-07-02` | 集合交集与差集逐步消元解码(汉堡配料) | [Q-2020-BEBRAS-AU-R1-11](../../questions/07-combinatorics-logic/Q-2020-BEBRAS-AU-R1-11.md) |

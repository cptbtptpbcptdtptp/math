---
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
title: 2023年澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Middle Primary, Years 3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras计算思维挑战赛
year: 2023
grade: G1-G2
round: Round 2 Middle Primary (Year 3–4) 精选12/15题
question_count: 12
full_score: 120
base_points: 0
suggested_minutes: 40
overall_difficulty: 2.4★
difficulty_breakdown: {1★: 2, 2★: 4, 3★: 5, 4★: 1, 5★: 0}
award_benchmarks: {gold_top5pct: 110, silver_top10pct: 95, bronze_top15pct: 80}
domains_covered:
  - 02-word-problems
  - 03-geometry-spatial
  - 05-number-theory
  - 07-combinatorics-logic
  - 08-measurement-life
question_ids:
  - Q-2023-BEBRAS-AU-R2-01
  - Q-2023-BEBRAS-AU-R2-02
  - Q-2023-BEBRAS-AU-R2-03
  - Q-2023-BEBRAS-AU-R2-04
  - Q-2023-BEBRAS-AU-R2-05
  - Q-2023-BEBRAS-AU-R2-06
  - Q-2023-BEBRAS-AU-R2-07
  - Q-2023-BEBRAS-AU-R2-08
  - Q-2023-BEBRAS-AU-R2-09
  - Q-2023-BEBRAS-AU-R2-10
  - Q-2023-BEBRAS-AU-R2-11
  - Q-2023-BEBRAS-AU-R2-12
recall_tags:
  - S级官方历年正卷
  - 2023澳大利亚Bebras计算思维
  - 宁缺毋滥单解严选
  - 官方解析与Python算法双重核验
ingested_at: 2026-11-30
---

# 2023年澳大利亚Bebras国际计算思维挑战赛 · Round 2 低段 (Years 3–4) 严选真题卷

- **权威信源**：Australian Mathematics Trust (AMT) 官方发布的 *Bebras Australia Computational Thinking Challenge 2023 Solutions Guide*（严格限定 **Middle Primary / Years 3+4** 组别，对标中国大陆 G1–G2 竞赛思维水平；Upper Primary Years 5+6 全部跳过）。
- **建议时长**：40 分钟（可拆为「基础+进阶」25 分钟热身与「挑战区」15 分钟攻坚）。
- **教练使用建议**：本卷涵盖顺时针环序、多维属性筛选、AND 逻辑判据、博多二进制编码解码、平衡三进制硬币找零、迷宫箭头指针追踪、双端队列最少取珠、相对视角转向编程、密码规则极值、机器河狸状态机排错、数字前缀树（Trie）位值匹配与方格位移抵消不变量，含金量极高。

---

## 第一部分：基础区（Easy）

### 第 1 题（Easy · Visiting Iguazu Falls） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-01`
玛莎和爸爸去热带雨林看伊瓜苏瀑布。在前往瀑布的路上，他们依次看到了下面这些动物：
**巨嘴鸟 → 猴子 → 浣熊 → 猴子 → 蚂蚁**，最后到达了**瀑布**。

请按照每个圆圈正中间的**顺时针箭头方向**观察，哪一幅图准确记录了玛莎看到动物并到达瀑布的顺序？

（英文原题：*Visiting Iguazu Falls — On the way to the waterfalls, Martha saw: Toucan, Monkey, Coati, Monkey, and Ant, then reached the falls. Moving clockwise, which option represents this order?*）

![Q-2023-BEBRAS-AU-R2-01](../../questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R2-01.svg)

(A) 图 A   (B) 图 B   (C) 图 C   (D) 图 D

### 第 2 题（Easy · Ski Village） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-02`
三只小河狸**佩特拉、维德、安特**在滑雪村迷路了。村里有 5 座小屋（从左到右编号为 **①～⑤ 号**），每只小河狸都记得自己小屋的一些特征（见下方线索表）。

请问，**佩特拉、维德、安特**住的小屋编号依次是哪三座？

（英文原题：*Ski Village — Petra (4 windows, green, black door), Vid (4 windows, not yellow, red door), Ante (2 windows, yellow, blue door). Match each beaver to their hut among the five huts.*）

![Q-2023-BEBRAS-AU-R2-02](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R2-02.svg)

(A) ④号、⑤号、①号   (B) ⑤号、④号、①号   (C) ④号、⑤号、②号   (D) ④号、②号、①号

### 第 3 题（Easy · New Car） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-03`
克里斯汀想买一辆新车，她的要求必须**同时满足**以下 3 个条件：
1. 车身是**红色**的；
2. 动力是**电动**的；
3. 充一次电**至少**能开 **150 公里**。

请查看下方 4 款汽车的参数表，克里斯汀应该买哪一辆车？

（英文原题：*New Car — Christine wants a red, electric car that can drive at least 150 km without recharging. Which car should she purchase?*）

![Q-2023-BEBRAS-AU-R2-03](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R2-03.svg)

(A) Shopper   (B) Comet   (C) AG12   (D) IT Car

---

## 第二部分：进阶区（Medium）

### 第 4 题（Medium · Golden Ticket） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-04`
犰狳玛丽亚和好朋友水豚胡安拿到了一张可以换 4 根玉米的**金色兑换券**，券上印着 4 组由小圆点 `.` 和圆圈 `o` 组成的密码：
**`oo ..o` `o. ..o` `o. o.o` `.o ooo`**

请对照售货机上的**解码表**，破译出他们应该输入的 **4 个大写字母**是什么？

（英文原题：*Golden Ticket — Using the Baudot code table on the vending machine, decode the four symbols `oo ..o`, `o. ..o`, `o. o.o`, `.o ooo` on the golden ticket.*）

![Q-2023-BEBRAS-AU-R2-04](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R2-04.svg)

(A) RSTD   (B) RSVD   (C) QSTD   (D) RSFD

### 第 5 题（Medium · Strange Payment） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-05`
黛莉拉想买一根绳子加固大坝，店员告诉她一共要付 **21 河狸币**。

河狸国只有面值为 **1、3、9、27** 这四种河狸币。今天**黛莉拉和店员各自都只有每种面值的硬币各 1 枚**（即黛莉拉手里有 `1, 3, 9, 27` 各 1 枚，店员手里也有 `1, 3, 9, 27` 各 1 枚）。

请问，黛莉拉怎样才能**刚好付清 21 河狸币**？

（英文原题：*Strange Payment — Denominations are 1, 3, 9, 27. Both Delilah and the clerk have only one coin of each denomination. How can Delilah pay 21 beavercoins?*）

![Q-2023-BEBRAS-AU-R2-05](../../questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-05.svg)

(A) 给店员两枚 9 元币和一枚 3 元币   (B) 给店员一枚 27 元币和一枚 3 元币，店员找回一枚 9 元币   (C) 给店员一枚 27 元币，店员找回一枚 3 元币和一枚 1 元币   (D) 无法刚好付清 21 河狸币

### 第 6 题（Medium · Where Is Beaver?） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-06`
贝拉想从地图上的**【起点】**房间出发，去寻找好朋友波比的房间。地图上每个房间都画着不同的图形符号。

每个箭头代表贝拉顺着该方向的走廊**移动到相邻的下一个房间**。贝拉从【起点】出发，依次执行下面 **10 个箭头指令**：
**`↑` → `→` → `↓` → `↓` → `↑` → `←` → `←` → `↓` → `→` → `→`**

请问，贝拉最后停下来的波比房间，画着哪一个符号？

（英文原题：*Where Is Beaver? — Bella starts at START and follows the 10-arrow sequence `↑ → ↓ ↓ ↑ ← ← ↓ → →`, moving from one room to the next. Which symbol marks Bobby's room?*）

![Q-2023-BEBRAS-AU-R2-06](../../questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-06.svg)

(A) 空心圆   (B) 同心圆   (C) 闪电   (D) 爱心

### 第 7 题（Medium · Making A Necklace） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-07`
莱拉喜欢用一根**不能剪断**的绳子串珠子做项链。绳子的**左端和右端都没有打结**，她可以从左端、也可以从右端把珠子一颗一颗取下来或穿上去。

现在她想把一颗黄色**星星珠**穿到**红色箭头所指的空隙**里，而且希望取下来的珠子数量**越少越好**。请问她**最少**需要取下几颗珠子？

（英文原题：*Making A Necklace — Beads can be removed from either the left or right end of the uncut string. Layla wants to insert a star bead where the arrow points while removing the fewest beads. How many beads should she remove?*）

![Q-2023-BEBRAS-AU-R2-07](../../questions/02-word-problems/assets/Q-2023-BEBRAS-AU-R2-07.svg)

(A) 3 颗   (B) 4 颗   (C) 5 颗   (D) 6 颗

### 第 8 题（Medium · Journey to the Hive） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-08`
一只机器蜜蜂站在 $3\times 3$ 草地最下面一行正中间，**面朝上方**。最上面一行从左到右分别是**黄色蜂巢（▲）、红色蜂巢（●）、蓝色蜂巢（■）**。

机器蜜蜂能听懂 3 种指令（均以**蜜蜂自己当前面对的方向**为准）：
- 蓝色 `↑`：**前进 1 格**（沿当前朝向走 1 格）；
- 绿色 `↱`：**原地右转** $90^\circ$（站在原地不前进）；
- 紫红 `↰`：**原地左转** $90^\circ$（站在原地不前进）。

请问，下面哪一组 5 步指令能让机器蜜蜂刚好走到**黄色蜂巢（左上角）**？

（英文原题：*Journey to the Hive — Using relative commands forward, turn right, turn left, which command sequence takes the robotic bee to the yellow hive?*）

![Q-2023-BEBRAS-AU-R2-08](../../questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-08.svg)

(A) 左转 → 前进 → 右转 → 前进 → 前进   (B) 前进 → 右转 → 左转 → 前进 → 右转   (C) 前进 → 右转 → 前进 → 左转 → 前进   (D) 右转 → 前进 → 左转 → 前进 → 左转

---

## 第三部分：挑战区（Hard）

### 第 9 题（Hard · Password） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-09`
玛吉的学校制定了下面两条**密码规则**：
1. 一个**合格密码**必须同时包含：至少 1 个**小写字母**（如 `a, b`）、至少 1 个**大写字母**（如 `A, B`）、至少 1 个**符号**（如 `,` `!` `_`）和至少 1 个**数字**（如 `0`–`9`）；
2. 在两个合格密码之间，**字符总长度更长**的那一个更安全（更强）。

玛吉想出下面 4 个候选密码，请问哪一个是符合学校规则且**最强**的合格密码？

（英文原题：*Password — A valid password must have at least one lowercase letter, one uppercase letter, one symbol, and one digit; longer valid passwords are stronger. Which of the four is the strongest valid password?*）

(A) `!TAVOUTT2020!!`   (B) `Th1nk,Thin9s2`   (C) `thinkabout20!`   (D) `2020TaT!`

### 第 10 题（Hard · Robot Beaver） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-10`
河狸鲍勃造了一台机器河狸**罗博**帮他建大坝。罗博起点在河的右岸，它**过河只能走 3 号桥**，而且**每次最多只能搬 1 根木头**。

罗博听得懂下面 3 种指令：
- `Tx`：走到 `x` 号地点（`x` 可以是 `1`、`2`、`3`、`4`）；
- `G`：抓起 1 根木头（Grab）；
- `D`：放下手里的木头（Drop）。

例如，指令 `T3 T1 G T3 D` 表示：走过 3 号桥，到 1 号堆抓起木头，再回到 3 号桥把木头放下。

现在鲍勃想让罗博从 **1 号木料堆**和 **2 号木料堆** **各搬 1 根木头**，并把这两根木头都放到 **4 号大坝**里。请问哪一条程序是**正确**的？

（英文原题：*Robot Beaver — Robo can only cross via bridge 3 and carry one log at a time. Commands: Tx, G (grab), D (drop). Which program takes one log from location 1 and one log from location 2 and places both at dam 4?*）

![Q-2023-BEBRAS-AU-R2-10](../../questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-10.svg)

(A) `T3 T1 G T3 T4 D T3 T1 G T3 T4 D`   (B) `T3 T1 G T3 T4 D T3 T2 D T3 T4 D`   (C) `T3 T2 G T3 T4 D T3 T1 G T3 T4 D`   (D) `T3 T1 G T3 D T3 T2 G T3 D T4 T3`

### 第 11 题（Hard · Pool Party Lockers） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-11`
河狸们去参加泳池派对，把各自储物柜的编号纸和钥匙交给老河狸保管。老河狸把所有柜号拆成一位一位的数字，画成了一棵**钥匙密码树**（从最左边的黑点出发，顺着箭头把经过的数字连起来，就是这把钥匙对应的柜号；例如 `2 → 4 → 3` 连着紫六边形钥匙，说明紫六边形钥匙对应 **243** 号柜）。

晚上编号纸不小心沾了水，有些数字糊掉了（用 `X` 表示模糊看不清的 1 位数字）。已知有三个柜子的模糊编号按顺序是：**`73X`、`24XX`、`7X1X`**。

请问，下面哪一组钥匙按顺序正好对应这三个储物柜？

（英文原题：*Pool Party Lockers — Follow the digit Trie from the black dot to each key. Knowing that the keys for locker numbers `73X`, `24XX`, `7X1X` are arranged in order, which set of keys is correct?*）

![Q-2023-BEBRAS-AU-R2-11](../../questions/05-number-theory/assets/Q-2023-BEBRAS-AU-R2-11.svg)

(A) 橙菱形、绿方、青三角   (B) 蓝五边形、橙菱形、绿方   (C) 紫六边形、橙菱形、绿方   (D) 红圆、绿方、青三角

### 第 12 题（Hard · Moving Around） $\rightarrow$ `Q-2023-BEBRAS-AU-R2-12`
一台机器人在 $5\times 5$ 的方格棋盘上移动，每次都从**正中间的黄色起点格**出发，听从 4 种字母指令：
`U`（向上 1 格）、`D`（向下 1 格）、`L`（向左 1 格）、`R`（向右 1 格）。

例如，执行指令 `URDL` 后，机器人转一圈刚好**回到起点格**（如图所示）。

请问，下面哪一条 8 步指令也能让机器人最终**回到正中间的起点格**？

（英文原题：*Moving Around — A robot starts at the centre of a 5×5 grid using commands L, R, U, D. For example, `URDL` returns to start. Which sequence returns to the starting field as well?*）

![Q-2023-BEBRAS-AU-R2-12](../../questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R2-12.svg)

(A) `ULDDRRUR`   (B) `DDRUURUL`   (C) `ULDDRRUL`   (D) `LURRRDLD`

---

## 标准答案速查表

| 题号 | 原卷难度 | 答案 | 星级 | 所属领域 (`skill_id`) | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- |
| 1 | Easy | **C（图 C）** | `1★` | 几何与空间 (`G1-03-03`) | 环形顺时针顺序不变性匹配 | [Q-2023-BEBRAS-AU-R2-01](../../questions/03-geometry-spatial/Q-2023-BEBRAS-AU-R2-01.md) |
| 2 | Easy | **A（④号、⑤号、①号）** | `2★` | 组合与逻辑推理 (`G1-07-02`) | 多属性表格线索与视觉特征交叉筛选 | [Q-2023-BEBRAS-AU-R2-02](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R2-02.md) |
| 3 | Easy | **C（AG12）** | `1★` | 组合与逻辑推理 (`G1-07-02`) | 逻辑与(AND)三条件全满足筛选 | [Q-2023-BEBRAS-AU-R2-03](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R2-03.md) |
| 4 | Medium | **A（RSTD）** | `2★` | 组合与逻辑推理 (`G1-07-02`) | 五位二进制点圈编码查表解码(博多码) | [Q-2023-BEBRAS-AU-R2-04](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R2-04.md) |
| 5 | Medium | **B（给 27 和 3，找回 9）** | `3★` | 量感与生活数学 (`G1-08-03`) | 平衡三进制硬币付钱与找零计算 | [Q-2023-BEBRAS-AU-R2-05](../../questions/08-measurement-life/Q-2023-BEBRAS-AU-R2-05.md) |
| 6 | Medium | **B（同心圆）** | `2★` | 量感与生活数学 (`G1-08-01`) | 多步绝对方向箭头指令迷宫追踪 | [Q-2023-BEBRAS-AU-R2-06](../../questions/08-measurement-life/Q-2023-BEBRAS-AU-R2-06.md) |
| 7 | Medium | **B（4 颗）** | `2★` | 应用题建模 (`G1-02-02`) | 双端开口线串插入位置两端最少移除计数 | [Q-2023-BEBRAS-AU-R2-07](../../questions/02-word-problems/Q-2023-BEBRAS-AU-R2-07.md) |
| 8 | Medium | **A（左转 → 前进 → 右转 → 前进 → 前进）** | `3★` | 量感与生活数学 (`G1-08-01`) | 相对视角转向与前进指令编程(海龟绘图) | [Q-2023-BEBRAS-AU-R2-08](../../questions/08-measurement-life/Q-2023-BEBRAS-AU-R2-08.md) |
| 9 | Hard | **B（`Th1nk,Thin9s2`）** | `3★` | 组合与逻辑推理 (`G1-07-02`) | 四类字符合规过滤与长度极值比较 | [Q-2023-BEBRAS-AU-R2-09](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R2-09.md) |
| 10 | Hard | **C（`T3 T2 G T3 T4 D T3 T1 G T3 T4 D`）** | `3★` | 量感与生活数学 (`G1-08-01`) | 状态机搬运指令序列排错调试 | [Q-2023-BEBRAS-AU-R2-10](../../questions/08-measurement-life/Q-2023-BEBRAS-AU-R2-10.md) |
| 11 | Hard | **A（橙菱形、绿方、青三角）** | `4★` | 数论 (`G1-05-02`) | 数字前缀树(Trie)位数与位值模糊匹配 | [Q-2023-BEBRAS-AU-R2-11](../../questions/05-number-theory/Q-2023-BEBRAS-AU-R2-11.md) |
| 12 | Hard | **C（`ULDDRRUL`）** | `3★` | 几何与空间 (`G1-03-04`) | 方格往返路径横竖方向抵消不变量 | [Q-2023-BEBRAS-AU-R2-12](../../questions/03-geometry-spatial/Q-2023-BEBRAS-AU-R2-12.md) |

---

## 严选跳过记录（宁缺毋滥审计）

本卷原 `Years 3+4` 共 15 题，严格筛除以下 3 道不符合“唯一解 / 非强交互拖拽 / 清晰示意图”标准的题目（`Years 5+6` 共 15 题按范围约束全部跳过）：

| 原题名 | 原卷难度 | 原页码 | 跳过原因 |
| :--- | :---: | :---: | :--- |
| Learn Traditional Art | Easy | p.12 | 交互式 6 卡拖拽排序题，且依赖印度瓦利画微小圆点与螺旋细节区分相邻步骤（违反严选规则 2、3）。 |
| Trail to Grandma | Easy | p.13–14 | 高度依赖区分 6 种细微手绘绿色树冠/树干有机插画，无法以极简清晰矢量示意图无歧义还原（违反严选规则 3）。 |
| Birthday Party | Hard | p.32–33 | 拓扑排序存在 **2 个合法解**，且与 Round 1 第 13 题完全重复（违反严选规则 1、2 及跨卷去重）。 |

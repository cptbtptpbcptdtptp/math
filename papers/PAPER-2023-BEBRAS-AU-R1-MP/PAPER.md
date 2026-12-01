---
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
title: 2023年澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Middle Primary, Years 3–4) 严选真题卷
source_type: 竞赛真题
competition: 澳大利亚Bebras计算思维挑战赛
year: 2023
grade: G1-G2
round: Round 1 Middle Primary (Year 3–4) 精选12/15题
question_count: 12
full_score: 120
base_points: 0
suggested_minutes: 40
overall_difficulty: 2.3★
difficulty_breakdown: {1★: 2, 2★: 6, 3★: 3, 4★: 1, 5★: 0}
award_benchmarks: {gold_top5pct: 110, silver_top10pct: 95, bronze_top15pct: 80}
domains_covered:
  - 02-word-problems
  - 03-geometry-spatial
  - 04-counting-probability
  - 06-puzzles-arrays
  - 07-combinatorics-logic
question_ids:
  - Q-2023-BEBRAS-AU-R1-01
  - Q-2023-BEBRAS-AU-R1-02
  - Q-2023-BEBRAS-AU-R1-03
  - Q-2023-BEBRAS-AU-R1-04
  - Q-2023-BEBRAS-AU-R1-05
  - Q-2023-BEBRAS-AU-R1-06
  - Q-2023-BEBRAS-AU-R1-07
  - Q-2023-BEBRAS-AU-R1-08
  - Q-2023-BEBRAS-AU-R1-09
  - Q-2023-BEBRAS-AU-R1-10
  - Q-2023-BEBRAS-AU-R1-11
  - Q-2023-BEBRAS-AU-R1-12
recall_tags:
  - S级官方历年正卷
  - 2023澳大利亚Bebras计算思维
  - 宁缺毋滥单解严选
  - 官方解析与Python算法双重核验
ingested_at: 2026-11-30
---

# 2023年澳大利亚Bebras国际计算思维挑战赛 · Round 1 低段 (Years 3–4) 严选真题卷

- **权威信源**：Australian Mathematics Trust (AMT) 官方发布的 *Bebras Australia Computational Thinking Challenge 2023 Solutions Guide*（严格限定 **Middle Primary / Years 3+4** 组别，对标中国大陆 G1–G2 竞赛思维水平；Upper Primary Years 5+6 全部跳过）。
- **建议时长**：40 分钟（可拆为「基础+进阶」25 分钟热身与「挑战区」15 分钟攻坚）。
- **教练使用建议**：本卷覆盖周期取模、表格统计、集合差集、栈（LIFO）、拉丁色排除、挑木棒拓扑排序、Map/Filter 流水线、置换追踪、立体堆叠依赖、汉堡多约束检查与贪心最近邻扫地路径，是一套极佳的一二年级计算思维与严谨逻辑实战卷。

---

## 第一部分：基础区（Easy）

### 第 1 题（Easy · Shirts in drawers） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-01`
布菲的床上叠着 **6 件**干净的衬衫，她想把它们放进衣柜的 **4 层抽屉**里（从上到下依次标着 ★、●、■、☾）。

她每次从床上拿 1 件衬衫：先放进最上面的第 1 层（★），接着放第 2 层（●），一路往下放；放完最底层的第 4 层（☾）后，又重新回到最上面的第 1 层（★）继续往下放。

请问，**最后 1 件（第 6 件）衬衫**会被放进哪一层抽屉？

（英文原题：*Shirts in drawers — Buffy has a pile of six clean shirts on her bed. She puts them one by one into four drawers from top to bottom, restarting from the top after the bottom drawer. Into which drawer will she put the last shirt?*）

![Q-2023-BEBRAS-AU-R1-01](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-01.svg)

(A) 第 1 层（★ 抽屉）   (B) 第 2 层（● 抽屉）   (C) 第 3 层（■ 抽屉）   (D) 第 4 层（☾ 抽屉）

### 第 2 题（Easy · Most popular book） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-02`
三位小朋友（分别拿着绿星卡、红方卡、蓝三角卡）经常去图书馆借书。图书管理员把最近 7 次借书的情况记在了下面的**借书记录表**里（左列是借书卡，右列是借走的书）。

请问，哪一本书**被借走的次数最多**？

（英文原题：*Most popular book — Three children often borrow books from the library. Based on the borrowing table between the 3 children's library cards and the 4 books, which book was borrowed the most?*）

![Q-2023-BEBRAS-AU-R1-02](../../questions/04-counting-probability/assets/Q-2023-BEBRAS-AU-R1-02.svg)

(A) 鳄鱼书   (B) 小鸡书   (C) 小猫书   (D) 河狸书

### 第 3 题（Easy · Pearls） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-03`
莫妮卡和迈克尔各自有一条 9 颗珍珠串成的项链。两人分别从自己的项链上取下了一些珍珠，合起来给好朋友安娜串了一条**6 颗珍珠的新项链**。

下图画出了他们**原来**的项链和**现在剩下**的项链。请问下面 `(A)`～`(D)` 中，哪一条才是安娜的新项链？

（英文原题：*Pearls — Monica and Michael each took several pearls from their own necklace to make a new necklace for their friend Anastasia. Comparing before and after, which is Anastasia's necklace?*）

![Q-2023-BEBRAS-AU-R1-03](../../questions/04-counting-probability/assets/Q-2023-BEBRAS-AU-R1-03.svg)

(A) 项链 A（3 颗橙三角 + 3 颗紫方）   (B) 项链 B（2 颗橙三角 + 4 颗紫方）   (C) 项链 C（含绿圆和蓝星）   (D) 项链 D（含绿圆和蓝星）

### 第 4 题（Easy · Lolly container） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-04`
小布有 5 种不同口味和形状的糖果，他要把它们全装进一根细长的糖果筒带去学校。糖果筒只有**最上面有开口**，白天吃糖时只能一颗一颗**从筒口倒出最上面的糖**。

今天他想按下面的顺序吃糖（先吃 ①，最后吃 ⑤）：
**① 绿三角 → ② 青星 → ③ 黄方 → ④ 红圈 → ⑤ 紫五边形**

请问，小布应该按怎样的**先后顺序**把这 5 颗糖依次放进糖果筒里（从**最先放进筒底**到**最后放进筒口**）？

（英文原题：*Lolly container — Brian puts five flavours of lollies into a top-opening tube and eats them as they come out of the top. In what order should he pack the container from first-in to last-in?*）

![Q-2023-BEBRAS-AU-R1-04](../../questions/02-word-problems/assets/Q-2023-BEBRAS-AU-R1-04.svg)

(A) 绿三角 → 青星 → 黄方 → 红圈 → 紫五边形   (B) 紫五边形 → 红圈 → 黄方 → 青星 → 绿三角   (C) 绿三角 → 紫五边形 → 青星 → 红圈 → 黄方   (D) 红圈 → 黄方 → 青星 → 绿三角 → 紫五边形

### 第 5 题（Easy · Robot colours） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-05`
塔维克有 4 个机器人好朋友，每个机器人的**帽子、脸部、双臂、身体、双腿**这五个部位，都只用**红、蓝、绿、黄**四种颜色涂色。

涂色有一条严格规则：**任何两个机器人的同一个部位，都不能涂成相同的颜色**（例如 4 个机器人的帽子颜色必须互不相同）。

根据前 3 个机器人的颜色，请问 **4 号机器人**的【帽子、脸部、双臂、身体、双腿】依次应该涂成什么颜色？

（英文原题：*Robot colours — Four robots are painted using red, blue, green and yellow so that never two robots have the same part painted in the same colour. What will the fourth robot look like?*）

![Q-2023-BEBRAS-AU-R1-05](../../questions/06-puzzles-arrays/assets/Q-2023-BEBRAS-AU-R1-05.svg)

(A) 帽黄、脸绿、臂红、身黄、腿蓝   (B) 帽黄、脸绿、臂红、身绿、腿蓝   (C) 帽绿、脸黄、臂红、身黄、腿蓝   (D) 帽黄、脸蓝、臂红、身黄、腿绿

---

## 第二部分：进阶区（Medium）

### 第 6 题（Medium · Pick up sticks） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-06`
小阮正在玩“挑木棒”游戏，他把 6 根不同颜色、标有字母 **A～F** 的木棒撒在桌上（如下图所示）。拾取规则如下：
- 每次只能拿走 **1 根**木棒；
- 只有当一根木棒**上面没有任何其他木棒压着它**时，才能把它拿走。

请问，小阮应该按照哪一种顺序（从左到右依次拿走）才能把 6 根木棒全部捡起来？

（英文原题：*Pick up sticks — Ruan drops 6 sticks on a table and picks them up one at a time, only picking a stick if no other stick is covering it. In which order should he pick them up?*）

![Q-2023-BEBRAS-AU-R1-06](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-06.svg)

(A) B → E → A → D → F → C   (B) B → A → E → D → F → C   (C) B → E → A → F → D → C   (D) E → B → A → D → F → C

### 第 7 题（Medium · Apples, bananas, broccoli and carrots） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-07`
桌上的 4 个盘子里放着一些**水果（苹果、香蕉）**和**蔬菜（西兰花、胡萝卜）**（如下图所示）：
- **1 号盘**：1 根香蕉
- **2 号盘**：2 朵西兰花、1 个苹果、1 根香蕉
- **3 号盘**：1 朵西兰花、1 根胡萝卜
- **4 号盘**：1 根胡萝卜、1 个苹果、1 根香蕉

现在严格按顺序执行下面 **4 步操作**：
1. 给**每一个**盘子都添上 **1 根香蕉**；
2. 把食物总数量**少于 4 样**的盘子全部拿走；
3. 把剩下盘子里的**所有水果**全部拿走；
4. 把**只剩下胡萝卜**的盘子拿走。

请问，4 步全部做完后，桌上还剩下几个盘子？

（英文原题：*Apples, bananas, broccoli and carrots — Perform the four mapping/filtering actions in order on the four plates. How many plates remain?*）

![Q-2023-BEBRAS-AU-R1-07](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-07.svg)

(A) 1 个   (B) 2 个   (C) 3 个   (D) 4 个

### 第 8 题（Medium · Sticker collection） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-08`
阿杰、迪雅、拉姆和希玛四位小朋友要分 **4 张新贴纸**：**汽车、汉堡、小狗、花朵**，每人分到 1 张最符合自己喜好的贴纸。

已知下面 4 条线索：
1. 阿杰不喜欢汽车，但非常喜欢**零食**；
2. 迪雅**不喜欢花朵**；
3. 拉姆把自己原本拿到的**汽车贴纸和迪雅交换了**；
4. 希玛是个**动物爱好者**。

请问，**阿杰、迪雅、拉姆、希玛**最后分别拿到了哪张贴纸？

（英文原题：*Sticker collection — Four students share four stickers (car, burger, dog, flower) based on four clues including an exchange between Ram and Divya. Which final stickers do Ajay, Divya, Ram and Seema get?*）

![Q-2023-BEBRAS-AU-R1-08](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-08.svg)

(A) 阿杰-汉堡，迪雅-汽车，拉姆-花朵，希玛-小狗   (B) 阿杰-汉堡，迪雅-花朵，拉姆-汽车，希玛-小狗   (C) 阿杰-小狗，迪雅-汽车，拉姆-花朵，希玛-汉堡   (D) 阿杰-花朵，迪雅-汽车，拉姆-汉堡，希玛-小狗

### 第 9 题（Medium · Lila's guessing game） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-09`
莉拉和朋友们玩猜宝游戏。游戏开始时，她在 **A 袋**放入一颗**弹珠**，在 **B 袋**放入一颗**宝石**，在 **C 袋**放入一张**纸条**。

接着朋友们闭上眼睛，莉拉按顺序进行了 **3 次交换**：
1. 第 1 次：交换 **A 袋和 B 袋**里的物品；
2. 第 2 次：交换 **A 袋和 C 袋**里的物品；
3. 第 3 次：交换 **B 袋和 C 袋**里的物品。

请问 3 次交换结束后，**A 袋、B 袋、C 袋**里现在依次装着什么？

（英文原题：*Lila's guessing game — Start: A=marble, B=gem, C=paper. Swap(A,B), then Swap(A,C), then Swap(B,C). Where are Lila's items now?*）

![Q-2023-BEBRAS-AU-R1-09](../../questions/02-word-problems/assets/Q-2023-BEBRAS-AU-R1-09.svg)

(A) A 袋-纸条，B 袋-宝石，C 袋-弹珠   (B) A 袋-宝石，B 袋-纸条，C 袋-弹珠   (C) A 袋-纸条，B 袋-弹珠，C 袋-宝石   (D) A 袋-弹珠，B 袋-纸条，C 袋-宝石

### 第 10 题（Medium · Building instruction） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-10`
在河狸王国，起重机按照指令的先后顺序，一次吊起 1 块积木，放到灰色**底座（Base）**上，或者**已经放好的积木正上方**（积木不能凭空悬在半空中）。

左边画出了要建造的**目标积木房子**：底座左边叠着「下红方、上灰三角」；底座右边从下到上叠着「青方、黄方、红方」。

请问，右边的 4 条建造指令中，哪一条**【不能】**搭出左边的房子？

（英文原题：*Building instruction — A crane places blocks in order onto the base or on top of another already-placed block. Which of the building instructions below cannot be used to build the house?*）

![Q-2023-BEBRAS-AU-R1-10](../../questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R1-10.svg)

(A) 底座 → 红 → 青 → 黄 → 灰三角 → 红   (B) 底座 → 青 → 灰三角 → 红 → 黄 → 红   (C) 底座 → 红 → 青 → 灰三角 → 黄 → 红   (D) 底座 → 青 → 黄 → 红 → 红 → 灰三角

---

## 第三部分：挑战区（Hard）

### 第 11 题（Hard · Burger recipe） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-11`
小美正在按下面 **3 条严格配方规则**制作汉堡（最顶上和最底下都是面包）：
1. **番茄酱**必须**紧挨着**放在**肉饼**的正上方；
2. **肉饼和芝士**都必须在**酸黄瓜、生菜、洋葱**的下面；
3. **洋葱**不能接触到顶层面包，也不能接触到底层面包。

看图中的食材图例和 4 个候选汉堡，请问哪一个汉堡**完全符合**所有规则？

（英文原题：*Burger recipe — Rules: 1. Sauce right above meat. 2. Meat and cheese below pickles, lettuce and onions. 3. Onions not in contact with buns. Which burger is correctly made?*）

![Q-2023-BEBRAS-AU-R1-11](../../questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-11.svg)

(A) 汉堡 A   (B) 汉堡 B   (C) 汉堡 C   (D) 汉堡 D

### 第 12 题（Hard · Robot cleaning up trash） $\rightarrow$ `Q-2023-BEBRAS-AU-R1-12`
丽娜的扫地机器人 **TUX** 正在方格草地上清理 7 件垃圾（图中分别标为 **A～G**）。TUX 每次只能**向上、下、左、右**移动到相邻方格（走 1 格算 1 步）。

TUX 的工作规则如下：
1. 从当前位置自动寻找**步数最少（最近）**的那一件垃圾；
2. 走过去把这件垃圾捡起来；
3. 从**这个新位置**出发，再次寻找剩下垃圾里步数最少的一件并捡起，不断重复直到全部捡完。

请问，TUX **最后一件**捡起的垃圾是哪一件？

（英文原题：*Robot cleaning up trash — TUX moves up/down/left/right on a grid, always moving to the nearest remaining piece of garbage and picking it up. Which piece of garbage will TUX pick up last?*）

![Q-2023-BEBRAS-AU-R1-12](../../questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R1-12.svg)

(A) 左上角的包装纸 A   (B) 右上角的纸杯 B   (C) 右下角的包装纸 F   (D) 左下角的苹果核 G

---

## 标准答案速查表

| 题号 | 原卷难度 | 答案 | 星级 | 所属领域 (`skill_id`) | 母题 (`Archetype`) | 单题卡链接 |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- |
| 1 | Easy | **B（第 2 层 ● 抽屉）** | `1★` | 组合与逻辑推理 (`G1-07-01`) | 周期轮流分配与带余定位 | [Q-2023-BEBRAS-AU-R1-01](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R1-01.md) |
| 2 | Easy | **C（小猫书）** | `1★` | 计数与概率 (`G1-04-03`) | 数据表分类频次统计找众数 | [Q-2023-BEBRAS-AU-R1-02](../../questions/04-counting-probability/Q-2023-BEBRAS-AU-R1-02.md) |
| 3 | Easy | **A（3 颗橙三角 + 3 颗紫方）** | `2★` | 计数与概率 (`G1-04-03`) | 多重集合前后作差分类计数 | [Q-2023-BEBRAS-AU-R1-03](../../questions/04-counting-probability/Q-2023-BEBRAS-AU-R1-03.md) |
| 4 | Easy | **B（紫五边形 → 红圈 → 黄方 → 青星 → 绿三角）** | `2★` | 应用题建模 (`G1-02-04`) | 栈结构(后进先出LIFO)逆向装填顺序推理 | [Q-2023-BEBRAS-AU-R1-04](../../questions/02-word-problems/Q-2023-BEBRAS-AU-R1-04.md) |
| 5 | Easy | **A（帽黄、脸绿、臂红、身黄、腿蓝）** | `2★` | 数字谜与数阵 (`G1-06-03`) | 四色属性拉丁行唯一余色推理 | [Q-2023-BEBRAS-AU-R1-05](../../questions/06-puzzles-arrays/Q-2023-BEBRAS-AU-R1-05.md) |
| 6 | Medium | **A（B → E → A → D → F → C）** | `3★` | 组合与逻辑推理 (`G1-07-02`) | 木棒叠压关系图唯一拓扑剥离 | [Q-2023-BEBRAS-AU-R1-06](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R1-06.md) |
| 7 | Medium | **A（1 个）** | `2★` | 组合与逻辑推理 (`G1-07-02`) | 多步算法流水线(映射与过滤)状态追踪 | [Q-2023-BEBRAS-AU-R1-07](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R1-07.md) |
| 8 | Medium | **A（阿杰-汉堡，迪雅-汽车，拉姆-花朵，希玛-小狗）** | `2★` | 组合与逻辑推理 (`G1-07-02`) | 四元逻辑配对与动态交换追踪 | [Q-2023-BEBRAS-AU-R1-08](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R1-08.md) |
| 9 | Medium | **A（A 袋-纸条，B 袋-宝石，C 袋-弹珠）** | `2★` | 应用题建模 (`G1-02-04`) | 三物连续两两交换状态追踪(置换) | [Q-2023-BEBRAS-AU-R1-09](../../questions/02-word-problems/Q-2023-BEBRAS-AU-R1-09.md) |
| 10 | Medium | **B（底座 → 青 → 灰三角 → 红 → 黄 → 红）** | `3★` | 几何与空间 (`G1-03-05`) | 立体堆叠重力先决依赖检验 | [Q-2023-BEBRAS-AU-R1-10](../../questions/03-geometry-spatial/Q-2023-BEBRAS-AU-R1-10.md) |
| 11 | Hard | **D（汉堡 D）** | `3★` | 组合与逻辑推理 (`G1-07-02`) | 多约束条件逐条核验(约束满足检查) | [Q-2023-BEBRAS-AU-R1-11](../../questions/07-combinatorics-logic/Q-2023-BEBRAS-AU-R1-11.md) |
| 12 | Hard | **D（左下角的苹果核 G）** | `4★` | 几何与空间 (`G1-03-04`) | 方格曼哈顿距离贪心最近邻路径追踪 | [Q-2023-BEBRAS-AU-R1-12](../../questions/03-geometry-spatial/Q-2023-BEBRAS-AU-R1-12.md) |

---

## 严选跳过记录（宁缺毋滥审计）

本卷原 `Years 3+4` 共 15 题，严格筛除以下 3 道不符合“唯一解 / 非强交互拖拽 / 清晰示意图”标准的题目（`Years 5+6` 共 15 题按范围约束全部跳过）：

| 原题名 | 原卷难度 | 原页码 | 跳过原因 |
| :--- | :---: | :---: | :--- |
| Remembering faces | Hard | p.23 | 交互式 7 图拖拽决策树配对题，且依赖微小卡通河狸服饰细节（耳环/领带/围巾），无法在不失真的前提下转为单一选择/简答题（违反严选规则 2、3）。 |
| Birthday party | Hard | p.24–25 | 拓扑排序存在 **2 个合法解**（买零食与选场地次序可互换），且为拖拽排序题，同时在 Round 2 重复出现（违反严选规则 1、2）。 |
| Tug of war | Hard | p.28–29 | 背包分组存在 **4 个等价最优解**（10kg 组可为 `{1,4,5}` 或 `{1,9}`，且 A/B 队可互换），同时为拖拽分组题（违反严选规则 1、2）。 |

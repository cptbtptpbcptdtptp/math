---
question_id: Q-2021-BEBRAS-AU-R1-10
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 10
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Where Do They Live?
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Where Do They Live?
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 网格避障与自身视角转向序列逆推目的地(海狸住哪家)
knowledge_points: [以行进方向为基准辨析自身左右转, 避开障碍格穷举各转向序列可达房屋并去重配对]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1280
reading_load: 中
cognitive_traps: [把‘朝上走再左转’的自身方向搞反，误以为左转总是朝地图左边, 发现山姆‘一左一右’能走到2号也能走到4号就混淆，没有先用埃米尔‘只左转一次’唯一锁定4号]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2021-BEBRAS-AU-R1-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 指令走位, 相对左右转向]
---

## 题干
亚当（Adam）、埃米尔（Emil）和山姆（Sam）三只小海狸站在学校门口，面对**向右**的箭头方向准备走路回家。他们住在 1～5 号不同的房子里，走路必须遵守以下规则：
- 只能**横着或竖着**走，不能斜着走，也不能穿过深灰色的障碍格；
- **亚当**回家路上恰好**左转 2 次**；
- **山姆**回家路上恰好**先左转 1 次，再右转 1 次**；
- **埃米尔**回家路上恰好**只左转 1 次**。

请问他们三只小海狸分别住在哪一座房子里？

（英文原题：*Adam, Emil and Sam stand in front of their school and face the indicated direction. Adam makes two left turns; Sam makes one left turn followed by one right turn; Emil makes one left turn. Each beaver lives in a different house. They cannot pass through the dark grey squares. Which house does each beaver live in?*）

![海狸小镇网格障碍地图与五座编号房屋](./assets/Q-2021-BEBRAS-AU-R1-10.svg)

- (A) 亚当住 4 号，山姆住 2 号，埃米尔住 5 号
- (B) 亚当住 3 号，山姆住 2 号，埃米尔住 1 号
- (C) 亚当住 4 号，山姆住 2 号，埃米尔住 1 号
- (D) 亚当住 3 号，山姆住 2 号，埃米尔住 4 号

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（亚当住 3 号，山姆住 2 号，埃米尔住 4 号）
- **严谨验算**：三人均从学校门口朝**右（东）**出发，沿着底部白格向右走，分别检查每种转向序列能到达的房子：
1. **埃米尔（只左转 1 次：东 $\rightarrow$ 北）**：
   - 先向右走几格，再左转面朝**上（北）**一路直走到底，不能再拐弯；
   - 只有走到倒数第 2 列（第 7 列）再左转朝上走 1 格，才能正好走进 **4 号房子**！（若提前左转朝上，一路往上都不会直接撞进 1、2、3、5 号房）
   - 所以 **埃米尔唯一只能住 4 号**！
2. **亚当（左转 2 次：东 $\rightarrow$ 北 $\rightarrow$ 西）**：
   - 先朝右走，再左转朝上走（需从第 4 列或第 6 列穿过中间的障碍带），再左转朝**左（西）**直走到底；
   - 若在第 2 行朝左直走，畅通无阻正好走进 **3 号房子**！（第 1 行第 3 列有灰格挡住，所以进不去 1 号房）
   - 所以 **亚当唯一只能住 3 号**！
3. **山姆（先左转再右转：东 $\rightarrow$ 北 $\rightarrow$ 东）**：
   - 先朝右走，左转朝上穿过障碍带，在第 1 行再右转朝**右（东）**直走，可到达 **2 号房子**（另也可在下方拐入 4 号房，但 4 号已被埃米尔占据）；
   - 所以 **山姆住 2 号**！

综上，唯一合法组合为 **亚当 3 号、山姆 2 号、埃米尔 4 号**，选 **`(D)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Where Do They Live?, Slovakia): Answer = D (Adam=3, Sam=2, Emil=4).

## CPA 三阶启发锦囊
1. **锦囊 1（找最简单路线）**：先找转弯最少的**埃米尔**（只左转 1 次）！他朝右走，左转一下变成朝**上**直走，沿着底部哪一列往上直走会直接撞进房子？
2. **锦囊 2（逐个追踪朝向）**：埃米尔向右走到第 7 列一左转就进 **4 号房**！接着看**亚当**（左转两次：右 $\rightarrow$ 上 $\rightarrow$ 左），朝上跨过中间灰块后往左直走，能直接走进几号房？（注意 1 号房右边有灰块挡着哦！）
3. **锦囊 3（排除唯一）**：亚当只能进 **3 号房**，山姆（右 $\rightarrow$ 上 $\rightarrow$ 右）走到最顶行再右转正好进 **2 号房**，稳稳选 `(D)`！

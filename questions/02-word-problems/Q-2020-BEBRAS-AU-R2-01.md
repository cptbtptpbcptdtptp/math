---
question_id: Q-2020-BEBRAS-AU-R2-01
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 1
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Lolly Shop
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Lolly Shop
domain: 02-word-problems
skill_id: G1-02-02
archetype: 队列与取物顺序一一对应(棒棒糖商店)
knowledge_points: [排队先后次序对应, 先进先出队列与就近取物规则]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [把柜台上棒棒糖从左到右数，忘了离海狸最近的是最右边的绿方糖]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2020-BEBRAS-AU-R2-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 排队对应, 队列FIFO]
---

## 题干
四只小海狸**亚历克斯（Alex）、鲍勃（Bob）、克洛伊（Chloe）、黛博拉（Deborah）**依次排成一队买棒棒糖，每人只拿 1 根。

店员每次都会把**离当前排在最前面那只海狸最近**的一根棒棒糖发给它（例如，最先发给亚历克斯的是最靠近他的绿方形棒棒糖）。

请问，哪一只小海狸会拿到**红三角形**棒棒糖？

（英文原题：*Beavers Alex, Bob, Chloe and Deborah stand in line. The shopkeeper always gives the lollipop closest to the current beaver. Who is going to get the red, triangular lollipop?*）

![棒棒糖商店排队示意图](./assets/Q-2020-BEBRAS-AU-R2-01.svg)

- (A) 亚历克斯 (Alex)
- (B) 鲍勃 (Bob)
- (C) 克洛伊 (Chloe)
- (D) 黛博拉 (Deborah)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（克洛伊 / Chloe）
- **严谨验算**：柜台上的棒棒糖从右到左（离海狸由近到远）依次是：`① 绿方 → ② 蓝圆 → ③ 红三角 → ④ 黄星`。
  按排队顺序一一对应发放：
  - 第 1 位 **亚历克斯** $\rightarrow$ 绿方；
  - 第 2 位 **鲍勃** $\rightarrow$ 蓝圆；
  - 第 3 位 **克洛伊** $\rightarrow$ **红三角**；
  - 第 4 位 **黛博拉** $\rightarrow$ 黄星。
  因此拿到红三角形棒棒糖的是 **`(C)` 克洛伊**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Easy (Lolly Shop, Pakistan): Chloe.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先找清楚哪边是排头：亚历克斯离柜台最近，是第 1 个；柜台里绿方糖离他最近，也是第 1 根！
2. **锦囊 2（画图破案）**：发走一根就划掉一根：绿方给第 1 位，接着剩下的糖里离得最近的是蓝圆，给第 2 位鲍勃。
3. **锦囊 3（列式总结）**：再划掉蓝圆，第 3 根就轮到红三角形棒棒糖啦，刚好发给排第 3 位的克洛伊，选 (C)！

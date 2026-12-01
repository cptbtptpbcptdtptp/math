---
question_id: Q-2021-BEBRAS-AU-R1-01
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 1
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Teddy Bear Hunt
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Teddy Bear Hunt
domain: 06-puzzles-arrays
skill_id: G1-06-04
archetype: 平面图单连通闭环路径与缺失节点逆推(寻熊散步图)
knowledge_points: [沿图边构造不重复节点的闭环路径, 利用已知3个必经节点锁定唯一缺失的第4个节点]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [忽略必须回到起点S构成闭环而随便选一只路边小熊, 没有数清总计经过4只小熊，误选需要绕行5只以上小熊的远路]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2021-BEBRAS-AU-R1-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 路径闭环, 图论推理]
---

## 题干
海狸一家在小镇里玩“寻找泰迪熊”的游戏。他们从标有 **S** 的家出发，沿着绿色的道路散步，**不重复经过同一座房子**，逛完一圈后回到了家。

他们一路上共经过了 **4 只**泰迪熊，原本想给每只遇到的泰迪熊都拍张照，但回到家后发现只拍到了图右侧这 **3 张**照片（紫星熊、橙领结熊、浅棕熊），漏拍了 **1 只**！

请问他们忘记给哪一只泰迪熊拍照了？

（英文原题：*The beaver family went on a teddy bear hunt around their town. They started from their home (marked S). They walked along the roads and went back home. Along the way, they took pictures of the teddy bears that they saw. When they got home, they saw that they only had 3 pictures! Which teddy bear did they forget to take a picture of?*）

![小镇寻熊路线图与已拍照片](./assets/Q-2021-BEBRAS-AU-R1-01.svg)

- (A) 红熊
- (B) 蓝雪花熊
- (C) 深蓝月亮熊
- (D) 深棕熊

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（深蓝月亮熊）
- **严谨验算**：我们需要在地图上找一条从 `S` 出发、最终回到 `S`、**恰好经过 4 只不同泰迪熊**且包含已拍到的 3 只小熊（紫星熊、橙领结熊、浅棕熊）的不重复路线：
1. 观察已拍到的 3 只小熊之间的连线：`紫星熊 — 橙领结熊 — 浅棕熊` 恰好依次直接相连，且 `S` 直接连着 `紫星熊`（`S — 紫星熊 — 橙领结熊 — 浅棕熊`）；
2. 现在已经位于右上角的 `浅棕熊` 处，还差 **1 只**小熊就必须直接走回 `S`！检查 `浅棕熊` 周围的邻居：
   - 如果走 `深蓝月亮熊`（中上方）：`深蓝月亮熊` 直接连着 `S`！正好构成 `S → 紫星熊 → 橙领结熊 → 浅棕熊 → 深蓝月亮熊 → S`（或反方向），共 4 只熊；
   - 如果走 `蓝雪花熊` 或 `深棕熊`：它们都不直接连着 `S`，想回家必须再绕经过 `红熊` 等更多房子，经过的小熊数量 $\ge 5$ 只，不符合只漏拍 1 只的条件；
3. 经 Python 穷举全图所有经过 4 只熊的简单回路，仅存在唯一回路 `S-紫星熊-橙领结熊-浅棕熊-深蓝月亮熊-S`（含逆序），因此漏拍的唯一一只泰迪熊是 **`(C)` 深蓝月亮熊**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Teddy Bear Hunt, Iceland): Answer = C (dark blue moon bear). Unique simple loop of 4 bears containing the 3 photographed bears.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先在图上把已拍到的 3 只熊（紫星熊、橙领结熊、浅棕熊）和起点 `S` 圈出来！记住海狸一家只漏拍了 **1 只**，说明整趟散步一共只路过 **4 只熊**就要回到 `S`。
2. **锦囊 2（连线找闭环）**：拿手指把 `S → 紫星熊 → 橙领结熊 → 浅棕熊` 连起来，看看现在停在右上角的浅棕熊家，通过哪 **1 只**小熊就能一步走回 `S` 家？
3. **锦囊 3（核对排伪）**：浅棕熊往左直接连着**深蓝月亮熊**，再往左一步就回到 `S` 家啦！走下面蓝雪花熊或深棕熊都要多绕路，所以稳稳选 `(C)`！

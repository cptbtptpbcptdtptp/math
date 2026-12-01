---
question_id: Q-2023-BEBRAS-AU-R1-04
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 4
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Lolly container(Easy)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Lolly container
domain: 02-word-problems
skill_id: G1-02-04
archetype: 栈结构(后进先出LIFO)逆向装填顺序推理
knowledge_points: [理解单口细筒后进先出约束, 由目标取出顺序逆推唯一装填顺序]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 970
reading_load: 低
cognitive_traps: [把吃的顺序直接当成装进筒里的顺序（漏掉后放的压在上面）]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2023-BEBRAS-AU-R1-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 栈LIFO, 逆向推理]
---

## 题干
小布有 5 种不同口味和形状的糖果，他要把它们全装进一根细长的糖果筒带去学校。糖果筒只有**最上面有开口**，白天吃糖时只能一颗一颗**从筒口倒出最上面的糖**。

今天他想按下面的顺序吃糖（先吃 ①，最后吃 ⑤）：
**① 绿三角 → ② 青星 → ③ 黄方 → ④ 红圈 → ⑤ 紫五边形**

请问，小布应该按怎样的**先后顺序**把这 5 颗糖依次放进糖果筒里（从**最先放进筒底**到**最后放进筒口**）？

（英文原题：*Lolly container — Brian puts five flavours of lollies into a top-opening tube and eats them as they come out of the top. In what order should he pack the container from first-in to last-in?*）

![糖果筒装填顺序图](./assets/Q-2023-BEBRAS-AU-R1-04.svg)

- (A) 绿三角 → 青星 → 黄方 → 红圈 → 紫五边形
- (B) 紫五边形 → 红圈 → 黄方 → 青星 → 绿三角
- (C) 绿三角 → 紫五边形 → 青星 → 红圈 → 黄方
- (D) 红圈 → 黄方 → 青星 → 绿三角 → 紫五边形

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（放进顺序：紫五边形 → 红圈 → 黄方 → 青星 → 绿三角）
- **严谨验算**：单口细筒遵守计算机科学中的**栈（Stack，后进先出 LIFO）**规则：
  1. 最先吃的糖（**绿三角**）必须停在筒口最上面，所以它必须**最后**放进去；
  2. 最后吃的糖（**紫五边形**）必须垫在筒底最下面，所以它必须**最先**放进去；
  3. 完整装填顺序（从第 1 颗放入筒底到第 5 颗放入筒口）是吃糖顺序的完全倒序：`紫五边形 → 红圈 → 黄方 → 青星 → 绿三角`；
  4. 正向模拟验证：依次放入后，筒内从上到下恰好为 `绿三角、青星、黄方、红圈、紫五边形`，从筒口逐颗倒出与愿望顺序 100% 一致，选 `(B)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Easy, *Lolly container*, UK)：筒内从顶到底为绿三角、青星、黄方、红圈、紫五边形，即先放紫五边形垫底、最后放绿三角在顶。

## CPA 三阶启发锦囊
1. **锦囊 1（生活联想）**：想想往薯片筒里放 5 片薯片——最先放进去的那一片会掉到最底下，最晚才能被吃到！
2. **锦囊 2（锁头锁尾）**：小布最想**最后**吃掉紫五边形，那紫五边形应该最先放进筒底还是最后放？最想**第一个**吃绿三角，它应该压在最上面！
3. **锦囊 3（倒序检验）**：把吃糖顺序整条倒过来放进筒里，再在心里一颗颗从上面倒出来，检查顺序是不是正好变回 ①绿三角→②青星→③黄方→④红圈→⑤紫五边形！

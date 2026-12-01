---
question_id: Q-2021-KANG-G1-CA-17
paper_id: PAPER-2021-KANG-G1-CA
question_no: 17
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第17题(5分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第17题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 五层书架上下约束绑定块与排除不可行位置
knowledge_points: [把紧挨着在上面打包成2层绑定块, 分类穷举全部合法排法找出恒被占用的层]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1310
reading_load: 高
cognitive_traps: [漏看否定词不能(not), 忽略象棋紧挨在球上面意味着球上面至少还要留2层(象棋和汽车)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-KANG-G1-CA-17-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 5分压轴题, 排序逻辑推理, 打包绑定法]
---

## 题干
小斯有 5 件玩具：皮球、积木、国际象棋、拼图和小汽车。他把每件玩具分别放在书架不同的一层上（从下到上编号 `1` 到 `5`）。已知：**皮球**比**积木**高，比**小汽车**低；**国际象棋**正好紧挨着放在**皮球**的上一层。请问**拼图不能**放在哪一层？

（英文原题：*Stan has five toys: a ball, a set of blocks, a chess game, a puzzle and a car. He puts each toy on a different shelf of the bookcase. The ball is higher than the blocks and lower than the car. The chess game is directly above the ball. On which shelf can the puzzle not be placed?*）

![五层编号书架](./assets/Q-2021-KANG-G1-CA-17-fig1.svg)

- (A) 1
- (B) 2
- (C) 3
- (D) 4
- (E) 5

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（第 3 层）
- **严谨验算**：1. **锁定皮球的可能楼层**：
   - 皮球比积木高 $\implies$ 皮球下面至少有 1 层（积木）$\implies$ 皮球 $\ge 2$；
   - 国际象棋紧挨在皮球正上方，且小汽车也在皮球上方（每层只放 1 件），所以小汽车必在象棋更上方 $\implies$ 皮球上面至少有 2 层（象棋 + 小汽车）$\implies$ 皮球 $\le 3$！
2. **分两种情况列出全部排法**：
   - **情况 1（皮球在 2 层）**：象棋必在 **3 层**，积木必在 1 层，拼图与汽车分占 4、5 层（拼图可在 4 或 5 层）；
   - **情况 2（皮球在 3 层）**：象棋必在 4 层，汽车必在 5 层，拼图与积木分占 1、2 层（拼图可在 1 或 2 层）。
3. 两种情况里，**第 3 层**不是放着象棋就是放着皮球，拼图绝对**不能**放在第 3 层！选 `(C)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q17 = C。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：重重圈出“**不能**放在哪一层”和“象棋**紧挨着**在皮球上一层”！
2. **锦囊 2（画图破案）**：先帮皮球找楼层：楼下得留 1 层给积木，楼上紧挨着象棋、象棋上面还得留 1 层给汽车（楼上至少 2 层），所以 5 层楼里皮球只能住 **2 楼或 3 楼**！
3. **锦囊 3（列式总结）**：皮球住 2 楼时 3 楼是象棋，皮球住 3 楼时 3 楼是皮球！不管怎么排，**3 楼**永远没拼图的份，选 `(C)`！

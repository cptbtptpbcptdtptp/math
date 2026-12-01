---
question_id: Q-2019-KANG-G1-CA-11
paper_id: PAPER-2019-KANG-G1-CA
question_no: 11
quality_tier: S
provenance: 2019加拿大袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第11题(4分)
source_label: 2019加拿大袋鼠数学G1-2·第11题
domain: 03-geometry-spatial
skill_id: G1-03-05
archetype: 等大正方卡片叠放遮挡层次还原
knowledge_points: [完整边界判定最顶层物体, 利用等宽边长推断上下遮挡顺序]
grade_band: [G1上, G1下]
difficulty_star: 3★
difficulty_score: 1120
reading_load: 中
cognitive_traps: [看不出1号绿卡和4号黄卡谁压着谁而误选5-2-3-4-1(B), 把2号蓝卡和3号白卡先后次序搞反(错选D)]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2019-KANG-G1-CA-11-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 4分中档题, 卡片叠放, 遮挡推理]
---

## 题干
桌子上叠放着 **5 张同样大小的正方形卡片**（如下图所示）。现在从最上面开始，一张一张把卡片拿走。请问卡片被拿走的顺序是怎样的？

（英文原题：*Five square cards are stacked on a table, as shown on the right. The cards are removed one by one from the top of the stack. In what order are the cards removed?*）

![五张编号1到5的彩色正方形卡片叠放图](./assets/Q-2019-KANG-G1-CA-11-fig1.svg)

- (A) 5-2-3-1-4
- (B) 5-2-3-4-1
- (C) 4-5-2-3-1
- (D) 5-3-2-1-4
- (E) 1-2-3-4-5

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（5-2-3-1-4）
- **严谨验算**：每次找**没有被任何其他卡片盖住**（能看到完整宽/高边界）的那一张，依次剥洋葱：
  1. **5 号红卡**：四条边完完整整露在最外面，一定在最顶层 $\rightarrow$ **第 1 张拿走 5**；
  2. 拿走 5 后看 **2 号蓝卡**：它的顶边笔直地压住了 1 号和 3 号的下沿，此时已无遮挡 $\rightarrow$ **第 2 张拿走 2**；
  3. 拿走 2 后看 **3 号白卡**：它的顶边宽度与 5 号一样是整张卡片的完整边长，压在 1 号和 4 号上方 $\rightarrow$ **第 3 张拿走 3**；
  4. 最后比 **1 号绿卡** 与 **4 号黄卡**：看最上面一条边，1 号绿卡露出的顶边是完整的正方形边长，而 4 号黄卡只露出一小截，说明 **1 号压在 4 号上面** $\rightarrow$ **第 4 张拿走 1，最后拿走 4**！
  完整顺序为 **`5-2-3-1-4`**，选 `(A)`。
- **官方答案留档**：Official Answer Key (Math Kangaroo Canada 2019, Grade 1–2, Q11): **A**（与独立验算完全一致）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：找“完整大佬”法：5 张卡片都是一样大的正方形！谁四条边一条都没被挡住？一眼看到右下角完整的 **5 号红卡**，第一个拿走它！
2. **锦囊 2（画图破案）**：想象把 5 号抽走，再看 2 号和 3 号交界的那条横线：2 号蓝卡的平平顶边把 3 号白卡的下半截盖住了，所以先拿 **2** 再拿 **3**！
3. **锦囊 3（列式总结）**：最后只剩 1 号绿卡和 4 号黄卡决胜负：比一比它俩在最顶上的宽度——1 号绿卡宽宽的占了整条边长，把 4 号黄卡挡掉了一大半，所以 **1 在 4 上面**，顺序 `5-2-3-1-4`，选 (A)！

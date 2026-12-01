---
question_id: Q-2020-IHC-S-T-D05
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: D05
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·D组第5题
source_label: 2020希望数学(HMTC)一年级团体战·D组第5题
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 3×2双色三角形方格矩阵同行颜色互换规律
knowledge_points: [按行对比识别左右两图形状不变且黄蓝颜色互换的映射规律, 结合三角形尖端朝向与底色双条件排除干扰选项]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 970
reading_load: 低
cognitive_traps: [误以为左右两图要镜像翻转错选B, 忘记反色直接选和原图一样的C]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-D05.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战D组, 图形找规律, 颜色反转]
---

## 题干
观察下面三行两列方格中每一行左右两个图形的变化规律，问号“?”处应选（ ）。

![三行两列黄蓝双色三角形方格规律矩阵及A到E五个选项图](./assets/Q-2020-IHC-S-T-D05.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`
- **严谨验算**：
1. **横向对比前两行的变化规律**：
   - **第 1 行**：左图与右图的折线分割位置完全相同（右边靠内的三角形），只是**黄色与蓝色互换**；
   - **第 2 行**：左图与右图同样保持向右指的大三角形位置不变，只是**黄色与蓝色互换**（左图黄底蓝三角 $ightarrow$ 右图蓝底黄三角）。
2. **类推第 3 行**：
   - 第 3 行左图是**黄底、尖端指向左边中点的蓝色大三角形**；
   - 保持三角形方向与线条完全不变，将黄、蓝两色互换，得到**蓝底、尖端指向左边中点的黄色大三角形**，正好对应选项 **`(A)`**。
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 D 组第 5 题官方答案：`A`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先横着看第 1 行和第 2 行：左边图变成右边图，线条的位置有没有转动？还是只有颜色变了？
2. **锦囊 2（画图破案）**：发现秘密啦！每一行左右两格的**三角形方向一模一样**，只是蓝衣服和黄衣服互相交换了！
3. **锦囊 3（列式总结）**：第 3 行左边的三角形尖尖指向**左边**，换完衣服后应该还是指向左边，但三角形变黄、背景变蓝，那就是 `(A)`！

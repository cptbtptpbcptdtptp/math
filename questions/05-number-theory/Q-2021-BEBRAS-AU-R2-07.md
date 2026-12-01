---
question_id: Q-2021-BEBRAS-AU-R2-07
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 7
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Book Encoding
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Book Encoding
domain: 05-number-theory
skill_id: G1-05-02
archetype: 多对一符号数字哈希映射与碰撞查找(图书编码)
knowledge_points: [按位查表将图形序列转换为十进制数字串, 理解不同符号可映射到同一数字(哈希碰撞)]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1000
reading_load: 低
cognitive_traps: [以为两本书编号相同就必须图案一模一样，忽略了不同海狸字母可以对应同一个数字（如螺旋和菱形都对应6）, 把圆形(4)和同心圆(5)或水波(4)查串行]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2021-BEBRAS-AU-R2-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 哈希编码, 查表译码]
---

## 题干
海狸图书管理员会按照书名上的“海狸字母”，对照上方表格把每个字母依次翻译成数字，拼成这本书的专属编号。

例如：书名如果是 `◎ ◇ ○ ☆ △`，查表依次对应 `5、6、4、3、2`，所以它的编号就是 **`56432`**。

请问下面 A、B、C、D 四本书中，**哪一本的专属编号和中间这本紫色书完全一样**？

（英文原题：*The special number is assigned to each book based on the Bebras letters in the book title according to the table. Which of the following books will have the same special number as the purple book?*）

![海狸字母数字编码对照表与目标紫色书和四本候选书](./assets/Q-2021-BEBRAS-AU-R2-07.svg)

- (A) 橘书
- (B) 绿书
- (C) 蓝书
- (D) 黄书

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（蓝书，编号为 6944）
- **严谨验算**：1. **先算出目标紫色书的编号**：书名符号依次为 `螺旋、空心十字、水波、圆圈`，对照编码表：
   `螺旋 → 6`，`空心十字 → 9`，`水波 → 4`，`圆圈 → 4` $\Rightarrow$ 紫色书编号 = **`6944`**。
2. **再依次计算 4 本候选书的编号**（注意不同符号可能映射到同一个数字！）：
   - `(A)` 橘书：`□(1)、花(0)、○(4)、水波(4)` $\Rightarrow$ `1044`（不符）；
   - `(B)` 绿书：`螺旋(6)、十字(9)、山峰(3)、山峰(3)` $\Rightarrow$ `6933`（不符）；
   - `(C)` 蓝书：`◇(6)、十字(9)、○(4)、水波(4)` $\Rightarrow$ **`6944`**（完全相同！）；
   - `(D)` 黄书：`螺旋(6)、花(0)、水波(4)、水波(4)` $\Rightarrow$ `6044`（不符）。

故唯一正确答案是 **`(C)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Book Encoding, Taiwan): Answer = C (6944, hash collision with purple book).

## CPA 三阶启发锦囊
1. **锦囊 1（先译紫色书）**：先别急着比花纹！把紫色书的 4 个符号一个个查表写成 4 位数字：`螺旋=6，十字=9，水波=4，圆圈=4`，也就是 **`6944`**！
2. **锦囊 2（发现小秘密）**：表格里 16 个符号只对应 0～9 十个数字，所以**不同符号可能代表同一个数字**（比如 `◇` 和 `螺旋` 都是 `6`）！
3. **锦囊 3（逐本算编号）**：橘书 `1044`，绿书 `6933`，蓝书 `6944`，黄书 `6044`——只有蓝书也是 `6944`，选 `(C)`！

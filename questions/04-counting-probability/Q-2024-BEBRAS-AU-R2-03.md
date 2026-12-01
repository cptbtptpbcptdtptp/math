---
question_id: Q-2024-BEBRAS-AU-R2-03
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 3
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Carnival Masks
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Carnival Masks
domain: 04-counting-probability
skill_id: G1-04-02
archetype: 二维搭配表行列属性交叉组合(狂欢节面具机)
knowledge_points: [从二维表格表头提取行属性与列属性, 双特征组合辨析排除干扰项]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 990
reading_load: 低
cognitive_traps: [没看清(C)的舌头嘴和(D)的两颗大门牙嘴的区别而误选C]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2024-BEBRAS-AU-R2-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 二维表格搭配, 细节辨析]
---

## 题干
一台面具制造机能把不同的“眼睛”和“嘴巴”搭配成新面具。下表第 1 行是可选的 4 种眼睛，第 1 列是可选的 4 种嘴巴，表格中间的每个格子就是它对应这一列眼睛和这一行嘴巴拼出来的面具。

请问**蓝色问号格子**里会造出哪一张面具？

（英文原题：*The first row and first column show the eyes and mouths available. The rest of the table shows some of the possible masks. Which mask will be created in the blue square?*）

![面具制造机二维搭配表](./assets/Q-2024-BEBRAS-AU-R2-03.svg)

- (A) 面具 A   (B) 面具 B   (C) 面具 C   (D) 面具 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（第 1 列大椭圆双眉眼 + 第 3 行两颗白门牙笑嘴）
- **严谨验算**：找到蓝色问号格子的“十字坐标”：
  - **抬头看所在列（第 1 列数据）**：表头是**竖椭圆大眼睛（上方带弯弯眼线）** $\rightarrow$ 立刻排除瞪眼的 (B)；
  - **向左看所在行（第 3 行数据）**：表头是**黑底大笑嘴，上排露出两颗白色方门牙** $\rightarrow$ (A) 是哭嘴，(C) 是底部吐白色小舌头的嘴，只有 **`(D)`** 露出两颗小白门牙！
  因此正确答案为 **`(D)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-UY-02 Carnival Masks): Answer = D (Col 1 eyes + Row 3 buck-teeth mouth).

## CPA 三阶启发锦囊
1. **锦囊 1（十字定位）**：站在蓝色问号格子里，先**抬头**看最顶上的眼睛款式，再**向左**看最左边的嘴巴款式！
2. **锦囊 2（放大看嘴巴）**：蓝色格子往左看，那张笑嘴里面藏着的是上排**两颗小白门牙**，可不是下面圆圆的舌头哦！
3. **锦囊 3（二选一定胜负）**：(C) 和 (D) 眼睛一样，但只有 (D) 的嘴巴里有两颗小白门牙，稳稳选 (D)！

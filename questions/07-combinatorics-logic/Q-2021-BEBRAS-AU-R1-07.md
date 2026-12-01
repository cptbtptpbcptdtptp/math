---
question_id: Q-2021-BEBRAS-AU-R1-07
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 7
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Object Sorter
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Object Sorter
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 决策树流程图缺失分支条件逆推(衣物整理器)
knowledge_points: [理解流程图是非分支分流机制, 对比两个终点集合找出100%区分的唯一属性]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1170
reading_load: 中
cognitive_traps: [只看了中抽屉的一两件衣服（如看到衬衫有口袋就选D），没有检查中抽屉的3件衣服是否全部满足“是”, 忘记反向检验右抽屉的3件衣服必须全部满足“否”]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-07.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 流程图, 决策树推理]
---

## 题干
波拉用一张流程图来把衣物整理进 3 个抽屉里。每次她先拿起一件衣物，从最上方出发沿着箭头回答菱形里的问题，根据“是”或“否”顺着箭头往下走，最后放进对应的抽屉里。

整理完成后，3 个抽屉里的衣物如图所示。请问流程图中打着 **“?”** 的菱形里，漏掉的应该是哪一个问题？

（英文原题：*Bora used a flowchart to organise her clothes into 3 different drawers. If her clothes are organised into the drawers as shown, what question is missing from her flowchart?*）

![衣物分类流程图与三个抽屉结果](./assets/Q-2021-BEBRAS-AU-R1-07.svg)

- (A) 它是长袖的吗？（Does it have long sleeves?）
- (B) 它有扣子吗？（Does it have buttons?）
- (C) 它有拉链吗？（Does it have a zipper?）
- (D) 它有口袋吗？（Does it have a pocket?）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（它有扣子吗？）
- **严谨验算**：观察问号菱形的两条出口：
- 回答 **“是”** 进入**中抽屉**（3 件衣物：长袖衬衫、牛仔短裤、条纹连衣裙）；
- 回答 **“否”** 进入**右抽屉**（3 件衣物：条纹短裤、长袖卫衣、橘色短裙）。

因此问号里的问题必须满足：**中抽屉全部 3 件回答“是”，右抽屉全部 3 件回答“否”**。逐项排查：
- `(A)` 长袖？中抽屉里的牛仔短裤和连衣裙都不是长袖（且右抽屉卫衣是长袖）$\Rightarrow$ 排除；
- `(B)` 有扣子？中抽屉里的衬衫、牛仔短裤、条纹连衣裙**全都有扣子**，右抽屉里的条纹短裤、套头卫衣、橘色短裙**全都没有扣子** $\Rightarrow$ **100% 吻合**！
- `(C)` 有拉链？中抽屉里的衬衫和连衣裙没有拉链 $\Rightarrow$ 排除；
- `(D)` 有口袋？中抽屉里的条纹连衣裙没有口袋 $\Rightarrow$ 排除。

故唯一正确答案是 **`(B)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Object Sorter, New Zealand): Answer = 'Does it have buttons?'.

## CPA 三阶启发锦囊
1. **锦囊 1（锁定比较对象）**：左抽屉跟问号没关系！问号只负责把衣物分成**中抽屉（是）**和**右抽屉（否）**两拨。
2. **锦囊 2（逐项找破绽）**：拿着 4 个问题去考中抽屉的 3 件衣服：牛仔短裤不是长袖（排除A），衬衫和连衣裙没拉链（排除C），连衣裙没口袋（排除D）！
3. **锦囊 3（双向复验）**：再看 `(B)` 扣子：中抽屉 3 件件件带扣子，右抽屉 3 件全都没扣子，稳稳选 `(B)`！

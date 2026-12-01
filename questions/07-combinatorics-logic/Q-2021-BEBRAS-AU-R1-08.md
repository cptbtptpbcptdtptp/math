---
question_id: Q-2021-BEBRAS-AU-R1-08
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 8
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Gifts
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Gifts
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多线索逐步消元一一对应匹配(五份礼物找主人)
knowledge_points: [寻找唯一确定线索作为突破口, 逐步划掉已配对元素完成二分图完美匹配]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 中
cognitive_traps: [急着从第2条‘有蝴蝶结’下手发现有3份礼物符合就卡住，不知道先跳过去找唯一线索, 忘记丹尼尔的细长礼物必须先排除已经被克洛伊占用的4号波浪纹礼物]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 一一对应, 逐步消元]
---

## 题干
加布里埃拉收到了 5 位好朋友送的 5 份礼物（图中 1～5 号），但礼物卡片都掉了。她记得下面 5 条线索：
- **爱娃 (Ava)** 送的礼物上有**星星**；
- **布莉安娜 (Brianna)** 送的礼物上有**蝴蝶结**；
- **克洛伊 (Chloe)** 送的礼物上有**波浪条纹**；
- **丹尼尔 (Daniel)** 送的礼物是**又长又扁**的；
- **伊森 (Ethan)** 送的礼物**没有蝴蝶结**。

请问 1 号～5 号礼物分别是哪位朋友送的？

（英文原题：*Gabriella received 5 presents but the gift tags have come off. Clues: Ava sent a present with stars; Brianna sent a present with a bow; Chloe sent a present with wavy stripes; Daniel sent a long thin present; Ethan's present did not have a bow. Match the correct present to the friend who sent it.*）

![5份不同包装的编号礼物与5位朋友](./assets/Q-2021-BEBRAS-AU-R1-08.svg)


<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`1号-伊森，2号-爱娃，3号-布莉安娜，4号-克洛伊，5号-丹尼尔`
- **严谨验算**：按照“**先找唯一特征、每确定一个就划掉一个**”的顺序逐步消元：
1. **爱娃（有星星）**：5 份礼物里只有 **2 号**画着星星 $\Rightarrow$ **爱娃 = 2 号**；
2. **克洛伊（有波浪条纹）**：只有 **4 号**是波浪条纹 $\Rightarrow$ **克洛伊 = 4 号**；
3. **丹尼尔（又长又扁）**：又长又扁的礼物有 4 号和 5 号，但 4 号已经是克洛伊的了 $\Rightarrow$ **丹尼尔 = 5 号**；
4. **伊森（没有蝴蝶结）**：剩下的礼物只有 1 号（无蝴蝶结）和 3 号（有蝴蝶结）$\Rightarrow$ **伊森 = 1 号**；
5. **布莉安娜（有蝴蝶结）**：最后唯一剩下的 **3 号**正好有蝴蝶结 $\Rightarrow$ **布莉安娜 = 3 号**。

全部 5 位朋友与礼物的唯一对应关系为：`1号-伊森、2号-爱娃、3号-布莉安娜、4号-克洛伊、5号-丹尼尔`。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Gifts, UK): 1=Ethan, 2=Ava, 3=Brianna, 4=Chloe, 5=Daniel.

## CPA 三阶启发锦囊
1. **锦囊 1（专挑最独特线索）**：别被“有蝴蝶结”绊住（有 3 份呢！）。先找全场**独一无二**的花纹：哪份有星星？哪份有波浪纹？
2. **锦囊 2（划掉再缩小）**：划掉 2 号（爱娃）和 4 号（克洛伊）后，看看剩下的礼物里，又长又扁的还剩哪一份？它一定属于丹尼尔！
3. **锦囊 3（最后二选一）**：现在只剩 1 号和 3 号啦！一份没蝴蝶结（伊森），一份有蝴蝶结（布莉安娜），全部水落石出！

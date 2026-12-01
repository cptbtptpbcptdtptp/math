---
question_id: Q-2021-BEBRAS-AU-R2-01
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 1
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Drawing A Robot
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Drawing A Robot
domain: 03-geometry-spatial
skill_id: G1-03-05
archetype: 图层前后遮挡偏序关系反推绘制顺序(画机器人)
knowledge_points: [根据重叠部位遮挡关系判断谁先谁后, 在选项中筛选满足全部偏序约束的唯一顺序]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 940
reading_load: 低
cognitive_traps: [把‘新部件盖在旧部件上面’理解反了，误把最上面的手臂当成第一个画的, 没有细看绿色脖子和灰色轮子顶部都被蓝色身体盖住的遮挡细节]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2021-BEBRAS-AU-R2-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 图层遮挡, 偏序推理]
---

## 题干
叶莲娜喜欢用电脑画机器人。她先画好了 4 个独立的部件（头、手臂、身体、轮子），然后按照一定顺序把它们依次叠合在一起，拼成了右侧的完整机器人。

规则是：**每后放上去的新部件，如果和前面的部件有重叠，就会盖在旧部件的上面**。

请问叶莲娜是按照下面哪一种**从先到后**的顺序叠合的？

（英文原题：*Jelena drew the four parts of the robot and merged them into the image shown. Each new robot part in the picture goes above the previous one, if they overlap. Which order of parts did Jelena use?*）

![机器人四个部件与叠合完成图](./assets/Q-2021-BEBRAS-AU-R2-01.svg)

- (A) 头、轮子、身体、手臂
- (B) 轮子、身体、头、手臂
- (C) 身体、轮子、手臂、头
- (D) 轮子、头、手臂、身体

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（头、轮子、身体、手臂）
- **严谨验算**：观察右侧“叠合完成图”中两两重叠的 3 处边界（后放的盖住先放的）：
1. **头 vs 身体**：蓝色身体盖住了头下方的绿色脖子 $\Rightarrow$ **头**必须在**身体**之前；
2. **轮子 vs 身体**：蓝色身体盖住了轮子顶部的圆弧缺口 $\Rightarrow$ **轮子**必须在**身体**之前；
3. **身体 vs 手臂**：完整手臂盖在蓝色身体正上方 $\Rightarrow$ **身体**必须在**手臂**之前。

逐项检验 4 个选项：
- `(A)` 头、轮子、身体、手臂：头在身体前 ✓，轮子在身体前 ✓，身体在手臂前 ✓ $\Rightarrow$ **完全满足**！
- `(B)` 头在身体后（脖子会压在身体上）$\Rightarrow$ 错；
- `(C)` 身体在最前（轮子和脖子都会压在身体上）$\Rightarrow$ 错；
- `(D)` 身体在最后（身体会把整个手臂盖消失）$\Rightarrow$ 错。

故唯一正确答案是 **`(A)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Drawing A Robot, Serbia): Answer = A (head, wheel, body, arm).

## CPA 三阶启发锦囊
1. **锦囊 1（盯紧盖住谁）**：记住口诀——**露在最外面的最晚放**！看一看手臂和身体，谁盖住了谁？
2. **锦囊 2（逐个查交界）**：手臂压在蓝色身体上，所以手臂比身体晚（排除 C、D）；再看脖子和蓝色身体，蓝色身体压住了绿色脖子，所以身体比头晚！
3. **锦囊 3（核对排伪）**：头和轮子都在身体前面，手臂在身体后面，4 个选项里只有 `(A)` 符合！

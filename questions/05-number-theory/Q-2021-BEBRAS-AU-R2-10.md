---
question_id: Q-2021-BEBRAS-AU-R2-10
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 10
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Lisa's Lovely Lyrics
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Lisa's Lovely Lyrics
domain: 05-number-theory
skill_id: G1-05-01
archetype: 有限状态自动机等价性与奇偶次数不变量(丽莎的奇妙歌词)
knowledge_points: [追踪有向环路生成歌词的重复次数集合, 识别奇数次循环(1,3,5,7…)与有限次/偶数次的本质差异]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1300
reading_load: 中
cognitive_traps: [只试了唱1次或3次Dup-pi就误选(B)，忘记原图可以绕圈唱5次、7次甚至更多奇数次, 没有仔细数清(C)图中间箭头写的是2个Dup-pi（会导致唱出偶数次2次）]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2021-BEBRAS-AU-R2-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 奇偶不变量, 有限状态机]
---

## 题干
小海狸丽莎喜欢按箭头规则图来唱歌：从 **`Start`** 出发，沿着箭头前进并依次唱出箭头上的歌词；走到 **`End`** 时可以结束唱歌，也可以沿着 `Yahoo` 箭头回到 `Start` 继续唱下一段。

图最上方是丽莎的一张**原歌词规则图**。请问下面 **(A)、(B)、(C)** 三张规则图中，**哪一张能唱出的全部歌曲集合和原图完全一模一样**（原图能唱的它都能唱，原图不能唱的它也都不能唱）？

（英文原题：*Consider the diagram which Lisa uses for Lisa's Lovely Lyrics. She begins at Start and follows the arcs; she may finish once she reaches End, or continue via Yahoo. Which of the following three diagrams is for the same songs?*）

![丽莎的原歌词规则图与三个候选规则图A/B/C](./assets/Q-2021-BEBRAS-AU-R2-10.svg)

- (A) 规则图 A
- (B) 规则图 B
- (C) 规则图 C

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（规则图 A）
- **严谨验算**：先分析最上方**原规则图**中，每一段（从 `Start` 走到 `End`）唱出的歌词结构：
1. 开头一定是 `Jup-pi`；
2. 中间两个圆点之间有一条前进 `Dup-pi` 箭头和一条返回 `Dup-pi` 箭头：直走过去唱 **1 次** `Dup-pi`，每绕一个来回就多唱 **2 次** `Dup-pi`！所以 `Dup-pi` 连续出现的次数可以是 **任意奇数次：`1, 3, 5, 7, 9, …`**，绝不能是偶数次！
3. 接着唱 `Doo` 到达 `End`（可结束，也可唱 `Yahoo` 回 `Start` 重复下一段）。

逐个对比三张候选图连续唱出 `Dup-pi` 的次数集合：
- **图 (A)**：走下路直接得 `1` 次 `Dup-pi`，走上路先得 `3` 次 `Dup-pi`，到达左侧圆点后有一个 2 步环路（每绕一圈 $+2$ 次 `Dup-pi`），所以次数集合是 $\{1,3,5,7,\dots\} \cup \{3,5,7,\dots\} = \{\text{全部正奇数}\}$ $\Rightarrow$ **与原图完全等价**！
- **图 (B)**：左侧没有循环环路，只能唱 **1 次** 或 **3 次** `Dup-pi`，**唱不出 5 次** $\Rightarrow$ 排除；
- **图 (C)**：走上路会唱出 **2 次（偶数次！）** `Dup-pi`，且唱不出 3 次 $\Rightarrow$ 排除。

故唯一与原图等价的是 **`(A)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Lisa's Lovely Lyrics, Switzerland): Answer = A (exact odd count of Dup-pi: 1, 3, 5, ...).

## CPA 三阶启发锦囊
1. **锦囊 1（找关键变化词）**：每张图的开头都是 `Jup-pi`、结尾都是 `Doo`、回头都是 `Yahoo`，唯一有花样的是中间的 **`Dup-pi`** 会连唱几次！
2. **锦囊 2（数原图奇偶）**：在原图中间来回绕圈：直走是 1 次，多绕 1 圈多 2 次变成 3 次，再绕 1 圈变成 5 次、7 次……只能唱**单数次（1, 3, 5, 7…）**！
3. **锦囊 3（用反例秒杀）**：图 B 没有回头圈，唱不出 5 次 `Dup-pi`；图 C 走上面居然唱出双数 2 次 `Dup-pi`！只有图 A 能唱出全部单数次，稳稳选 `(A)`！

---
question_id: Q-2024-BEBRAS-AU-R1-12
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 12
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Beaverbeard's Gold
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Beaverbeard's Gold
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 假设反证法与时间先后矛盾排除(海盗藏宝之谜)
knowledge_points: [枚举假设三种可能位置并检验矛盾, 精确利用“恰好1人在藏宝前、2人在藏宝后”数量约束]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1330
reading_load: 高
cognitive_traps: [只看谁拍到的空箱最多就乱猜, 忘记“拍到藏宝处为空的人一定是在海盗藏宝之前来的”这一因果链]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2024-BEBRAS-AU-R1-12.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 假设反证法, 逻辑推理压轴]
---

## 题干
一座小岛上有 3 个宝箱：一个在**山洞旁**，一个在**椰子树下**，一个在**海边**。清晨时，3 个宝箱全都是空的。

这一天的某个时刻，海盗大胡子把一袋金子藏进了**其中 1 个宝箱**里。这一天有 3 位游客先后登岛拍照，而且**恰好有 1 位游客是在海盗藏金子之前拍的照片，另外 2 位是在藏金子之后拍的**。幸运的是，3 位游客拍到的宝箱里全都是空的（谁也没发现金子）：
- **爱丽丝**：拍到**海边**的宝箱是空的；
- **鲍勃**：拍到**海边**和**椰子树下**的宝箱都是空的；
- **卡拉**：拍到**山洞旁**和**椰子树下**的宝箱都是空的。

请问海盗把金子藏进了哪一个宝箱里？

（英文原题：*One tourist took their photos before Beaverbeard filled a chest with gold. The other two took their photos after. Luckily no tourist found the gold. Which treasure chest was the gold in?*）

![海盗大胡子的三个宝箱与游客照片](./assets/Q-2024-BEBRAS-AU-R1-12.svg)

- (A) 山洞旁的宝箱
- (B) 椰子树下的宝箱
- (C) 海边的宝箱
- (D) 无法确定

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（山洞旁的宝箱）
- **严谨验算**：**假设反证法**：只要某位游客拍到“藏金子的那个宝箱是空的”，那位游客就**必然**是在海盗藏金子**之前**拍的。而题目规定：**只有 1 位游客**是在藏金子之前拍的！依次检验三个宝箱：
  1. **假设金子在海边**：爱丽丝和鲍勃都拍到海边宝箱是空的 $\Rightarrow$ 至少 **2 位**游客在藏金子之前拍照，与“只有 1 位”矛盾！排除 (C)。
  2. **假设金子在椰子树下**：鲍勃和卡拉都拍到椰子树下宝箱是空的 $\Rightarrow$ 至少 **2 位**游客在藏金子之前拍照，与“只有 1 位”矛盾！排除 (B)。
  3. **假设金子在山洞旁**：只有**卡拉**拍过山洞旁宝箱（所以卡拉是在藏金子之前拍的），而爱丽丝和鲍勃都没去拍山洞旁（两人都是在藏金子之后拍的，所以没发现金子）$\Rightarrow$ 恰好 1 人在前、2 人在后，**完全符合**！
  因此金子一定藏在 **`(A)` 山洞旁的宝箱**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-UY-01 Beaverbeard's Gold): Answer = chest by the mountains (only Carla photographed it empty, matching 'exactly 1 tourist before').

## CPA 三阶启发锦囊
1. **锦囊 1（关键因果）**：如果一个宝箱里藏了金子，可游客却拍到它是空的，说明这位游客一定是在海盗**藏金子之前**来拍的！
2. **锦囊 2（逐个试探）**：只有 **1 位**游客在藏金子之前来过！数一数每个宝箱被几位游客拍成“空的”：
- 海边宝箱被几人拍到空？（爱丽丝、鲍勃，2人！）
- 椰子树下被几人拍到空？（鲍勃、卡拉，2人！）
- 山洞旁被几人拍到空？（只有卡拉，1人！）
3. **锦囊 3（一击破案）**：如果金子在海边或椰子树下，都会逼出 2 个人在藏宝前拍照，跟条件打架！只有藏在**山洞旁**才刚好只有卡拉 1 人在前，选 (A)！

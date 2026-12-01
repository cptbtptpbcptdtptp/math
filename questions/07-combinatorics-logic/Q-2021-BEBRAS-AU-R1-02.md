---
question_id: Q-2021-BEBRAS-AU-R1-02
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 2
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Creatures Zoo
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Creatures Zoo
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 集合归类与存在性条件核验(怪兽动物园食性检查)
knowledge_points: [按食性集合快速识别元素归属, 核查“至少有1个”存在性条件并找反例]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [把“忘记放吃植物怪兽的园区”看反，误选成已经放了吃植物怪兽的2号和4号园区, 把绿色只吃鱼的梨形怪兽和绿色只吃植物的圆身怪兽看混]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 集合归类, 条件核验]
---

## 题干
奇幻动物园管理员要把不同的小怪兽按每组 3 只分进 4 个园区。图上方标出了两种食性：左边蓝色框里的 **5 种**小怪兽**只吃鱼**，右边绿色框里的 **4 种**小怪兽**只吃植物**。

因为每个园区里的植物长得太茂盛了，规定**每个园区里都必须至少有 1 只吃植物的小怪兽**。

管理员已经按图下方把小怪兽分进了 1 号～4 号园区。请问管理员在**哪几个园区**忘记放吃植物的小怪兽了？（请写出所有漏放的园区编号）

（英文原题：*A zookeeper wants to allocate creatures to different enclosures in groups of three different creatures. Some creatures only eat fish, others only eat plants. Because there is too much vegetation, there has to be at least one plant-eating creature in each enclosure. Select the enclosures where they forgot to put a plant-eating creature.*）

![怪兽食性分类与四个园区安排](./assets/Q-2021-BEBRAS-AU-R1-02.svg)


<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`1号和3号园区`（1号、3号）
- **严谨验算**：逐个检查 4 个园区里有没有右边绿色框内的“吃植物小怪兽”（水滴蓝独眼、灰梯形块、绿凸点怪、橘双触角独眼）：
- **1 号园区**：粉方块怪（吃鱼）+ 黄三角怪（吃鱼）+ 绿梨形独眼（吃鱼）$\Rightarrow$ **0 只吃植物**（漏放！）；
- **2 号园区**：灰梯形块（**吃植物**）+ 黄三角怪（吃鱼）+ 水滴蓝独眼（**吃植物**）$\Rightarrow$ 有 2 只吃植物（合格）；
- **3 号园区**：紫章鱼（吃鱼）+ 粉方块怪（吃鱼）+ 天蓝螃蟹（吃鱼）$\Rightarrow$ **0 只吃植物**（漏放！）；
- **4 号园区**：橘双触角独眼（**吃植物**）+ 紫章鱼（吃鱼）+ 天蓝螃蟹（吃鱼）$\Rightarrow$ 有 1 只吃植物（合格）。

因此忘记放吃植物小怪兽的是 **`1号和3号园区`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Creatures Zoo, Ireland): Answer = 1st and 3rd enclosures.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出问题关键词——找**忘记放**吃植物小怪兽的园区，也就是里面 **一只吃植物的都没有**（全是吃鱼的）园区！
2. **锦囊 2（逐个打勾）**：只盯住右边绿色框里的 4 只吃植物怪兽，挨个去 1、2、3、4 号园区里找它们的身影，找到一只就给那个园区打 `√`。
3. **锦囊 3（核对结果）**：2 号园区有灰梯形和蓝水滴，4 号园区有橘双触角怪，只有 **1 号和 3 号园区**一只也没找到！

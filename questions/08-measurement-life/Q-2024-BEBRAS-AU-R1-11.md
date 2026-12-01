---
question_id: Q-2024-BEBRAS-AU-R1-11
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 11
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Planting Carrots
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Planting Carrots
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 指令走位与边界约束逆推起点(机器兔种胡萝卜)
knowledge_points: [利用左右跳动极值范围唯一锁定未知起点, 顺推指令序列得出最终落点]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1300
reading_load: 中
cognitive_traps: [默认机器兔从最左边第1个土堆出发导致往左跳出界, 把“向右跳1次、向左跳3次”算成共占3个土堆]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R1-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 逆推起点, 指令走位]
---

## 题干
一只机器兔要在排成一排的 **4 个土堆**上种胡萝卜种子，它能听懂 3 种指令：**向左跳 1 格**、**向右跳 1 格**、**在当前土堆种下 1 颗种子**。

现在机器兔依次执行了图中的 **7 条指令**。我们不知道它最开始站在哪个土堆上，但知道它全程没有跳出这 4 个土堆，并且把 3 颗种子种在了 **3 个不同的土堆**上。

请问执行完所有指令后，胡萝卜种子应该是哪一种分布？

（英文原题：*We don't know which mound the rabbit started on, but we do know that when it followed this sequence, it placed each of the three carrot seeds on different mounds. Which picture shows how the carrot seeds could have been planted?*）

![机器兔种胡萝卜指令与选项](./assets/Q-2024-BEBRAS-AU-R1-11.svg)

- (A) 分布 A（第 1、2、4 堆）
- (B) 分布 B（第 1、2、3 堆）
- (C) 分布 C（第 2、3、4 堆）
- (D) 分布 D（第 1、3、4 堆）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（机器兔必然从第 3 个土堆出发，最终种在第 1、3、4 号土堆）
- **严谨验算**：把 4 个土堆从左到右编号为 `1、2、3、4`。先写出 7 条指令：`右跳、种、左跳、种、左跳、左跳、种`。
  1. **用边界约束锁定唯一起点**：
     - 第 1 步要**向右跳 1 格** $\rightarrow$ 起点不能是 4，只能 $\le 3$；
     - 从最右到达的位置开始，后面连续**向左跳了 3 格**（1 次左跳 + 2 次左跳）$\rightarrow$ 总跨度需要 4 个土堆！因此最右位置必须是 **4 号**，最左位置必须是 **1 号**，倒推起点只能是 **`3 号土堆`**！
  2. **从 3 号土堆顺推每一步**：
     - 第 1–2 步：从 3 右跳到 **4**，在 **4 号**种第 1 颗；
     - 第 3–4 步：从 4 左跳到 **3**，在 **3 号**种第 2 颗；
     - 第 5–7 步：从 3 连跳两格向左（$3 \rightarrow 2 \rightarrow 1$），在 **1 号**种第 3 颗！
  3. 最终种有种子的是 **1、3、4 号土堆**（只有 2 号空着），对应选项 **`(D)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-SK-02 Planting Carrots): Answer = D (must start at mound 3; seeds planted on mounds 4, 3, 1).

## CPA 三阶启发锦囊
1. **锦囊 1（抓“跨度”锁起点）**：数数机器兔先往右跳了 1 步，后来一共往左跳了 3 步！一共只有 4 个土堆，要能连续往左跳 3 步不掉下去，它往右跳完那一步一定正好踩在**最右边第 4 堆**！
2. **锦囊 2（倒推起跳点）**：往右跳 1 步才到第 4 堆，那出发点肯定就是**第 3 堆**！
3. **锦囊 3（演一遍）**：站在第 3 堆出发：右跳到 `4`（种！）$\rightarrow$ 左跳到 `3`（种！）$\rightarrow$ 连跳两下跳过 `2` 落到 `1`（种！）。只有 2 号土堆是空的，选 (D)！

---
question_id: Q-2024-BEBRAS-AU-R1-04
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 4
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Magic Tree
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Magic Tree
domain: 02-word-problems
skill_id: G1-02-04
archetype: 识别隐含清零事件与状态机流程图运算(魔法苹果树)
knowledge_points: [识别归零重置事件跳过冗余前置步骤, 按顺序状态加减计算]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1060
reading_load: 中
cognitive_traps: [忽略小蛇“全部消失归零”规则，把早晨的25个苹果一路算到底误得31, 漏数最后一条小蛇后面的第4只小鸟误选3]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2024-BEBRAS-AU-R1-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 归零重置, 流程图还原]
---

## 题干
小海狸贝恩家门口有一棵魔法苹果树，每当不同动物来访时，树上的苹果数量就会发生变化：
- 每来一只**小鸟**：树上会**长出 2 个**苹果（$+2$）；
- 每来一只**松鼠**：树上会**掉落 1 个**苹果（$-1$，如果树上有苹果的话）；
- 每来一条**小蛇**：树上**所有的苹果瞬间全部消失**（直接变成 $0$）！

这天早晨，树上一共有 **25 个**苹果。贝恩把一整天先后来到树上的 18 只动物画了下来（从左到右按时间顺序）。请问**一天结束时**，树上还剩几个苹果？

（英文原题：*Whenever a bird lands on it, the tree grows 2 apples. Whenever a squirrel climbs up it, the tree drops 1 apple. Whenever a snake visits the tree, all of the apples instantly disappear! One morning the tree contains 25 apples. How many apples are on the tree at the end of the day?*）

![魔法苹果树动物记录](./assets/Q-2024-BEBRAS-AU-R1-04.svg)

- (A) 3   (B) 7   (C) 17   (D) 31

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（7 个苹果）
- **严谨验算**：**关键洞察（清零截断法）**：因为每来一条小蛇，树上所有苹果都会**清零变成 0**，所以**最后一条小蛇（第 13 号）之前**发生的一切（包括早晨原有的 25 个苹果）全部归零，完全不需要算！
  直接从第 13 号小蛇之后（此时苹果数 $= 0$）往后数：
  - 第 14、15、16、17 号连续来了 **4 只小鸟**：长出 $4 \times 2 = 8$ 个苹果；
  - 第 18 号来了 **1 只松鼠**：掉落 $1$ 个苹果，$8 - 1 = 7$ 个。
  因此一天结束时树上还剩 **`7` 个苹果**，选 **`(B)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-CA-01 Magic Tree): Answer = 7 (after the last snake: 4 birds * 2 - 1 squirrel = 7).

## CPA 三阶启发锦囊
1. **锦囊 1（抓住魔法规则）**：看到“小蛇来了，所有苹果瞬间全部消失”这句话眼睛要放光！它就像计算器上的 **归零键 `C`**！
2. **锦囊 2（倒着找清零点）**：从记录的最右边往左找，找到**最后一条小蛇**（第 13 号）。它一走，树上清清爽爽变成 `0` 个苹果，前面 12 只动物和早晨的 25 个都不用管啦！
3. **锦囊 3（轻松收尾）**：只数最后一条小蛇右边：4 只小鸟长出 `2+2+2+2 = 8` 个，最后 1 只松鼠弄掉 1 个，`8 - 1 = 7` 个！

---
question_id: Q-2023-BEBRAS-AU-R1-01
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 1
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Shirts in drawers(Easy)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Shirts in drawers
domain: 07-combinatorics-logic
skill_id: G1-07-01
archetype: 周期轮流分配与带余定位
knowledge_points: [按固定顺序周期循环, 数到第6项的周期余数定位]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [放完第4层后忘了重新回到第1层，误以为倒着往上放]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 周期规律, 取模思维]
---

## 题干
布菲的床上叠着 **6 件**干净的衬衫，她想把它们放进衣柜的 **4 层抽屉**里（从上到下依次标着 ★、●、■、☾）。

她每次从床上拿 1 件衬衫：先放进最上面的第 1 层（★），接着放第 2 层（●），一路往下放；放完最底层的第 4 层（☾）后，又重新回到最上面的第 1 层（★）继续往下放。

请问，**最后 1 件（第 6 件）衬衫**会被放进哪一层抽屉？

（英文原题：*Shirts in drawers — Buffy has a pile of six clean shirts on her bed. She puts them one by one into four drawers from top to bottom, restarting from the top after the bottom drawer. Into which drawer will she put the last shirt?*）

![6件衬衫与4层抽屉柜](./assets/Q-2023-BEBRAS-AU-R1-01.svg)

- (A) 第 1 层（★ 抽屉）
- (B) 第 2 层（● 抽屉）
- (C) 第 3 层（■ 抽屉）
- (D) 第 4 层（☾ 抽屉）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（第 2 层 ● 抽屉）
- **严谨验算**：抽屉按周期 `4` 循环（`★ → ● → ■ → ☾`）：
  1. 第 1 件 → ★（第 1 层），第 2 件 → ●（第 2 层），第 3 件 → ■（第 3 层），第 4 件 → ☾（第 4 层）；
  2. 第 4 层已是最底层，因此重新回到顶部：第 5 件 → ★（第 1 层），第 6 件 → **●（第 2 层）**；
  3. 用带余除法速算：$6 \div 4 = 1\text{ 轮} \cdots 2\text{ 件}$，余数 `2` 正好对应从上往下第 2 层（● 抽屉），选 `(B)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Easy, *Shirts in drawers*, Pakistan)：标准答案为第 2 层圆形（●）抽屉，对应计算机科学中的取模（modulo）轮询分配。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出关键数字和规则：共有 **6 件**衬衫、**4 层**抽屉，放完最底层要**回到最上面**重新开始，不是倒着往回放哦！
2. **锦囊 2（手指点数）**：拿手指着图上的 4 层抽屉一边点一边数：`1(★) → 2(●) → 3(■) → 4(☾)`，然后手指马上跳回最上面继续数 `5(★) → 6(?)`！
3. **锦囊 3（周期总结）**：每 4 件刚好放满 1 轮，6 件就是 1 整轮再多 2 件，所以第 6 件落在从上往下第 2 层（● 抽屉），选 (B)！

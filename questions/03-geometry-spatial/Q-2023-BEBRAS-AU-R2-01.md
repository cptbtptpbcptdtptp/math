---
question_id: Q-2023-BEBRAS-AU-R2-01
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 1
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Visiting Iguazu Falls(Easy)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Visiting Iguazu Falls
domain: 03-geometry-spatial
skill_id: G1-03-03
archetype: 环形顺时针顺序不变性匹配
knowledge_points: [识别中心顺时针旋转箭头方向, 沿环逐项核对顺序排伪]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 900
reading_load: 低
cognitive_traps: [顺逆时针方向看反, 忽略最后两项“猴子→蚂蚁”的顺序误选B]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2023-BEBRAS-AU-R2-01.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 顺时针方向, 顺序编码]
---

## 题干
玛莎和爸爸去热带雨林看伊瓜苏瀑布。在前往瀑布的路上，他们依次看到了下面这些动物：
**巨嘴鸟 → 猴子 → 浣熊 → 猴子 → 蚂蚁**，最后到达了**瀑布**。

请按照每个圆圈正中间的**顺时针箭头方向**观察，哪一幅图准确记录了玛莎看到动物并到达瀑布的顺序？

（英文原题：*Visiting Iguazu Falls — On the way to the waterfalls, Martha saw: Toucan, Monkey, Coati, Monkey, and Ant, then reached the falls. Moving clockwise, which option represents this order?*）

![伊瓜苏瀑布之旅环形路线选项图](./assets/Q-2023-BEBRAS-AU-R2-01.svg)

- (A) 图 A
- (B) 图 B
- (C) 图 C
- (D) 图 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`
- **严谨验算**：从每幅图左上方的「瀑布」后面第 1 个点出发，沿**顺时针**方向读出完整序列：
  - `(A)`：猴子 → 浣熊 → 巨嘴鸟 → 蚂蚁 → 猴子 → 瀑布（第 1 个不是巨嘴鸟）✗；
  - `(B)`：巨嘴鸟 → 猴子 → 浣熊 → **蚂蚁 → 猴子** → 瀑布（最后两个动物颠倒了）✗；
  - `(C)`：**巨嘴鸟 → 猴子 → 浣熊 → 猴子 → 蚂蚁 → 瀑布**（完全一致）✓；
  - `(D)`：浣熊 → 猴子 → 巨嘴鸟 → 猴子 → 蚂蚁 → 瀑布（第 1 个是浣熊）✗。
  - 唯一正确答案为 `(C)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Easy, *Visiting Iguazu Falls*, Argentina)：Answer is C。

## CPA 三阶启发锦囊
1. **锦囊 1（先认准顺时针）**：顺时针就是时钟指针转动的方向——从最上面往**右边**转、再转到下面、再转回左边！
2. **锦囊 2（锁住第一只动物）**：瀑布是终点，所以紧跟在「瀑布」顺时针下一格的必须是第 1 只动物**巨嘴鸟**！先把不是巨嘴鸟的 `(A)` 和 `(D)` 划掉！
3. **锦囊 3（比对最后两格）**：剩下的 `(B)` 和 `(C)` 只有最后两只动物顺序不同，题目说看到**蚂蚁**之后立刻到**瀑布**，谁的蚂蚁紧挨在瀑布前面？

---
question_id: Q-2020-BEBRAS-AU-R1-02
paper_id: PAPER-2020-BEBRAS-AU-R1-MP
question_no: 2
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Crossroads
source_label: 2020澳大利亚Bebras·R1低段(Y3-4)·Crossroads
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 路口路标防死循环逆推走位(十字路口)
knowledge_points: [方向路标指令走位, 逆向推理与避免死循环]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 980
reading_load: 低
cognitive_traps: [在路口 ① 错放向左箭头，导致绕一圈回到起点进入死循环, 没有从终点小海狸的家倒推路口 ③ 必须放向上箭头]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2020-BEBRAS-AU-R1-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R1, 指令走位, 防死循环]
---

## 题干
小海狸乔丹要按路口箭头路标指示的方向回家（从底部起点走到左上角的家）。可是大风把路口 **①、②、③** 处的 3 块路标吹掉了，现在手里剩下 **`↑`、`→`、`←`** 三块蓝色路标，每个路口恰好放 1 块。

请问把这 3 块路标分别放回 **①、②、③** 处，下面哪一种放法能让乔丹顺利回到家？

（英文原题：*Jordan wants to go home. Normally he follows the directions on the signs, but a strong wind has blown 3 of them away. Place the three blue signs (↑, →, ←) into the three missing spots so Jordan reaches home.*）

![十字路口路标归位图](./assets/Q-2020-BEBRAS-AU-R1-02.svg)

- (A) ① `←`，② `→`，③ `↑`
- (B) ① `→`，② `←`，③ `↑`
- (C) ① `↑`，② `←`，③ `→`
- (D) ① `→`，② `↑`，③ `←`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（① 放 `→`，② 放 `←`，③ 放 `↑`）
- **严谨验算**：用**从终点倒推**的方法一步锁死：
  1. 看离家最近的路口 **③**：往上是小海狸的家，往右会绕回中间的红色 `←` 进入死循环，往左没有路，所以 **③ 必须放 `↑`**；
  2. 剩下 `→` 和 `←` 放进 ① 和 ②。看第一个到达的路口 **①**：如果放 `←`，就会向左下绕一圈回到红色 `↑` 下方，永远在底下转圈（死循环）！所以 **① 必须放 `→`**（绕右边经过红色 `←` 到达 ②）；
  3. 最后剩下的 **`←` 放进 ②**：乔丹从 ② 往左转再向上到达 ③，再按 ③ 的 `↑` 稳稳进家门！
  经 Python 枚举全部 $3!=6$ 种排列，仅有 `(①→, ②←, ③↑)` 能到达终点，对应 **`(B)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R1 Years 3+4 Easy (Crossroads, Romania): Working backwards: last intersection ③ = ↑, first intersection ① = → (to avoid loop), second intersection ② = ←.

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先看终点——左上角小海狸的家！离家门口最近的路口 ③，应该指向哪个方向才能进家门？
2. **锦囊 2（画图破案）**：确定 ③ 必须是 `↑` 后，只剩 `→` 和 `←`。拿手指从底部起点出发走到 ①：如果 ① 往左拐，顺着路滑一圈会回到哪里？
3. **锦囊 3（列式总结）**：往左会掉进转圈圈陷阱！所以 ① 必须选 `→` 绕到右边，经过红箭头走到 ②，再用最后一块 `←` 拐向 ③ 回家，选 (B)！

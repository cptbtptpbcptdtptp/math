---
question_id: Q-2021-BEBRAS-AU-R2-02
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 2
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Bear Selection
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Bear Selection
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多条件与或非布尔逻辑筛选(挑选泰迪熊)
knowledge_points: [拆解“且/或/非”三条复合布尔条件, 逐条筛选排除不符合特征的候选对象]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 880
reading_load: 低
cognitive_traps: [漏看“不戴眼镜”这一否定条件而误选(D)或(E), 把“围巾或蝴蝶结”误当成“围巾和蝴蝶结都要有”]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 布尔逻辑, 多条件筛选]
---

## 题干
小任可以带一只泰迪熊去学校做展示。他要挑一只同时满足下面 **3 个条件**的泰迪熊：
1. **脚上有一颗星星**；
2. 戴着**围巾或者蝴蝶结**（至少有其中一种）；
3. **没有戴眼镜**。

请问小任会选图中的哪一只泰迪熊？

（英文原题：*Ren chooses a bear that has a star on its foot, and is wearing a scarf or a bow, but not glasses. Which bear does Ren choose?*）

![6只特征各异的候选泰迪熊](./assets/Q-2021-BEBRAS-AU-R2-02.svg)

- (A) 泰迪熊 A
- (B) 泰迪熊 B
- (C) 泰迪熊 C
- (D) 泰迪熊 D
- (E) 泰迪熊 E
- (F) 泰迪熊 F

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（泰迪熊 B）
- **严谨验算**：用 3 条条件依次筛选 6 只泰迪熊：
1. **条件③（没有戴眼镜）**：淘汰戴眼镜的 `(C)`、`(D)`、`(E)`，剩下 `(A)`、`(B)`、`(F)`；
2. **条件①（脚上有星星）**：`(A)` 脚上没有星星，淘汰！剩下 `(B)`、`(F)`；
3. **条件②（戴围巾或蝴蝶结）**：`(F)` 既没戴围巾也没戴蝴蝶结，淘汰！只剩下 **`(B)`**（脚上有星 ✓、戴绿围巾 ✓、不戴眼镜 ✓）。

故唯一正确答案是 **`(B)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Bear Selection, Canada): Answer = B (top middle bear: star on foot, teal scarf, no glasses).

## CPA 三阶启发锦囊
1. **锦囊 1（先踢戴眼镜）**：先用最显眼的“**没有戴眼镜**”划掉 3 只小熊：`C、D、E` 全部出局！
2. **锦囊 2（再查小星星）**：剩下的 `A、B、F` 三只里，低头看看哪只脚底板没有黄星星？（`A` 出局！）
3. **锦囊 3（最后看装饰）**：只剩 `B` 和 `F` 了，`F` 脖子和耳朵光秃秃的啥也没戴，`B` 戴着绿围巾，稳稳选 `(B)`！

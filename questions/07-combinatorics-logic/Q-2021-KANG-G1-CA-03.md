---
question_id: Q-2021-KANG-G1-CA-03
paper_id: PAPER-2021-KANG-G1-CA
question_no: 3
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第3题(3分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第3题
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 重叠同尺寸方纸公共交集定位
knowledge_points: [利用相同正方形宽窄延伸边界, 逐张排除找四层公共交集]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 900
reading_load: 低
cognitive_traps: [没顺着被压住的纸边往里延长, 误把只位于三张纸交集里的A/C/E当成四张]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-KANG-G1-CA-03-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分基础题, 图形交集, 逐张排除法]
---

## 题干
四张**一模一样**的正方形纸像下图那样叠放在一起。小迈想在纸上打一个洞，让这个洞**同时穿透全部四张纸**。请问小迈应该把洞打在哪个位置？

（英文原题：*Four identical pieces of paper are placed as shown. Michael wants to make a hole that goes through all four pieces of paper. Where should Michael make the hole?*）

![四张叠放的正方形纸](./assets/Q-2021-KANG-G1-CA-03-fig1.svg)

- (A) A
- (B) B
- (C) C
- (D) D
- (E) E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（位置 D）
- **严谨验算**：四张纸是完全相同的正方形，把被遮挡的边沿直线向内延长，逐张排除不在其中的点：
  1. **最前面第 4 张纸（最靠下）**：上边缘在 `A、B` 下方，只盖住 `{C, D, E}`，排除 `A、B`；
  2. **最左边第 1 张纸**：右边缘顺着上方竖线直直往下落，落在 `A/D` 与 `B/E` 之间，排除 `B、E`；
  3. **最右上第 2 张纸**：左边缘顺着最上方竖线直直往下落，落在 `C` 与 `A/D` 之间，排除 `C`；
  4. **中间第 3 张纸**：完整覆盖全部五个点。
  因此唯一同时落在全部 4 张纸公共区域里的点是 **`D`**，选 `(D)`！
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q3 = D。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出“**一模一样**”和“**穿透全部四张纸**”，必须找到 4 张纸都盖到的点。
2. **锦囊 2（画图破案）**：玩“透视眼”逐张踢人：最前面那张纸没盖住 A、B（划掉）；最左纸的右边往下延长没盖住 E（划掉）；右上纸的左边往下延长没盖住 C（划掉）！
3. **锦囊 3（列式总结）**：5 个点划掉 A、B、C、E，唯一穿透全部 4 张纸的就是 `(D)`！

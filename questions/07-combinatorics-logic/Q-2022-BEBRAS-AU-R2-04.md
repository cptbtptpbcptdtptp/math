---
question_id: Q-2022-BEBRAS-AU-R2-04
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 4
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Dancing Dress
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Dancing Dress
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 忽略干扰项的三条件交集筛选(手工材料袋挑选)
knowledge_points: [在含多余干扰物品的集合中检验三项必备条件, 辨别金色星星与银色星星细节差异]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 900
reading_load: 低
cognitive_traps: [把手工袋A里的银色星星误看成金色星星, 误以为袋子里不能有多余物品(如订书机)而犹豫]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R2-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 集合包含, 多条件筛选]
---

## 题干
祖莉要为舞蹈比赛做一件演出服，她必须买到**粉色布料**、**剪刀**和**金色星星贴纸**这三样东西（袋子里多装了别的小工具也没关系）。

商店里有 4 种已经装好的手工材料袋（A、B、C、D），请问祖莉应该买哪一袋？

（英文原题：*Zuri needs pink fabric, scissors, and gold stars to make the costume. Which of these craft bags should Zuri buy?*）

![四种手工材料袋](./assets/Q-2022-BEBRAS-AU-R2-04.svg)

- (A) 手工袋 A
- (B) 手工袋 B
- (C) 手工袋 C
- (D) 手工袋 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（手工袋 D）
- **严谨验算**：对照三项必需品清单 `{粉色布料, 剪刀, 金色星星}` 逐袋安检：
  - `(A)` 有线轴、银色星星、粉色布料、剪刀 $\rightarrow$ **缺金色星星**（只有银色星星）✗；
  - `(B)` 有线轴、金色星星、银色星星、粉色布料 $\rightarrow$ **缺剪刀** ✗；
  - `(C)` 有金色星星、订书机、剪刀、纽扣 $\rightarrow$ **缺粉色布料** ✗；
  - `(D)` 有金色星星 ✓、粉色布料 ✓、剪刀 ✓（另附订书机不影响）$\Rightarrow$ **三样齐全！**
  经 Python 集合包含校验，唯一答案为 **`(D)`**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Easy, *Dancing Dress*, Ireland): Answer = Craft Bag D.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：列好三样必备清单：**① 粉色布料、② 剪刀、③ 金色星星**，袋子里多出来的别的东西不用管！
2. **锦囊 2（画图追踪）**：先用“粉色布料”筛一遍：哪一袋里没有粉色布卷？把 (C) 划掉！再用“剪刀”筛一遍：哪一袋里没有剪刀？把 (B) 划掉！
3. **锦囊 3（收口检验）**：最后只剩 (A) 和 (D)，睁大眼睛比比星星的颜色：一袋是灰色银星星，一袋是金色星星——答案就出来啦！

---
question_id: Q-2020-IHC-S-T-A04
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: A04
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·A组第4题
source_label: 2020希望数学(HMTC)一年级团体战·A组第4题
domain: 02-word-problems
skill_id: G1-02-02
archetype: 直线两端同物植树型间隔插空计数
knowledge_points: [两端都有时“间隔数 = 物体数 - 1”, 每间隔插放多个物体的连加/乘法]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [忘记减1直接算6×2=12只, 把“每两只相邻大羊之间有2只”错当成1只算成5只]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方第4页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战A组, 间隔问题, 植树插空]
---

## 题干
一群羊排成队过桥，有 6 只大羊，最前面和最后面都是大羊，每两只相邻的大羊之间有两只小羊，一共有________只小羊。

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`10`（只）
- **严谨验算**：
1. **画图找间隔数**：6 只大羊排成一排，且最前和最后都是大羊：
   `大 — 大 — 大 — 大 — 大 — 大`
   相邻两只大羊之间形成 $6 - 1 = 5$ 个空隙（间隔）。
2. **算小羊总数**：每个空隙里有 2 只小羊，共 $5 \times 2 = 2 + 2 + 2 + 2 + 2 = 10$ 只小羊。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 4 页答案表：A 组第 4 题 = `10`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出关键词：**6 只大羊**、**最前最后都是大羊**、**每两只相邻之间有 2 只小羊**！
2. **锦囊 2（画图破案）**：伸出 6 根手指当大羊（或者在纸上画 6 个大圆圈 `○ ○ ○ ○ ○ ○`），数一数中间有几个空隙？
3. **锦囊 3（列式总结）**：6 只大羊中间有 $6 - 1 = 5$ 个空隙，每个空隙塞 2 只小羊，$2+2+2+2+2 = 10$ 只！

# 单题召回卡与索引格式 (Question Card Format)

路径：`questions/<domain>/<question_id>.md`（`question_id` 形如 `Q-2025-IHC-G1-R1-13`）。

## 1. 单题卡模板

```markdown
---
question_id: Q-2025-IHC-G1-R1-13
paper_id: PAPER-2025-IHC-G1-R1
question_no: 13
quality_tier: S                # S(官方正赛历年真题) | A(一线竞赛机构/经典体系阶梯母题) —— 严禁低于 A 级的题目入库
provenance: 2025希望数学(IHC1)一年级春季一试真题·第13题
source_label: 2025希望数学IHC1春季·第13题
domain: 02-word-problems
skill_id: G1-02-02                # 必须对应 reference/skill-tree.md 中已定义的技能ID，且中间两位须与 domain 一致
archetype: 排队问题-已知左右序数求之间人数
knowledge_points: [基数与序数辨析, 区间不含端点的减法建模]
grade_band: [G1上, G1下]
difficulty_star: 3★
difficulty_score: 1120
reading_load: 中               # 低 | 中 | 高
cognitive_traps: [审题字眼:之间, 容易少减1]
has_figure: false
figure_paths: []
verified_status: ai_dual_verified # official_and_verified | ai_dual_verified | needs_human_check
answer_source: 双盲独立推导        # 官方解析核验一致 | 线下培训老师课堂讲法 | 双盲独立推导
related_archetype_ids: []
recall_tags: [希望杯真题, 排队问题, 必画圆圈图]
---

## 题干
小朋友们排成一队去春游。从前往后数，小明排第 4 个；从后往前数，小红排第 5 个，已知这一队一共有 12 个小朋友。请问小明和小红之间有几个小朋友？

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`3`（个）
- **严谨验算**：全队 12 人，编号 `1..12`。小明位置 `4`，小红位置 `12 - 5 + 1 = 8`，中间为 `5, 6, 7` 共 `3` 人（$12 - 4 - 5 = 3$）。
- **官方/课堂原版解析留档**：无（模式 C/D 原样保留于此）。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：圈出 `第4`、`第5`、`一共12` 和问题里的 **“之间”**（想想算不算小明和小红自己？）。
2. **锦囊 2（画图破案）**：画 12 个圆圈 `○○○○○○○○○○○○`，左数第 4 涂黑，右数第 5 画三角，数中间空心圆。
3. **锦囊 3（列式总结）**：把小明及前面 4 人请走（`-4`），把小红及后面 5 人请走（`-5`），剩 $12 - 4 - 5 = 3$（个）。
```

## 2. 全局索引行格式 (`questions/INDEX.jsonl`)

每新增一张单题卡，向 `questions/INDEX.jsonl` 末尾追加一行 JSON：
```json
{"id":"Q-2025-IHC-G1-R1-13","tier":"S","provenance":"2025希望数学IHC1春季一试·T13","paper":"PAPER-2025-IHC-G1-R1","domain":"02-word-problems","skill_id":"G1-02-02","archetype":"排队问题-已知左右序数求之间人数","grade":["G1上","G1下"],"star":"3★","score":1120,"read":"中","traps":["审题字眼:之间","容易少减1"],"fig":false,"tags":["希望杯真题","排队问题","必画圆圈图"],"path":"questions/02-word-problems/Q-2025-IHC-G1-R1-13.md"}
```

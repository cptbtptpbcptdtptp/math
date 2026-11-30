---
name: daily-checkin
description: 在对话流中直接组装并发起今日 15 分钟数学日常真题打卡（100% 已做去重 + 到期母题异卷换测）。当用户说“今天打卡”、“每日一练”或选择做 15 分钟心流真题打卡时使用。
---

基于孩子最新存档与记忆窗口，从 `questions/` 单题召回库按 **75%～85% 心流区 (`Flow zone`)** 召回一套约 15 分钟（默认 5 题）的高质量日常打卡真题组，**直接在对话流中一次性呈现**（不生成外部独立的 `.html` 网页）。

## 执行步骤

1. **读取存档与全量已做去重池**：
   - 读取 `MISSION.md`、`reference/skill-tree.md`、`profile/skill-tree-status.md`、`profile/student-overview.md`、`profile/session-handoff.md`、`profile/training-log.md`、`profile/mistake-memory-ledger.md`（筛出 `next_review_date <= 今天` 的到期母题）以及 `profile/practice-history.jsonl`（全量已做原题 `qid` 池）。
2. **多路召回选品与严格异卷去重（锁定 75%～85% 心流区）**：
   - 扫描 `questions/INDEX.jsonl`，**严格剔除 `practice-history.jsonl` 中所有已做原题 `id`**，结合 `profile/skill-tree-status.md` 中的技能点段位精确配比挑出 5 道未做过的 `S/A` 级真题：
     - **3 题「稳态巩固、精通解锁与到期异卷换测」**（当前分 $-50 \sim 0$）：优先覆盖 `🔧 熟练` 节点的跨日盲测验证（做对即解锁 `🌟 精通 90%–100%`）以及本周已学/到期 `⚠️ 需回炉` 技能点，**强制抽取同 `skill_id` / `archetype` 下不同年份或试卷的异卷真题**（依托 `related_archetype_ids` 跨卷联查，严防背上次原题答案）；
     - **1 题「跨模块盲盒混排」**（当前分 $0 \sim +40$）：从未实测或 `🟡 待实测` 核心节点抽题，隐去章节或题型暗示词，专练赛场真实辨识力；
     - **1 题「举一反三挑战」**（当前分 $+50 \sim +100$）：检验高阶边界迁移。
   - **库存兜底规则**：若某母题所有历年真题均已被孩子做过，调用 [`craft-problems`](../craft-problems/SKILL.md) 基于经典母题与目标 `Ck` 创作全新同款变式（严格程序校验唯一解 + 独立盲算双验证），显式标注 `[同构变式]`，绝不把做过的原题重新推给孩子。
3. **对话流原生一次性出卷**：
   - 仅提取每张单题卡 `<!-- QUESTION_END_DELIMITER -->` 之前的纯净题干；含图形题目直接只读引用 `questions/<domain>/assets/` 中现成的 `.svg`（或裁切 `.png`）绝对路径，用 Markdown `![图注](/绝对路径/xxx.svg)` **直嵌秒出**（严禁现场渲染耗时长、严禁答案或辅助线泄题，不依赖 `html_render`）。
   - 一次性下发全部 5 题，请小朋友集中精力一口气头脑风暴做完后通过话筒口述答案/思路或拍照交卷。
   - *闭环衔接*：交卷后自动衔接 [`review-work`](../review-work/SKILL.md) 评测落库；暴露出的 `P0/P1` 漏洞立刻切入苏格拉底视觉 CR 微循环当场清零，无需等下次。

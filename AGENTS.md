# Math Workspace & Skills Architecture

本仓库采用**分桶原子化 Skills 架构**，将「可组合教练技能 (`skills/`)」与「有状态伴学数据区 (`profile/`, `papers/`, `questions/`)」解耦管理。所有领域术语以 [GLOSSARY.md](./GLOSSARY.md) 为准。正式验收变式归档在 `profile/variants/`，入库和编译入口见 [README.md](./README.md)。

## 伴学模式 · 触发与 CLI 路由表

命中伴学意图时读取对应 `SKILL.md`。本会话已读过的技能可直接使用。仅参数已确定的只读查询可与读技能同轮并行。写入前先读技能、准备正文或证据，再执行写操作。表中是常用默认模板，按用户意图和对应技能补充 `--allow-partial`、`--competition`、`--grade`、`--outcomes` 或 `--purpose retest --mistake-id` 等参数。

| 触发意图 | 对应 Skill | 默认 CLI / 动作 |
| :--- | :--- | :--- |
| 宽泛开场（我要学数学 / 今天练什么） | `skills/coaching/ask-coach/SKILL.md` | `python3 scripts/coach-tool.py read_profile` |
| 指定知识点 / 选「练：`<技能>`」 | `skills/coaching/teach-math/SKILL.md` | `python3 scripts/coach-tool.py read_skill '<技能 ID 或关键词>'` |
| 今天打卡 / 每日一练 | `skills/coaching/daily-checkin/SKILL.md` | `python3 scripts/coach-tool.py recall_qs --purpose checkin` |
| 做真题 / 模考 / 专项闭卷 | `skills/coaching/mock-exam/SKILL.md` | 看卷单 `list_papers`；指定卷 `load_paper <paper_id> --slice all\|first60`；专项 `recall_qs --purpose topic --skill-id <ID> --limit 10` |
| 交卷 / 核对答案 / 复盘 | `skills/coaching/review-work/SKILL.md` | `python3 scripts/coach-tool.py answers --qids <qid1,qid2,...>`（批改后 `record_result --stdin` 存档） |
| 暂停 / 续接或跳过书签 | `skills/workflow/handoff/SKILL.md` | 暂停时先准备下一问，再用 `handoff --set --stdin` 保存。用户明确选续接或跳过时，用 `--consume` 或 `--skip`，并传 `--expected-revision <展示时的版本>` |
| 发照片 / PDF / Word / 链接 / 讲义录入 | `skills/vault/ingest-paper/SKILL.md` 或 `log-class/SKILL.md` | 前台快速分诊推荐，后台 `invoke_subagent` 异步精算入库 |

## Skill 分桶结构 (`skills/`)

- `skills/vault/`：真题卷与线下培训课入库沉淀（`ingest-paper`, `log-class`）
- `skills/coaching/`：日常打卡、CPA 教学、真卷模考、批改复盘、精准巧题创作与全局路由（`ask-coach`, `daily-checkin`, `teach-math`, `mock-exam`, `review-work`, `craft-problems`）
- `skills/diagnostic/`：数学通用追问式深度评估原语与入口（`math-grilling`, `grill-math`, `grill-with-profile`）
- `skills/workflow/`：通用元认知、系统自进化复盘与无感续接（`retro`, `wait-what`, `research`, `handoff`）
- `skills/in-progress/`：孵化中的实验性技能（公开试用，不计入正式稳定清单）

## 仓库维护铁律

1. **单一事实源**：共享分类、星级标尺、记忆公式与竞赛原子技能树统一存放在 [reference/taxonomy-and-rubric.md](./reference/taxonomy-and-rubric.md)、[reference/skill-tree.md](./reference/skill-tree.md) 与 [reference/curriculum-hz-xihu.md](./reference/curriculum-hz-xihu.md)；单技能专属模板使用大写同级文件（如 `PAPER-FORMAT.md`）就近存放在该技能目录内。
2. **新增或修改正式桶（`vault/`, `coaching/`, `diagnostic/`, `workflow/`）中的任何 Skill 时，必须同步完成四件事**：
   - 更新所属桶的 `skills/<bucket>/README.md` 与顶层 [README.md](./README.md)（区分 **User-invoked** 与 **Model-invoked**）；
   - 创建或同步镜像文档 `docs/<bucket>/<skill-name>.md`（固定四节：**它的作用**、**何时使用**、**常见问题**、**生效标志**）；
   - 更新路由技能 [`ask-coach`](./skills/coaching/ask-coach/SKILL.md) 中的流程图谱；
   - 运行 `bash scripts/link-skills.sh` 更新 `.agents/skills/` 软链接，并运行 `bash scripts/check-skills.sh && bash scripts/check-vault.sh` 确保零校验错误。
3. **独立子智能体上下文、前后台异步解耦与「`md + svg` 零原图冗余」铁律**：凡在 Skill 中派生子智能体执行双盲解题验算或题库检索，必须使用全新独立上下文（避免继承父对话先入为主的计算偏见）。录题/录卷时严格执行**前台秒级分诊 + 后台异步精算落盘**：前台收到图/PDF/Word/网址后只做快速理解、血统归类（真题 vs 培训讲义）、技能点映射、整卷查重与意图推荐（真题首推刷题，同类培训题首推强化知识点）；除非用户明确要求立刻看答案或示意图，程序求解、双盲验算、长篇破题分析、矢量配图重绘、写库与 `check-vault.sh` 校验一律由后台 `invoke_subagent` 异步完成、绝不死锁阻塞前台。**原始输入零冗余落盘**：用户提供的手机照片、整页 `.png/.jpg`、PDF、Word 文档或网页快照仅作为**一次性解析输入**，后台一律先转为干净的结构化 **`.md` 题卡/日志 + 干净白底 `.svg` 矢量示意图（若有配图）**落盘，**严禁把原始拍照图片、PDF 或整页扫描件复制保存进 `papers/`、`questions/`、`profile/` 成为冗余资产**（该规则由 `scripts/check-vault.sh` 硬校验把关）。
4. **伴学数据、金库严选、三层去重与技能树量化铁律**：
   - **真题金库 `S/A` 双引擎准入与入库双层去重**：`papers/` 与 `questions/` 执行**`S/A` 双引擎并行准入**（`S` 级官方历年正赛真卷负责考场混排检验，`A` 级覆盖全国及杭州一线教研高地正版经典教材与高含金量阶梯讲义/测评题——包括高思课本与导引、学而思大白本/秘籍/创新班、武汉明心资优教程与水平测试、上海蘑菇/四季/百花/乐课力、北京优才/仁华、杭州睿达/望舒苑等本地精品阶梯讲义、新加坡 SAP 及《奥数教程》；详见 [`QUALITY-GATE.md`](./skills/vault/ingest-paper/QUALITY-GATE.md)）；每道单题必须标注有效 `skill_id`（接受 `check-vault.sh` 校验）；入库前必查 `papers/INDEX.md`（整卷防重）与 `questions/INDEX.jsonl` 题干指纹（单题防重，命中同源题直接复用 `question_id`）；日常校内作业、机械刷题与未核实出处的网传模拟题一律归入 `profile/`（`daily-logs/`、`training-log.md` 或内联错题卡），严禁污染真题金库。
   - **伴学状态与循证晋级**：抽题、教学、批改和续接优先按任务调用 `python3 scripts/coach-tool.py`。用 `read_profile` 读取基线、书签与推荐；用 `read_skill` 读取目标要点；用 `recall_qs` 或 `load_paper` 取得去重题干。交卷或明确索要解析后才用 `answers`。用 `record_result` 提交循证判卷、用 `handoff` 管理书签。直接维护档案时在 `profile/.write.lock` 下读改写，判卷派生文件由 CLI 从事件日志恢复。异卷复测只用不同来源组的同母题同要点证据。当堂最高 `🔧 85%`，跨日混排盲测符合要点与星级门槛才升 `🌟 90%–100%`。G2 预览只记作答历史。
5. **对话流原生伴学、极简主动交互与真题闭环铁律**：
   - **意图明确时直达**：指定知识点、打卡或上传资料时直接进入相应技能。宽泛开场由 [`ask-coach`](./skills/coaching/ask-coach/SKILL.md) 一次 `read_profile` 后给单层三选一，首项用首推技能或未完书签。用户选录入时只请其发照片、PDF、Word、链接或文字。所有选项直接在对话内用数字编号，首推标 `⭐`。教练按现有要点预测选择初学或强化，并抛出第一问。课堂问答走零工具追问；暂停才落书签。
   - **严禁生成外部做题网页，示意图统一 `.svg` 优先直嵌**：所有苏格拉底启发问答、图形演示与真题测试一律原生在对话流中完成。出真题时直接只读引用 `questions/<domain>/assets/` 中现成的 `.svg` 绝对路径，用 Markdown `![图注](/绝对路径/xxx.svg)` 秒级直嵌；教学新绘示意图优先直接编写干净白底圆角 `.svg` 存至 `profile/visuals/` 后直嵌（结构复杂易重叠时再用 `html_preview` + `read_file` 做一次防遮挡目视复核，绝不单独依赖 `html_render` 帧，严禁生成独立 `.html` 做题页或 `worksheets/` 文件）。
   - **先按 `C1..CN` 要点 CR 清零（$\ge 90\%$，掌握第一优先级）再集中实战**：教学与追问中自动包容错别字与同音误写，但按 `P0/P1/P2` 标准严审思路逻辑链；围绕每个技能点自带的可变长 **`C1..CN` 知识要点**（按推理层级跃迁与跨点融合出巧题，严禁靠拉大盘面/加大数字造伪难度）稳扎稳打——**以彻底掌握为第一优先级，不强行卡 15 分钟学完单一知识点**（未竟进度由 `handoff` 书签续接）。随堂要点达 $\ge 90\%$ 熟练度后转入多题闭卷验证并用 `record_result` 提交逐项证据；未达标必须带具体 `Ck✗` 错因回炉重修并用新巧题或 B 组真题复验。

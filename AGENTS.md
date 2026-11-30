# Math Workspace & Skills Architecture

本仓库采用**分桶原子化 Skills 架构**，将「可组合教练技能 (`skills/`)」与「有状态伴学数据区 (`profile/`, `papers/`, `questions/`)」解耦管理。所有领域术语以 [GLOSSARY.md](./GLOSSARY.md) 为准。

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
3. **独立子智能体上下文与前后台异步解耦**：凡在 Skill 中派生子智能体执行双盲解题验算或题库检索，必须使用全新独立上下文（避免继承父对话先入为主的计算偏见）。录题/录卷时严格执行**前台秒级分诊 + 后台异步精算落盘**：前台收到图/PDF/Word/网址后只做快速理解、血统归类（真题 vs 培训讲义）、技能点映射、整卷查重与意图推荐（真题首推刷题，同类培训题首推强化知识点）；除非用户明确要求立刻看答案或示意图，程序求解、双盲验算、长篇破题分析、棋盘/配图精加工、写库与 `check-vault.sh` 校验一律由后台 `invoke_subagent` 异步完成、绝不死锁阻塞前台。干净空白原卷配图优先脚本裁切高清 `.png`，仅手写脏卷再用 `.svg` 重绘洗净。
4. **伴学数据、金库严选、三层去重与技能树量化铁律**：
   - **真题金库 `S/A` 双引擎准入与入库双层去重**：`papers/` 与 `questions/` 执行**`S/A` 双引擎并行准入**（`S` 级官方历年正赛真卷负责考场混排检验，`A` 级高思/学而思大白本/秘籍/SAP及按 `C1..CN` 递进的精品讲义阶梯母题负责拓展题型多样性与 `craft-problems` 原型库；详见 [`QUALITY-GATE.md`](./skills/vault/ingest-paper/QUALITY-GATE.md)）；每道单题必须标注有效 `skill_id`（接受 `check-vault.sh` 校验）；入库前必查 `papers/INDEX.md`（整卷防重）与 `questions/INDEX.jsonl` 题干指纹（单题防重，命中同源题直接复用 `question_id`）；日常校内作业、机械刷题与未核实出处的网传模拟题一律归入 `profile/`（`daily-logs/`、`training-log.md` 或内联错题卡），严禁污染真题金库。
   - **出题去重、状态先读与循证晋级**：涉及孩子抽题、教学、复盘或有状态 Grill 时，先读取 [MISSION.md](./MISSION.md)、[reference/skill-tree.md](./reference/skill-tree.md)、[profile/skill-tree-status.md](./profile/skill-tree-status.md)、[profile/student-overview.md](./profile/student-overview.md) 与 [profile/practice-history.jsonl](./profile/practice-history.jsonl)（100% 剔除已做原题，到期复习与回炉复测必须同母题异卷换测）。刚学完当场测对最高封顶 `🔧 熟练 (85%)`，仅跨日无提示混排盲测独立做对才可解锁 `🌟 精通 (90%–100%)`；若存在非空的 `profile/session-handoff.md` 自动进度书签，开场先读取并温和询问是否接着上次进度继续（续接或确认跳过后清空该书签）。
5. **对话流原生伴学、极简主动交互与真题闭环铁律**：
   - **极简纯文本交互与直达录题引导**：严禁调用 `ask_question` 弹窗工具（避免客户端强制弹出第 `2/2` 步多余补充输入框），所有选单均**直接在对话流输出极简 `1 / 2 / 3` 纯文本编号**（首推项仅标 `⭐`，选项后严禁附带冗长 `（...）` 说明）。面对“我要学数学/开始今天数学课”等宽泛指令，`ask-coach` 读档后直接以 `1 / 2 / 3` 抛出 `学习/强化知识点`、`做历年真题`、`录入题目/试卷`。用户选 `3` / `录入题目/试卷` 时，只用极简一句话请对方发出 **照片、PDF、Word 文档（`.docx`）、网页链接或题目文字**（若用户中途直接丢来资料则直接开启录入，不先弹菜单）；选 `1` / `学习/强化知识点` 且未指明内容时，按技能树四级优先级给出 Top 3 极简短名推荐；录完同类题/培训题后，主动用 `1 / 2 / 3` 询问是否立即强化学习该知识点；进入学习时先判别「初学 vs 复习强化」后再开启微课。
   - **严禁生成外部做题网页，示意图统一 `.svg` 优先直嵌**：所有苏格拉底启发问答、图形演示与真题测试一律原生在对话流中完成。出真题时直接只读引用 `questions/<domain>/assets/` 中现成的 `.svg`（或裁切原图 `.png`）绝对路径，用 Markdown `![图注](/绝对路径/xxx.svg)` 秒级直嵌；教学新绘示意图优先直接编写干净白底圆角 `.svg` 存至 `profile/visuals/` 后直嵌（结构复杂易重叠时再用 `html_preview` + `read_file` 做一次防遮挡目视复核，绝不单独依赖 `html_render` 帧，严禁生成独立 `.html` 做题页或 `worksheets/` 文件）。
   - **先按 `C1..CN` 要点 CR 清零（$\ge 90\%$，掌握第一优先级）再集中实战**：教学与追问中自动包容小朋友话筒语音（ASR）同音错字，但按 `P0/P1/P2` 标准严审口述逻辑链；围绕每个技能点自带的可变长 **`C1..CN` 知识要点**（按推理层级跃迁与跨点融合出巧题，严禁靠拉大盘面/加大数字造伪难度）稳扎稳打——**以彻底掌握为第一优先级，不强行卡 15 分钟学完单一知识点**（未竟进度由 `handoff` 书签续接）。随堂要点达 $\ge 90\%$ 熟练度后转入多题闭卷验证并逐项回写 `profile/skill-tree-status.md` 要点打卡条；未达标必须带具体 `Ck✗` 错因回炉重修并用新巧题或 B 组真题复验。

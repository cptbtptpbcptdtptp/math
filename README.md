# Math Skills · K12 数学与奥数私教伴学技能库

不搞臃肿黑盒软件、不生成割裂的外部做题网页，全程在原生对话流中通过**「苏格拉底一问一答 × 全程内嵌视觉示意 × 代码审查级（CR）查漏补缺 $\rightarrow$ 集中多道真题脑暴实战 $\rightarrow$ 评测复盘与回炉闭环」**，驱动「孩子动态存档 + 双层 `S/A` 级真题金库」。

## 核心设计哲学

1. **对话即课堂，视觉即黑板**：全程原生对话一问一答，凡能启发理解之处默认在对话流内嵌清晰直观示意图（参考 Codex `Visualize`），零外部网页跳转。
2. **代码审查级（CR）认知清零**：像审代码一样严查推导逻辑链，将思维卡点分级为 `P0`（算理断层）、`P1`（逆向与边界崩塌）、`P2`（无序硬算习惯债），打穿「基础 $\rightarrow$ 提升 $\rightarrow$ 举一反三」达到 $\ge 90\%$ 熟练度才开闸放真题。
3. **集中真题脑暴 + AB 卷回炉闭环**：出关时一次性下发多道严选真题静心独立脑暴；未达标立即带错因回炉重修，二次验收自动切换 B 组新真题防背答案。
4. **真题金库零垃圾容量**：`papers/` 与 `questions/` 仅准入 `S` 级官方历年正赛真卷与 `A` 级殿堂母题，日常普通练习归入 `profile/`，资产 12 年零腐烂。

---

## 快速挂载与校验 (Setup)

将所有正式技能软链接到当前工作区 `.agents/skills/` 并执行完整性与金库门禁自检：

```bash
bash scripts/link-skills.sh
bash scripts/check-skills.sh && bash scripts/check-vault.sh
```

---

## 核心伴学主流程 (Main Flow)

不确定当前该调哪个技能时，随时调用路由技能 [`/ask-coach`](./skills/coaching/ask-coach/SKILL.md)。

1. **严选题源供血** $\rightarrow$ [`ingest-paper`](./skills/vault/ingest-paper/SKILL.md)（严选 `S/A` 级正赛真卷双盲验算入库）与 [`log-class`](./skills/vault/log-class/SKILL.md)（记录每周线下奥数课）。
2. **苏格拉底视觉启发与 CR 清零** $\rightarrow$ [`teach-math`](./skills/coaching/teach-math/SKILL.md) 或 [`/grill-with-profile`](./skills/diagnostic/grill-with-profile/SKILL.md)（对话问答 + 全程内嵌视觉图，清零 `P0/P1/P2`，打穿基础/提升/举一反三至 $\ge 90\%$ 熟练度）。
3. **集中多题真题脑暴闯关** $\rightarrow$ [`mock-exam`](./skills/coaching/mock-exam/SKILL.md) / [`daily-checkin`](./skills/coaching/daily-checkin/SKILL.md)（在对话流一次性下发多道真题，零提示独立完卷）。
4. **量化评测、错题集沉淀与回炉裁决** $\rightarrow$ [`review-work`](./skills/coaching/review-work/SKILL.md)（批改打分、四维归因入错题集；未达标退回第 2 步 Loop 重修并用 B 组新真题复测，达标则落档结案）。

---

## 伴学 CLI

运行 `python3 scripts/coach-tool.py compile --check` 预编译仓库。首次读取或发现源文件变化时会自动构建缓存，缓存位于 `.cache/coach/`。

| 任务 | 命令 |
| :--- | :--- |
| 开场或定位技能 | `read_profile`、`read_skill <ID 或关键词>` |
| 打卡、专项或异卷复测 | `recall_qs --purpose checkin\|topic\|retest` |
| 整卷库存与原题槽位 | `list_papers [--status 状态] [--full]`、`load_paper <ID> --slice all\|first60 [--start-slot N --end-slot M]` |
| 交卷后查解析、记录证据 | `answers --qids <ID,ID>`、`record_result --stdin` |
| 保存、续接或跳过 | `handoff --set --stdin`、`handoff --consume --expected-revision <版本>`、`handoff --skip --expected-revision <版本>` |

命令返回 JSON 信封，退出码 0 表示成功，2 表示参数或校验错误，3 表示状态冲突或 I/O 失败。所有伴学命令先恢复已提交的事件。用 `python3 scripts/test-coach-tool.py` 可在隔离副本运行验收。

## 技能总览 (Skills Catalog)

### 1. 题库与课外沉淀桶 (`skills/vault/`)

#### Model-invoked
- [`ingest-paper`](./skills/vault/ingest-paper/SKILL.md)：前后台解耦录入 `S/A` 级竞赛真卷与全国教研高地阶梯母题（支持照片、PDF、Word 文档、网址与文本）：前台秒级判断归属、技能点与意图首推，后台异步转为干净 `md + svg`（零原图冗余）、双盲验算与双层入库。（[文档](./docs/vault/ingest-paper.md)）
- [`log-class`](./skills/vault/log-class/SKILL.md) 前台分诊，后台验算并在档案锁下发布培训记录。 （[文档](./docs/vault/log-class.md)）

### 2. 苏格拉底伴学与真题实战桶 (`skills/coaching/`)

#### Model-invoked
- [`ask-coach`](./skills/coaching/ask-coach/SKILL.md) 按意图直达，宽泛开场一次读档给单层入口。 （[文档](./docs/coaching/ask-coach.md)）
- [`teach-math`](./skills/coaching/teach-math/SKILL.md) 定位首个未过的要点，零工具对话追问，再以闭卷题验收。 （[文档](./docs/coaching/teach-math.md)）
- [`daily-checkin`](./skills/coaching/daily-checkin/SKILL.md) 一次召回 3+1+1 未见题，按到期错题绑定合格异卷题。 （[文档](./docs/coaching/daily-checkin.md)）
- [`mock-exam`](./skills/coaching/mock-exam/SKILL.md) 恢复原卷槽位、前 60% 切片及计分，按诊断提供可用卷单。 （[文档](./docs/coaching/mock-exam.md)）
- [`review-work`](./skills/coaching/review-work/SKILL.md) 对证据判卷，通过事件日志更新历史、段位与错题。 （[文档](./docs/coaching/review-work.md)）
- [`craft-problems`](./skills/coaching/craft-problems/SKILL.md) 轻轨即时反例，重轨校验并登记正式变式。 （[文档](./docs/coaching/craft-problems.md)）

### 3. 代码审查级（CR）追问评估桶 (`skills/diagnostic/`)

#### User-invoked
- [`grill-math`](./skills/diagnostic/grill-math/SKILL.md)：无状态版数学 `/grill-me`，随时随地拷问任意题目、概念定理、解法漏洞或备赛想法，不改本地存档。（[文档](./docs/diagnostic/grill-math.md)）
- [`grill-with-profile`](./skills/diagnostic/grill-with-profile/SKILL.md)：有状态版数学 `/grill-with-docs`，在追问深挖的同时将认知突破与破题暗号沉淀至 `profile/learning-records/`、`GLOSSARY.md` 与错题档案。（[文档](./docs/diagnostic/grill-with-profile.md)）

#### Model-invoked
- [`math-grilling`](./skills/diagnostic/math-grilling/SKILL.md)：底层追问原语，结合内嵌视觉反例图与 `P0/P1/P2` CR 标准，按轮次推进认知决策树前沿面直至清零一切假懂。（[文档](./docs/diagnostic/math-grilling.md)）

### 4. 通用元认知与协作工作流桶 (`skills/workflow/`)

#### User-invoked
- [`retro`](./skills/workflow/retro/SKILL.md)：复盘本次会话中 Agent 与技能库自身的表现（区别于批改孩子作业的 `review-work`），排查导航、自动校验护栏缺口与规则歧义。（[文档](./docs/workflow/retro.md)）
- [`wait-what`](./skills/workflow/wait-what/SKILL.md)：急刹车重讲键，当刚才一步讲解没听懂时，补齐前置台阶并退回具象小数字与内嵌图形重新讲透。（[文档](./docs/workflow/wait-what.md)）

#### Model-invoked
- [`research`](./skills/workflow/research/SKILL.md)：派生全新上下文子智能体核查一手权威信源（新课标、官方赛事章程、西湖区升学路径）并落盘带引用的报告。（[文档](./docs/workflow/research.md)）
- [`handoff`](./skills/workflow/handoff/SKILL.md) 使用锁内书签保存、续接或跳过未完成进展。 （[文档](./docs/workflow/handoff.md)）

---

## 工作区目录布局 (Workspace Layout)

```text
.
├── AGENTS.md / CLAUDE.md       # 仓库维护契约与 Agent 引导规则
├── GLOSSARY.md                 # 全局统一领域术语词典
├── MISSION.md                  # 孩子伴学北极星目标
├── skills/                     # 模块化技能源码（vault / coaching / diagnostic / workflow / in-progress）
├── docs/                       # 与 skills/ 1:1 镜像的人类可读技能文档
├── scripts/                    # 伴学 CLI、缓存配置、技能软链与校验
├── reference/                  # 跨技能共享基准（西湖区课标 + 八大领域标尺 + 竞赛原子技能树）
├── profile/                    # 孩子动态存档（画像、技能树进度账本、培训周记、日常日志、双层错题集、正式变式与事件日志）
├── papers/                     # 第一层真题金库：历年 S/A 级真试卷整卷归档
├── questions/                  # 第二层真题金库：八大领域单题真题卡与 INDEX.jsonl
├── textbooks/                  # 校内与竞赛教材索引库
└── inbox/                      # 待录入官方试卷 PDF / 照片收件箱
```

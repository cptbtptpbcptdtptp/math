# Math Skills · K12 数学与奥数私教伴学技能库

参考 [`mattpocock/skills`](https://github.com/mattpocock/skills) 的模块化架构构建：不搞臃肿黑盒软件、不生成割裂的外部做题网页，全程在原生对话流中通过**「苏格拉底语音一问一答 × 全程内嵌视觉示意 × 代码审查级（CR）查漏补缺 $\rightarrow$ 集中多道真题脑暴实战 $\rightarrow$ 评测复盘与回炉闭环」**，驱动「孩子动态存档 + 双层 `S/A` 级真题金库」。

## 核心设计哲学

1. **对话即课堂，视觉即黑板**：全程适配小朋友麦克风语音口述，凡能启发理解之处默认在对话流内嵌清晰直观示意图（参考 Codex `Visualize`），零外部网页跳转。
2. **代码审查级（CR）认知清零**：像审代码一样严查口述推导链，将思维卡点分级为 `P0`（算理断层）、`P1`（逆向与边界崩塌）、`P2`（无序硬算习惯债），打穿「基础 $\rightarrow$ 提升 $\rightarrow$ 举一反三」达到 $\ge 90\%$ 熟练度才开闸放真题。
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
2. **苏格拉底视觉启发与 CR 清零** $\rightarrow$ [`teach-math`](./skills/coaching/teach-math/SKILL.md) 或 [`/grill-with-profile`](./skills/diagnostic/grill-with-profile/SKILL.md)（语音问答 + 全程内嵌视觉图，清零 `P0/P1/P2`，打穿基础/提升/举一反三至 $\ge 90\%$ 熟练度）。
3. **集中多题真题脑暴闯关** $\rightarrow$ [`mock-exam`](./skills/coaching/mock-exam/SKILL.md) / [`daily-checkin`](./skills/coaching/daily-checkin/SKILL.md)（在对话流一次性下发多道真题，零提示独立完卷）。
4. **量化评测、错题集沉淀与回炉裁决** $\rightarrow$ [`review-work`](./skills/coaching/review-work/SKILL.md)（批改打分、四维归因入错题集；未达标退回第 2 步 Loop 重修并用 B 组新真题复测，达标则落档结案）。

---

## 技能总览 (Skills Catalog)

### 1. 题库与课外沉淀桶 (`skills/vault/`)

#### Model-invoked
- [`ingest-paper`](./skills/vault/ingest-paper/SKILL.md)：前后台解耦录入 `S/A` 级竞赛真卷（支持照片、PDF、Word 文档、网址与文本）：前台秒级判断归属、技能点与意图首推，后台异步速裁/洗图、双盲验算与双层入库。（[文档](./docs/vault/ingest-paper.md)）
- [`log-class`](./skills/vault/log-class/SKILL.md)：前后台解耦录入课外奥数培训课或今日培训题：前台秒判专题与 `skill_id` 并首推巩固学习，后台异步查重分流、程序/双盲验算与写档。（[文档](./docs/vault/log-class.md)）

### 2. 苏格拉底伴学与真题实战桶 (`skills/coaching/`)

#### Model-invoked
- [`ask-coach`](./skills/coaching/ask-coach/SKILL.md)：主动式数学总控教练。禁用冗余二次弹窗，读档后直接以极简 `1 / 2 / 3` 纯文本抛出入口，按录题材料秒判「真题首推刷题 vs 同类题首推巩固」，并与技能树联动统筹推进。（[文档](./docs/coaching/ask-coach.md)）
- [`teach-math`](./skills/coaching/teach-math/SKILL.md)：按技能树量化推荐 Top 3 并先判「初学 vs 复习强化」，走苏格拉底语音问答 × 全程内嵌视觉示意 × `P0/P1/P2` 清零，达 $\ge 90\%$ 主动推进多题真题实战，量化更新技能树与回炉闭环。（[文档](./docs/coaching/teach-math.md)）
- [`daily-checkin`](./skills/coaching/daily-checkin/SKILL.md)：基于技能树段位、记忆账本与全量已做去重池，在对话流一次性下发 5 道 75%～85% 心流区异卷真题进行 15 分钟脑暴打卡（跨日独立做对解锁精通）。（[文档](./docs/coaching/daily-checkin.md)）
- [`mock-exam`](./skills/coaching/mock-exam/SKILL.md)：在对话流一次性下发专项梯度真题组（支持去重与 A/B 组池切换）、分层拆卷或历年整卷进行闭卷实战。（[文档](./docs/coaching/mock-exam.md)）
- [`review-work`](./skills/coaching/review-work/SKILL.md)：支持话筒口述思路或照片批改，执行四维错因复盘、整理双层错题集、量化更新 `profile/skill-tree-status.md` 并裁决 $\ge 90\%$ 通关或回炉重修。（[文档](./docs/coaching/review-work.md)）
- [`craft-problems`](./skills/coaching/craft-problems/SKILL.md)：规则驱动的精准数学巧题创作与变式技能（不写死固定出题器，随 LLM 升级变强），覆盖离散唯一解分层校验与 2D/3D 空间几何同源 `.svg` 渲染 + 独立双盲验题。（[文档](./docs/coaching/craft-problems.md)）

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
- [`handoff`](./skills/workflow/handoff/SKILL.md)：全自动无感进度书签，半途暂停或长会话跨阶段时自动写入 `profile/session-handoff.md`，下次新开窗口自动续接。（[文档](./docs/workflow/handoff.md)）

---

## 工作区目录布局 (Workspace Layout)

```text
.
├── AGENTS.md / CLAUDE.md       # 仓库维护契约与 Agent 引导规则
├── GLOSSARY.md                 # 全局统一领域术语词典
├── MISSION.md                  # 孩子伴学北极星目标
├── skills/                     # 模块化技能源码（vault / coaching / diagnostic / workflow / in-progress）
├── docs/                       # 与 skills/ 1:1 镜像的人类可读技能文档
├── scripts/                    # 技能软链安装、列表与金库门禁校验脚本
├── reference/                  # 跨技能共享基准（西湖区课标 + 八大领域标尺 + 竞赛原子技能树）
├── profile/                    # 孩子动态存档（画像、技能树进度账本、培训周记、日常日志、双层错题集、learning-records）
├── papers/                     # 第一层真题金库：历年 S/A 级真试卷整卷归档
├── questions/                  # 第二层真题金库：八大领域单题真题卡与 INDEX.jsonl
├── textbooks/                  # 校内与竞赛教材索引库
└── inbox/                      # 待录入官方试卷 PDF / 照片收件箱
```

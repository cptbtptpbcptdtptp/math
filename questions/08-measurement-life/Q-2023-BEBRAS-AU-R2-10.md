---
question_id: Q-2023-BEBRAS-AU-R2-10
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 10
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Robot Beaver(Hard)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Robot Beaver
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 状态机搬运指令序列排错调试
knowledge_points: [追踪位置过桥约束与手持状态(空手/拿木头), 通过定位首个报错指令排除错误程序]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 高
cognitive_traps: [漏看两个搬运任务必须从 1 号堆和 2 号堆各搬 1 根（误选两次都去 T1 的 A）, 看漏选项 B 中把 G(抓) 写成了 D(放)]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2023-BEBRAS-AU-R2-10.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 程序调试, 状态机模拟]
---

## 题干
河狸鲍勃造了一台机器河狸**罗博**帮他建大坝。罗博起点在河的右岸，它**过河只能走 3 号桥**，而且**每次最多只能搬 1 根木头**。

罗博听得懂下面 3 种指令：
- `Tx`：走到 `x` 号地点（`x` 可以是 `1`、`2`、`3`、`4`）；
- `G`：抓起 1 根木头（Grab）；
- `D`：放下手里的木头（Drop）。

例如，指令 `T3 T1 G T3 D` 表示：走过 3 号桥，到 1 号堆抓起木头，再回到 3 号桥把木头放下。

现在鲍勃想让罗博从 **1 号木料堆**和 **2 号木料堆** **各搬 1 根木头**，并把这两根木头都放到 **4 号大坝**里。请问哪一条程序是**正确**的？

（英文原题：*Robot Beaver — Robo can only cross via bridge 3 and carry one log at a time. Commands: Tx, G (grab), D (drop). Which program takes one log from location 1 and one log from location 2 and places both at dam 4?*）

![机器河狸罗博过桥搬木头建大坝图](./assets/Q-2023-BEBRAS-AU-R2-10.svg)

- (A) `T3 T1 G T3 T4 D T3 T1 G T3 T4 D`
- (B) `T3 T1 G T3 T4 D T3 T2 D T3 T4 D`
- (C) `T3 T2 G T3 T4 D T3 T1 G T3 T4 D`
- (D) `T3 T1 G T3 D T3 T2 G T3 D T4 T3`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（`T3 T2 G T3 T4 D T3 T1 G T3 T4 D`）
- **严谨验算**：把每条 12 步程序拆成「第一趟搬运 + 第二趟搬运」逐段调试（Debug）：
  - **`(A)`** `T3 T1 G T3 T4 D` | `T3 T1 G T3 T4 D`：两趟全去了 `T1`（1 号堆），**一次都没去过 2 号堆 (`T2`)** ✗；
  - **`(B)`** `T3 T1 G T3 T4 D` | `T3 T2 D T3 T4 D`：第二趟走到 2 号堆后写成了 **`D`（放下）** 而不是 `G`（抓起），空手没法放下木头 ✗；
  - **`(C)`** `T3 T2 G T3 T4 D` | `T3 T1 G T3 T4 D`：
    - 第一趟：过桥 `T3` → 去 2 号堆 `T2` → 抓木头 `G` → 过桥 `T3` → 去大坝 `T4` → 放下 `D` ✓；
    - 第二趟：过桥 `T3` → 去 1 号堆 `T1` → 抓木头 `G` → 过桥 `T3` → 去大坝 `T4` → 放下 `D` ✓；
    - 1 号堆和 2 号堆各搬 1 根并全部送到 4 号大坝（先后顺序不限），完全正确！
  - **`(D)`** `T3 T1 G T3 D` | `T3 T2 G T3 D T4 T3`：把两根木头全都直接丢在了 **3 号桥 (`T3 D`)** 上，没有送到 4 号大坝 ✗。
  - 唯一正确程序为 `(C)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Hard, *Robot Beaver*, Montenegro)：`T3 T2 G T3 T4 D T3 T1 G T3 T4 D` is the only bug-free program.

## CPA 三阶启发锦囊
1. **锦囊 1（把长程序一刀切两半）**：要搬 2 根木头，每趟都需要「过桥 → 去木堆抓(`G`) → 过桥 → 去 4 号坝放(`D`)」，正好 6 条指令为一趟！
2. **锦囊 2（当程序员找 Bug！）**：盯住 3 个关键检查点：① 必须既有 `T1` 又有 `T2`；② 到木堆后必须是 `G`（抓）；③ 每次 `D`（放）前面必须是 `T4`！
3. **锦囊 3（秒杀排除）**：`(A)` 缺 `T2`；`(B)` 在 `T2` 后面错写成 `D`；`(D)` 在 `T3` 后面就 `D` 了把木头丢在桥上！只剩 `(C)` 先搬 2 号再搬 1 号，完美无 Bug！

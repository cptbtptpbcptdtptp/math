---
question_id: Q-2022-BEBRAS-AU-R2-07
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 7
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Birds Song
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Birds Song
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 三规则字符串模式匹配与分类筛选(小鸟报天气)
knowledge_points: [逐条检验全集出现、恰好次数与相邻重复三个模式条件, 利用逐条淘汰法快速锁定唯一合法序列]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1010
reading_load: 低
cognitive_traps: [把‘恰好叫1声’误看成‘至少叫1声’而误选(D), 忽略‘连续至少2声’只看S总共叫了2次而误选(A)]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 模式识别, 多条件筛选]
---

## 题干
山洞里住着一只小熊，每天早上它都会听树上三只小鸟——**奥利（记作 `O`）**、**桑迪（记作 `S`）**和**菲利克斯（记作 `F`）**的叫声来预测天气。

只有当叫声顺序**同时满足下面 3 条规则**时，小熊才相信今天是好天气并走出山洞：
1. 三只小鸟（`O`、`S`、`F`）**每一只都至少叫了 1 声**；
2. 奥利（`O`）**恰好只叫了 1 声**；
3. 桑迪（`S`）**至少连续叫了 2 声**（也就是序列里出现挨在一起的 `S-S`）。

请问听到下面哪一串鸟叫声时，小熊会走出山洞？

（英文原题：*Conditions for good weather: 1. All three birds sing at least one sound. 2. Ollie (O) sings exactly one sound. 3. Sandy (S) sings at least two sounds in a row. Which sequence of bird sounds will make the bear come out of the cave?*）

- (A) `S-F-O-F-F-S-F`
- (B) `S-S-S-O-S-S-S`
- (C) `F-S-O-S-S-F-F`
- (D) `S-F-O-S-S-O-F`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（`F-S-O-S-S-F-F`）
- **严谨验算**：对照 3 条规则逐项核查：
  - `(A)` `S-F-O-F-F-S-F`：三鸟都有 ✓，`O` 有 1 次 ✓，但两个 `S` 隔开了、**没有连续的 `S-S`** ✗；
  - `(B)` `S-S-S-O-S-S-S`：**完全没有 `F`** ✗；
  - `(C)` `F-S-O-S-S-F-F`：`F, S, O` 三鸟都有 ✓，`O` 恰好 1 次 ✓，中间有连续的 `S-S` ✓ $\Rightarrow$ **全部满足！**
  - `(D)` `S-F-O-S-S-O-F`：**`O` 叫了 2 次**（违反“恰好 1 声”）✗。
  经 Python 独立校验，唯一合法序列为 **`(C)`**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Medium, *Birds Song*, Pakistan): Answer = F-S-O-S-S-F-F.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：把 3 条规则翻译成三个超短口诀：**① F/O/S 全都有**、**② 只有 1 个 O**、**③ 必须有挨着的 S-S**！
2. **锦囊 2（画图追踪）**：一条一条去查 4 个选项：谁少了 `F`？(B) 出局！谁有两个 `O`？(D) 出局！
3. **锦囊 3（收口检验）**：只剩 (A) 和 (C)，瞪大眼睛找哪一串里面有肩并肩挨在一起的 **`S-S`**！

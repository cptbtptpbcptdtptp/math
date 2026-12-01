---
question_id: Q-2023-BEBRAS-AU-R2-09
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 9
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Password(Hard)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Password
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 四类字符合规过滤与长度极值比较
knowledge_points: [区分大写字母、小写字母、数字与标点符号四类字符, 先筛合规项再按长度求最强极值]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1120
reading_load: 高
cognitive_traps: ["只数长度最长的 14 位误选缺少小写字母的 (A)", "没认出逗号 `,` 也属于符号而错排除 (B)"]
has_figure: false
figure_paths: []
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 密码规则, 条件筛选与极值]
---

## 题干
玛吉的学校制定了下面两条**密码规则**：
1. 一个**合格密码**必须同时包含：至少 1 个**小写字母**（如 `a, b`）、至少 1 个**大写字母**（如 `A, B`）、至少 1 个**符号**（如 `,` `!` `_`）和至少 1 个**数字**（如 `0`–`9`）；
2. 在两个合格密码之间，**字符总长度更长**的那一个更安全（更强）。

玛吉想出下面 4 个候选密码，请问哪一个是符合学校规则且**最强**的合格密码？

（英文原题：*Password — A valid password must have at least one lowercase letter, one uppercase letter, one symbol, and one digit; longer valid passwords are stronger. Which of the four is the strongest valid password?*）

- (A) `!TAVOUTT2020!!`
- (B) `Th1nk,Thin9s2`
- (C) `thinkabout20!`
- (D) `2020TaT!`

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（`Th1nk,Thin9s2`）
- **严谨验算**：对 4 个候选密码逐一执行“四项安检 + 长度计数”：
  - `(A)` `!TAVOUTT2020!!`（长 14）：大写 ✓、数字 ✓、符号 `!` ✓、**小写 ✗** $\Rightarrow$ 不合格，淘汰！
  - `(B)` `Th1nk,Thin9s2`（长 **13**）：大写 `T` ✓、小写 `h,n,k,i,s` ✓、数字 `1,9,2` ✓、符号 `,` ✓ $\Rightarrow$ **合格（长度 13）**！
  - `(C)` `thinkabout20!`（长 13）：小写 ✓、数字 ✓、符号 `!` ✓、**大写 ✗** $\Rightarrow$ 不合格，淘汰！
  - `(D)` `2020TaT!`（长 **8**）：大写 `T` ✓、小写 `a` ✓、数字 `2,0` ✓、符号 `!` ✓ $\Rightarrow$ 合格（长度 8）。
  - 比较两个合格密码 `(B)` 与 `(D)`：长度 $13 > 8$，故最强合格密码为 `(B)` `Th1nk,Thin9s2`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Hard, *Password*, Iceland)：`Th1nk,Thin9s2` 是同时包含大写、小写、数字和符号的最长合格密码。

## CPA 三阶启发锦囊
1. **锦囊 1（先查“合格”，再比“长短”）**：千万别一看 `(A)` 最长就直接选它！先把 4 项要求列成清单：小写、大写、数字、符号，少一样就直接出局！
2. **锦囊 2（快速揪出两个不合格项）**：看看 `(A)` 里有没有小写字母？看看 `(C)` 里有没有大写字母？两个全是大写或全是小写的马上淘汰！
3. **锦囊 3（比对两位幸存者）**：`(B)` 里中间的逗号 `,` 就是符号，而且有大写 `T`、小写 `h`、数字 `1,9,2`，它和 `(D)` 都合格——数一数谁的字符总数更长？

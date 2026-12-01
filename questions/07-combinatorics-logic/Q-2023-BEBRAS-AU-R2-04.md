---
question_id: Q-2023-BEBRAS-AU-R2-04
paper_id: PAPER-2023-BEBRAS-AU-R2-MP
question_no: 4
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Golden Ticket(Medium)
source_label: 2023澳大利亚Bebras(R2)·Year 3-4·Golden Ticket
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 五位二进制点圈编码查表解码(博多码)
knowledge_points: [按前缀两位分组快速查表, 精确核对点号与圆圈的位置顺序]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1040
reading_load: 中
cognitive_traps: [把左二位的 `o.` 和 `.o` 看反, 把右三位的 `..o` 和 `.o.` 看错行]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R2-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R2, 二进制编码, 查表解码]
---

## 题干
犰狳玛丽亚和好朋友水豚胡安拿到了一张可以换 4 根玉米的**金色兑换券**，券上印着 4 组由小圆点 `.` 和圆圈 `o` 组成的密码：
**`oo ..o` `o. ..o` `o. o.o` `.o ooo`**

请对照售货机上的**解码表**，破译出他们应该输入的 **4 个大写字母**是什么？

（英文原题：*Golden Ticket — Using the Baudot code table on the vending machine, decode the four symbols `oo ..o`, `o. ..o`, `o. o.o`, `.o ooo` on the golden ticket.*）

![金色玉米券密码与售货机解码表](./assets/Q-2023-BEBRAS-AU-R2-04.svg)

- (A) RSTD
- (B) RSVD
- (C) QSTD
- (D) RSFD

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（`RSTD`）
- **严谨验算**：每组编码分为“前 2 位 + 后 3 位”（历史上著名的 5 位二进制电报码——博多码 Baudot Code），利用解码表按前 2 位分区精准查找：
  1. `oo ..o`：在 `oo` 区找到 `oo ..o` $\rightarrow$ **`R`**；
  2. `o. ..o`：在 `o.` 区找到 `o. ..o` $\rightarrow$ **`S`**；
  3. `o. o.o`：在 `o.` 区找到 `o. o.o` $\rightarrow$ **`T`**；
  4. `.o ooo`：在 `.o` 区找到 `.o ooo` $\rightarrow$ **`D`**。
  - 依次拼起来就是 **`RSTD`**，选 `(A)`。
- **官方解析留档**：AMT 2023 Round 2 (Years 3+4 Medium, *Golden Ticket*, Argentina)：The code corresponds to letters `R S T D`.

## CPA 三阶启发锦囊
1. **锦囊 1（学会“先看前两位”分块查表）**：解码表不是乱排的！开头是 `..`、` .o`、`oo`、`o.` 的字母都各自聚在一起，先按前 2 位缩小范围！
2. **锦囊 2（逐个破译前两个）**：第 1 组 `oo ..o`（两圈+两点一圈）查 `oo` 区得 `R`；第 2 组 `o. ..o`（一圈一点+两点一圈）查 `o.` 区得 `S`！
3. **锦囊 3（细查后两个防眼花）**：第 3 组 `o. o.o`（注意中间有个点，不是三个圈 `ooo`！）查得 `T`；第 4 组 `.o ooo` 查得 `D`，连起来是 `RSTD`！

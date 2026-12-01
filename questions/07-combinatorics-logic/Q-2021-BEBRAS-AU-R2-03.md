---
question_id: Q-2021-BEBRAS-AU-R2-03
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 3
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Crypto Keys
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Crypto Keys
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 成对互换对合密码逐位解码(密码键盘)
knowledge_points: [理解双向箭头对称替换规则(加密与解密相同), 逐字母查表译码并校验完整单词]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 950
reading_load: 低
cognitive_traps: [在密集的斜向双箭头中把相邻键看错（如把 F 的搭档 R 看成 E 或 T）, 只解了第1个字母 M 就乱猜，没有继续解码前3位唯一锁定]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 替换密码, 符号译码]
---

## 题干
扬有一把专门写秘密信息的特殊键盘：每当按下一个字母键，屏幕上就会显示出**橙色双箭头另一端**对应的那个字母。

例如：按下 `S`，屏幕上会显示 `E`；反过来按下 `E`，屏幕上就会显示 `S`。

现在扬的屏幕上显示了一串密文：**`NIFMOMB`**。请问扬原来想输入的英文单词是哪一个？

（英文原题：*When a key is pressed, a different letter is displayed on the screen, according to the keyboard map. Jan's screen displays 'NIFMOMB'. What is the original message written by Jan?*）

![带有13对橙色双箭头的密码键盘图](./assets/Q-2021-BEBRAS-AU-R2-03.svg)

- (A) MOLDING
- (B) MERMAID
- (C) MORNING
- (D) MICROBE

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（MORNING）
- **严谨验算**：因为每对字母由双向箭头两两互换，所以从屏幕密文反推原始按键，只需把密文中的每个字母沿着橙色箭头换到它的搭档字母即可：
- `N` $\leftrightarrow$ **`M`**
- `I` $\leftrightarrow$ **`O`**
- `F` $\leftrightarrow$ **`R`**
- `M` $\leftrightarrow$ **`N`**
- `O` $\leftrightarrow$ **`I`**
- `M` $\leftrightarrow$ **`N`**
- `B` $\leftrightarrow$ **`G`**

连起来恰好是 **`MORNING`**，对应选项 **`(C)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Crypto Keys, Canada): Answer = C (MORNING).

## CPA 三阶启发锦囊
1. **锦囊 1（认准双向配对）**：橙色双箭头表示两个键手拉手互换！想把密文变回原词，只需顺着每个字母身上的橙色箭头找到它的好朋友。
2. **锦囊 2（逐字破译前三位）**：`N` 的好朋友是 `M`，`I` 的好朋友是 `O`，`F` 的好朋友是 `R`——前三个字母已经是 `M-O-R` 啦！
3. **锦囊 3（完整复核）**：继续查后面四位 `M→N, O→I, M→N, B→G`，正好拼出 `MORNING`，稳稳选 `(C)`！

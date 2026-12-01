---
question_id: Q-2021-BEBRAS-AU-R1-05
paper_id: PAPER-2021-BEBRAS-AU-R1-MP
question_no: 5
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Polly's Pets
source_label: 2021澳大利亚Bebras·R1低段(Y3-4)·Polly's Pets
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 德摩根律且与或否定推理(波莉的宠物)
knowledge_points: [理解“A而且B”不成立等价于“至少有一个不成立”, 辨析包容性“或者”与排他性“要么……要么……”]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1260
reading_load: 中
cognitive_traps: [误以为“A且B不对”就一定推出“A不对且B也不对”(误选A), 混淆“至少一个不是”(或)与“恰好一个不是”(要么…要么…，误选B)]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R1-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R1, 逻辑命题, 德摩根律]
---

## 题干
凯文问波莉：“**果冻是猫，而且泡芙是狗，对吗？**”

波莉回答说：“**不对，那不是真的。**”

根据波莉的回答，下面哪一句话**一定是对的**？

（英文原题：*Kevin asks the following question to Polly, 'Gummy is a cat and Puffy is a dog, right?' Polly responds, 'No, that's not true.' Which of the following statements is true?*）

![凯文与波莉关于宠物的逻辑对话](./assets/Q-2021-BEBRAS-AU-R1-05.svg)

- (A) 果冻不是猫，**而且**泡芙不是狗。
- (B) **要么**果冻不是猫，**要么**泡芙不是狗（两者只占其一，不能同时都不是）。
- (C) 果冻不是猫，**或者**泡芙不是狗（至少有一句是真的）。
- (D) 果冻不是猫，**但是**泡芙是狗。
- (E) 果冻是猫，**但是**泡芙不是狗。
- (F) 关于果冻和泡芙，我们什么结论也得不出来。

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（果冻不是猫，或者泡芙不是狗）
- **严谨验算**：用真值枚举检查所有可能情况：记命题 $P=$“果冻是猫”，$Q=$“泡芙是狗”。
波莉说“$P$ 而且 $Q$”是假的，排除了 $(P=\text{真}, Q=\text{真})$ 这一种情况，剩下 **3 种**都可能真实存在：
1. 情况①：果冻是猫、泡芙**不是**狗（如两只都是猫）；
2. 情况②：果冻**不是**猫、泡芙是狗（如两只都是狗）；
3. 情况③：果冻**不是**猫、泡芙**也不是**狗（如一只狗一只猫，或两只都是兔子）。

逐项检验哪句话在**全部 3 种情况**下都必然为真：
- `(A)` 要求两句都假，但在情况①和②下不成立 $\Rightarrow$ 错；
- `(B)` 要求“恰好一句不对”，但在情况③（两句都不对）下不成立 $\Rightarrow$ 错；
- `(C)` 表示“至少有一句不对”（逻辑包容性“或”，即德摩根律 $\neg(P\land Q) \equiv (\neg P)\lor(\neg Q)$），在情况①、②、③中**全部成立** $\Rightarrow$ **唯一一定正确**！
- `(D)` 在情况①、③下不成立；`(E)` 在情况②、③下不成立；`(F)` 因为 `(C)` 一定成立，所以 `(F)` 错。

故标准答案为 **`(C)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R1 Middle Primary (Polly's Pets, Hungary): Answer = C ('Gummy is not a cat, or Puffy is not a dog.'). De Morgan's Law.

## CPA 三阶启发锦囊
1. **锦囊 1（举反例试探）**：波莉只说“果冻是猫**而且**泡芙是狗”不对——那有没有可能两只其实**都是猫**？或者两只**都是狗**？或者**果冻是狗、泡芙是猫**？
2. **锦囊 2（三情况验身）**：把这 3 种可能记在小本子上，拿每个选项去套：只要有哪怕 1 种情况让这句话说谎，那个选项就不能选“一定是对的”！
3. **锦囊 3（锁定规律）**：3 种情况共同的特点就是“**至少猜错了一只**”，也就是“果冻不是猫，或者泡芙不是狗”，选 `(C)`！

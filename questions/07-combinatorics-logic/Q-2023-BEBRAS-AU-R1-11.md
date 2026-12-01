---
question_id: Q-2023-BEBRAS-AU-R1-11
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 11
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Burger recipe(Hard)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Burger recipe
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多约束条件逐条核验(约束满足检查)
knowledge_points: [区分“紧挨着在上面”与“在下方”两类位置约束, 用排除法逐条筛掉违规方案]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1160
reading_load: 中
cognitive_traps: [把“紧挨在肉饼正上方”误认为只要在肉饼上面就行, 忘了检查顶层面包和底层面包两边都不能碰洋葱]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 约束检查, 排除法]
---

## 题干
小美正在按下面 **3 条严格配方规则**制作汉堡（最顶上和最底下都是面包）：
1. **番茄酱**必须**紧挨着**放在**肉饼**的正上方；
2. **肉饼和芝士**都必须在**酸黄瓜、生菜、洋葱**的下面；
3. **洋葱**不能接触到顶层面包，也不能接触到底层面包。

看图中的食材图例和 4 个候选汉堡，请问哪一个汉堡**完全符合**所有规则？

（英文原题：*Burger recipe — Rules: 1. Sauce right above meat. 2. Meat and cheese below pickles, lettuce and onions. 3. Onions not in contact with buns. Which burger is correctly made?*）

![汉堡食材图例与四个候选汉堡图](./assets/Q-2023-BEBRAS-AU-R1-11.svg)

- (A) 汉堡 A
- (B) 汉堡 B
- (C) 汉堡 C
- (D) 汉堡 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`
- **严谨验算**：从下往上逐层检验 4 个汉堡是否满足规则 1、2、3：
  - **汉堡 A**（底面包、肉饼、番茄酱、芝士、生菜、酸黄瓜、洋葱、顶面包）：洋葱紧贴顶层面包，**违反规则 3** ✗；
  - **汉堡 B**（底面包、生菜、肉饼、番茄酱、芝士、洋葱、酸黄瓜、顶面包）：生菜放在了肉饼和芝士的下面，**违反规则 2** ✗；
  - **汉堡 C**（底面包、肉饼、芝士、番茄酱、洋葱、酸黄瓜、生菜、顶面包）：芝士夹在肉饼和番茄酱中间，番茄酱没有紧挨肉饼正上方，**违反规则 1** ✗；
  - **汉堡 D**（底面包、肉饼、番茄酱、芝士、生菜、洋葱、酸黄瓜、顶面包）：
    - 规则 1：肉饼正上方紧挨着番茄酱 ✓；
    - 规则 2：肉饼和芝士都在生菜、洋葱、酸黄瓜下面 ✓；
    - 规则 3：洋葱夹在生菜和酸黄瓜中间，完全不碰顶/底面包 ✓。
  - 唯一全部合规的是 `(D)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Hard, *Burger recipe*, South Korea)：正确汉堡从下到上为底面包-肉饼-番茄酱-芝士-生菜-洋葱-酸黄瓜-顶面包。（注：AMT PDF 题面插图误将 A 图重复贴至第 4 位，本卡严格依据该 PDF 第 21 页官方 Answer 正确配图及韩国原题完整还原。）

## CPA 三阶启发锦囊
1. **锦囊 1（抓最容易查的规则 3）**：先找紫色的**洋葱圈**！规则 3 说洋葱不能碰面包，看看哪个汉堡的洋葱紧贴着顶上的面包？先把它划掉！
2. **锦囊 2（查规则 1：肉饼+番茄酱连体）**：红波浪（番茄酱）必须紧贴在棕色肉饼正上方，中间不能夹芝士！看看哪个汉堡被芝士插队了？
3. **锦囊 3（查规则 2：肉和芝士在下半区）**：剩下的两个汉堡里，谁把绿色生菜垫到了最下面（在肉饼下面）？排除掉它，唯一幸存的就是答案！

---
question_id: Q-2024-BEBRAS-AU-R2-02
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 2
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Coded Ages
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Coded Ages
domain: 05-number-theory
skill_id: G1-05-02
archetype: 二进制权值卡片数的分拆编码(彩色卡片报年龄)
knowledge_points: [将目标数唯一分拆为1/2/4/8之和, 颜色与数值一一对应解码]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 970
reading_load: 低
cognitive_traps: [把粉色(2)和黄色(1)记混，误把红+粉(8+2=10)当成9]
has_figure: true
figure_paths: [questions/05-number-theory/assets/Q-2024-BEBRAS-AU-R2-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 数的分拆, 二进制启蒙]
---

## 题干
佐伊教史蒂文用 4 张不同颜色的数字卡片来表示自己的年龄：红色代表 `8`，蓝色代表 `4`，粉色代表 `2`，黄色代表 `1`。

- 佐伊今年 **6 岁**，她亮出「蓝色 + 粉色」两张卡（$4 + 2 = 6$）；
- 史蒂文今年 **7 岁**，他亮出「蓝色 + 粉色 + 黄色」三张卡（$4 + 2 + 1 = 7$）。

姐姐卡莉今年 **9 岁**，请问她应该亮出哪一组颜色的卡片？

（英文原题：*Zoe is 6, so she uses blue+pink (4+2=6). Steven is 7, so he uses blue+pink+yellow (4+2+1=7). Big sister Kali is 9. What cards will she use?*）

![彩色卡片年龄编码](./assets/Q-2024-BEBRAS-AU-R2-02.svg)

- (A) 红 + 粉   (B) 红 + 黄   (C) 红 + 粉 + 黄   (D) 红 + 蓝 + 黄

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（红 + 黄，$8 + 1 = 9$）
- **严谨验算**：把 4 个选项的颜色分别翻译回数字相加：
  - (A) 红 + 粉 $= 8 + 2 = 10$；
  - **(B) 红 + 黄 $= 8 + 1 = 9$** $\rightarrow$ 正好是 9 岁！
  - (C) 红 + 粉 + 黄 $= 8 + 2 + 1 = 11$；
  - (D) 红 + 蓝 + 黄 $= 8 + 4 + 1 = 13$。
  也可以直接把 $9$ 从最大卡片拆起：$9 = 8 + 1$，对应红色和黄色，选 **`(B)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-IE-05 Coded Ages): Answer = B (Red 8 + Yellow 1 = 9).

## CPA 三阶启发锦囊
1. **锦囊 1（从最大的数凑）**：想凑出 `9`，看看 `8、4、2、1` 四张卡里哪张最大又不超 `9`？当然是红色 `8`！
2. **锦囊 2（算算还差几）**：拿了红色 `8`，离 `9` 还差 `9 - 8 = 1`，正好再配一张代表 `1` 的黄色卡片！
3. **锦囊 3（核对选项）**：“红色 + 黄色”正好对应选项 (B)！

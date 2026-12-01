---
question_id: Q-2021-BEBRAS-AU-R2-08
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 8
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Picking Mushrooms
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Picking Mushrooms
domain: 01-calculation-algebra
skill_id: G1-01-01
archetype: 多特征加权求和与阈值分类判定(采摘稀有蘑菇)
knowledge_points: [识别物体的多重组合特征分别查分, 连加求总分并与阈值4比较分类]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 990
reading_load: 低
cognitive_traps: [漏掉同时具有两种特征的蘑菇的其中一项得分（如漏算②号菌盖边缘的尖角或④号菌柄的多层皱褶）, 把3分误当成稀有蘑菇，没看清阈值是‘4分及以上’]
has_figure: true
figure_paths: [questions/01-calculation-algebra/assets/Q-2021-BEBRAS-AU-R2-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 加权计分, 分类阈值]
---

## 题干
小海狸苏米去森林里为蘑菇博物馆采集**稀有蘑菇**。每朵蘑菇按它的外观特征累计加分：
- **多层皱褶菌柄**：$+1$ 分；
- **尖角菌盖**：$+2$ 分；
- **白点菌盖**：$+3$ 分；
- **白条纹菌盖**：$+5$ 分。

总分 **0～3 分**是普通蘑菇，总分 **4 分及以上**才是**稀有蘑菇**。请问苏米应该采摘图中的**哪几朵**蘑菇？（请写出所有稀有蘑菇的编号）

（英文原题：*Mushroom total score is 0–3 points = common, 4 points or more = rare. Which rare mushrooms should Somi pick?*）

![蘑菇稀有度评分规则表与森林里的5朵编号蘑菇](./assets/Q-2021-BEBRAS-AU-R2-08.svg)


<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`②、③、④号蘑菇`
- **严谨验算**：逐朵识别 5 朵蘑菇的全部特征并计算总分：
- **① 号蘑菇**（棕色）：多层皱褶菌柄（1 分）+ 尖角菌盖（2 分）= **$3$ 分** $\rightarrow$ 普通（不采）；
- **② 号蘑菇**（蓝绿）：尖角菌盖（2 分）+ 白点菌盖（3 分）= **$5$ 分** $\ge 4$ $\rightarrow$ **稀有（采！）**；
- **③ 号蘑菇**（红色）：白条纹菌盖（5 分）= **$5$ 分** $\ge 4$ $\rightarrow$ **稀有（采！）**；
- **④ 号蘑菇**（紫色）：多层皱褶菌柄（1 分）+ 白点菌盖（3 分）= **$4$ 分** $\ge 4$ $\rightarrow$ **稀有（采！）**；
- **⑤ 号蘑菇**（橘黄）：白点菌盖（3 分）= **$3$ 分** $\rightarrow$ 普通（不采）。

因此苏米应该采摘 **`②、③、④号蘑菇`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Picking Mushrooms, South Korea): Answer = mushrooms #2 (5 pts), #3 (5 pts), #4 (4 pts).

## CPA 三阶启发锦囊
1. **锦囊 1（防漏看双特征）**：一朵蘑菇可能**同时拥有两种特征**！看每朵蘑菇时，先看下面**菌柄**有没有多层波浪皱褶，再看上面**菌盖**有没有尖角、白点或白条纹。
2. **锦囊 2（逐朵算总分）**：①号 `1+2=3` 分，②号 `2+3=5` 分，③号 `5` 分，④号 `1+3=4` 分，⑤号 `3` 分。
3. **锦囊 3（过线打勾）**：只要达到 **4 分或更高**就达标，②号（5分）、③号（5分）、④号（4分）刚好过线！

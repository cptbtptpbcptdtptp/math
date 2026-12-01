---
question_id: Q-2020-BEBRAS-AU-R2-05
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 5
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Stamps
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Stamps
domain: 03-geometry-spatial
skill_id: G1-03-01
archetype: 图形重叠覆盖最少盖章次数(木头印章)
knowledge_points: [方格尺寸对应与图形分解, 利用重叠边减少盖章次数的最值思维]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 中
cognitive_traps: [受限于不能重叠的思维定式，把图案 ③ 拆成 1 个大框 + 3 条线段（盖 4 次）或 6 条长短线]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-BEBRAS-AU-R2-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 图形重叠, 最值构造]
---

## 题干
海狸保罗有 4 枚印章（方格纸每小格边长为 `5 cm`）：
- **印章 A**：`10cm × 10cm` 大方框（$2\times 2$ 格）；
- **印章 B**：`5cm × 5cm` 小方框（$1\times 1$ 格）；
- **印章 C**：`10cm` 长直线（2 格）；
- **印章 D**：`5cm` 短直线（1 格）。

他已经盖出了两个示例图案（允许印章线条**重复叠加**，但不能画出图案以外的多余线条）：
- 图案 ①：用印章 B 盖 4 次，总共盖了 **4 次**；
- 图案 ②：用印章 B 盖 1 次 + 印章 D 盖 2 次，总共盖了 **3 次**。

现在保罗想盖出**图案 ③**（高 3 格、宽 2 格，中间有两条横线、没有竖线）。请问**最少**只需要盖**几次**印章？

（英文原题：*What is the smallest number that the Stamp Total can be to make pattern 3?*）

![4枚木头印章与3个目标图案](./assets/Q-2020-BEBRAS-AU-R2-05.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`2`（最少盖 2 次：把印章 A 上下错开 1 格盖 2 次）
- **严谨验算**：观察图案 ③ 的网格结构：宽 2 格（10 cm）、高 3 格（15 cm），包含第 0、1、2、3 条水平边和左右两条高 3 格的竖边，且内部**没有**中间竖线。
  - **能否 1 次盖成？** 4 枚印章中最大的是 $2\times 2$ 的印章 A，无法一次盖出 3 格高，故至少需要 2 次；
  - **2 次巧盖法**：巧妙利用**线条可以重叠**！
    1. 第 1 次用**印章 A**（$2\times 2$ 大方框）盖在图案 ③ 的**上半部分**（盖住第 1–2 层，画出第 0、2 条横线和上半竖边）；
    2. 第 2 次再用**印章 A**往下移 1 格盖在**下半部分**（盖住第 2–3 层，画出第 1、3 条横线和下半竖边，中间两段竖边刚好重合！）。
  经 Python 穷举所有合法印章组合，唯一最少次数为 **`2` 次**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Medium (Stamps, Switzerland): 2 (overlap Stamp A twice, shifted vertically by 1 grid unit).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：先量一量图案 ③ 的长宽：宽是 **2 格（10 cm）**，高是 **3 格（15 cm）**，而且中间没有竖线，是不是很像印章 A（2×2 大方框）？
2. **锦囊 2（画图破案）**：别被“不能重叠”骗了！印章盖在纸上，线条叠在已经画好的黑线上完全看不出来！
3. **锦囊 3（列式总结）**：先把印章 A 盖在图案 ③ 的上面 2 层，再把印章 A 往下挪 1 格盖在下面 2 层，看看四条横线和两条长竖边是不是全部一笔到位？只要 **2 次**！

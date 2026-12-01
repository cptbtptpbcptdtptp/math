---
question_id: Q-2020-IHC-S-T-B05
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: B05
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·B组第5题
source_label: 2020希望数学(HMTC)一年级团体战·B组第5题
domain: 03-geometry-spatial
skill_id: G1-03-02
archetype: 轴对称花色图形取左半边且保持空实心属性类比
knowledge_points: [沿竖直对称轴切取左半图形, 同时保持空心/实心填充属性不变]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [忘了黑桃是实心误选空心的A, 看反左右方向误选右半边C, 漏看黑桃底部的柄误选E]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-IHC-S-T-B05.svg]
verified_status: official_and_verified
answer_source: 官方第8页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战B组, 轴对称, 图形类比]
---

## 题干
观察下表中左列图形变成右列图形的规律，“？”处应选哪一个图形？（ ）

![3行2列表格：第1行空心桃心对左半空心桃心，第2行实心梅花对左半实心梅花，第3行实心黑桃对问号，下方给出A到E选项](./assets/Q-2020-IHC-S-T-B05.svg)

- (A) 图形 A
- (B) 图形 B
- (C) 图形 C
- (D) 图形 D
- (E) 图形 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`
- **严谨验算**：
1. **提炼变换规则**：
   - 第 1 行：空心桃心 $\rightarrow$ 沿中间竖直对称轴切开，保留**左半边**，依然是**空心**；
   - 第 2 行：实心梅花 $\rightarrow$ 沿中间竖直对称轴切开，保留**左半边**，依然是**实心**。
2. **应用到第 3 行**：实心黑桃切开保留**左半边**，必须满足 3 个条件：**左半边**（排除 C、D）+ **实心黑色**（排除 A）+ **底部保留小柄**（排除 E）。
3. 唯一全部满足的是 `(B)`。
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 8 页答案表：B 组第 5 题 = `B`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：观察前两行：右边图形和左边图形有什么关系？是不是把左边图形从正中间竖着一刀切开，只留了**左半边**？
2. **锦囊 2（画图破案）**：检查三个细节：方向是**左半边**（鼓肚皮朝左）、颜色是**全黑实心**、黑桃底下还有个**小尾巴（柄）**！
3. **锦囊 3（列式总结）**：排除空心的 A、朝右的 C 和 D、没尾巴的 E，稳稳选 (B)！

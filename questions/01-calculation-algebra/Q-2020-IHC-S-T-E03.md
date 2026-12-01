---
question_id: Q-2020-IHC-S-T-E03
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: E03
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·E组第3题
source_label: 2020希望数学(HMTC)一年级团体战·E组第3题
domain: 01-calculation-algebra
skill_id: G1-01-03
archetype: 有向彩色箭头共中心图文加法等量代换
knowledge_points: [先由已知红箭头算式求出公共五角星数值4, 再用绿箭头验算并顺蓝箭头代入求出最终问号]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1000
reading_load: 低
cognitive_traps: [没看清绿色和蓝色曲线箭头方向把13和9搞反, 忘记中心五角星在三条箭头中代表同一个数]
has_figure: true
figure_paths: [questions/01-calculation-algebra/assets/Q-2020-IHC-S-T-E03.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战E组, 图文等量代换, 流程图算式]
---

## 题干
顺着箭头的方向进行加法运算，最后的“?”是________。

![以五角星为中心的红绿蓝三色有向加法流程图：5加星得9、9加星得13、13加星得问号](./assets/Q-2020-IHC-S-T-E03.svg)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`17`
- **严谨验算**：
1. **顺着红色箭头求中心五角星**：
   - $5 + igstar = 9 \implies igstar = 9 - 5 = 4$；
2. **顺着绿色箭头复核验证**：
   - $9 + igstar = 9 + 4 = 13$，正好等于上方圆圈里的 `13`，100% 吻合！
3. **顺着蓝色箭头求“?”**：
   - $13 + igstar = 13 + 4 = 17$。
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 E 组第 3 题官方答案：`17`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：图里有红、绿、蓝三条颜色不同的小路，它们全都穿过正中间那颗**黄五角星**！先走红箭头：`5 + ★ = 9`，想想 ★ 是几？
2. **锦囊 2（画图破案）**：算出 `★ = 4` 后，沿着绿箭头检查一下：`9 + 4` 是不是正好等于顶上的 `13`？太对啦！
3. **锦囊 3（列式总结）**：最后沿着蓝箭头从顶上的 `13` 出发，加上中间的 `4`：$13 + 4 = 17$！

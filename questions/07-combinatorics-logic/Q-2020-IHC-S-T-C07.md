---
question_id: Q-2020-IHC-S-T-C07
paper_id: PAPER-2020-IHC-SUMMER-TEAM-AC
question_no: C07
quality_tier: S
provenance: 2020希望数学(HMTC)国际精英挑战营巅峰对决·一年级团体战·C组第7题
source_label: 2020希望数学(HMTC)一年级团体战·C组第7题
domain: 07-combinatorics-logic
skill_id: G1-07-03
archetype: 五架倾斜天平多动物传递链排序锁定最重者
knowledge_points: [天平下沉一侧更重的直观判断, 多架天平排除被压轻者与传递链全排序]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 低
cognitive_traps: [把翘高的一边当成更重而把最轻的小兔当答案, 未梳理传递链在5架天平之间看乱]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-IHC-S-T-C07.svg]
verified_status: official_and_verified
answer_source: 官方第11页答案表与独立Python程序双重核验一致
related_archetype_ids: []
recall_tags: [希望数学真题, 2020夏令营团体战C组, 天平推理, 薄弱技能补强]
---

## 题干
观察下面 5 架天平的倾斜情况，这 5 只小动物中谁**最重**？（ ）

![五架倾斜蓝色天平分别比较小羊与小马、小猪与小马、小猪与小羊、小猪与小猴、小猴与小兔的轻重，下方为A到E选项](./assets/Q-2020-IHC-S-T-C07.svg)

- (A) 小羊
- (B) 小马
- (C) 小猪
- (D) 小猴
- (E) 小兔

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（小马）
- **严谨验算**：
1. **读出 5 架天平的不等关系**（下沉的一侧更重）：
   - 天平 ①：小马沉、小羊翘 $\Rightarrow$ **小马 $>$ 小羊**；
   - 天平 ②：小马沉、小猪翘 $\Rightarrow$ **小马 $>$ 小猪**；
   - 天平 ③：小羊沉、小猪翘 $\Rightarrow$ **小羊 $>$ 小猪**；
   - 天平 ④：小猪沉、小猴翘 $\Rightarrow$ **小猪 $>$ 小猴**；
   - 天平 ⑤：小猴沉、小兔翘 $\Rightarrow$ **小猴 $>$ 小兔**。
2. **串成完整轻重链条**：
   **小马 $>$ 小羊 $>$ 小猪 $>$ 小猴 $>$ 小兔**！
3. **快招“淘汰法”复核**：只要某只动物在任意一架天平上被压翘起来，它就绝对不可能是最重的——小羊(①)、小猪(②③)、小猴(④)、小兔(⑤)都被压翘过，唯独**小马**从未翘起，所以**小马最重**，选 `(B)`！
- **官方原版答案留档**：2020 希望数学（HMTC）国际精英挑战营巅峰对决·一年级团体战官方第 11 页答案表：C 组第 7 题 = `B`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：天平就像跷跷板：**沉下去的更重，翘起来的更轻**！
2. **锦囊 2（画图破案）**：超快秒杀法：我们要找“重量冠军”，只要在任何一架天平上翘起来（输过一次），就马上划掉淘汰！
3. **锦囊 3（列式总结）**：小羊、小猪、小猴、小兔全都在天平上翘起来过，只有**小马**从来没输过，稳拿冠军 (B)！

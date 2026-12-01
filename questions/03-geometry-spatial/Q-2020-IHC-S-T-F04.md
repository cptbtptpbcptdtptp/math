---
question_id: Q-2020-IHC-S-T-F04
paper_id: PAPER-2020-IHC-SUMMER-TEAM-DF
question_no: F04
quality_tier: S
provenance: 2020希望数学(HMTC)夏令营巅峰对决·一年级团体战·F组第4题
source_label: 2020希望数学(HMTC)一年级团体战·F组第4题
domain: 03-geometry-spatial
skill_id: G1-03-04
archetype: 立体交叉缠绕绳索连续路径追踪定位端点
knowledge_points: [遇到上下交叉路口保持原切线方向直穿不拐弯, 从目标端F逆向追踪至唯一配对端B并复核]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1020
reading_load: 低
cognitive_traps: [在立交交叉路口跟着横穿的另一根绳子拐错道, 没有双向复核验证]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-IHC-S-T-F04.svg]
verified_status: official_and_verified
answer_source: 官方答案表核验一致 + Python独立程序验算
related_archetype_ids: []
recall_tags: [希望数学真题, 2020团体战F组, 连续路径追踪, 交叉路口直穿]
---

## 题干
观察下面相互交叉缠绕的绳子，顺着绳子追踪，与 `F` 相连的是（ ）。

![左侧五个绳头A到E与右侧绳头F相互缠绕交叉的路径追踪绳结图](./assets/Q-2020-IHC-S-T-F04.svg)

- (A) A
- (B) B
- (C) C
- (D) D
- (E) E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`
- **严谨验算**：
1. **过立交桥法则**：绳子交叉时一上一下互不粘连，追踪到交叉口时务必沿着原本弯曲的方向**直穿过去**，切忌跳到相交的另一根绳子上。
2. **从 `F` 出发逆向追踪**：
   - 从右侧 `F` 向左上绕过弧顶，向下穿过上方绳索绕至右下方大弧；
   - 沿最底部弧线向左上方滑行，再穿过中间两条交叉绳索一路向左上延伸，最终稳稳到达 **`B`**（另两根绳子分别为 `A—D` 与 `C—E`）。
3. **结论**：与 `F` 相连的是 **`(B)`**。
- **官方原版答案留档**：2020 希望数学（HMTC）夏令营巅峰对决·一年级团体战 F 组第 4 题官方答案：`B`。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：玩绳子迷宫记住一条铁律：**遇到十字交叉口就像汽车过立交桥，直直穿过去，千万别拐到桥面另一条路上**！
2. **锦囊 2（画图破案）**：从唯一的单头 **`F`** 倒着往回找最快，用手指（或彩色笔）贴着绳子一直画到最底部大弯道再往左上走！
3. **锦囊 3（列式总结）**：顺着走出来刚好到达 **`B`**！再从 `B` 顺着走一遍回到 `F` 双向验算，100% 确定选 `(B)`！

---
question_id: Q-2021-BEBRAS-AU-R2-06
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 6
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Train Ticket Reservation
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Train Ticket Reservation
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 多约束条件逐步筛选与最优化选址(火车选座)
knowledge_points: [结合图例区分座位朝向与可选状态, 依次叠加相邻、朝前、最近三层过滤条件]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1010
reading_load: 低
cognitive_traps: [忽略朝前/朝后椅背朝向，误选离零食吧也很近的5排A/B座（实际朝后）, 把跨过中间过道的同排两个座位误当成紧挨着]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2021-BEBRAS-AU-R2-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 多条件筛选, 空间方位]
---

## 题干
亚历克斯和鲍勃周末要坐火车去旅行，打开选座软件后看到了如图所示的车厢座位图（灰色表示**已预订、不可选**，蓝色可选座位分为**朝前**和**朝后**两种，车尾最下方是**零食吧**）。

他们选座必须同时满足 3 个要求：
1. 两人要**紧挨着坐**（同一排、过道同一侧的相邻两座，如 A/B 或 C/D）；
2. 亚历克斯容易晕车，必须坐**朝前**的座位；
3. 鲍勃想坐得**离车尾的零食吧越近越好**。

请问他们应该预订**第几排的哪两个座位**？（例如填写：`第X排 A、B 座`）

（英文原题：*Alex and Bob want to sit next to each other. Alex wants to sit in the forward position. Bob wants to sit as close as possible to the snack bar at the back of the train. Which seats should Alex and Bob book?*）

![火车车厢6排24座选座图与图例](./assets/Q-2021-BEBRAS-AU-R2-06.svg)


<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`第 6 排 C、D 座`
- **严谨验算**：按 3 个条件从松到严逐层过滤：
1. **条件①（蓝色可选且紧挨着的两座）**：全车厢共有 5 对可选连座：
   - `1 排 C、D 座`（朝后）
   - `2 排 A、B 座`（**朝前**）
   - `4 排 C、D 座`（**朝前**）
   - `5 排 A、B 座`（朝后）
   - `6 排 C、D 座`（**朝前**）
2. **条件②（必须朝前：浅蓝 U 形靠背在下方，座椅面向车头箭头）**：淘汰朝后的 1 排和 5 排，剩下 `2 排 A、B 座`、`4 排 C、D 座`、`6 排 C、D 座`；
3. **条件③（离车尾零食吧最近）**：6 排紧挨着车尾零食吧，比 2 排和 4 排都近！

因此唯一最佳选择是 **`第 6 排 C、D 座`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Train Ticket Reservation, South Korea): Answer = Row 6, right-side pair (6C, 6D).

## CPA 三阶启发锦囊
1. **锦囊 1（倒着找更快）**：鲍勃想离车尾零食吧越近越好，那就直接从最下面的 **第 6 排**往上找！
2. **锦囊 2（核对三件套）**：看第 6 排左边 A、B：B 是灰色已被订走了；再看第 6 排右边 C、D：两个都是蓝色可选，而且紧挨着！
3. **锦囊 3（核对朝向）**：拿第 6 排 C、D 的小椅子跟右边图例比一比：浅蓝靠背在下面，正好是**朝前座位**！三条全满且紧贴零食吧，就是 **第 6 排 C、D 座**！

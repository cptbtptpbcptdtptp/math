---
question_id: Q-2021-BEBRAS-AU-R2-04
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 4
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Street
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Street
domain: 06-puzzles-arrays
skill_id: G1-06-03
archetype: 多属性拉丁方每行全不重复缺项补全(三条街道的房子)
knowledge_points: [将复合图形拆解为屋顶、阁楼窗、主窗三个独立维度, 在每行中分别找出缺失的唯一属性组合]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 980
reading_load: 低
cognitive_traps: [只顾着看阁楼窗或主窗，漏看了屋顶样式（尖顶带侧翼 vs 纯三角形尖顶）的区别, 把波浪屋顶和普通尖顶混淆]
has_figure: true
figure_paths: [questions/06-puzzles-arrays/assets/Q-2021-BEBRAS-AU-R2-04.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 多维属性, 拉丁方推理]
---

## 题干
苏按照一套严谨的规则画了 3 条街道，每条街道上都排着 **3 座房子**。现在第 3 条街的第 3 座房子空着没画出来。

请你仔细观察第 1 条街和第 2 条街中房子的**屋顶、阁楼小窗、一楼大窗**的变化规律，选出第 3 条街缺少的那座房子！

（英文原题：*Sue draws streets using a system. Can you recognise it? Which house is missing from the 3rd street?*）

![三条街道的房子矩阵与四个候选房子](./assets/Q-2021-BEBRAS-AU-R2-04.svg)

- (A) 房子 A
- (B) 房子 B
- (C) 房子 C
- (D) 房子 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（房子 A）
- **严谨验算**：把每座房子拆解为 **3 个独立特征**，观察第 1 条街和第 2 条街可以发现：**同一条街的 3 座房子里，每种特征的 3 个款式都恰好各出现 1 次（互不重复）**：
1. **屋顶样式**（共 3 种：波浪檐屋顶、纯三角形尖顶、两侧带小平顶的陡尖顶）：
   第 3 条街已有“两侧带平顶的陡尖顶”和“波浪檐屋顶”，所以缺少 **纯三角形尖顶**（排除 B、C）；
2. **阁楼小窗**（共 3 种：带小尖帽的窗、小正方窗、双斜顶大阁楼窗）：
   第 3 条街已有“小正方窗”和“带小尖帽的窗”，所以缺少 **双斜顶大阁楼窗**；
3. **一楼大窗**（共 3 种：竖长 6 格窗、方形 4 格窗、双扇 2 格长窗）：
   第 3 条街已有“竖长 6 格窗”和“方形 4 格窗”，所以缺少 **双扇 2 格长窗**（排除 D）。

同时具备“纯三角形尖顶 + 双斜顶大阁楼窗 + 双扇 2 格长窗”的唯一选项是 **`(A)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Street, Hungary): Answer = A.

## CPA 三阶启发锦囊
1. **锦囊 1（拆零件看）**：别整座房子一起看，把房子拆成 3 个零件：**屋顶**、**阁楼小窗**、**一楼大窗**，每个零件都有 3 种花样，每条街必须 3 种齐全！
2. **锦囊 2（逐个找缺货）**：看第 3 条街的**屋顶**：有带侧翼的陡尖顶、有黄色波浪顶，缺的是**纯三角形蓝边尖顶**（先淘汰 B 和 C）！
3. **锦囊 3（一招定胜负）**：在剩下的 A 和 D 里比**一楼大窗**：第 3 条街已经有 6 格细长窗和 4 格方窗了，缺的是绿色双扇 2 格窗，稳稳选 `(A)`！

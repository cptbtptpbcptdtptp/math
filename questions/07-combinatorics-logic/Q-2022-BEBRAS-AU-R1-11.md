---
question_id: Q-2022-BEBRAS-AU-R1-11
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 11
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Beaver Farmer
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Beaver Farmer
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 分支汇流管道布尔与或闸门开关推理(海狸农夫引水)
knowledge_points: [水流单向向下流动的串联(AND)与并联(OR)通断分析, 逐田倒推必开闸门与必关闸门锁定唯一解]
grade_band: [G2上, G2下]
difficulty_star: 4★
difficulty_score: 1280
reading_load: 高
cognitive_traps: [以为关掉F就能挡住6号荒地的水，忘了右侧D→E还有另一条水渠流向H(并联OR汇流), 不敢关B因为担心3号麦田没水，忘了C→G可以给3号供水]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2022-BEBRAS-AU-R1-11.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 布尔逻辑与或, 管网推理]
---

## 题干
农夫默特种了 6 块**麦田**（画着麦穗的黄色田地：1、3、4、7、8、11 号），中间还夹杂着 5 块长不出庄稼的**石头荒地**（棕色田地：2、5、6、9、10 号）。

为了节约用水，默特希望**所有麦田都能浇上水，所有石头荒地都不能进水**。湖水从上方**只能向下流动**（绝不倒流），他可以关闭标有字母 `A` 到 `J` 的任意几个水闸来截断水流。

请问默特应该**关闭哪几个水闸**？

（英文原题：*Farmer Mert only wants to water the wheat fields and block water from flowing to the stony fields. Water only flows downwards. Which gates (A to J) should be closed?*）

![湖泊引水渠与十个闸门A到J](./assets/Q-2022-BEBRAS-AU-R1-11.svg)

- (A) B、F、J
- (B) B、F、H、J
- (C) B、G、H、J
- (D) B、E、F、J

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（关闭 **`B、F、H、J`**）
- **严谨验算**：从底部的每块田地向上倒推水闸开关：
  1. **看 1 号麦田**：唯一水源经 `A` $\Rightarrow$ **`A` 必须开**；
  2. **看 2 号荒地**：水流经 `A → B` 到达，既然 `A` 开着，为了挡住 2 号 $\Rightarrow$ **`B` 必须关**！
  3. **看 3 号和 4 号麦田**：`B` 关后，3 号只能走 `C → G` 获得水源，4 号走 `C` $\Rightarrow$ **`C`、`G` 必须开**；
  4. **看 5 号荒地**：水流经 `C → F` 到达，既然 `C` 开着 $\Rightarrow$ **`F` 必须关**！
  5. **看 7 号和 8 号麦田**：8 号经 `D`，7 号经 `D → E` $\Rightarrow$ **`D`、`E` 必须开**；
  6. **看 6 号荒地**：水从 `F` 右侧和 `E` 左侧汇入 `H`；虽然 `F` 关了，但开着的 `D → E` 仍会把水送到 `H`！所以 **`H` 必须关**！
  7. **看 9、10 号荒地与 11 号麦田**：11 号唯一经 `I` $\Rightarrow$ **`I` 必须开**；9、10 号经 `I → J` $\Rightarrow$ **`J` 必须关**！
  经 Python 穷举全部 $2^{10}=1024$ 种开关状态，唯一满足“全部麦田有水且全部荒地无水”的关闭集合就是 **`{B, F, H, J}`**，选 **`(B)`**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Hard, *Beaver Farmer*, Turkey): Closed gates = B, F, H, J.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先用“**保麦田**”定下哪些顶层大闸**绝对不能关**：1 号麦田要靠 A，4 号要靠 C，8 号和 7 号要靠 D 和 E，11 号要靠 I——所以 A、C、D、E、I 统统必须打开！
2. **锦囊 2（画图追踪）**：接着用“**挡荒地**”找必须关的小闸：A 开着但 2 号是荒地，必须关 **B**（别怕 3 号没水，C 和 G 会给它送水！）；C 开着但 5 号是荒地，必须关 **F**；I 开着但 9、10 号是荒地，必须关 **J**！
3. **锦囊 3（收口检验）**：最后千万别漏掉 **6 号荒地**上面的 **H**！虽然 F 已经关了，但右边打开的 D→E 还会把水流到 H 里，所以 **H 也必须关掉**！

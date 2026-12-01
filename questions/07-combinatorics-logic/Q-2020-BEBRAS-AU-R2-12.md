---
question_id: Q-2020-BEBRAS-AU-R2-12
paper_id: PAPER-2020-BEBRAS-AU-R2-MP
question_no: 12
quality_tier: S
provenance: 2020澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Wood Allergies
source_label: 2020澳大利亚Bebras·R2低段(Y3-4)·Wood Allergies
domain: 07-combinatorics-logic
skill_id: G1-07-04
archetype: 最小集合覆盖与必选元素突破口(木头过敏)
knowledge_points: [从唯一选择者(单元素集合)找必选突破口, 剩余人员交集判别最小覆盖数]
grade_band: [G1下, G2上]
difficulty_star: 4★
difficulty_score: 1310
reading_load: 中
cognitive_traps: [盲目从能吃最多木头的安开始选，没先锁死只能吃橡木的塞西尔, 误以为剩下 3 只海狸能靠 1 种木头全部满足，其实他们三者没有共同可吃的木头]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2020-BEBRAS-AU-R2-12.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2020R2, 集合覆盖, 最值推理]
---

## 题干
有些小海狸对特定种类的木头过敏。乔治正在为聚会准备木头点心，每种点心只用 1 种木头做成，大家很乐意分享同一种点心。下表列出了参加聚会的 **7 只海狸**各自可以安心食用的木头种类。

为了省时间，乔治想尽量少做几种木头点心，同时保证**每只海狸至少有 1 种点心可以放心吃**。

请问，乔治**最少**需要准备**几种**木头点心？

（英文原题：*What are the fewest types of wood George can use to make snacks so that everyone can eat without getting sick?*）

![6种木头与7只海狸可食用清单](./assets/Q-2020-BEBRAS-AU-R2-12.svg)

- (A) 1 种
- (B) 2 种
- (C) 3 种
- (D) 4 种
- (E) 5 种
- (F) 6 种

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（3 种）
- **严谨验算**：用**最挑食（选择最少）的人作突破口**逐步覆盖：
  1. 看**塞西尔（Cecil）**：他**只能吃橡木（Oak）**！所以乔治**必须**做**橡木**点心（第 1 种）；
  2. 选了橡木后，顺带满足了**安、本杰明、塞西尔、弗雷德**这 4 只海狸！
  3. 还没吃上点心的只剩 **3 只海狸**：
     - 丹尼：`{白蜡木, 桦木}`
     - 艾玛：`{柳木, 枫木, 桦木}`
     - 乔治：`{杨木, 枫木}`
     观察丹尼和乔治的可选清单：`{白蜡木, 桦木}` 与 `{杨木, 枫木}` **完全没有交集**！因此光靠再加 1 种木头绝不可能同时满足这 3 只海狸，至少还要再加 **2 种**（总计 $\ge 1 + 2 = 3$ 种）；
  4. 检验 3 种能否做到：例如选 **`{橡木, 白蜡木, 枫木}`**（白蜡木满足丹尼，枫木同时满足艾玛和乔治），或者 `{橡木, 桦木, 枫木}`、`{橡木, 桦木, 杨木}`，全部 7 只海狸都有得吃！
  经 Python 穷举验证，最小覆盖数严格为 **`3` 种**，选 **`(C)`**。
- **官方/课堂原版解析留档**：2020 AMT Bebras AU R2 Years 3+4 Hard (Wood Allergies, Slovenia): 3 (must include Oak for Cecil; remaining Danny, Emma, George cannot be covered by 1 wood, but 2 more suffice, e.g. Oak + Ash + Maple).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：面对 7 只海狸，先找**最挑食、只有 1 种选择**的海狸当突破口——看看表里的塞西尔！
2. **锦囊 2（画图破案）**：塞西尔只能吃**橡木**，所以橡木必选！把所有能吃橡木的海狸（安、本杰明、塞西尔、弗雷德）全都划掉，看看还剩哪 3 只？
3. **锦囊 3（列式总结）**：剩下的丹尼（白蜡/桦）和乔治（杨/枫）压根没有一样的木头，说明剩下这 3 只至少还得选 2 种木头！试试“枫木+白蜡木”，刚好把艾玛也一起照顾到了，总共 `1 + 2 = 3` 种，选 (C)！

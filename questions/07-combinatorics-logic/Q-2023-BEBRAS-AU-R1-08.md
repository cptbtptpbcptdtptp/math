---
question_id: Q-2023-BEBRAS-AU-R1-08
paper_id: PAPER-2023-BEBRAS-AU-R1-MP
question_no: 8
quality_tier: S
provenance: 2023澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Sticker collection(Medium)
source_label: 2023澳大利亚Bebras(R1)·Year 3-4·Sticker collection
domain: 07-combinatorics-logic
skill_id: G1-07-02
archetype: 四元逻辑配对与动态交换追踪
knowledge_points: [先锁定直接肯定条件再消元, 追踪交换动作后的最终归属]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1030
reading_load: 中
cognitive_traps: [漏看“交换”把汽车贴纸错配给拉姆, 没注意每名学生只喜欢一种事物]
has_figure: true
figure_paths: [questions/07-combinatorics-logic/assets/Q-2023-BEBRAS-AU-R1-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2023 Solutions Guide解析与Python独立算法验算双重核验一致
related_archetype_ids: []
recall_tags: [Bebras澳大利亚真题, 2023R1, 逻辑推理, 配对排除]
---

## 题干
阿杰、迪雅、拉姆和希玛四位小朋友要分 **4 张新贴纸**：**汽车、汉堡、小狗、花朵**，每人分到 1 张最符合自己喜好的贴纸。

已知下面 4 条线索：
1. 阿杰不喜欢汽车，但非常喜欢**零食**；
2. 迪雅**不喜欢花朵**；
3. 拉姆把自己原本拿到的**汽车贴纸和迪雅交换了**；
4. 希玛是个**动物爱好者**。

请问，**阿杰、迪雅、拉姆、希玛**最后分别拿到了哪张贴纸？

（英文原题：*Sticker collection — Four students share four stickers (car, burger, dog, flower) based on four clues including an exchange between Ram and Divya. Which final stickers do Ajay, Divya, Ram and Seema get?*）

![四张贴纸与四位小朋友图](./assets/Q-2023-BEBRAS-AU-R1-08.svg)

- (A) 阿杰-汉堡，迪雅-汽车，拉姆-花朵，希玛-小狗
- (B) 阿杰-汉堡，迪雅-花朵，拉姆-汽车，希玛-小狗
- (C) 阿杰-小狗，迪雅-汽车，拉姆-花朵，希玛-汉堡
- (D) 阿杰-花朵，迪雅-汽车，拉姆-汉堡，希玛-小狗

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)`（阿杰-汉堡，迪雅-汽车，拉姆-花朵，希玛-小狗）
- **严谨验算**：从最直接的肯定线索切入，逐步排除：
  1. 由线索 1，阿杰喜欢零食 $\Rightarrow$ **阿杰 = 汉堡**；
  2. 由线索 4，希玛喜欢动物 $\Rightarrow$ **希玛 = 小狗**；
  3. 此时剩下的两张贴纸是**汽车**和**花朵**，对应**迪雅**和**拉姆**；
  4. 由线索 2 和 3，迪雅不喜欢花朵，且拉姆把汽车贴纸和迪雅交换了 $\Rightarrow$ 交换后 **迪雅 = 汽车**，**拉姆 = 花朵**。
  - 四人最终配对唯一确定，选 `(A)`。
- **官方解析留档**：AMT 2023 Round 1 (Years 3+4 Medium, *Sticker collection*, India)：Ajay=Burger, Divya=Car, Ram=Flower, Seema=Dog。

## CPA 三阶启发锦囊
1. **锦囊 1（找最好猜的两人）**：先看线索 1 和线索 4——4 张贴纸里哪个是零食？哪个是动物？先帮阿杰和希玛把贴纸领走！
2. **锦囊 2（剩下二选一）**：阿杰拿了汉堡、希玛拿了小狗，手里只剩**汽车**和**花朵**分给迪雅和拉姆。
3. **锦囊 3（看清交换）**：迪雅不喜欢花朵，而且拉姆把汽车换给了迪雅，所以最后汽车在谁手里、花朵在谁手里？核对选项 `(A)`！

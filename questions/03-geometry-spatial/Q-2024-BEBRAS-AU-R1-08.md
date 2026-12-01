---
question_id: Q-2024-BEBRAS-AU-R1-08
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 8
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Photo
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Photo
domain: 03-geometry-spatial
skill_id: G1-03-05
archetype: 三维立体俯视图与物体环绕相对方位(海狸拍木头)
knowledge_points: [根据侧视图推断正上方俯视的相邻关系, 区分顺逆时针方位排除镜像图]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1220
reading_load: 低
cognitive_traps: [忽略木头围绕中心点的左右顺序，落入镜像选项(B)陷阱, 没看清绿色尖头铅笔木正夹在两根棕色木头中间]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2024-BEBRAS-AU-R1-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 俯视图, 三维空间推理]
---

## 题干
小海狸爬上梯子，伸出相机从**正上方往下**给地上靠在一起的 4 根木头拍了一张俯视照片。

请问下面哪一张照片是小海狸刚刚拍出来的？

（英文原题：*The beaver just took a photo. It is one of the four images below. Which one?*）

![海狸从上方俯拍四根木头](./assets/Q-2024-BEBRAS-AU-R1-08.svg)

- (A) 照片 A   (B) 照片 B   (C) 照片 C   (D) 照片 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（从上往下看，按顺时针依次为：绿色尖头“铅笔木” $\rightarrow$ 带绿叶棕木 $\rightarrow$ 斑点白桦木 $\rightarrow$ 粗大无叶棕木）
- **严谨验算**：观察上方立体图，4 根木头斜靠成一圈，我们用**“相邻关系 + 左右方位”**两步秒杀：
  1. **看对角/相邻关系**：绿色尖头“铅笔木”正好夹在**两根棕色木头**（左前的粗大无叶棕木、右后的带绿叶棕木）之间，而斑点白桦木在它的对面！
     - (A) 中白桦木和粗棕木夹着铅笔木（铅笔木不在两根棕木之间）$\rightarrow$ 排除；
     - (C) 中白桦木挨着铅笔木 $\rightarrow$ 排除。
  2. **看顺逆时针方向（关键排除镜像 B）**：假设你就是梯子上的海狸，面朝右下方俯视木堆：
     - 左前方是**粗大无叶棕木**，它顺时针转过去紧挨着的是左后方的**绿色铅笔木**，再顺时针是右后方的**带绿叶棕木**，再顺时针是右前方的**斑点白桦木**。
     - 核对 (B)：从粗棕木顺时针数过去是白桦木 $\rightarrow$ 带叶棕木 $\rightarrow$ 铅笔木（正好是镜像反的）$\rightarrow$ 排除；
     - 核对 (D)：从粗棕木顺时针数过去是铅笔木 $\rightarrow$ 带叶棕木 $\rightarrow$ 白桦木 $\rightarrow$ **完全一致**！
  故正确答案为 **`(D)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-LT-02 Photo): Answer = D (pencil log is between the two brown logs, and clockwise from big brown log is pencil -> leaf brown -> birch).

## CPA 三阶启发锦囊
1. **锦囊 1（找中间夹心）**：仔细看 4 根木头谁和谁挨着——绿色的尖头“铅笔木”两边夹着的，正好是**两根棕色木头**（一根粗、一根长绿叶），斑点白桦木在它正对面！先划掉不对的两个选项！
2. **锦囊 2（代入海狸视角）**：剩下 (B) 和 (D) 像照镜子一样刚好反着。想象自己站在梯子上从上往下看：顺时针转一圈，粗棕木的下一根是绿色铅笔木，再下一根才是带绿叶的棕木！
3. **锦囊 3（顺时针验货）**：用手指在 (B) 和 (D) 上顺时针指一圈，只有 (D) 是 `粗棕木 → 铅笔木 → 带叶棕木 → 白桦木`！

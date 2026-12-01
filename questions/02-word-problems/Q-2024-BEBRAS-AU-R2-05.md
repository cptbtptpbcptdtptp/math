---
question_id: Q-2024-BEBRAS-AU-R2-05
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 5
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Hamburger Shop
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Hamburger Shop
domain: 02-word-problems
skill_id: G1-02-04
archetype: 后进先出栈(LIFO)加减操作流程模拟(汉堡店实验)
knowledge_points: [严格执行“撤掉最上面1层”的栈弹出规则, 总量守恒快速排除总层数错误的选项]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1050
reading_load: 中
cognitive_traps: [以为垃圾桶是把所有前面食材清空，或者漏掉连续两个垃圾桶拿走了两层(肉饼+芝士), 没先算总层数(9加-3删=6层)被5层的A干扰]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2024-BEBRAS-AU-R2-05.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 栈LIFO, 流程模拟]
---

## 题干
小正想给妈妈做一个美味汉堡，由纪在旁边按顺序记下了他每一步往汉堡上**叠放食材**或**拿走食材**的过程（见图上方 12 步操作，从左到右）。其中，**绿色垃圾桶**表示小正把当前汉堡**最上面那 1 层**拿掉扔了。

请问小正最后做出来的是下面哪一个汉堡？

（英文原题：*Yuki recorded the order in which Masahiro added and took away items. The trash icon means Masahiro took away one item from the top of the hamburger. Which hamburger did Masahiro make?*）

![汉堡制作12步栈操作记录](./assets/Q-2024-BEBRAS-AU-R2-05.svg)

- (A) 汉堡 A   (B) 汉堡 B   (C) 汉堡 C   (D) 汉堡 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（从下往上 6 层依次为：底包、肉饼、肉饼、番茄、生菜、顶包）
- **严谨验算**：用“**消消乐（遇到垃圾桶就划掉左边最近的 1 个未划食材）**”模拟 12 步操作：
  1. 步 1–4 叠放：`[底包, 肉饼, 芝士, 肉饼]`；
  2. 步 5–6 **连续两个垃圾桶**：依次拿走最上面的 `肉饼` 和 `芝士`，剩下 `[底包, 肉饼]`；
  3. 步 7 放 `番茄` $\rightarrow$ `[底包, 肉饼, 番茄]`；
  4. 步 8 **第 3 个垃圾桶**：把刚放上去的 `番茄` 拿走，又变回 `[底包, 肉饼]`；
  5. 步 9–12 依次叠放 `肉饼、番茄、生菜、顶包` $\rightarrow$ 最终得到 **`[底包, 肉饼, 肉饼, 番茄, 生菜, 顶包]`**（共 $9 - 3 = 6$ 层，两块肉饼、没有芝士、一片番茄）。
  核对选项：(A) 只有 5 层；(B) 含芝士；(D) 含两片番茄；只有 **`(C)`** 完全正确！
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-JP-05 Hamburger Shop): Answer = C (bottom bun, patty, patty, tomato, lettuce, top bun).

## CPA 三阶启发锦囊
1. **锦囊 1（消消乐绝招）**：每看到一个绿色垃圾桶，就把它**紧挨着左边还没被划掉的那 1 个食材**一起划掉！
2. **锦囊 2（逐个配对划掉）**：第 5、6 步两个垃圾桶，刚好划掉第 4 步的肉饼和第 3 步的芝士（芝士没啦！）；第 8 步的垃圾桶，刚好划掉第 7 步的番茄！
3. **锦囊 3（把剩下的叠起来）**：数数没被划掉的食材，从左到右正好是：底包、肉饼、肉饼、番茄、生菜、顶包——双层肉饼汉堡 (C)！

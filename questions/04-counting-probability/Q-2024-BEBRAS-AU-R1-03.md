---
question_id: Q-2024-BEBRAS-AU-R1-03
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 3
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Ball Sort
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Ball Sort
domain: 04-counting-probability
skill_id: G1-04-03
archetype: 栈结构从顶向下分类计数(先装满的小球桶)
knowledge_points: [从上到下依次出栈模拟, 三类物品打勾计数比先后]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 980
reading_load: 低
cognitive_traps: [从桶底往上数误选篮球桶, 只看最上面第1个球是篮球就以为篮球桶最先装满]
has_figure: true
figure_paths: [questions/04-counting-probability/assets/Q-2024-BEBRAS-AU-R1-03.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 分类统计, 栈思维]
---

## 题干
一个大球桶里竖着放了 9 个球，一共有 3 种球（篮球、足球、排球各 3 个）。萨拉想把它们按种类分别装进 3 个小桶里（每个小桶装满 3 个球）。

她每次都从大球桶的**最上面**依次拿出 1 个球，放进对应的小桶中。请问萨拉**最先装满**哪一个小桶？

（英文原题：*There are 9 balls in one big container. There are three different types of ball. Sarah takes the balls, one by one, from the top of the big container and puts them in the container for its type. Which ball container will Sarah fill first?*）

![大球桶分球装桶](./assets/Q-2024-BEBRAS-AU-R1-03.svg)

- (A) 篮球桶
- (B) 足球桶
- (C) 排球桶

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（排球桶——第 7 次取球时就集齐 3 个排球率先装满）
- **严谨验算**：大球桶里的 9 个球从上到下（第 1 个到第 9 个）依次为：`1篮球、2足球、3排球、4足球、5篮球、6排球、7排球、8足球、9篮球`。
  因为每次从最上面取球，只要看每种球的**第 3 个**（也就是最后出现的那一个）在第几位被取出：
  - **排球**：出现在第 3、6、**7** 位 $\rightarrow$ 第 7 步最先集齐 3 个！
  - **足球**：出现在第 2、4、**8** 位 $\rightarrow$ 第 8 步才装满；
  - **篮球**：出现在第 1、5、**9** 位 $\rightarrow$ 第 9 步最后装满。
  因此最先装满的是 **`(C)` 排球桶**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-SA-01 Ball Sort): Answer = Volleyball container (3rd volleyball comes out 7th, before 3rd soccer ball 8th and 3rd basketball 9th).

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：注意拿球顺序是从**最上面**一个个往外拿，装满一个小桶需要集齐同种球的**第 3 个**。
2. **锦囊 2（逆向巧看）**：反过来想更简单！只要看**最底下**压着哪几种球：第 9 个（最底）是篮球，第 8 个是足球，说明篮球和足球的最后一个都被压在最下面了！
3. **锦囊 3（顺数验证）**：从上往下给每种球画“正”字记数：拿到第 7 个球时，排球已经满 3 个了，足球和篮球都还只有 2 个，所以排球桶最先满！

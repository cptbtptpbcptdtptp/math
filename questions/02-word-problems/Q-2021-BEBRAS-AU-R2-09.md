---
question_id: Q-2021-BEBRAS-AU-R2-09
paper_id: PAPER-2021-BEBRAS-AU-R2-MP
question_no: 9
quality_tier: S
provenance: 2021澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Library Books
source_label: 2021澳大利亚Bebras·R2低段(Y3-4)·Library Books
domain: 02-word-problems
skill_id: G1-02-04
archetype: 后进先出(LIFO)栈结构状态演化模拟(图书馆借还书)
knowledge_points: [严格按栈顶出栈(借)与入栈(还)追踪每一步书堆状态, 领悟‘最后还回的那本书最先被借走’的栈顶性质]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1150
reading_load: 低
cognitive_traps: [把还回的书误放回书堆最底端（当成队列）而误选《狗狗快跑》, 没有记录每位海狸手里拿着哪本书，搞混阿尔巴和菲利克斯还回的是哪一本]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2021-BEBRAS-AU-R2-09.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2021R2, 栈结构LIFO, 流程状态追踪]
---

## 题干
海狸镇图书馆里只有一小摞书，借书和还书都严格遵守栈规则：
- **借书**：登记名字，并拿走当前**最上面**的那本书；
- **还书**：登记名字，并把自己借的书放回书堆**最上面**。

周一清晨的书堆顺序（从上到下）和本周 6 条借还记录如图所示。请问最后一位来的**卡托 (Cato)** 借到了哪一本书？

（英文原题：*When a beaver borrows a book, they take the book from the top of the pile. When a beaver returns a book, they place their book back on the top of the pile. Which book did Cato borrow?*）

![海狸镇图书馆书堆初始顺序与本周借还登记簿](./assets/Q-2021-BEBRAS-AU-R2-09.svg)

- (A) 《夏洛的网》 (Charlotte's Web)
- (B) 《好奇的乔治》 (Curious George)
- (C) 《狗狗快跑》 (Go, Dog, Go!)
- (D) 《霍比特人》 (The Hobbit)

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(B)`（《好奇的乔治》 / Curious George）
- **严谨验算**：按时间顺序一步步追踪书堆顶部和每位海狸手里的书（初始从上到下：`夏洛 → 乔治 → 狗狗 → 霍比特 → 狐狸`）：
1. **阿尔巴借书**：拿走最上面的 **《夏洛的网》**（堆顶变《好奇的乔治》）；
2. **菲利克斯借书**：拿走最上面的 **《好奇的乔治》**（堆顶变《狗狗快跑》）；
3. **阿尔巴还书**：把《夏洛的网》放回最上面（堆顶变《夏洛的网》）；
4. **玛塔借书**：拿走最上面的 **《夏洛的网》**（堆顶变《狗狗快跑》）；
5. **菲利克斯还书**：把 **《好奇的乔治》** 放回最上面（堆顶变《好奇的乔治》）；
6. **卡托借书**：直接拿走当前最上面的书——正是菲利克斯刚刚还回来的 **《好奇的乔治》**！

（巧解：卡托借书前一步刚好是菲利克斯还书，所以卡托拿到的必是菲利克斯当初借走的那本——第 2 本《好奇的乔治》！）选 **`(B)`**。
- **官方/课堂原版解析留档**：2021 AMT Bebras AU R2 Middle Primary (Library Books, Canada): Answer = Curious George.

## CPA 三阶启发锦囊
1. **锦囊 1（画小纸条模拟）**：拿 5 张小纸片叠在一起，记住铁律：**借书拿最上面，还书也放回最上面**！
2. **锦囊 2（盯住前一步）**：看看第 6 步“卡托借书”的前一步是谁干了什么？第 5 步是**菲利克斯还书**，他刚把书放到了最顶上！
3. **锦囊 3（回查菲利克斯）**：只要查清楚第 2 步菲利克斯借走了哪本书（第 1 本被阿尔巴借走，所以菲利克斯借走了第 2 本《好奇的乔治》），卡托拿到的就一定是它，选 `(B)`！

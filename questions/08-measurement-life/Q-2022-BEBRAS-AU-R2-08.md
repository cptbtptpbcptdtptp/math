---
question_id: Q-2022-BEBRAS-AU-R2-08
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 8
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Between Dots
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Between Dots
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 八方向点阵箭头指令序列轨迹追踪(点阵画图机器人)
knowledge_points: [准确识别上下左右与四个斜向(↖↗↙↘)共8种格点位移, 按指令顺序在点阵中逐步连线还原完整图形]
grade_band: [G1下, G2上]
difficulty_star: 2★
difficulty_score: 1030
reading_load: 低
cognitive_traps: [把斜下(↘/↙)与斜上(↗/↖)看反, 未看清第6~9步的凹折(↖ ↙ ↖ ↙)而误选顶边平直的钻石(A)]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2022-BEBRAS-AU-R2-08.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 方向指令, 点阵轨迹]
---

## 题干
艾玛在玩一款“点阵画图机器人”。她按下方向键，机器人就会从**画着橙色圆圈的点**出发，每按一个键就沿着那个方向走到紧邻的下一个点并画出一条橙线（上方为 5 步示例）。

现在艾玛从下方点阵的橙圈出发，依次按下了这 **10 个方向键**（`↘ ↘ ↗ ↗ ↑ ↖ ↙ ↖ ↙ ↓`），然后按下绿色开始键。请问机器人画出了哪一幅图？

（英文原题：*Emma pushed the buttons in this sequence, and started on the dot with an orange circle around it. What did the robot draw in this grid?*）

![点阵画图机器人指令与四个图形选项](./assets/Q-2022-BEBRAS-AU-R2-08.svg)

- (A) 图 A（钻石）
- (B) 图 B（房子）
- (C) 图 C（小鱼）
- (D) 图 D（爱心）

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（图 D，爱心）
- **严谨验算**：记 $7\times 7$ 点阵行 `0..6`、列 `0..6`，橙圈起点在 `(3, 1)`，依次执行 10 条方向指令：
  1. `↘` $\rightarrow (4, 2)$；2. `↘` $\rightarrow (5, 3)$（底部尖角）；
  3. `↗` $\rightarrow (4, 4)$；4. `↗` $\rightarrow (3, 5)$；
  5. `↑` $\rightarrow (2, 5)$（右侧竖边）；
  6. `↖` $\rightarrow (1, 4)$（右上峰顶）；
  7. `↙` $\rightarrow (2, 3)$（**顶部中间向下凹进一个 V 尖！**）；
  8. `↖` $\rightarrow (1, 2)$（左上峰顶）；
  9. `↙` $\rightarrow (2, 1)$；
  10. `↓` $\rightarrow (3, 1)$（回到起点闭合）。
  闭合轮廓正是顶部带 V 形凹口的**爱心 `(D)`**！经 Python 坐标模拟 100% 吻合。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Medium, *Between Dots*, Iceland): Answer = Heart (Option D).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：先看前 4 个箭头：`↘ ↘ ↗ ↗`，从左边出发先斜着往右下走两步，再斜着往右上走两步，画出了一个**大大的尖底 V 字**！（平底的房子 (B) 和扁平的小鱼 (C) 马上淘汰！）
2. **锦囊 2（画图追踪）**：现在只剩钻石 (A) 和爱心 (D)，它们下半部分长得一模一样，差别全在**最上面的顶边**！
3. **锦囊 3（收口检验）**：看看第 6～9 个箭头：`↖ ↙ ↖ ↙`——先左上、再左下凹下去、再左上、再左下，画出了一个“M”形的爱心顶！所以一定是 **(D) 爱心**！

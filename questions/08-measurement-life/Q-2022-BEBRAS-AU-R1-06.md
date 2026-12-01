---
question_id: Q-2022-BEBRAS-AU-R1-06
paper_id: PAPER-2022-BEBRAS-AU-R1-MP
question_no: 6
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Dentist
source_label: 2022澳大利亚Bebras·R1低段(Y3-4)·Dentist
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 单向转向指令走位与绕圈右转次数推理(海狸看牙医)
knowledge_points: [只能直走或右转90度绕圈代替左转, 边界方向奇偶不变量排除2次与6次右转]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1130
reading_load: 中
cognitive_traps: [以为不能左转就根本到不了家而误选(A), 到达牙医诊所后直接往上走（误用了禁止的左转）而错选右转2次]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2022-BEBRAS-AU-R1-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R1, 指令走位, 绕圈右转]
---

## 题干
小海狸露丝放学后要**先去牙医诊所，再回家**（见左图，露丝从左下角**面朝上方**出发）。为了好玩，她给自己定了行走规则：
1. 每次只能**沿当前朝向直走**到相邻的下一格；
2. 或者停在格子里**向右转 90°**（不能向左转，也不能斜着走）；
3. 以上两种动作可以任意次、任意顺序重复使用。

请问按这个规则，露丝能先到牙医诊所再回家吗？

（英文原题：*Beaver Ruth is heading home from school but first she must go to the dentist. Ruth can only move straight ahead, or turn right. She must NOT go diagonally. Is it possible to go to the dentist first and then home if Ruth follows her rules?*）

![海狸露丝看牙医再回家的方格地图](./assets/Q-2022-BEBRAS-AU-R1-06.svg)

- (A) 不可能同时到达这两个地方
- (B) 可以，需要恰好向右转 2 次
- (C) 可以，需要恰好向右转 4 次
- (D) 可以，需要恰好向右转 6 次

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（可以，需要恰好向右转 4 次）
- **严谨验算**：露丝从左下角 `(第6行, 第1列)` 面朝上（北）出发，牙医诊所在 `(第3行, 第5列)`，家在 `(第1行, 第3列)`：
  1. 先沿第 1 列**向上直走** 3 格到达 `(第3行, 第1列)`；
  2. **第 1 次右转**（朝东）$ightarrow$ 向右直走 4 格到达**牙医诊所** `(第3行, 第5列)`；
  3. 此时想去左上方“家”却不能左转，只能用**连续 3 次右转绕个小圈**：
     - **第 2 次右转**（朝南）$ightarrow$ 向下走 1 格到 `(第4行, 第5列)`；
     - **第 3 次右转**（朝西）$ightarrow$ 向左走 2 格到 `(第4行, 第3列)`；
     - **第 4 次右转**（朝北）$ightarrow$ 向上直走 3 格直接到达**家** `(第1行, 第3列)`！
  4. **严格排除 2 次与 6 次**：初始朝北，每右转 1 次顺时针旋转 $90^\circ$；若恰好右转 2 次或 6 次（$\equiv 2 \pmod 4$），到达家时必定**朝南**（即从家的正上方格往下走），但家在最顶行第 1 行，上方没有格子，因此 2 次和 6 次在数学上都**绝对不可能**！经 Python 全状态 BFS 验证，在 `{2, 4, 6}` 中唯一可达的只有 **`4` 次**，选 **`(C)`**。
- **官方解析留档**：2022 AMT Bebras AU R1 Middle Primary (Years 3+4 Medium, *Dentist*, Croatia): Answer = It is possible, if she turns right exactly 4 times.

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：露丝从左下角**面朝上**出发！先试着只用“直走”和“右转”走到牙医诊所：往上走 3 格，**右转 1 次**，再往右走 4 格就到牙医诊所啦！
2. **锦囊 2（画图追踪）**：到了牙医诊所时她面朝右边，想去左上方的家，可规则**不准左转**怎么办？想想开车时不能左转，怎么绕个小圈调头向上？
3. **锦囊 3（收口检验）**：继续向右转！右转第 2 次朝下走 1 格 $\rightarrow$ 右转第 3 次朝左走到家的正下方 $\rightarrow$ 右转第 4 次朝上直奔回家！一共正好右转了几次？

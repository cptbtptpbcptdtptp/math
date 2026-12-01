---
question_id: Q-2020-KANG-G1-CA-02
paper_id: PAPER-2020-KANG-G1-CA
question_no: 2
quality_tier: S
provenance: 2020袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第2题(3分)
source_label: 2020加拿大袋鼠数学G1-G2·第2题
domain: 03-geometry-spatial
skill_id: G1-03-01
archetype: 2x2拼图块位置还原与边界对齐
knowledge_points: [拼图局部特征定位, 2x2四宫格位置编码对照]
grade_band: [G1上, G1下]
difficulty_star: 1★
difficulty_score: 900
reading_load: 低
cognitive_traps: [把块1(脚)和块2(尾)左右顺序放反误选D, 把头(块3)放在左上角误选B或E]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2020-KANG-G1-CA-02-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分基础题, 拼图还原, 空间位置]
---

## 题干
艾琳娜有一张剪成 4 块的袋鼠拼图，现在 4 块被打乱了（如右图所示，每块右上角标着编号 `1, 2, 3, 4`）。请问下面哪一种摆法能重新拼出一只**完整的袋鼠**？

（英文原题：*Elena has a mixed-up picture of a kangaroo in 4 pieces, as shown. How can she put them together to make a good picture?*）

![袋鼠四块拼图还原](./assets/Q-2020-KANG-G1-CA-02-fig1.svg)

- (A) 摆法 A
- (B) 摆法 B
- (C) 摆法 C
- (D) 摆法 D
- (E) 摆法 E

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(A)（上排 `4, 3`，下排 `2, 1`）`
- **严谨验算**：逐块观察 4 块拼图的身体部位与朝向（完整袋鼠面向右侧）：
  1. **块 3**：是袋鼠的头部和两只大耳朵（脸朝右），脖子向下接身体，应位于**右上角**；
  2. **块 1**：是袋鼠的胸腹、前爪和站在地面上的两只脚，上接脖子、左接屁股，应位于**右下角**；
  3. **块 2**：是袋鼠向左下方垂的长尾巴和后腰，右接身体（块 1），应位于**左下角**；
  4. **块 4**：大部分是空白背景，仅右下角露出一小块后背，应位于**左上角**。
  合并为 2×2 方格：上排从左到右 `4, 3`，下排从左到右 `2, 1`，对应选项 `(A)`。
- **官方/课堂原版解析留档**：Official Answer Key (CMKC 2020 Grade 1-2, Q2): A ([4,3 / 2,1])。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：注意拼图不能旋转，只能平移换位置，每一块右上角的数字就是这块图的名字。
2. **锦囊 2（画图破案）**：先找最好认的**袋鼠头（块 3）**和**袋鼠脚（块 1）**——头必须在脚的正上方！再看尾巴（块 2）长在屁股左边，所以块 2 在左下、块 1 在右下；头（块 3）就在右上，空白最多的块 4 自然补在左上！
3. **锦囊 3（列式总结）**：记住“上排 `4 | 3`，下排 `2 | 1`”，对照五个选项方格图，只有 (A) 吻合！

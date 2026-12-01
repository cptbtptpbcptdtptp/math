---
question_id: Q-2024-BEBRAS-AU-R1-06
paper_id: PAPER-2024-BEBRAS-AU-R1-MP
question_no: 6
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R1低段(Year 3-4)·Umbrella
source_label: 2024澳大利亚Bebras·R1低段(Y3-4)·Umbrella
domain: 03-geometry-spatial
skill_id: G1-03-03
archetype: 环形花纹顺序旋转不变性与侧视匹配(安娜的雨伞)
knowledge_points: [从俯视图转为侧视图时逆时针顺序与从左到右一一对应, 排除镜像反转与相邻调换干扰项]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1170
reading_load: 低
cognitive_traps: [把俯视图的顺时针当成侧视图的从左到右，落入镜像反序陷阱误选D, 只看前3块花纹没核对第4、5块而误选B]
has_figure: true
figure_paths: [questions/03-geometry-spatial/assets/Q-2024-BEBRAS-AU-R1-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R1低段, 旋转不变性, 空间视图转换]
---

## 题干
安娜有一把漂亮的 10 瓣花纹雨伞，每瓣花纹都各不相同（上方是从正上方俯视的样子）。

下面四张从**侧面平视**拍摄的雨伞照片中（每次能看到连续的 5 瓣花纹），请问**哪一张**拍的是安娜的雨伞？

（英文原题：*This is Anna's umbrella. One of the four images below shows Anna's umbrella. Which one?*）

![安娜的花纹雨伞](./assets/Q-2024-BEBRAS-AU-R1-06.svg)

- (A) 雨伞 A   (B) 雨伞 B   (C) 雨伞 C   (D) 雨伞 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（从左到右 5 瓣依次为：细小点 $\rightarrow$ 大圆点 $\rightarrow$ 五角星 $\rightarrow$ 棋盘小方格 $\rightarrow$ 粗横条纹）
- **严谨验算**：**空间视图转化法则**：站在雨伞侧面平视时，正对着你从**左到右**看到的连续 5 瓣，正好对应俯视图里沿**逆时针方向**连续的 5 瓣！
  将安娜雨伞的 10 瓣按**逆时针**依次编号 `1..10`：
  `1细密小点 → 2大圆点 → 3五角星 → 4棋盘小格 → 5粗横条 → 6斜细条 → 7大圆环 → 8稀疏方块 → 9空心三角 → 10纯棕色`。
  逐一核对四个选项（从左到右 5 瓣）：
  - (A) `5粗横条 → 4棋盘小格 → 2大圆点 → 10纯棕 → 8方块`：不是连续顺序，排除；
  - (B) `6斜细条 → 7大圆环 → 8方块 → 10纯棕 → 9三角`：最后两瓣 `9` 和 `10` 顺序颠倒，排除；
  - (C) `1细密小点 → 2大圆点 → 3五角星 → 4棋盘小格 → 5粗横条`：严格吻合逆时针连续 5 瓣 `1-2-3-4-5`，**完全正确**！
  - (D) `4棋盘小格 → 3五角星 → 2大圆点 → 1细小点 → 10纯棕`：这是**顺时针**反序（左右镜像），排除。
  故唯一正确答案为 **`(C)`**。
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R1 Middle Primary (2023-CH-01 Umbrella): Answer = C (panels 1-2-3-4-5 in counter-clockwise order).

## CPA 三阶启发锦囊
1. **锦囊 1（定方向）**：想象自己站在雨伞的边上往伞顶看，你眼睛从左往右扫过去，在俯视图上其实是沿着**逆时针**一瓣一瓣转的哦！
2. **锦囊 2（盯紧五角星）**：找最有特点的“五角星”！在俯视图上逆时针看，五角星左边是“大圆点”，右边是“棋盘小方格”，再右边是“粗横条纹”。
3. **锦囊 3（逐个排伪）**：(D) 把顺序完全写反了；(B) 末尾纯棕色和三角形换了位子；只有 (C) 从左到右 `细小点→大圆点→五角星→棋盘格→粗横条` 严丝合缝！

---
question_id: Q-2024-BEBRAS-AU-R2-06
paper_id: PAPER-2024-BEBRAS-AU-R2-MP
question_no: 6
quality_tier: S
provenance: 2024澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Walking Logs
source_label: 2024澳大利亚Bebras·R2低段(Y3-4)·Walking Logs
domain: 08-measurement-life
skill_id: G1-08-01
archetype: 行进视角转身左右互换与沿途拍景(温蒂散步拍照)
knowledge_points: [根据行进方向动态确定自身左手边与右手边, 面朝南和面朝西时的左右方位转换]
grade_band: [G1下, G2上]
difficulty_star: 3★
difficulty_score: 1180
reading_load: 中
cognitive_traps: [面朝下(南)走时忘记左右互换，把左手边的房子错当成右手边误选B或D, 在最后一个红圈面朝左(西)走时把右手边(上方)的树错看成左手边]
has_figure: true
figure_paths: [questions/08-measurement-life/assets/Q-2024-BEBRAS-AU-R2-06.svg]
verified_status: official_and_verified
answer_source: 官方AMT解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, R2低段, 自身左右辨析, 空间视角]
---

## 题干
温蒂沿着图中的白色小路从箭头处出发一直走到终点，途中在 **3 个红底白圈**的位置停下来，分别面向**正前方**拍了一张照片。

每张照片正好拍下她**正前方那一格小路**以及**紧挨着那一格小路左手边和右手边**的景物（小房子、绿树或空草地）。

请问温蒂按顺序拍下的 3 张照片是哪一组？

（英文原题：*Wendy stopped 3 times (at the white circles) to take photographs of the path ahead. Each photograph shows the square directly in front of Wendy, and the objects to either side of that square. Select which 3 photographs were taken by Wendy.*）

![温蒂散步路线与三张照片选项](./assets/Q-2024-BEBRAS-AU-R2-06.svg)

- (A) 照片组 A   (B) 照片组 B   (C) 照片组 C   (D) 照片组 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(C)`（图1：左空右房；图2：左房右树；图3：左空右树）
- **严谨验算**：沿着白色小路从箭头（向右）出发，依次确定温蒂到达 3 个红圈时的**面朝方向**以及**正前方那一格的左/右景物**：
  1. **第 1 个红圈（左中）**：温蒂正**面朝上（北）**走。正前方 1 格的左手边（西）是空草地，右手边（东）是**小房子** $\Rightarrow$ **`[空 | 房]`**（排除 A）；
  2. **第 2 个红圈（右中）**：温蒂绕过上方弯道后正**面朝下（南）**走！注意**面朝下时左右反转**：你的左手指向地图右边（东），右手指向地图左边（西）！正前方 1 格的左手边（东）是**小房子**，右手边（西）是**绿树** $\Rightarrow$ **`[房 | 树]`**（排除 B、D）；
  3. **第 3 个红圈（左下）**：温蒂拐弯后正**面朝左（西）**走。此时左手朝下（南）是空草地，右手朝上（北）是**绿树** $\Rightarrow$ **`[空 | 树]`**。
  三张照片依次为 `[空|房]、[房|树]、[空|树]`，唯一吻合的是 **`(C)`**！
- **官方/课堂原版解析留档**：2024 AMT Bebras AU R2 Middle Primary (2023-JP-03a Walking Logs): Answer = C (Photo 1: facing N -> house on right; Photo 2: facing S -> house on left, tree on right; Photo 3: facing W -> tree on right).

## CPA 三阶启发锦囊
1. **锦囊 1（找准拍照那一格）**：温蒂拍的不是脚下这格，而是**正前方下一步**的左右两侧哦！先顺着白路标出温蒂在 3 个红圈分别是朝上、朝下还是朝左走。
2. **锦囊 2（转身转书本法）**：走到第 2 个红圈时温蒂**面朝下**！千万别按屏幕左右看，可以把脑袋假想转个身面朝下：此时你的左手在屏幕右边（是房子！），右手在屏幕左边（是树！）
3. **锦囊 3（核对第 2 张秒杀）**：光是第 2 张照片必须是“左房右树”，就已经把 (B) 和 (D) 踢出局啦！再验第 1 张“左空右房”和第 3 张“左空右树”，完美选 (C)！

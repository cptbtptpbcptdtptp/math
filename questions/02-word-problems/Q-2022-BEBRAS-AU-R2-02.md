---
question_id: Q-2022-BEBRAS-AU-R2-02
paper_id: PAPER-2022-BEBRAS-AU-R2-MP
question_no: 2
quality_tier: S
provenance: 2022澳大利亚Bebras国际计算思维挑战赛·R2低段(Year 3-4)·Funny Filter
source_label: 2022澳大利亚Bebras·R2低段(Y3-4)·Funny Filter
domain: 02-word-problems
skill_id: G1-02-04
archetype: 多特征属性状态逆向还原(趣味照片滤镜)
knowledge_points: [识别未使用的滤镜对应特征保持不变, 逆向撤销已使用的两个滤镜还原原图]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 960
reading_load: 低
cognitive_traps: [忽略‘没用放大门牙滤镜，说明原图门牙本来就大’而误选小门牙的(C), 没仔细看(A)(B)少了胡须]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2022-BEBRAS-AU-R2-02.svg]
verified_status: official_and_verified
answer_source: 官方AMT 2022 Solutions Guide解析与Python独立程序双盲核验一致
related_archetype_ids: []
recall_tags: [Bebras真题, 澳大利亚AMT, 2022R2, 逆向还原, 属性状态]
---

## 题干
一款拍照软件有 4 种趣味滤镜，每种滤镜会改变小海狸照片上的一个特征：**去掉胡须**、**放大门牙**、**涂上腮红**、**变瘦脸型**（见图上方说明）。

小海狸给一张原照片先后用了**【涂上腮红】**和**【变瘦脸型】**这两种滤镜后，照片变成了中间橙框里的样子。请问**原来的照片**可能是下面哪一张？

（英文原题：*After Little Beaver applied the two filters 'apply blush' and 'reshape face' on a photo, the photo looks like the middle image. What might the original photo look like?*）

![四种趣味照片滤镜与原图选项](./assets/Q-2022-BEBRAS-AU-R2-02.svg)

- (A) 照片 A
- (B) 照片 B
- (C) 照片 C
- (D) 照片 D

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（圆脸、无腮红、**有胡须、大门牙**）
- **严谨验算**：逐一分析 4 个面部特征的变化：
  1. 最终照片状态：`有胡须`、`大门牙`、`有腮红`、`瘦脸`；
  2. 只用了【涂上腮红】和【变瘦脸型】，把这两个效果**倒回去撤销**：去掉腮红 $\rightarrow$ `无腮红`，脸型还原 $\rightarrow$ `圆脸`；
  3. 另外两个滤镜【去掉胡须】和【放大门牙】**根本没用过**，所以原图的胡须和门牙必须和最终照片一样：原来就有**胡须**（排除没胡须的 A、B），原来就是**大门牙**（排除小门牙的 A、C）！
  经 Python 状态转移穷举验证，4 张选项里唯一能变出目标照片的是 **`(D)`**。
- **官方解析留档**：2022 AMT Bebras AU R2 Middle Primary (Years 3+4 Easy, *Funny Filter*, Taiwan): Explanation text and 3-step reversal graphic confirm Option D (with whiskers & large teeth; note the PDF P13 top thumbnail had a print slip omitting whiskers, while P13 text explicitly rules out A, B, and C).

## CPA 三阶启发锦囊
1. **锦囊 1（审题破题）**：想想看，小海狸**只**改了“腮红”和“脸型”，**没有**动过胡须，也**没有**动过门牙！
2. **锦囊 2（画图追踪）**：先看最终照片：小海狸脸上**长着胡须**，而且没有“添胡须”的滤镜，说明原来就一定有胡须！把光秃秃没胡须的 (A) 和 (B) 直接淘汰！
3. **锦囊 3（收口检验）**：再看最终照片里的**两颗大门牙**：既然没用过“放大门牙”滤镜，那原图门牙本来就很大！对比 (C) 和 (D) 谁是大门牙？

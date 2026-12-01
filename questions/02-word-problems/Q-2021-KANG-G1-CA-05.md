---
question_id: Q-2021-KANG-G1-CA-05
paper_id: PAPER-2021-KANG-G1-CA
question_no: 5
quality_tier: S
provenance: 2021袋鼠数学(Math Kangaroo Canada)·Grade 1-2正赛·第5题(3分)
source_label: 2021袋鼠数学加拿大赛区(G1-G2)·第5题
domain: 02-word-problems
skill_id: G1-02-02
archetype: 剪折绕彩带断点数与段数间隔转化
knowledge_points: [一根绳子剪n处得n+1段, 沿剪切虚线从上到下有序数交点]
grade_band: [G1上, G1下]
difficulty_star: 2★
difficulty_score: 1000
reading_load: 低
cognitive_traps: [直接把剪刀穿过的11个交点当成段数误选C(11), 数弯折段时漏掉最上或最下两个端头]
has_figure: true
figure_paths: [questions/02-word-problems/assets/Q-2021-KANG-G1-CA-05-fig1.svg]
verified_status: official_and_verified
answer_source: 官方答案核验一致
related_archetype_ids: []
recall_tags: [袋鼠真题, 3分题, 剪绳子间隔模型, 段数等于刀数加1]
---

## 题干
小艾像下图这样，用剪刀沿着蓝色虚线一刀剪断了这根盘绕的彩带。请问剪完后一共有多少段彩带？

（英文原题：*Edmund cut a ribbon as shown in the picture. How many pieces of ribbon were there after the cut?*）

![沿虚线剪断盘绕彩带](./assets/Q-2021-KANG-G1-CA-05-fig1.svg)

- (A) 9
- (B) 10
- (C) 11
- (D) 12
- (E) 13

<!-- QUESTION_END_DELIMITER -->

> 以下答案、推导链与三阶锦囊在入库时一次性校验固化，后续批改、讲题与复盘直接读取复用，不重复重算改口。

## 标准答案与严谨推导
- **标准答案**：`(D)`（12 段）
- **严谨验算**：- **方法一（剪绳子间隔定理）**：原本是 **1 根**连续不断的彩带；顺着蓝色虚线从上到下逐一数出剪刀一共剪断了 **11 处**。每剪断 1 处就多出 1 段，因此总段数 $= 1 + 11 = \mathbf{12}$ 段！
- **方法二（左右分段点数）**：虚线左边有 1 个上端头 + 5 个左弯折环 = 6 段；虚线右边有 5 个右弯折环 + 1 个下端头 = 6 段；合起来 $6 + 6 = \mathbf{12}$ 段！故稳选 `(D)`。
- **官方/课堂原版解析留档**：CMKC 2021 Grade 1-2 Answer Key Q5 = D。

## CPA 三阶启发锦囊
1. **锦囊 1（审题圈词）**：这是一根连在一起的彩带，沿着蓝虚线一刀下去，问最后有**多少段**。
2. **锦囊 2（画图破案）**：先比划小规律：1 根绳剪 1 刀变 2 段，剪 2 刀变 3 段……顺着蓝虚线从上往下，每碰到彩带就点一个点记数！
3. **锦囊 3（列式总结）**：一共剪断了 11 处，`段数 = 剪断次数 + 1 = 11 + 1 = 12` 段（左 6 段 + 右 6 段也是 12），选 `(D)`！

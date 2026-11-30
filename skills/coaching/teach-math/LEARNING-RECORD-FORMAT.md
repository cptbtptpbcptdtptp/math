# 学习洞察记录格式 (Learning Record Format)

路径：`profile/learning-records/NNNN-<dash-case-slug>.md`（扫描目录最大四位序号加 1，如 `0001-queue-between-endpoints.md`）。

`Learning record` 是数学伴学中的架构决策记录（ADR）：只记录经过证据验证的认知跃迁、被纠正的典型误区或新确立的破题公理，用于精准计算下一步最近发展区（ZPD）。

## 模板

```markdown
---
status: active # active | superseded by LR-NNNN
date: YYYY-MM-DD
domain: 02-word-problems
skill_id: G1-02-02
archetype: 排队问题-已知左右序数求之间人数
---

# {简短标题：确立了什么理解或纠正了什么误区}

{1–3 句话：学通了什么核心机制（或暴露了什么前置边界），以及这对后续出题和教学意味着什么。}

- **证据 (Evidence)**：{通过哪道真题独立画图解出，或在 Grill 中如何回答反例验证。}
- **后续影响 (Implications)**：{解锁了哪一层级（如升入 L3 盲盒建模），或排除了哪类重复基础练习。}
```

## 何时写入

满足其一即写：(1) 独立完成了非平凡母题迁移；(2) 纠正了一个曾导致丢分的错误直觉；(3) 调整了 `MISSION.md` 阶段策略。仅仅“听老师讲过一遍”绝不写入。若后续记录推翻或深化了旧记录，将旧记录标为 `superseded by LR-NNNN`，保留演进历史。

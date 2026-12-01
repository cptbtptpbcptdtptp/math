# Coaching Skills · 苏格拉底伴学与真题实战桶

管理对话流原生的章节启发精通（苏格拉底一问一答 + 全程内嵌视觉示意 + CR 查漏补缺）、日常心流真题打卡、集中真题脑暴模考、批改复盘与回炉裁决。

## Model-invoked

- [`ask-coach`](./ask-coach/SKILL.md) 按意图直达，宽泛开场一次读档给单层入口。
- [`daily-checkin`](./daily-checkin/SKILL.md) 一次召回 3+1+1 未见题，按到期错题绑定合格异卷题。
- [`teach-math`](./teach-math/SKILL.md) 定位首个未过的要点，零工具对话追问，再以闭卷题验收。
- [`mock-exam`](./mock-exam/SKILL.md) 恢复原卷槽位、前 60% 切片及计分，按状态筛选卷单，长卷按槽位分段读取。
- [`review-work`](./review-work/SKILL.md) 对证据判卷，记录可重放回执，并按错题 ID 绑定校内首错复测。
- [`craft-problems`](./craft-problems/SKILL.md) 轻轨即时反例，重轨校验并登记正式变式。

统一入口为 `python3 scripts/coach-tool.py`。课堂作答证据由教练收集，已做去重、异卷资格和判卷存档由 CLI 执行。

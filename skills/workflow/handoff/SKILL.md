---
name: handoff
description: 自动保存未完待续的学习进度书签以便下次或新窗口无缝接力。当小朋友或家长说“先到这/去吃饭了/下次继续”、任务中断半途、或单次对话轮次过长跨越阶段边界时自动使用。
---

# 未完成进度书签

暂停教学、追问或做题时，使用 `python3 scripts/coach-tool.py handoff --set --stdin`。若本会话已读过书签，保存时附加 `--expected-revision <读到的版本>`，读到空书签时传 `null`。遇到 `STATE_CONFLICT` 先重新展示当前进度。书签写清停在哪一步、已过的 `Ck`、下一问和续接技能。已落盘内容用相对路径，未作答题用题号。

开场保存同次 `read_profile` 返回的正文和 `handoff_revision`。用户明确选续接时用 `handoff --consume --expected-revision <展示时的版本>`，明确跳过时将 `--consume` 换为 `--skip`。交卷消费书签时传 `consume_handoff: true` 和同一版本的 `expected_handoff_revision`。回执若为 `handoff_cleared: false`，重新展示当前书签，请用户选择。

写、取、跳过都由 CLI 在 `profile/.write.lock` 下完成。恢复时按提交时的书签内容判断是否消费，保留后来写入的书签。暂停后直接向孩子说明进度已保存。

#!/usr/bin/env python3
"""Acceptance tests against disposable copies of the repository."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from datetime import date, timedelta
from decimal import Decimal
from io import StringIO
import json
from math import ceil
import os
from pathlib import Path
import re
import runpy
import shutil
from statistics import median
import subprocess
import sys
import tempfile
from time import perf_counter

REPO = Path(__file__).resolve().parent.parent
TOOL = "scripts/coach-tool.py"
DAY = "2026-12-01"
HISTORY = "profile/practice-history.jsonl"
STATUS = "profile/skill-tree-status.md"
OVERVIEW = "profile/student-overview.md"
LEDGER = "profile/mistake-memory-ledger.md"
HANDOFF = "profile/session-handoff.md"
JOURNAL = "profile/event-journal.jsonl"
PRIOR = ["G1-02-02", "G1-02-03", "G1-01-03"]
BANK = {q["id"]: q for q in map(json.loads, (REPO / "questions/INDEX.jsonl").read_text().splitlines())}


def assert_eq(actual, expected):
    assert actual == expected, f"expected {expected!r}, got {actual!r}"


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*")
            if p.is_file() and p.name != ".write.lock"}


def assert_snapshot(actual, expected):
    differences = sorted(path for path in actual.keys() | expected.keys()
                         if actual.get(path) != expected.get(path))
    assert not differences, f"files differ: {differences}"


def cli(root, *args, status=0, code=None, stdin=None, measured=False):
    start = perf_counter()
    process = subprocess.run([sys.executable, str(root / TOOL), *args], cwd=root, text=True,
                             input=stdin, capture_output=True, check=False)
    wall = (perf_counter() - start) * 1000
    answer = json.loads(process.stdout)
    assert_eq(set(answer), {"v", "ok", "cmd", "elapsed_ms", "data", "error"})
    assert_eq(answer["v"], "1.0")
    assert process.returncode == status, (args, process.returncode, answer)
    assert_eq(answer["ok"], status == 0)
    assert_eq(answer["cmd"], args[0])
    if code:
        assert_eq(answer["error"]["code"], code)
    assert isinstance(answer["elapsed_ms"], (int, float)) and answer["elapsed_ms"] >= 0
    if measured:
        return answer["elapsed_ms"], wall
    return answer["data"] if status == 0 else answer["error"]


def state(root, skill):
    return cli(root, "read_skill", skill)


def active_build(root):
    cache = root / ".cache/coach"
    return cache / "builds" / (cache / "CURRENT").read_text().strip()


def compiled(root, name):
    return json.loads((active_build(root) / (name + ".json")).read_text())


def write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def attempt(qid, *, result="pass", passed=(), failed=(), **fields):
    q = BANK[qid]
    return {"qid": qid, "skill_id": q["skill_id"], "star": int(q["star"][0]),
            "result": result, "independent": result == "pass", "hints_used": int(result == "hinted"),
            "recall_quality": {"pass": "pass_fluent", "fail": "fail_or_guessed",
                               "hinted": "hinted_self_solved", "unanswered": "fail_or_guessed"}[result],
            "demonstrated_cks": list(passed), "failed_cks": list(failed), **fields}


def event(name, *attempts, day=DAY, mode="micro_quiz", clear=True, mixed=False, **fields):
    return {"event_id": name, "date": day, "mode": mode, "attempts": list(attempts),
            "p0_p1_p2_clear": clear, "is_mixed_blind": mixed, **fields}


def record(root, payload, **expected):
    return cli(root, "record_result", "--stdin",
               stdin=json.dumps(payload, ensure_ascii=False), **expected)


def change_skill(root, sid, status, score, marks=None):
    text = (root / STATUS).read_text()
    pattern = rf"(?m)^\| `{sid}` \|[^\n]+"

    def update(match):
        row = match[0].split("|")
        row[3] = f" `{status}` "
        row[4] = f" `{score}%` "
        if marks is not None:
            row[5] = " `" + " ".join(f"C{i}{mark}" for i, mark in enumerate(marks, 1)) + "` "
        return "|".join(row)

    updated, count = re.subn(pattern, update, text)
    assert_eq(count, 1)
    write(root, STATUS, updated)


def restore_profile(root, files):
    shutil.rmtree(root / "profile")
    for rel, data in files.items():
        path = root / "profile" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def suite_one(root):
    result = cli(root, "compile", "--check")
    assert_eq(result["counts"], {"questions": len(BANK),
                                  "papers": len(list((root / "papers").glob("*/PAPER.md"))),
                                  "skills": 55})
    initial = active_build(root)
    assets = compiled(root, "skills")
    assert_eq(sum(s["is_preview_grade"] for s in assets.values()), 24)
    for sid in PRIOR + ["G1-06-04"]:
        probe = state(root, sid)["starter_probe"]
        assert_eq(probe["target_ck"], "C1")
        assert Path(probe["path"]).is_relative_to(root)
        assert probe["image_md"].startswith("![题目示意图](") and probe["path"] in probe["image_md"]
    preview = state(root, "G2-04-02")
    assert preview["is_preview_grade"] and preview["mastery_update"] == "preview_only"
    assert_eq(preview["checkpoints"], [])
    assert preview["first_unpassed_ck"] is None
    assert_eq(state(root, "G1-02-02")["unseen_inventory"]["5★"], 0)
    assert cli(root, "read_skill", "图形")["candidates"]
    cli(root, "read_skill", "不存在", status=2, code="NOT_FOUND")
    cli(root, "load_paper", "--slice", "bad", status=2, code="ARGUMENT_ERROR")

    path = "questions/02-word-problems/Q-2022-IHC-T-11.md"
    raw = (root / path).read_text()
    write(root, path, raw.replace("<!-- QUESTION_END_DELIMITER -->", ""))
    err = cli(root, "compile", "--check", status=2, code="VALIDATION_ERROR")
    assert path + ":" in err["message"] and "QUESTION_END_DELIMITER" in err["message"]
    assert_eq(active_build(root), initial)

    outside = root.parent / "outside.svg"
    outside.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
    symlink = root / "questions/02-word-problems/assets/escape.svg"
    symlink.symlink_to(outside)
    write(root, path, raw.replace("## 题干\n", "## 题干\n![spoiler](./assets/escape.svg)\n"))
    err = cli(root, "recall_qs", "--purpose", "topic", status=2, code="VALIDATION_ERROR")
    assert path + ":" in err["message"] and ":image:" in err["message"]
    symlink.unlink()
    outside.unlink()
    write(root, path, raw)
    cli(root, "read_skill", PRIOR[0])
    assert active_build(root) != initial
    paper = root / "papers/PAPER-2023-YMO-34-G1-PRELIM/PAPER.md"
    original = paper.read_text()
    stat = paper.stat()
    previous = active_build(root)
    paper.write_text(original.replace("suggested_minutes: 65", "suggested_minutes: 66"))
    os.utime(paper, ns=(stat.st_atime_ns, stat.st_mtime_ns))
    updated = cli(root, "load_paper", "PAPER-2023-YMO-34-G1-PRELIM")
    assert_eq(updated["suggested_minutes"], 66)
    assert active_build(root) != previous
    assert len(list((active_build(root).parent).iterdir())) <= 3
    card = root / BANK["Q-2023-YMO-34-P-01"]["path"]
    old_fingerprint = compiled(root, "manifest")["document_sha256"]
    original = card.read_bytes()
    stamp = card.stat()
    assert b"128" in original
    card.write_bytes(original.replace(b"128", b"129"))
    os.utime(card, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
    fresh = cli(root, "load_paper", "PAPER-2023-YMO-34-G1-PRELIM")["slots"][0]
    assert "129" in fresh["question"]["stem_md"] and "128" not in fresh["question"]["stem_md"]
    assert compiled(root, "manifest")["document_sha256"] != old_fingerprint

    ledger = (root / LEDGER).read_text()
    ghost = ("```markdown\n| 错题档案ID | 领域 | 母题 | 首错 | 错因 | 阶段 | S | 上次 | 下次 | 路径 |\n"
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
             "| M-20000101-01 | 02 | 随例 | Q-2022-IHC-T-11 | R2 | 待突破 | 1 | "
             "2000-01-01 | 2000-01-02 | — |\n```\n")
    write(root, LEDGER, ledger + "\n" + ghost)
    profile = cli(root, "read_profile", "--as-of", DAY)
    assert_eq([x["skill_id"] for x in profile["top3"]], PRIOR)
    assert_eq(profile["due_mistakes"], [])
    assert assets["G1-02-04"]["is_core_competition"]
    assert assets["G1-07-01"]["is_core_competition"]
    assert_eq([r["coach_priority_rank"] for r in profile["top3"]], [1, 2, 3])
    write(root, "MISSION.md", (root / "MISSION.md").read_text().replace("小学一年级", "小学二年级"))
    assert "小学二年级" in cli(root, "read_profile", "--as-of", DAY)["baseline"]["mission_learner_md"]

    change_skill(root, PRIOR[0], "🌱 入门", 50, "✓✓✓--")
    skill = state(root, PRIOR[0])
    assert_eq(skill["first_unpassed_ck"], "C4")
    assert skill["starter_probe"] is None
    for sid, data in assets.items():
        if not data["is_preview_grade"]:
            change_skill(root, sid, "🔧 熟练", 65)
    for sid in (PRIOR[0], "G1-06-04", "G1-07-03"):
        change_skill(root, sid, "🟡 待实测", 20)
    recommendations = cli(root, "read_profile", "--as-of", "2026-12-13")["top3"]
    assert_eq(recommendations[0]["coach_priority_rank"], 4)
    assert any(r["skill_id"] == "G1-06-04" and r["priority"] == "P3" for r in recommendations)
    later = cli(root, "read_profile", "--as-of", "2026-12-14")["top3"]
    assert all(r["priority"] != "P3" for r in later)


def suite_two(root):
    pid = "PAPER-2023-YMO-34-G1-PRELIM"
    result = cli(root, "load_paper", pid)
    assert_eq(result["total_original_slots"], 20)
    assert_eq(len(result["slots"]), 20)
    reused = [s["display_no"] for s in result["slots"] if s["state"] == "exact_reuse"]
    assert_eq(reused, ["9", "12", "14"])
    papers = compiled(root, "papers")
    for paper_id, no in (("PAPER-2020-YMO-30-G1-FINAL", "8"), ("PAPER-2020-YMO-29-G1-FINAL", "9"),
                         ("PAPER-2024-IHC-G1-TRAIN-B", "55")):
        slot = next(s for s in papers[paper_id]["slots"] if s["display_no"] == no)
        assert_eq(slot["state"], "variant_only")
        assert slot["canonical_qid"] is None
        assert_eq(cli(root, "load_paper", paper_id)["slots"], [])
    missing = cli(root, "load_paper", "PAPER-2021-IHC-G1-TRAIN-A")
    assert "9" in missing["missing_question_nos"]
    assert_eq(missing["slots"], [])
    partial = cli(root, "load_paper", "PAPER-2021-IHC-G1-TRAIN-A", "--allow-partial")
    assert partial["slots"] and all(s["display_no"] != "9" for s in partial["slots"])
    pages = []
    for start in range(1, 51, 10):
        page = cli(root, "load_paper", "PAPER-2021-IHC-G1-TRAIN-A", "--allow-partial",
                   "--start-slot", str(start), "--end-slot", str(start + 9))
        assert_eq(page["slice_question_points"], partial["slice_question_points"])
        pages.extend(page["slots"])
    assert_eq(pages, partial["slots"])
    assert_eq(len(pages), 48)
    assert all(set(s["question"]) == {"skill_id", "star", "stem_md"} for s in pages)
    for paper_id, first, last in (("PAPER-2020-IHC-SUMMER-TEAM-AC", "A01", "C10"),
                                  ("PAPER-2021-IHC-SUMMER-TEAM-DF", "31", "60"),
                                  ("PAPER-2024-IHC-G1-TRAIN-B", "51", "100")):
        slots = papers[paper_id]["slots"]
        assert_eq((slots[0]["display_no"], slots[-1]["display_no"]), (first, last))
    qid = next(s["canonical_qid"] for s in result["slots"] if s["display_no"] == "9")
    write(root, HISTORY, json.dumps({"date": DAY, "qid": qid, "result": "pass"}) + "\n")
    seen = cli(root, "load_paper", pid, "--slice", "first60")
    assert_eq(seen["slots"], [])
    assert_eq(seen["slice_diagnostics"]["seen_question_nos"], ["9"])

    rel = f"papers/{pid}/PAPER.md"
    raw = (root / rel).read_text()
    last = "Q-2023-YMO-34-P-20"
    lines = raw.splitlines()
    index = next(i for i, row in enumerate(lines) if row.startswith("| 20 |") and last in row)
    lines[index] = lines[index][:-1] + " `Q-2022-IHC-T-11` |"
    write(root, rel, "\n".join(lines) + "\n")
    err = cli(root, "compile", "--check", status=2, code="VALIDATION_ERROR")
    assert f"{rel}:{index+1}:slots:" in err["message"]


def suite_three(root):
    score_rules = load_module(root)["declared_points"]
    numbers = ["1", "2", "3"]
    assert_eq(score_rules("full_score: 12", numbers, {}, "test"), {})
    assert_eq(score_rules("## 第一部分：3 分题（第 1–2 题）\n## 第二部分：4 分题\n### 第 3 题",
                          numbers, {}, "test"), {"1": 3, "2": 3, "3": 4})
    assert_eq(score_rules("### 第 2 题（4分）", numbers, {}, "test"), {"2": 4})
    assert_eq(score_rules("- **题型与计分**：每题 4 分", numbers, {}, "test"), dict.fromkeys(numbers, 4))
    variants = (("PAPER-2019-KANG-G1-CA", "13", 17.0, "fixed"),
                ("PAPER-2020-KANG-G1-CA", "13", 17.0, "fixed"),
                ("PAPER-2021-KANG-G1-CA", "13", 16.75, "proportional"),
                ("PAPER-2025-KANG-G1-FELIX", "11", 13.75, "proportional"))
    for pid, wrong_slot, score, mode in variants:
        data = cli(root, "load_paper", pid, "--outcomes", json.dumps({wrong_slot: "wrong", "1": "unanswered"}))
        assert_eq(data["exam_score"], score)
        assert_eq(data["scoring_rule"]["wrong_penalty_mode"], mode)
        assert_eq(sum(s["points"] for s in data["slots"]) + data["base_points"], data["original_full_score"])
        cut = cli(root, "load_paper", pid, "--slice", "first60", "--outcomes", '{"1":"correct"}')
        assert_eq(len(cut["slots"]), ceil(data["total_original_slots"] * 0.6))
        assert_eq(cut["slice_question_points"], sum(s["points"] for s in cut["slots"]))
        assert_eq(cut["original_full_score"], data["original_full_score"])
        assert_eq(cut["exam_score"], cut["base_points"] + cut["slots"][0]["points"])
    for pid in ("PAPER-2024-BEBRAS-AU-R1-MP", "PAPER-2006-2013-KANG-G1-ARCHIVE"):
        data = cli(root, "load_paper", pid)
        assert_eq(data["collection_kind"], "curated_selection")
        cli(root, "load_paper", pid, "--slice", "first60", status=2, code="VALIDATION_ERROR")
    filtered = cli(root, "list_papers", "--competition", "KANG", "--grade", "G1")
    assert filtered["papers"] and all("KANG" in p["paper_id"] for p in filtered["papers"])
    compact = cli(root, "list_papers")["papers"]
    full = cli(root, "list_papers", "--full")["papers"]
    assert_eq([p["paper_id"] for p in compact], [p["paper_id"] for p in full])
    assert len(json.dumps(compact, ensure_ascii=False).encode()) < len(json.dumps(full, ensure_ascii=False).encode()) / 2
    assert_eq(cli(root, "list_papers", "--status", "partial")["papers"],
              [p for p in compact if p["status"] == "partial"])
    for year in (2023, 2024, 2025):
        pid = f"PAPER-{year}-KANG-G1-FELIX"
        whole = cli(root, "load_paper", pid)
        assert_eq([s["points"] for s in whole["slots"]], [3]*5 + [4]*5 + [5]*5)
        cut = cli(root, "load_paper", pid, "--slice", "first60", "--outcomes", '{"1":"correct"}')
        assert_eq([s["points"] for s in cut["slots"]], [3]*5 + [4]*4)
        assert_eq((cut["slice_question_points"], cut["exam_score"]), (31, 18))
        slots = [s["canonical_qid"] for s in whole["slots"]]
        a = event(f"felix-{year}", attempt(slots[0]), mode="full_paper", paper_id=pid, slice="first60")
        applied = record(root, a)
        assert_eq(applied["exam_score"], 18)
        outcomes = '{"1":"wrong","6":"wrong","11":"wrong"}'
        assert_eq(cli(root, "load_paper", pid, "--outcomes", outcomes)["exam_score"], 12)
        wrong = [attempt(slots[n], result="fail") for n in (0, 5, 10)]
        assert_eq(record(root, event(f"penalty-{year}", *wrong, mode="full_paper", paper_id=pid))["exam_score"], 12)
        saved = snapshot(root / "profile")
        assert_eq(record(root, a), {**applied, "replayed": True})
        assert_snapshot(snapshot(root / "profile"), saved)


def pick(skill, star, exclude=()):
    return next(q["id"] for q in BANK.values()
                if q["skill_id"] == skill and q["star"] == f"{star}★" and q["id"] not in exclude)


def suite_four(root):
    initial = snapshot(root / "profile")
    sid = "G1-02-01"
    q1 = pick(sid, 1)
    q2 = pick(sid, 2)
    q3 = pick(sid, 3)
    other1 = pick(sid, 1, [q1])
    other3 = pick(sid, 3, [q3])
    all_cks = ["C1", "C2", "C3", "C4"]
    batch = (attempt(q1, passed=all_cks), attempt(q2), attempt(q3))
    score = record(root, event("same-day", *batch))["skill_updates"][sid]
    assert_eq((score["status"], score["score"]), ("🔧 熟练", 85))
    assert (root / f"profile/learning-records/{DAY}-{sid}.md").is_file()
    skill_text = (root / STATUS).read_text()
    assert "680 / 3100" in skill_text and "G1-02-01` |" in skill_text and "33.0%" in skill_text
    overview = (root / OVERVIEW).read_text()
    assert "21.9%" in overview and "33.0%" in overview and "核心症结判断" in overview

    after = "2026-12-02"
    five = install_variant(root, q2, 1, ["C4"], star=5)
    reprint = pick(sid, 2, [q2])
    overrides = root / "scripts/paper_slot_overrides.json"
    config = json.loads(overrides.read_text())
    config["exact_reprints"].append({"qids": [q2, reprint], "evidence": "测试用同题重印关系"})
    overrides.write_text(json.dumps(config))
    for label, att in (("repeated", attempt(q2, passed=["C4"])),
                       ("exact-reprint", attempt(reprint, passed=["C4"])), ("five-star", five)):
        denied = record(root, event(label, att, day=after, mode="daily_checkin", mixed=True))["skill_updates"][sid]
        assert_eq((denied["status"], denied["qualifying_cn_stars"]), ("🔧 熟练", []))
    one = record(root, event("one-star", attempt(other1, passed=["C4"]), day=after,
                             mode="daily_checkin", mixed=True))["skill_updates"][sid]
    assert_eq((one["status"], one["score"]), ("🔧 熟练", 85))

    # Retain dated evidence from the quiz and use a new two-star CN question.
    other2 = pick(sid, 2, [q2, reprint])
    precise = record(root, event("two-star-cn", attempt(other2, passed=["C4"]), attempt(other3, passed=["C1"]),
                                  day=after, mode="daily_checkin", mixed=True))["skill_updates"][sid]
    assert_eq((precise["status"], precise["score"], precise["qualifying_cn_stars"]),
              ("🌟 精通", 90, [2]))
    raise_score = record(root, event("three-star-cn", attempt(q3, passed=["C4"]),
                                     day=after, mode="daily_checkin"))["skill_updates"][sid]
    assert_eq((raise_score["status"], raise_score["score"]), ("🌟 精通", 95))
    stay = record(root, event("keep-mastered", attempt(q1), mode="topic_exam",
                               day=after))["skill_updates"][sid]
    assert_eq((stay["status"], stay["score"]), ("🌟 精通", 95))
    collapse = record(root, event("mastered-failure", attempt(q1, result="fail", failed=["C3"]),
                                   day=after))["skill_updates"][sid]
    assert_eq((collapse["status"], collapse["score"]), ("⚠️ 需回炉", 95))
    short_fix = record(root, event("brief-fix", attempt(q1, passed=["C3"]), day=after))["skill_updates"][sid]
    assert_eq((short_fix["status"], short_fix["score"], short_fix["checks"]["C3"]), ("⚠️ 需回炉", 95, "✓"))
    repair = record(root, event("enough-fix", *batch, day=after))["skill_updates"][sid]
    assert_eq((repair["status"], repair["score"]), ("🔧 熟练", 85))

    restore_profile(root, initial)
    fallback = record(root, event("cr-open", *batch, clear=False))["skill_updates"][sid]
    assert_eq((fallback["status"], fallback["score"]), ("🌱 入门", 55))
    fail = record(root, event("starter-failure", attempt(q1, result="fail", failed=["C2"])))["skill_updates"][sid]
    assert_eq((fail["status"], fail["score"]), ("⚠️ 需回炉", 55))
    before = snapshot(root / "profile")
    record(root, event("forged", {**attempt(q1), "skill_id": PRIOR[0]}),
           status=2, code="SKILL_MISMATCH")
    record(root, event("forged-star", {**attempt(q1), "star": 5}), status=2, code="SKILL_MISMATCH")
    record(root, event("contradiction", attempt(q1, result="hinted", hints_used=0)),
           status=2, code="VALIDATION_ERROR")
    assert_snapshot(snapshot(root / "profile"), before)
    no_study = record(root, event("no-date-evidence", attempt(pick("G1-05-01", 2),
                      passed=all_cks), day=after, mode="daily_checkin", mixed=True))["skill_updates"]["G1-05-01"]
    assert_eq(no_study["status"], "🌱 入门")
    assert_eq(no_study["prior_study_dates"], [])
    preview_id = pick("G2-04-02", 3)
    before = snapshot(root / "profile")
    bank_preview = record(root, event("preview-only", attempt(preview_id, result="fail")))
    assert_eq(bank_preview["mistake_updates"], [])
    inline_preview = {"qid": "inline-daily", "skill_id": "G2-04-02", "result": "fail",
                      "independent": False, "hints_used": 0, "recall_quality": "fail_or_guessed"}
    assert_eq(record(root, event("preview-inline", inline_preview))["mistake_updates"], [])
    assert_eq([json.loads(line)["qid"] for line in (root / HISTORY).read_text().splitlines()[-2:]],
              [preview_id, "inline-daily"])
    current = snapshot(root / "profile")
    for unchanged in (STATUS, OVERVIEW, LEDGER):
        key = unchanged.removeprefix("profile/")
        assert_eq(current[key], before[key])
    assert_eq(state(root, "G2-04-02")["unseen_inventory"]["3★"], 0)
    ordinary = {"qid": "inline-daily", "skill_id": PRIOR[0], "result": "fail",
                "independent": False, "hints_used": 0, "recall_quality": "fail_or_guessed",
                "failed_cks": ["C1"]}
    inline = record(root, event("inline-daily", ordinary, mode="inline-daily"))
    assert_eq(inline["skill_updates"], {})
    assert inline["mistake_updates"]
    mid = inline["mistake_updates"][0]["mistake_id"]
    assert "校内散题（题干未提供）" in (root / f"profile/mistakes/{mid}.md").read_text()
    assert_eq((root / STATUS).read_bytes(), current["skill-tree-status.md"])


def load_module(root):
    module = runpy.run_path(str(root / TOOL))
    return module["main"].__globals__


def install_variant(root, source, number, cks, *, inline_skill=None, star=2):
    sid = inline_skill or BANK[source]["skill_id"]
    qid = f"VAR-20261201-{number:02}"
    path = f"profile/variants/{qid}.md"
    write(root, path, f"""# 重轨验收变式

## 题干
有 {11 + 2 * number} 人排队，小圆排在正中间，小圆排第几？

<!-- QUESTION_END_DELIMITER -->

## 标准答案与严谨推导
去掉正中间一人，把剩余人数平分，每边 {5 + number} 人。答第 {6 + number}。

## CPA 三阶启发锦囊
用圆圈画两侧人数，再指出正中一人。
""")
    source_key = "source_mistake_id" if inline_skill else "source_qid"
    row = {"qid": qid, "skill_id": sid, "star": star, "path": path, source_key: source,
           "target_cks": list(cks), "source_group_ids": [f"SRC-TEST-TRACK-HEAVY-{number}"],
           "verification": "track_heavy_verified"}
    with (root / "profile/variants/INDEX.jsonl").open("a", encoding="utf-8") as index:
        index.write(json.dumps(row, ensure_ascii=False) + "\n")
    return {"qid": qid, "skill_id": sid, "star": star, "result": "pass",
            "independent": True, "hints_used": 0, "recall_quality": "pass_fluent",
            "demonstrated_cks": list(cks)}


def suite_five(root):
    cli(root, "compile", "--check")
    cli(root, "handoff", "--set", "--text", "旧书签 · 还有一题")
    revision = cli(root, "read_profile")["handoff_revision"]
    sid = "G1-02-01"
    batch = [attempt(pick(sid, i), passed=["C1", "C2", "C3", "C4"] if i == 1 else [])
             for i in (1, 2, 3)]
    batch.append(attempt("Q-2022-IHC-T-11", result="fail", failed=["C3"]))
    payload = event("crash-all-projections", *batch, consume_handoff=True, expected_handoff_revision=revision)
    initial = snapshot(root / "profile")
    record(root, payload)
    expected = snapshot(root / "profile")
    journal = json.loads((root / JOURNAL).read_text())
    targets = list(journal["computed_targets"])
    assert {HISTORY, LEDGER, STATUS, OVERVIEW, HANDOFF} <= set(targets)
    assert any("/learning-records/" in rel for rel in targets)
    assert any("/mistakes/" in rel for rel in targets)

    class InterruptedWrite(Exception):
        pass

    runner = load_module(root)
    atomic_write = runner["atomic_write"]
    for target in [JOURNAL, *targets]:
        restore_profile(root, initial)

        def write_then_stop(path, contents):
            atomic_write(path, contents)
            if path.relative_to(root).as_posix() == target:
                raise InterruptedWrite(target)

        runner["atomic_write"] = write_then_stop
        try:
            with redirect_stdout(StringIO()):
                runner["main"](["record_result", "--json", json.dumps(payload)])
        except InterruptedWrite as exc:
            assert_eq(str(exc), target)
        else:
            raise AssertionError(f"no interruption at {target}")
        finally:
            runner["atomic_write"] = atomic_write
        cli(root, "read_profile", "--as-of", DAY)
        assert_snapshot(snapshot(root / "profile"), expected)

    # Seed one legacy open mistake, then commit A and B as sequences 1 and 2.
    restore_profile(root, initial)
    source, retest = "Q-2022-IHC-T-11", "Q-2025-IHC-T-52"
    first = record(root, event("seed", attempt(source, result="fail", failed=["C3"])))
    mid = first["mistake_updates"][0]["mistake_id"]
    legacy = {k: re.sub(rb"(?m)^<!-- LAST_APPLIED_SEQ: \d+ -->\n?", b"", value)
              for k, value in snapshot(root / "profile").items()
              if k not in ("event-journal.jsonl", "practice-history.jsonl")}
    legacy["practice-history.jsonl"] = (json.dumps({"date": DAY, "qid": source, "result": "fail"}) + "\n").encode()
    restore_profile(root, legacy)
    variant = install_variant(root, source, 1, ["C3"])
    a = event("A", attempt(retest, passed=["C3"], mistake_id=mid), mode="retest",
              day="2026-12-02", consume_handoff=True, expected_handoff_revision=revision)
    b = event("B", {**variant, "mistake_id": mid, "recall_quality": "pass_slow"},
              mode="retest", day="2026-12-05")
    applied_a = record(root, a)
    assert_eq((applied_a["seq"], applied_a["mistake_updates"][0]["S_days"]), (1, 3))
    applied_b = record(root, b)
    assert_eq((applied_b["seq"], applied_b["mistake_updates"][0]["S_days"]), (2, 7))
    cli(root, "handoff", "--set", "--text", "较新的书签")
    complete = snapshot(root / "profile")
    assert_eq(record(root, a), {**applied_a, "replayed": True})
    assert_snapshot(snapshot(root / "profile"), complete)
    record(root, {**a, "mode": "topic_exam"}, status=3, code="EVENT_CONFLICT")
    assert_snapshot(snapshot(root / "profile"), complete)
    new_revision = cli(root, "read_profile")["handoff_revision"]
    cli(root, "handoff", "--set", "--text", "来自旧会话", "--expected-revision", revision,
        status=3, code="STATE_CONFLICT")
    for action in ("--consume", "--skip"):
        stale = cli(root, "handoff", action, "--expected-revision", revision)
        assert not stale["handoff_cleared"] and stale["handoff"] is None
        assert not cli(root, "handoff", action)["cleared"]
        assert_eq(cli(root, "read_profile")["handoff_revision"], new_revision)
    stale_result = record(root, event("stale-session", attempt(source), consume_handoff=True,
                                      expected_handoff_revision=revision))
    assert not stale_result["handoff_cleared"]
    assert_eq(cli(root, "handoff", "--consume", "--expected-revision", new_revision)["handoff"], "较新的书签")
    cli(root, "handoff", "--set", "--text", "可以跳过")
    skip_revision = cli(root, "read_profile")["handoff_revision"]
    assert cli(root, "handoff", "--skip", "--expected-revision", skip_revision)["cleared"]
    empty = cli(root, "read_profile", "--as-of", DAY)
    assert empty["handoff_revision"] is None and empty["handoff"] is None

    concurrent = [event(f"concurrent-{i}", attempt(pick("G1-05-01", i))) for i in (1, 2)]
    with ThreadPoolExecutor(max_workers=2) as pool:
        completed = list(pool.map(lambda payload: record(root, payload), concurrent))
    assert_eq(sorted(r["seq"] for r in completed), [4, 5])
    replayed = [json.loads(line)["seq"] for line in (root / JOURNAL).read_text().splitlines()]
    assert_eq(replayed, [1, 2, 3, 4, 5])


def suite_six(root):
    topic = cli(root, "recall_qs", "--purpose", "topic", "--skill-id", "G1-06-04", "--target-ck", "C1")
    assert "Q-2026-TRAIN-G1-CM-01" in [q["qid"] for q in topic["questions"]]
    first = cli(root, "recall_qs", "--purpose", "checkin", "--as-of", DAY)
    buckets = first["buckets"]
    assert_eq({key: len(value) for key, value in buckets.items()},
              {"consolidation": 3, "mixed_blind": 1, "challenge": 1})
    assert_eq(set(first["bucket_shortages"].values()), {0})
    qids = [item["qid"] for bucket in buckets.values() for item in bucket]
    assert_eq(len(set(qids)), 5)
    for bucket in buckets.values():
        for q in bucket:
            assert not ({"traps", "archetype", "answer_md", "cpa_md"} & q.keys())
            assert "QUESTION_END_DELIMITER" not in q["stem_md"]
            assert all(alt == "题目示意图" for alt in re.findall(r"!\[([^\]]*)\]", q["stem_md"]))
    none = cli(root, "recall_qs", "--purpose", "checkin", "--star", "5")
    assert_eq(none["bucket_shortages"], {"consolidation": 3, "mixed_blind": 1, "challenge": 1})
    selected = [attempt(qid, result="fail", failed=["C1"], error_axes=["R2"])
                if i == 0 else attempt(qid) for i, qid in enumerate(qids)]
    output = record(root, event("checkin", *selected, mode="daily_checkin", mixed=True))
    assert_eq(output["mistake_updates"][0]["S_days"], 1)
    assert (root / "profile/mistakes" / (output["mistake_updates"][0]["mistake_id"] + ".md")).is_file()
    next_checkin = cli(root, "recall_qs", "--purpose", "checkin", "--as-of", "2026-12-02")
    assert set(qids).isdisjoint(q["qid"] for group in next_checkin["buckets"].values() for q in group)

    coin = sorted(q["id"] for q in BANK.values() if q["paper"] == "A-2026-TRAIN-G1-COIN-MAZE")
    compiled_bank = compiled(root, "questions")
    assert_eq(len(coin), 6)
    assert all(compiled_bank[qid]["source_group_ids"] == ["SRC-A-2026-TRAIN-G1-COIN-MAZE"] for qid in coin)
    open_coin = record(root, event("coin", attempt(coin[0], result="fail", failed=["C1"])))
    coin_mid = open_coin["mistake_updates"][0]["mistake_id"]
    coin_retest = cli(root, "recall_qs", "--purpose", "retest", "--mistake-id", coin_mid, "--limit", "40")
    assert coin_retest["exact_archetype_shortage"]
    assert_eq(coin_retest["eligible_retest_candidates"], [])
    assert set(coin).isdisjoint(q["qid"] for q in coin_retest["supplemental_neighbors"])
    record(root, event("coin-same-source", attempt(coin[1], passed=["C1"], mistake_id=coin_mid),
                       mode="retest"), status=2, code="RETEST_INELIGIBLE")

    mirror, fold = "Q-2024-KANG-G1-06", "Q-2023-KANG-G1-07"
    mirror_fail = record(root, event("mirror", attempt(mirror, result="fail", failed=["C2"])))
    mirror_mid = mirror_fail["mistake_updates"][0]["mistake_id"]
    other = cli(root, "recall_qs", "--purpose", "retest", "--mistake-id", mirror_mid, "--limit", "50")
    assert fold in {q["qid"] for q in other["supplemental_neighbors"]}
    assert other["exact_archetype_shortage"]
    record(root, event("mirror-fold", attempt(fold, passed=["C3"], mistake_id=mirror_mid), mode="retest"),
           status=2, code="RETEST_INELIGIBLE")

    origin = "Q-2022-IHC-T-11"
    miss = record(root, event("head", attempt(origin, result="fail", failed=["C3"])))
    mid = miss["mistake_updates"][0]["mistake_id"]
    known = cli(root, "recall_qs", "--purpose", "retest", "--mistake-id", mid)
    assert "Q-2025-IHC-T-52" in {q["qid"] for q in known["eligible_retest_candidates"]}
    plan = [install_variant(root, origin, i, ["C3"]) for i in (1, 2, 3)]
    unrelated = install_variant(root, origin, 4, ["C1"])
    recalled = cli(root, "recall_qs", "--purpose", "retest", "--mistake-id", mid)
    eligible = {q["qid"] for q in recalled["eligible_retest_candidates"]}
    assert {q["qid"] for q in plan} <= eligible and unrelated["qid"] not in eligible
    answers = cli(root, "answers", "--qids", plan[0]["qid"] + "," + origin)
    assert_eq(len(answers["answers"]), 2)
    assert "标准答案与严谨推导" in answers["answers"][0]["answer_md"]
    assert "CPA 三阶启发锦囊" in answers["answers"][0]["cpa_md"]
    assert "answer_section_md" not in answers["answers"][0]
    after_fail = date.fromisoformat(DAY) + timedelta(days=1)
    for i, (variant, expected_days) in enumerate(zip(plan, [3, 8, 22]), 1):
        update = record(root, event(f"heavy-{i}", {**variant, "mistake_id": mid},
                                    mode="retest", day=after_fail.isoformat()))["mistake_updates"][0]
        assert_eq((update["mistake_id"], update["S_days"], update["fluent_streak"]),
                  (mid, expected_days, i))
        after_fail += timedelta(days=expected_days)
        assert_eq(update["next_review_date"], after_fail.isoformat())
    assert_eq(update["stage"], "内化归档")
    detail = (root / f"profile/mistakes/{mid}.md").read_text()
    assert_eq(detail.count("异卷复测"), 3)
    assert all(v["qid"] in detail for v in plan)
    profile = cli(root, "read_profile", "--as-of", after_fail.isoformat())
    assert mid not in {m["mistake_id"] for m in profile["due_mistakes"]}
    memory = load_module(root)["advance_memory"]
    assert_eq(memory(22, "内化归档", 3, "pass_fluent"), (62, "内化归档", 4))
    assert_eq(memory(7, "稳固", 2, "fail_or_guessed"), (1, "待突破", 0))
    assert_eq(memory(3, "稳固", 2, "hinted_self_solved"), (4, "看提示会", 0))
    assert_eq(memory(1, "看提示会", 2, "pass_slow"), (4, "初次掌握", 0))
    assert_eq(load_module(root)["round_half_up"](Decimal("2.5")), 3)
    guard = subprocess.run(["bash", str(root / "scripts/check-vault.sh")], cwd=root,
                           capture_output=True, text=True)
    assert guard.returncode == 0, guard.stdout + guard.stderr


def suite_inline_and_gate(root):
    sid = "G1-02-02"
    inline = {"qid": "inline-daily", "skill_id": sid, "failed_cks": ["C3"], "result": "fail",
              "independent": False, "hints_used": 0, "recall_quality": "fail_or_guessed"}
    pair = record(root, event("two-mistakes", {**inline, "stem_md": "排队题甲"},
                              {**inline, "stem_md": "排队题乙"}, mode="inline-daily"))
    mids = [m["mistake_id"] for m in pair["mistake_updates"]]
    assert len(set(mids)) == 2
    variants = [install_variant(root, mid, i, ["C3"], inline_skill=sid) for i, mid in enumerate(mids, 1)]
    due = cli(root, "recall_qs", "--purpose", "checkin", "--as-of", "2026-12-02")
    assert_eq({q["mistake_id"] for q in due["buckets"]["consolidation"] if "mistake_id" in q}, set(mids))
    for i, mid in enumerate(mids):
        retest = cli(root, "recall_qs", "--purpose", "retest", "--mistake-id", mid)
        assert_eq([q["qid"] for q in retest["eligible_retest_candidates"]], [variants[i]["qid"]])
        other = root / f"profile/mistakes/{mids[1-i]}.md"
        before = other.read_bytes()
        record(root, event(f"wrong-target-{i}", {**variants[i], "mistake_id": mids[1-i]}, mode="retest",
                           day="2026-12-02"), status=2, code="RETEST_INELIGIBLE")
        result = record(root, event(f"target-{i}", {**variants[i], "mistake_id": mid},
                                    mode="retest", day="2026-12-02"))
        assert_eq([(m["mistake_id"], m["S_days"]) for m in result["mistake_updates"]], [(mid, 3)])
        assert_eq(other.read_bytes(), before)

    def gate(*args, error=None):
        result = subprocess.run(["bash", "scripts/check-vault.sh", *args], cwd=root, text=True, capture_output=True)
        assert_eq(result.returncode, int(error is not None))
        if error:
            assert error in result.stdout, result.stdout

    gate()
    index = root / "profile/variants/INDEX.jsonl"
    published = index.read_bytes()
    build = active_build(root)
    candidate = root / "candidate.jsonl"
    rows = [json.loads(line) for line in published.splitlines()]
    for fields, error in [({"target_cks": ["C3", "C99"]}, "invalid metadata"),
                          ({"target_cks": ["C2"]}, "failed checkpoints"),
                          ({"skill_id": "G1-02-01"}, "invalid metadata"),
                          ({"source_group_ids": ["SRC-INLINE-" + mids[0]]}, "shares its original source")]:
        candidate.write_text(json.dumps({**rows[0], **fields}) + "\n" + json.dumps(rows[1]) + "\n")
        gate("--variant-index", str(candidate), error=error)
        assert_eq(index.read_bytes(), published)
        assert_eq(active_build(root), build)
    origin = {**rows[0], "source_qid": "Q-2026-TRAIN-G1-CM-01", "target_cks": ["C1"]}
    del origin["source_mistake_id"]
    candidate.write_text(json.dumps(origin) + "\n" + json.dumps(rows[1]) + "\n")
    gate("--variant-index", str(candidate), error="invalid metadata")
    origin.update(skill_id="G1-06-04", source_group_ids=["SRC-A-2026-TRAIN-G1-COIN-MAZE"])
    candidate.write_text(json.dumps(origin) + "\n" + json.dumps(rows[1]) + "\n")
    gate("--variant-index", str(candidate), error="shares its original source")
    assert_eq(index.read_bytes(), published)
    for directory in ("learning-records", "daily-logs"):
        rel = f"profile/{directory}/sample.PDF"
        write(root, rel, "test")
        gate(error=rel)
        (root / rel).unlink()
    gate()


def benchmark(root):
    cli(root, "compile", "--check")
    entries = {
        "compile": ("compile", "--check"),
        "read_profile": ("read_profile", "--as-of", DAY),
        "read_skill": ("read_skill", "排队"),
        "recall_qs": ("recall_qs", "--purpose", "checkin", "--as-of", DAY),
        "list_papers": ("list_papers", "--competition", "KANG"),
        "load_paper": ("load_paper", "PAPER-2025-KANG-G1-FELIX", "--slice", "first60"),
        "answers": ("answers", "--qids", "Q-2025-KANG-G1-01,Q-2024-KANG-G1-06"),
        "record_result": ("record_result", "--stdin"),
        "handoff": ("handoff", "--set", "--text", "benchmark"),
    }
    samples = {name: [] for name in entries}
    for _ in range(5):
        samples["compile"].append(cli(root, *entries["compile"], measured=True))
    for i in range(20):
        for name, command in entries.items():
            if name == "compile":
                continue
            stdin = None
            if name == "record_result":
                stdin = json.dumps(event(f"benchmark-{i}", attempt("Q-2025-KANG-G1-01"),
                                         mode="daily_checkin"))
            samples[name].append(cli(root, *command, stdin=stdin, measured=True))
    print("Warm benchmark (ms)       n   CLI p50  CLI p95  Wall p50  Wall p95", flush=True)
    slow = []
    for name, raw in samples.items():
        elapsed, wall = (sorted(column) for column in zip(*raw))
        p95 = ceil(len(elapsed) * 0.95) - 1
        print(f"{name:20} {len(raw):6} {median(elapsed):9.2f} {elapsed[p95]:8.2f} "
              f"{median(wall):9.2f} {wall[p95]:9.2f}", flush=True)
        if name not in ("compile", "record_result", "handoff") and elapsed[p95] >= 50:
            slow.append((name, elapsed[p95]))
    assert not slow, f"warm read p95 >= 50 ms: {slow}"


def copy_repo(destination, *, live_profile=False):
    excluded = [".git", ".cache", ".agents", "__pycache__", ".DS_Store", ".write.lock"]
    if not live_profile:
        excluded.append("profile")
    shutil.copytree(REPO, destination, symlinks=True,
                    ignore=shutil.ignore_patterns(*excluded))
    if not live_profile:
        shutil.copytree(REPO / "scripts/fixtures/coach-profile", destination / "profile")
        for probe in json.loads((REPO / "scripts/starter_probes.json").read_text())["probes"]:
            target = destination / probe["path"]
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / probe["path"], target)


def main():
    before = snapshot(REPO / "profile")
    suites = (suite_one, suite_two, suite_three, suite_four, suite_five, suite_six, suite_inline_and_gate)
    try:
        with tempfile.TemporaryDirectory(prefix="math-coach-test-") as work:
            live = Path(work).resolve() / "live-compatibility"
            copy_repo(live, live_profile=True)
            cli(live, "read_profile", "--as-of", DAY)
            cli(live, "recall_qs", "--purpose", "checkin", "--as-of", DAY)
            print("PASS live profile compatibility (disposable copy)", flush=True)
            shutil.rmtree(live)
            for i, suite in enumerate(suites, 1):
                root = Path(work).resolve() / f"suite-{i}"
                copy_repo(root)
                suite(root)
                print(f"PASS suite {i}", flush=True)
                shutil.rmtree(root)
            root = Path(work).resolve() / "benchmark"
            copy_repo(root)
            benchmark(root)
    finally:
        assert_snapshot(snapshot(REPO / "profile"), before)
    print(f"PASS all {len(suites)} suites; live profile bytes unchanged.")


if __name__ == "__main__":
    main()

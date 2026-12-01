#!/usr/bin/env python3
"""Compile the math vault and apply journaled coaching results."""

import argparse
from collections import Counter, defaultdict
from contextlib import contextmanager
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
from time import perf_counter, time_ns

REPO_ROOT = Path(__file__).resolve().parent.parent
CACHE = REPO_ROOT / ".cache/coach"
PROFILE = "profile/"
HISTORY = PROFILE + "practice-history.jsonl"
STATUS = PROFILE + "skill-tree-status.md"
OVERVIEW = PROFILE + "student-overview.md"
LEDGER = PROFILE + "mistake-memory-ledger.md"
HANDOFF = PROFILE + "session-handoff.md"
JOURNAL = PROFILE + "event-journal.jsonl"
VARIANTS = PROFILE + "variants/INDEX.jsonl"
SKILL_TREE = "reference/skill-tree.md"
QUESTION_INDEX = "questions/INDEX.jsonl"
PAPER_INDEX = "papers/INDEX.md"
PROBES = "scripts/starter_probes.json"
OVERRIDES = "scripts/paper_slot_overrides.json"
RETEST = "scripts/verified_retest_links.json"
BUILD_INPUTS = (QUESTION_INDEX, PAPER_INDEX, SKILL_TREE, PROBES, OVERRIDES, RETEST,
                "scripts/coach-tool.py")
PRIORITY_RANKS = {"G1-02-02": 1, "G1-02-03": 2, "G1-01-03": 3}

ANCHORS = ("## 题干", "<!-- QUESTION_END_DELIMITER -->", "## 标准答案与严谨推导",
           "## CPA 三阶启发锦囊")
IMAGE = re.compile(r"!\[([^\]\n]*)\]\((<[^>\n]+>|[^)\n]+)\)")
ANSWER_ASSET = re.compile(r"(?:answer|solution|答案|解析)", re.I)
QID = re.compile(r"\bQ-[A-Z0-9]+(?:-[A-Z0-9]+)+\b")
VAR_ID = re.compile(r"VAR-\d{8}-\d{2,}")
SKILL_ID = re.compile(r"G[12]-\d{2}-\d{2}")
MARKER = re.compile(r"(?m)^<!-- LAST_APPLIED_SEQ: (\d+) -->\n?")
STAGES = ("待突破", "看提示会", "初次掌握", "稳固", "内化归档")
LEVELS = ("🌟 精通", "🔧 熟练", "🌱 入门", "🟡 待实测", "⚪ 未解锁", "⚠️ 需回炉")
QUALITIES = {
    "pass": {"pass_fluent", "pass_slow"},
    "hinted": {"hinted_self_solved", "fail_or_guessed"},
    "fail": {"fail_or_guessed"},
    "unanswered": {"fail_or_guessed"},
}


class CoachError(Exception):
    def __init__(self, code, message, status=2, data=None):
        super().__init__(message)
        self.code = code
        self.status = status
        self.data = data


def require(condition, message, code="VALIDATION_ERROR", status=2):
    if not condition:
        raise CoachError(code, message, status)


def invalid(rel, line, field, message):
    raise CoachError("VALIDATION_ERROR", f"{rel}:{line}:{field}: {message}")


def read_text(rel, optional=False):
    try:
        return (REPO_ROOT / rel).read_text(encoding="utf-8")
    except FileNotFoundError:
        if optional:
            return ""
        invalid(rel, 1, "file", "missing file")
    except UnicodeError as exc:
        invalid(rel, 1, "encoding", str(exc))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_text(value, sort_keys=False):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=sort_keys,
                      allow_nan=False)


def read_json(rel):
    try:
        return json.loads(read_text(rel))
    except json.JSONDecodeError as exc:
        invalid(rel, exc.lineno, "json", exc.msg)


def json_rows(rel, optional=False):
    for line, raw in enumerate(read_text(rel, optional).splitlines(), 1):
        if raw.strip():
            try:
                row = json.loads(raw)
            except json.JSONDecodeError as exc:
                invalid(rel, line, "json", exc.msg)
            if not isinstance(row, dict):
                invalid(rel, line, "json", "expected an object")
            yield line, row


def fsync_dir(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix=".write-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as target:
            target.write(text)
            target.flush()
            os.fsync(target.fileno())
        os.replace(temp, path)
        fsync_dir(path.parent)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


@contextmanager
def file_lock(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def frontmatter(text, rel):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        invalid(rel, 1, "frontmatter", "missing frontmatter boundary")
    end = lines.index("---", 1)
    fields = {}
    locations = {}
    for line, raw in enumerate(lines[1:end], 2):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")):
            if not fields:
                invalid(rel, line, "frontmatter", "unattached continuation")
            continue
        match = re.fullmatch(r"([A-Za-z_][\w-]*):\s*(.*)", raw)
        if not match:
            invalid(rel, line, "frontmatter", "expected key: value")
        key, value = match.groups()
        if key in fields:
            invalid(rel, line, key, "duplicate field")
        fields[key] = value.strip()
        locations[key] = line
    return fields, locations


def scalar(value):
    if len(value) >= 2 and value[0] in "\"'" and value[-1] == value[0]:
        return value[1:-1]
    return value


def list_field(value, rel, line, field):
    if not (value.startswith("[") and value.endswith("]")):
        invalid(rel, line, field, "expected an inline list")
    return [scalar(item.strip()) for item in value[1:-1].split(",") if item.strip()]


def cells(line):
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip()[1:-1])]


def table_rows(text):
    """Yield rows only from Markdown tables with a header and separator."""
    lines = text.splitlines()
    headers = None
    for i, line in enumerate(lines):
        if not line.lstrip().startswith("|") or not line.rstrip().endswith("|"):
            headers = None
        elif i + 1 < len(lines) and re.fullmatch(r"[ |:\-]+", lines[i + 1].strip()):
            headers = cells(line)
        elif headers and not re.fullmatch(r"[ |:\-]+", line):
            yield i + 1, headers, cells(line)


def inside_asset(rel, allow_answer=False):
    path = REPO_ROOT / rel
    real = Path(os.path.realpath(path))
    try:
        parts = real.relative_to(REPO_ROOT).parts
    except ValueError:
        parts = ()
    question_asset = len(parts) >= 4 and parts[0] == "questions" and parts[2] == "assets"
    visual = len(parts) >= 3 and parts[:2] == ("profile", "visuals")
    return ((question_asset or visual) and path.suffix == real.suffix == ".svg"
            and real.is_file() and (allow_answer or not ANSWER_ASSET.search("/".join(parts))))


def asset_path(rel, line, path, *, allow_answer=False):
    if not inside_asset(path, allow_answer):
        invalid(rel, line, "image", f"missing, out-of-bounds, or answer asset: {path}")
    return os.path.realpath(REPO_ROOT / path)


def render_images(text, card, start_line, *, absolute, allow_answer=False):
    def replace(match):
        path = match[2].strip("<>")
        if not absolute:
            if Path(path).is_absolute():
                path = os.path.relpath(path, REPO_ROOT)
            else:
                path = os.path.normpath(str(Path(card).parent / path))
        lineno = start_line + text.count("\n", 0, match.start())
        resolved = asset_path(card, lineno, path, allow_answer=allow_answer)
        alt = match[1] if allow_answer else "题目示意图"
        target = resolved if absolute else path
        dest = f"<{target}>" if any(c.isspace() for c in target) else target
        return f"![{alt}]({dest})"

    if "![" in IMAGE.sub("", text) or re.search(r"<img\b", text, re.I):
        invalid(card, start_line, "image", "expected an inline Markdown SVG link")
    return IMAGE.sub(replace, text)


def card_sections(text, rel):
    lines = text.splitlines()
    positions = []
    for marker in ANCHORS:
        matches = [i for i, line in enumerate(lines) if line.rstrip() == marker]
        if len(matches) != 1:
            invalid(rel, (matches[-1] + 1 if matches else 1), marker, "expected one anchor")
        positions.append(matches[0])
    if positions != sorted(positions):
        invalid(rel, positions[0] + 1, "anchors", "anchors out of order")
    if not any(line.strip() for line in lines[positions[0] + 1:positions[1]]):
        invalid(rel, positions[0] + 1, "stem_md", "empty stem")
    return lines, positions


def checked_card_path(rel, qid, variant=False):
    parts = Path(rel).parts
    expected = ("profile", "variants") if variant else ("questions",)
    require(len(parts) == 3 and parts[:len(expected)] == expected
            and parts[-1] == qid + ".md" and ".." not in parts
            and Path(os.path.realpath(REPO_ROOT / rel)).parts == (REPO_ROOT / rel).parts,
            f"{rel}:1:path: invalid card path for {qid}")
    return rel


def compile_skills():
    skills = {}
    domain = None
    for line, raw in enumerate(read_text(SKILL_TREE).splitlines(), 1):
        header = re.match(r"^### \d\d .+? \(`([-\w]+)`\)", raw)
        if header:
            domain = header[1]
        match = re.match(r"^\|\s*`(G[12]-\d{2}-\d{2})`\s*\|", raw)
        if not match:
            continue
        sid, name, curriculum, prereqs, checks = cells(raw)
        sid = match[1]
        if sid in skills or not domain or domain[:2] != sid[3:5]:
            invalid(SKILL_TREE, line, "skill_id", f"duplicate or misplaced skill {sid}")
        preview = sid.startswith("G2-")
        ck = [{"id": m[1], "text": m[2].strip()} for m in
              re.finditer(r"`(C\d+)`\s*([^｜]+)", checks)] if not preview else []
        if not preview and (not ck or [c["id"] for c in ck] !=
                            [f"C{i}" for i in range(1, len(ck) + 1)]):
            invalid(SKILL_TREE, line, "checkpoints", f"invalid checkpoint order for {sid}")
        skills[sid] = {
            "skill_id": sid, "name": name, "domain": domain, "curriculum": curriculum,
            "skill_order_index": len(skills), "prereqs": SKILL_ID.findall(prereqs),
            "checkpoints": ck, "is_core_competition": bool(
                re.search(r"(?:IHC\d?(?:高频|必考)?核心|袋鼠[^/|]*(?:核心|高频))", curriculum)),
            "coach_priority_rank": PRIORITY_RANKS.get(sid, 4), "is_preview_grade": preview,
            "mastery_update": "preview_only" if preview else "evidence_based",
            "starter_probes": {},
        }
    for sid, skill in skills.items():
        if not set(skill["prereqs"]) <= skills.keys():
            invalid(SKILL_TREE, 1, "prereqs", f"unknown prerequisite for {sid}")
    for probe in config(PROBES, "probes", list):
        sid, ck, path = (probe.get(key) for key in ("skill_id", "target_ck", "path"))
        skill = skills.get(sid)
        require(skill and ck in {c["id"] for c in skill["checkpoints"]}
                and ck not in skill["starter_probes"] and isinstance(path, str)
                and path.startswith("profile/visuals/") and isinstance(probe.get("prompt"), str),
                f"{PROBES}:1:probes: invalid probe for {sid} {ck}")
        asset_path(PROBES, 1, path)
        skill["starter_probes"][ck] = {key: probe[key] for key in ("skill_id", "target_ck", "path", "prompt")}
    return skills


def config(rel, key, kind):
    obj = read_json(rel)
    if not isinstance(obj, dict) or obj.get("v") != "1" or not isinstance(obj.get(key), kind):
        invalid(rel, 1, key, "invalid versioned configuration")
    return obj[key]


def question_form(stem):
    if re.search(r"(?m)^\s*(?:[-*]\s*)?[（(]A[)）]|[（(]A[)）].*[（(]B[)）]", stem):
        return "choice"
    if re.search(r"(?:画出|画一条|找出).*?(?:路径|路线)|连成.*?路径", stem):
        return "path_construction"
    blanks = re.findall(r"_{2,}|[（(][\s　]*[)）]|\\quad", stem)
    if blanks:
        return "multi_blank" if len(blanks) > 1 else "fill"
    return "other"


def compile_questions(skills):
    questions = {}
    indexed_paths = set()
    string_keys = ("id", "tier", "provenance", "paper", "domain", "skill_id", "archetype",
                   "star", "read", "path")
    for line, row in json_rows(QUESTION_INDEX):
        for key in string_keys:
            if not isinstance(row.get(key), str) or not row[key].strip():
                invalid(QUESTION_INDEX, line, key, "expected nonempty text")
        for key in ("grade", "traps", "tags"):
            if not isinstance(row.get(key), list) or any(not isinstance(x, str) for x in row[key]):
                invalid(QUESTION_INDEX, line, key, "expected a list of strings")
        qid, rel, sid = row["id"], row["path"], row["skill_id"]
        checks = {
            "id": QID.fullmatch(qid) and qid not in questions,
            "path": rel not in indexed_paths and rel.startswith(f"questions/{row['domain']}/"),
            "tier": row["tier"] in ("S", "A"),
            "skill_id": sid in skills and skills[sid]["domain"] == row["domain"],
            "star": re.fullmatch(r"[1-5]★", row["star"]),
            "score": type(row.get("score")) is int,
            "read": row["read"] in ("低", "中", "高"),
            "fig": type(row.get("fig")) is bool,
        }
        for key, valid in checks.items():
            if not valid:
                invalid(QUESTION_INDEX, line, key, f"invalid or duplicate value for {qid}")
        raw = read_text(checked_card_path(rel, qid))
        meta, locations = frontmatter(raw, rel)
        for key in ("paper_id", "question_no", "related_archetype_ids"):
            if key not in meta:
                invalid(rel, 1, key, "missing field")
        if scalar(meta["paper_id"]) != row["paper"]:
            invalid(rel, locations["paper_id"], "paper_id", "disagrees with index")
        qno = slot_number(meta["question_no"])
        if not qno:
            invalid(rel, locations["question_no"], "question_no", "expected a slot number")
        related = list_field(meta["related_archetype_ids"], rel, locations["related_archetype_ids"],
                             "related_archetype_ids")
        if any(not QID.fullmatch(item) for item in related):
            invalid(rel, locations["related_archetype_ids"], "related_archetype_ids", "invalid qid")
        recall_tags = list_field(meta.get("recall_tags", "[]"), rel,
                                 locations.get("recall_tags", 1), "recall_tags")
        tagged_cks = {tag for tag in recall_tags if re.fullmatch(r"C\d+", tag)}
        if not tagged_cks <= {ck["id"] for ck in skills[sid]["checkpoints"]}:
            invalid(rel, locations["recall_tags"], "recall_tags", f"unknown checkpoint for {sid}")
        lines, (start, end, answer, cpa) = card_sections(raw, rel)
        stem = render_images("\n".join(lines[start + 1:end]).strip(), rel, start + 2, absolute=False)
        for begin, stop in ((answer, cpa), (cpa, None)):
            render_images("\n".join(lines[begin:stop]), rel, begin + 1, absolute=False, allow_answer=True)
        groups = [] if row["paper"].startswith("PAPER-") else [
            "SRC-" + re.sub(r"[^A-Z0-9]+", "-", row["paper"].upper()).strip("-")]
        questions[qid] = {
            "qid": qid, "tier": row["tier"], "paper": row["paper"], "question_no": qno,
            "paper_memberships": [], "source_group_ids": groups, "domain": row["domain"],
            "skill_id": sid, "star": int(row["star"][0]), "star_label": row["star"],
            "score": row["score"], "read": {"低": "low", "中": "med", "高": "high"}[row["read"]],
            "path": rel, "stem_md": stem, "exact_reprint_qids": [], "verified_archetype_qids": [],
            "grading": {"archetype": row["archetype"], "traps": row["traps"]},
            "verified_retest_cks": {}, "heuristic_related_qids": related,
            "selection_tags": {"ck_candidates": sorted(tagged_cks), "has_figure": bool(IMAGE.search(stem)),
                               "question_form": question_form(stem), "char_len": len(stem)},
        }
        indexed_paths.add(rel)
    disk = {p.relative_to(REPO_ROOT).as_posix() for p in (REPO_ROOT / "questions").glob("*/*.md")}
    if disk != indexed_paths:
        invalid(sorted(disk ^ indexed_paths)[0], 1, "path", "index and disk disagree")
    for question in questions.values():
        missing = set(question["heuristic_related_qids"]) - questions.keys()
        if missing:
            rel = question["path"]
            _, loc = frontmatter(read_text(rel), rel)
            invalid(rel, loc["related_archetype_ids"], "related_archetype_ids",
                    f"unknown qids: {', '.join(sorted(missing))}")
    return questions


def slot_number(raw):
    cleaned = re.sub(r"[`*~\s]", "", raw.upper())
    cleaned = re.sub(r"^[第Q]|题$", "", cleaned)
    m = re.fullmatch(r"([A-Z]?)(\d+)", cleaned)
    if m and int(m[2]) > 0:
        return m[1] + (f"{int(m[2]):02}" if m[1] else str(int(m[2])))
    return None


def slot_sort(no):
    if no[0].isdigit():
        return int(no)
    return (ord(no[0]) - ord("A")) * 100 + int(no[1:])


def numeric(text):
    m = re.fullmatch(r"`?(\d+(?:\.\d+)?)\s*分?`?", text.strip().strip("*"))
    return Decimal(m[1]) if m else None


def slot_order(numbers, original_count, rel):
    ordered = sorted(numbers, key=slot_sort)
    if not ordered:
        invalid(rel, 1, "slots", "no numbered slots")
    if all(no.isdigit() for no in ordered):
        start = int(ordered[0])
        if start not in (31, 51) and start <= 30:
            start = 1
        stop = max(int(ordered[-1]), start + (original_count or 0) - 1)
        return [str(i) for i in range(start, stop + 1)]
    if all(re.fullmatch(r"[A-Z](?:0[1-9]|10)", no) for no in ordered):
        return [f"{chr(g)}{i:02}" for g in range(ord(ordered[0][0]), ord(ordered[-1][0]) + 1)
                for i in range(1, 11)]
    invalid(rel, 1, "slots", "inconsistent slot numbers")


def declared_points(raw, ordered, rows, rel):
    points = {no: row["points"] for no, row in rows.items() if row["points"] is not None}
    slots = set(ordered)

    def assign(no, value, line):
        if no not in slots or points.setdefault(no, Decimal(value)) != Decimal(value):
            invalid(rel, line, "points", f"unknown slot or conflicting score for {no}")

    number = r"(\d+(?:\.\d+)?)"
    span = r"第\s*(\d+)\s*[–—~～-]\s*(\d+)\s*题"
    per_question = r"每(?:小|道)?题\s*(?:参考\s*)?" + number + r"\s*分(?!钟)"
    section_level, section_points = 0, None
    for line, raw_line in enumerate(raw.splitlines(), 1):
        heading = raw_line.replace("`", "").replace("*", "").strip()
        if heading.startswith("#"):
            level = len(heading) - len(heading.lstrip("#"))
            if level <= section_level:
                section_points = None
            section = re.match(r"^#+\s+第\S*部分\s*[：:]\s*" + number + r"\s*分(?!钟)", heading)
            if section:
                section_level, section_points = level, section[1]
                bounds = re.search(span, heading)
                if bounds:
                    for n in range(int(bounds[1]), int(bounds[2]) + 1):
                        assign(str(n), section_points, line)
            item = re.match(r"^#+\s+第\s*(\d+)\s*题", heading)
            if item:
                no = str(int(item[1]))
                if section_points is not None:
                    assign(no, section_points, line)
                explicit = re.match(r"\s*[（(]\s*" + number + r"\s*分[）)]", heading[item.end():])
                if explicit:
                    assign(no, explicit[1], line)
        elif re.match(r"^-\s*(?:官方计分规则|题型与计分|建议时长)\s*[：:]", heading):
            ranges = list(re.finditer(span + r"\s*" + per_question, heading))
            if ranges:
                for group in ranges:
                    for n in range(int(group[1]), int(group[2]) + 1):
                        assign(str(n), group[3], line)
            else:
                uniform = re.search(per_question, heading)
                if uniform:
                    for no in ordered:
                        assign(no, uniform[1], line)
    return points


def compile_papers(questions):
    overrides = config(OVERRIDES, "papers", dict)
    papers = {}
    owned = defaultdict(dict)
    for qid, question in questions.items():
        pid, no = question["paper"], question["question_no"]
        if not pid.startswith("PAPER-"):
            continue
        if no in owned[pid]:
            rel = question["path"]
            _, loc = frontmatter(read_text(rel), rel)
            invalid(rel, loc["question_no"], "question_no", f"duplicate owner for {pid} {no}")
        owned[pid][no] = qid

    for index_line, _, fields in table_rows(read_text(PAPER_INDEX)):
        pid = fields[0].strip("`")
        if not pid.startswith("PAPER-"):
            continue
        if not re.fullmatch(r"PAPER-[A-Z0-9-]+", pid) or pid in papers:
            invalid(PAPER_INDEX, index_line, "paper_id", f"invalid or duplicate {pid}")
        rel = f"papers/{pid}/PAPER.md"
        if Path(os.path.realpath(REPO_ROOT / rel)).parts != (REPO_ROOT / rel).parts:
            invalid(PAPER_INDEX, index_line, "path", f"invalid path for {pid}")
        raw = read_text(rel)
        meta, loc = frontmatter(raw, rel)
        render_images(raw, rel, 1, absolute=False, allow_answer=True)
        if scalar(meta.get("paper_id", "")) != pid:
            invalid(rel, loc.get("paper_id", 1), "paper_id", "disagrees with index")
        override = overrides.get(pid, {})
        configured = override.get("slots", {})
        kind = override.get("collection_kind", "full_exam")
        require(kind in ("full_exam", "curated_selection"),
                f"{OVERRIDES}:1:collection_kind: invalid kind for {pid}")
        rows = {}
        excluded_source_numbers = []
        slot_headers = {"编号", "序号", "题号", "原题号", "原题编号"}
        for line, headers, row in table_rows(raw):
            if headers[0] not in slot_headers:
                continue
            no = slot_number(row[0])
            if not no and kind == "curated_selection" and headers[0] == "原题编号":
                excluded_source_numbers.append(row[0].strip("`"))
                continue
            if not no:
                invalid(rel, line, "display_no", f"invalid slot {row[0]}")
            slot = rows.setdefault(no, {"line": line, "refs": set(), "points": None})
            slot["refs"].update(QID.findall(" ".join(row)))
            for i, header in enumerate(headers):
                if header in ("分值", "年份/分值") and i < len(row):
                    value = re.split(r"[/·]", row[i])[-1]
                    points = numeric(value)
                    if points is not None:
                        slot["points"] = points
        for key in ("skipped_questions", "skipped_question_nos"):
            if key in meta:
                for value in list_field(meta[key], rel, loc[key], key):
                    no = slot_number(value)
                    if not no:
                        invalid(rel, loc[key], key, f"invalid slot {value}")
                    rows.setdefault(no, {"line": loc[key], "refs": set(), "points": None})
        universe = rows.keys() | owned[pid].keys() | configured.keys()
        count_match = re.match(r"(?:\d+\s*/\s*)?(\d+)\s*题", fields[6])
        source_count = numeric(meta.get("original_question_count", ""))
        if source_count is None and count_match:
            source_count = int(count_match[1])
        if source_count is None:
            source_count = numeric(meta.get("question_count", ""))
        if kind == "curated_selection":
            ordered = sorted(universe, key=slot_sort)
        else:
            ordered = slot_order(universe, int(source_count or 0), rel)
        require(bool(ordered), f"{rel}:1:slots: no slots")
        base = Decimal(str(override.get("base_points", meta.get("base_points", "0"))))
        total = numeric(meta.get("full_score", ""))
        if kind == "curated_selection":
            total = None
        scoring = override.get("scoring_rule", {"wrong_penalty_mode": "none",
                                                "wrong_penalty_value": 0.0,
                                                "unanswered_points": 0.0})
        require(scoring.get("wrong_penalty_mode") in ("none", "fixed", "proportional")
                and type(scoring.get("wrong_penalty_value")) in (int, float)
                and scoring.get("wrong_penalty_value") >= 0
                and scoring.get("unanswered_points") == 0,
                f"{OVERRIDES}:1:scoring_rule: invalid scoring for {pid}")
        values = declared_points(raw, ordered, rows, rel)
        if total is not None and len(values) == len(ordered) and sum(values.values()) + base != total:
            invalid(rel, loc["full_score"], "full_score", "slot points and base disagree with total")
        slots = []
        for i, no in enumerate(ordered, 1):
            row = rows.get(no, {"line": 1, "refs": set(), "points": None})
            owner = owned[pid].get(no)
            refs = row["refs"]
            missing = refs - questions.keys()
            if missing:
                invalid(rel, row["line"], "qid", f"slot {no} has unknown refs {sorted(missing)}")
            if no in configured:
                rule = configured[no]
                state, canonical = rule.get("state"), rule.get("canonical_qid")
                audited = set(rule.get("reference_qids", []))
                require(state in ("exact_reuse", "variant_only", "own", "missing")
                        and bool(rule.get("evidence")) and refs <= audited and audited <= questions.keys()
                        and (canonical in audited if state in ("own", "exact_reuse") else canonical is None)
                        and (owner == canonical if state == "own" else owner is None)
                        and (not canonical or state == "own" or questions[canonical]["paper"] != pid),
                        f"{rel}:{row['line']}:slots: invalid override for {no}")
            elif refs - ({owner} if owner else set()):
                invalid(rel, row["line"], "slots", f"slot {no} needs reviewed override: {sorted(refs)}")
            else:
                state, canonical = ("own", owner) if owner else ("missing", None)
            if canonical:
                q = questions[canonical]
                q["paper_memberships"].append(pid)
                q["source_group_ids"].append(pid)
            points = values.get(no)
            slots.append({"sort_index": i, "display_no": no, "state": state,
                          "canonical_qid": canonical, "points": float(points) if points is not None else None})
        declaration = re.search(r"(?m)^question_ids:[^\n]*(?:\n[ \t]+-[^\n]+)*", raw)
        declared = QID.findall(declaration[0]) if declaration else []
        if set(declared) != set(owned[pid].values()) or len(declared) != len(set(declared)):
            invalid(rel, loc.get("question_ids", 1), "question_ids", "declared cards disagree with index")
        recorded_count = numeric(meta.get("question_count", ""))
        if recorded_count != len(owned[pid]):
            invalid(rel, loc.get("question_count", 1), "question_count", "owned card count disagrees")
        minutes = numeric(meta.get("suggested_minutes", ""))
        papers[pid] = {
            "paper_id": pid, "path": rel, "competition": scalar(meta.get("competition", fields[3])),
            "grade": scalar(meta.get("grade", fields[4])), "title": scalar(meta.get("title", "")),
            "collection_kind": kind, "total_original_slots": len(slots), "slots": slots,
            "excluded_source_numbers": excluded_source_numbers,
            "original_full_score": float(total) if total is not None else None,
            "base_points": float(base), "scoring_rule": scoring,
            "suggested_minutes": int(minutes) if minutes is not None else None,
            "training_est_minutes": minutes_for_slots(len(slots)),
        }
    disk = {p.parent.name for p in (REPO_ROOT / "papers").glob("*/PAPER.md")}
    unindexed = (disk ^ papers.keys()) | (owned.keys() - papers.keys()) | (overrides.keys() - papers.keys())
    if unindexed:
        invalid(PAPER_INDEX, 1, "paper_id", f"index and disk/config disagree: {sorted(unindexed)}")
    for question in questions.values():
        question["paper_memberships"] = sorted(set(question["paper_memberships"]))
        question["source_group_ids"] = sorted(set(question["source_group_ids"]))
    return papers


def minutes_for_slots(count):
    return max(1, count * 3)


def compile_exact_reprints(questions):
    for entry in config(OVERRIDES, "exact_reprints", list):
        qids = entry.get("qids")
        require(isinstance(qids, list) and len(qids) == 2 and qids[0] != qids[1]
                and all(isinstance(qid, str) and qid in questions for qid in qids)
                and entry.get("evidence"),
                f"{OVERRIDES}:1:exact_reprints: invalid reviewed reprint pair")
        left, right = (questions[qid] for qid in qids)
        require(left["skill_id"] == right["skill_id"] and right["qid"] not in left["exact_reprint_qids"],
                f"{OVERRIDES}:1:exact_reprints: conflicting reprint pair {qids}")
        left["exact_reprint_qids"].append(right["qid"])
        right["exact_reprint_qids"].append(left["qid"])


def compile_retest_links(questions, skills):
    links = config(RETEST, "links", list)
    candidates = config(RETEST, "ck_candidates", dict)
    for entry in links:
        pair, cks = entry.get("qids"), entry.get("cks")
        require(isinstance(pair, list) and len(pair) == 2 and pair[0] != pair[1]
                and all(qid in questions for qid in pair) and entry.get("evidence"),
                f"{RETEST}:1:links: invalid pair {pair}")
        left, right = (questions[qid] for qid in pair)
        require(left["skill_id"] == right["skill_id"]
                and set(left["source_group_ids"]).isdisjoint(right["source_group_ids"])
                and isinstance(cks, list) and cks
                and set(cks) <= {ck["id"] for ck in skills[left["skill_id"]]["checkpoints"]},
                f"{RETEST}:1:cks: invalid checkpoints or shared source for {pair}")
        for source, target in ((left, right), (right, left)):
            require(target["qid"] not in source["verified_retest_cks"],
                    f"{RETEST}:1:links: duplicate pair {pair}")
            source["verified_archetype_qids"].append(target["qid"])
            source["verified_retest_cks"][target["qid"]] = cks
    for qid, rule in candidates.items():
        require(qid in questions and isinstance(rule, list)
                and set(rule) <= {ck["id"] for ck in skills[questions[qid]["skill_id"]]["checkpoints"]},
                f"{RETEST}:1:ck_candidates: invalid checkpoints for {qid}")
    for qid, question in questions.items():
        question["selection_tags"]["ck_candidates"] = sorted(
            set(question["selection_tags"]["ck_candidates"]) | set(candidates.get(qid, []))
            | {ck for cks in question["verified_retest_cks"].values() for ck in cks})


def input_snapshot(previous=None):
    hashes = {rel: digest((REPO_ROOT / rel).read_bytes()) if (REPO_ROOT / rel).is_file()
              else digest(read_text(rel).encode("utf-8")) for rel in BUILD_INPUTS}
    files = []
    documents = []
    for name in ("questions", "papers", "profile/visuals"):
        path = REPO_ROOT / name
        pending = [(str(path), name)]
        while pending:
            directory, prefix = pending.pop()
            with os.scandir(directory) as entries:
                for entry in entries:
                    rel = f"{prefix}/{entry.name}"
                    if entry.is_dir(follow_symlinks=False):
                        pending.append((entry.path, rel))
                    else:
                        stat = entry.stat(follow_symlinks=False)
                        # ctime changes on in-place writes even when a sync restores mtime.
                        # The inode also distinguishes atomically replaced files.
                        files.append((rel, stat.st_mtime_ns, stat.st_size, stat.st_ctime_ns, stat.st_ino))
                        if entry.name.endswith(".md") and name in ("papers", "questions") and not entry.is_symlink():
                            documents.append((rel, entry.path))
                        if entry.is_symlink():
                            files.append((rel + "@", os.path.realpath(entry.path), 0))
    version = digest(json_text(sorted(files)).encode())
    if previous and version == previous.get("file_state_sha256") and previous.get("document_sha256"):
        document_hash = previous["document_sha256"]
    else:
        fingerprints = []
        for rel, path in sorted(documents):
            with open(path, "rb") as source:
                fingerprints.append((rel, digest(source.read())))
        document_hash = digest(json_text(fingerprints).encode())
    return {"input_sha256": hashes, "file_state_sha256": version, "document_sha256": document_hash}


def validate_svgs():
    from xml.etree import ElementTree

    for stem in ("questions", "papers", "profile/visuals"):
        for svg in (REPO_ROOT / stem).rglob("*.svg"):
            rel = str(svg.relative_to(REPO_ROOT))
            if svg.is_symlink() and not inside_asset(rel, allow_answer=True):
                invalid(rel, 1, "svg", "out-of-bounds SVG link")
            try:
                root = ElementTree.parse(svg).getroot()
            except ElementTree.ParseError as exc:
                invalid(rel, exc.position[0], "svg", str(exc))
            if root.tag not in ("svg", "{http://www.w3.org/2000/svg}svg"):
                invalid(rel, 1, "svg", "expected SVG document root")


def indexed_question_json(questions):
    """Keep a valid JSON object with byte ranges for individual question lookups."""
    parts = []
    offsets = {}
    by_skill = defaultdict(list)
    byte_offset = 2
    for qid, row in questions.items():
        key = json_text(qid) + ":"
        value = json_text(row)
        key_length = len(key)  # Canonical question IDs contain only ASCII.
        value_length = len(value.encode("utf-8"))
        offsets[qid] = (byte_offset + key_length, value_length)
        by_skill[row["skill_id"]].append(qid)
        parts.append(key + value)
        byte_offset += key_length + value_length + 2  # comma and newline
    return "{\n" + ",\n".join(parts) + "\n}\n", offsets, by_skill


def publish_build(snapshot):
    skills = compile_skills()
    questions = compile_questions(skills)
    papers = compile_papers(questions)
    compile_exact_reprints(questions)
    compile_retest_links(questions, skills)
    validate_svgs()
    require(input_snapshot() == snapshot, "vault inputs changed during compile; retry",
            "INPUT_CHANGED", 3)
    build_id = f"{time_ns()}_{digest(json_text(snapshot).encode())[:8]}"
    counts = {"questions": len(questions), "papers": len(papers), "skills": len(skills)}
    question_json, offsets, by_skill = indexed_question_json(questions)
    manifest = {
        "build_id": build_id, "counts": counts, **snapshot, "question_offsets": offsets,
        "questions_by_skill": by_skill,
        "exact_reprints": {qid: {"exact_reprint_qids": row["exact_reprint_qids"]}
                           for qid, row in questions.items() if row["exact_reprint_qids"]},
    }
    builds = CACHE / "builds"
    builds.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".build-", dir=builds) as temp_dir:
        temp = Path(temp_dir) / build_id
        temp.mkdir()
        # Recall ranks every row, then reads full cards only for the selected questions.
        question_meta = {}
        for qid, row in questions.items():
            meta = {k: row[k] for k in ("qid", "skill_id", "domain", "score", "star", "source_group_ids")}
            for key in ("exact_reprint_qids", "verified_retest_cks", "heuristic_related_qids"):
                if row[key]:
                    meta[key] = row[key]
            cks = row["selection_tags"]["ck_candidates"]
            if cks:
                meta["selection_tags"] = {"ck_candidates": cks}
            question_meta[qid] = meta
        atomic_write(temp / "questions.json", question_json)
        for name, record in (("question_meta", question_meta), ("papers", papers),
                             ("skills", skills), ("manifest", manifest)):
            atomic_write(temp / (name + ".json"), json_text(record) + "\n")
        os.rename(temp, builds / build_id)
        fsync_dir(builds)
    atomic_write(CACHE / "CURRENT", build_id + "\n")
    history = sorted((p for p in builds.iterdir() if p.name != build_id
                      and re.fullmatch(r"\d+_[a-f0-9]{8}", p.name)), reverse=True)
    for old in history[2:]:
        shutil.rmtree(old)
    return manifest


class Build:
    def __init__(self, force=False):
        # All callers also hold profile/.write.lock while reading this immutable build.
        with file_lock(CACHE / ".build.lock"):
            current = read_text(".cache/coach/CURRENT", optional=True).strip()
            manifest = None
            if not force and re.fullmatch(r"\d+_[a-f0-9]{8}", current):
                rel = f".cache/coach/builds/{current}"
                if all((REPO_ROOT / rel / f"{name}.json").is_file()
                       for name in ("manifest", "skills", "questions", "question_meta", "papers")):
                    try:
                        manifest = read_json(f"{rel}/manifest.json")
                    except CoachError:
                        manifest = None
            if not isinstance(manifest, dict) or manifest.get("build_id") != current:
                manifest = None
            snapshot = input_snapshot(manifest)
            if manifest is None or any(manifest.get(key) != value for key, value in snapshot.items()):
                manifest = publish_build(snapshot)
            self.manifest = manifest
        self.rel = f".cache/coach/builds/{self.manifest['build_id']}"
        self.loaded = {}

    def get(self, key):
        if key not in self.loaded:
            self.loaded[key] = read_json(f"{self.rel}/{key}.json")
        return self.loaded[key]


    def select_questions(self, qids):
        offsets = self.manifest["question_offsets"]
        picked = {}
        with (REPO_ROOT / self.rel / "questions.json").open("rb") as source:
            for qid in dict.fromkeys(qids):
                if qid in offsets:
                    start, length = offsets[qid]
                    source.seek(start)
                    picked[qid] = json.loads(source.read(length))
        return picked


def parse_date(value):
    require(isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value),
            "expected date YYYY-MM-DD")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise CoachError("VALIDATION_ERROR", f"invalid date: {value}") from None


def shanghai_today():
    return datetime.now(timezone(timedelta(hours=8))).date()


def without_fences(text):
    fence = None
    clean = []
    for line in text.splitlines():
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if match and match[1].startswith(fence) and not match[2].strip():
                fence = None
            clean.append("")
        elif match:
            fence = match[1]
            clean.append("")
        else:
            clean.append(line)
    return "\n".join(clean)


def mastery_rows(text, skills):
    mastery = {}
    for line, _, row in table_rows(text):
        sid = row[0].strip("`")
        if sid not in skills or skills[sid]["is_preview_grade"]:
            continue
        score = re.fullmatch(r"`?(\d{1,3})%`?", row[3])
        stage = row[2].strip("`")
        checks = dict(re.findall(r"(C\d+)([✓✗-])", row[4]))
        if (sid in mastery or not score or int(score[1]) > 100 or stage not in LEVELS
                or set(checks) != {ck["id"] for ck in skills[sid]["checkpoints"]}):
            invalid(STATUS, line, "mastery", f"invalid row for {sid}")
        mastery[sid] = {"status": stage, "score": int(score[1]), "checks": checks,
                        "note": row[6], "line": line}
    if set(mastery) != {s for s in skills if not skills[s]["is_preview_grade"]}:
        invalid(STATUS, 1, "skill_id", "profile rows and G1 skill tree disagree")
    return mastery


def history_rows():
    return [row for _, row in json_rows(HISTORY, optional=True)]


def expand_seen(questions, qids):
    seen = set(qids)
    pending = list(seen)
    while pending:
        for repeat in questions.get(pending.pop(), {}).get("exact_reprint_qids", []):
            if repeat not in seen:
                seen.add(repeat)
                pending.append(repeat)
    return seen


def mistake_rows(text):
    rows = {}
    for line, _, row in table_rows(without_fences(text)):
        mid = row[0].strip("`") if row else ""
        if not re.fullmatch(r"M-\d{8}-\d{2,}", mid):
            continue
        if len(row) != 10 or mid in rows:
            invalid(LEDGER, line, "mistake_id", f"invalid or duplicate row for {mid}")
        stage = row[5].strip("` ")
        stability = row[6].strip("` ")
        if stage not in (*STAGES, "内化") or not stability.isdecimal() or int(stability) < 1:
            invalid(LEDGER, line, "stability_days", f"invalid memory state for {mid}")
        next_date = row[8].strip("` ")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", next_date):
            invalid(LEDGER, line, "next_review_date", f"invalid date for {mid}")
        rows[mid] = {
            "mistake_id": mid, "domain": row[1].strip("`"), "archetype": row[2].strip("`"),
            "first_wrong_qid": row[3].strip("`"), "error_axes": row[4].strip("`"),
            "stage": "内化归档" if stage == "内化" else stage,
            "S_days": int(stability), "last_practiced": row[7].strip("`"),
            "next_review_date": next_date, "line": line,
            "path": f"profile/mistakes/{mid}.md",
        }
    return rows


def enrich_mistake(row, questions):
    info = dict(row)
    raw = read_text(row["path"], optional=True)
    meta, _ = frontmatter(raw, row["path"]) if raw.startswith("---\n") else ({}, {})
    original = questions.get(row["first_wrong_qid"], {})
    info["skill_id"] = scalar(meta.get("skill_id", original.get("skill_id", "")))
    info["first_wrong_qid"] = scalar(meta.get("first_wrong_question_id", row["first_wrong_qid"]))
    info["failed_cks"] = re.findall(r"\bC\d+\b", meta.get("failed_cks", ""))
    info["fluent_streak"] = int(meta.get("fluent_streak", 0))
    info["last_retest_qid"] = scalar(meta.get("last_retest_qid", info["first_wrong_qid"]))
    return info


def due_mistakes(day, rows, questions):
    return [enrich_mistake(row, questions) for row in sorted(
        rows.values(), key=lambda row: (row["next_review_date"], row["mistake_id"]))
            if row["stage"] != "内化归档" and row["next_review_date"] <= day.isoformat()]


def handoff_state():
    raw = read_text(HANDOFF, optional=True)
    content = re.sub(r"(?m)^<!-- HANDOFF_REVISION: \d+ -->\n?", "", MARKER.sub("", raw)).strip()
    return content or None, digest(raw.encode()) if content else None


def recent_training(day, skills):
    window_start = day - timedelta(days=13)
    entries = []
    for _, _, row in table_rows(without_fences(read_text(PROFILE + "training-log.md", optional=True))):
        if not re.fullmatch(r"`?\d{4}-\d{2}-\d{2}`?", row[0]) or len(row) < 3:
            continue
        trained = parse_date(row[0].strip("`"))
        sids = [sid for sid in SKILL_ID.findall(row[2]) if sid in skills]
        if window_start <= trained <= day and sids:
            main, *cross = list(dict.fromkeys(sids))
            entries.append((trained, main, cross))
    return entries


def recommendations(day, skills, mastery, due):
    total = sum(entry["score"] for entry in mastery.values())
    early = total < 40 * len(mastery)
    items = {}

    def add(sid, priority, **fields):
        if sid in skills and sid not in items:
            items[sid] = {"skill_id": sid, "name": skills[sid]["name"], "priority": priority,
                          "score": mastery.get(sid, {}).get("score", 0), **fields}

    for mistake in due:
        if mistake["skill_id"] in mastery:
            add(mistake["skill_id"], "P1", mistake_id=mistake["mistake_id"])
    for sid, entry in mastery.items():
        if entry["status"] == "⚠️ 需回炉":
            add(sid, "P1")
    p2 = []
    for sid, entry in mastery.items():
        skill = skills[sid]
        prereq_min = min((mastery[p]["score"] if mastery[p]["status"] in LEVELS[:3] else 0
                          for p in skill["prereqs"]), default=100)
        if (entry["status"] in ("🟡 待实测", "🌱 入门") and skill["is_core_competition"]
                and prereq_min >= 30):
            p2.append((skill["coach_priority_rank"] if early else 4, -prereq_min,
                       skill["skill_order_index"], sid))
    for rank, neg_score, _, sid in sorted(p2):
        add(sid, "P2", coach_priority_rank=rank, prereq_min_score=-neg_score)
    training = sorted(recent_training(day, skills), reverse=True)
    for column in (1, 2):
        for entry in training:
            for sid in ([entry[1]] if column == 1 else entry[2]):
                if sid in mastery and mastery[sid]["status"] not in LEVELS[:2]:
                    add(sid, "P3", trained_on=entry[0].isoformat(), primary_skill=column == 1)
    for sid, skill in skills.items():
        state = mastery.get(sid, {}).get("status", "⚪ 未解锁")
        if state == "⚪ 未解锁" and all(
            mastery.get(prereq, {}).get("status") in LEVELS[:2] for prereq in skill["prereqs"]
        ):
            add(sid, "P4", is_preview_grade=skill["is_preview_grade"])
    return list(items.values())[:3]


def markdown_section(text, heading_prefix):
    match = re.search(r"(?m)^" + heading_prefix + r"[^\n]*\n", text)
    return re.split(r"(?m)^## ", text[match.end():], maxsplit=1)[0].strip() if match else ""


def baseline():
    mission = read_text("MISSION.md")
    overview = read_text(OVERVIEW)
    placements = {}
    for _, _, row in table_rows(overview):
        m = re.match(r"`(\d{2})`", row[0])
        if m and len(row) >= 4:
            value = re.search(r"\d+", row[3])
            if value:
                placements[m[1]] = int(value[0])
    learner = markdown_section(mission, r"## 学习者基线")
    goal = markdown_section(mission, r"## 阶段使命")
    overview_intro = markdown_section(overview, r"## 1\. 基础画像")

    def score_range(text):
        match = re.search(r"(\d+)\s*%?\s*[～~–—-]\s*(\d+)\s*(?:%|分)", text)
        return [int(value) for value in match.groups()] if match else None

    return {
        "mission_learner_md": learner, "mission_goal_md": goal, "student_overview_md": overview_intro,
        "mission_baseline_percent_range": score_range(learner),
        "student_baseline_percent_range": score_range(overview_intro),
        "flow_percent_range": score_range(goal), "domain_anchor_scores": placements,
    }


def display_question(question):
    fields = ("qid", "tier", "paper", "paper_memberships", "source_group_ids", "domain",
              "skill_id", "star", "star_label", "score", "read", "selection_tags")
    visible = {key: question[key] for key in fields if key in question}
    visible["stem_md"] = render_images(question["stem_md"], question["path"], 1,
                                       absolute=True)
    return visible


def lookup_skill(skills, query):
    if query in skills:
        return skills[query]
    matches = [skill for skill in skills.values() if query in skill["name"]]
    if not matches:
        raise CoachError("NOT_FOUND", f"no skill matches {query}")
    return matches[0] if len(matches) == 1 else matches


def read_profile(build, day):
    skills = build.get("skills")
    mastery = mastery_rows(read_text(STATUS), skills)
    mistakes = mistake_rows(read_text(LEDGER))
    known = build.select_questions(row["first_wrong_qid"] for row in mistakes.values())
    due = due_mistakes(day, mistakes, known)
    total = sum(v["score"] for v in mastery.values())
    handoff, revision = handoff_state()
    return {
        "as_of": day.isoformat(), "baseline": baseline(), "g1_mastery_percent": round(total / len(mastery), 1),
        "g1_score": total, "g1_max_score": 100 * len(mastery), "handoff": handoff,
        "handoff_revision": revision,
        "due_mistakes": [{k: row[k] for k in ("mistake_id", "skill_id", "failed_cks", "stage",
                                              "S_days", "next_review_date")} for row in due],
        "top3": recommendations(day, skills, mastery, due),
    }


def read_skill(build, query):
    skills = build.get("skills")
    skill = lookup_skill(skills, query)
    if isinstance(skill, list):
        return {"candidates": [{"skill_id": entry["skill_id"], "name": entry["name"]}
                               for entry in skill]}
    sid = skill["skill_id"]
    preview = skill["is_preview_grade"]
    state = {} if preview else mastery_rows(read_text(STATUS), skills)[sid]
    checkpoints = [{**ck, "status": state["checks"][ck["id"]]} for ck in skill["checkpoints"]]
    first = next((ck["id"] for ck in checkpoints if ck["status"] != "✓"), None)
    probe = skill["starter_probes"].get(first)
    if probe:
        path = asset_path(PROBES, 1, probe["path"])
        dest = f"<{path}>" if any(c.isspace() for c in path) else path
        probe = {**probe, "path": path, "image_md": f"![题目示意图]({dest})"}
    seen = expand_seen(build.manifest["exact_reprints"],
                       (row["qid"] for row in history_rows() if "qid" in row))
    mistakes = mistake_rows(read_text(LEDGER))
    skill_qids = build.manifest["questions_by_skill"].get(sid, [])
    questions = build.select_questions([*skill_qids, *(row["first_wrong_qid"] for row in mistakes.values())])
    inventory = Counter(questions[qid]["star_label"] for qid in skill_qids if qid not in seen)
    misses = [m for m in (enrich_mistake(row, questions) for row in mistakes.values())
              if m["skill_id"] == sid]
    return {
        **{key: value for key, value in skill.items() if key != "starter_probes"},
        "status": state.get("status"), "score": state.get("score"), "checkpoints": checkpoints,
        "first_unpassed_ck": first, "starter_probe": probe, "historical_mistakes": misses,
        "unseen_inventory": {f"{i}★": inventory[f"{i}★"] for i in range(1, 6)},
    }


def inline_source(mistake):
    return {"qid": "inline-daily", "skill_id": mistake["skill_id"],
            "source_group_ids": ["SRC-INLINE-" + mistake["mistake_id"]]}


def variant_cards(skills, questions, index=VARIANTS):
    variants = {}
    mistakes = None
    for line, row in json_rows(index, optional=index == VARIANTS):
        qid, sid, star, path = (row.get(key) for key in ("qid", "skill_id", "star", "path"))
        source = row.get("source_qid")
        mid = row.get("source_mistake_id")
        cks = row.get("target_cks")
        source_groups = row.get("source_group_ids")
        source_meta = questions.get(source, variants.get(source, {}))
        if mid is not None:
            if mistakes is None:
                mistakes = mistake_rows(read_text(LEDGER))
            if source is not None or mid not in mistakes or mistakes[mid]["first_wrong_qid"] != "inline-daily":
                invalid(index, line, "source_mistake_id", f"expected one inline mistake source for {qid}")
            mistake = enrich_mistake(mistakes[mid], questions)
            source_meta = inline_source(mistake)
            if not mistake["failed_cks"] or not isinstance(cks, list) or not set(mistake["failed_cks"]) <= set(cks):
                invalid(index, line, "target_cks", f"must cover failed checkpoints of {mid}")
        if not (isinstance(qid, str) and VAR_ID.fullmatch(qid) and qid not in variants
                and sid in skills and type(star) is int and 1 <= star <= 5
                and path == f"profile/variants/{qid}.md"
                and isinstance(source_groups, list) and source_groups
                and all(isinstance(g, str) and g.startswith("SRC-") for g in source_groups)
                and source_meta and source_meta.get("skill_id") == sid
                and isinstance(cks, list) and cks and all(isinstance(ck, str) for ck in cks)
                and set(cks) <= {ck["id"] for ck in skills[sid]["checkpoints"]}
                and row.get("verification") == "track_heavy_verified"):
            invalid(index, line, "variant", f"invalid metadata for {qid}")
        if set(source_groups) & set(source_meta["source_group_ids"]):
            invalid(index, line, "source_group_ids", "formal variant shares its original source")
        raw = read_text(checked_card_path(path, qid, variant=True))
        lines, (start, end, _, _) = card_sections(raw, path)
        stem = render_images("\n".join(lines[start + 1:end]).strip(), path, start + 2,
                             absolute=False)
        variants[qid] = {**row, "domain": skills[sid]["domain"], "star_label": f"{star}★",
                         "stem_md": stem, "selection_tags": {
                             "ck_candidates": sorted(set(cks)), "has_figure": bool(IMAGE.search(stem)),
                             "question_form": question_form(stem), "char_len": len(stem)}}
    return variants


def eligible_retest(mistake, candidate, questions, seen):
    source = questions.get(mistake["first_wrong_qid"])
    if mistake["first_wrong_qid"] == "inline-daily":
        source = inline_source(mistake)
    attempted = questions.get(mistake["last_retest_qid"])
    if (not candidate or not source or not mistake["failed_cks"]
            or candidate["qid"] in seen or candidate["qid"] == source["qid"]
            or candidate["qid"] == mistake["last_retest_qid"]
            or candidate["skill_id"] != mistake["skill_id"]):
        return False
    prior_groups = set(source["source_group_ids"])
    if attempted:
        prior_groups.update(attempted["source_group_ids"])
    if not prior_groups.isdisjoint(candidate["source_group_ids"]):
        return False
    if candidate["qid"].startswith("VAR-"):
        bound = (candidate.get("source_mistake_id") == mistake["mistake_id"] or
                 candidate.get("source_qid") == source["qid"])
        cks = candidate["target_cks"] if bound else []
    else:
        cks = source.get("verified_retest_cks", {}).get(candidate["qid"], [])
    return set(mistake["failed_cks"]) <= set(cks)


def recall_questions(build, args):
    bank = build.get("question_meta")
    skills = build.get("skills")
    seen = expand_seen(bank, (row["qid"] for row in history_rows() if "qid" in row))
    variants = variant_cards(skills, bank) if args.purpose in ("retest", "checkin") else {}
    questions = {**bank, **variants}
    today = parse_date(args.as_of) if args.as_of else shanghai_today()
    matches = args.skill_id
    if matches:
        skill = lookup_skill(skills, matches)
        require(isinstance(skill, dict), f"ambiguous skill: {matches}")
        matches = skill["skill_id"]
    options = [q for q in questions.values() if q["qid"] not in seen
               and (not matches or q["skill_id"] == matches) and (not args.star or q["star"] == args.star)
               and (not args.target_ck or args.target_ck in q.get("selection_tags", {}).get("ck_candidates", []))]

    def render_list(items):
        missing_qids = [q["qid"] for q in items if "stem_md" not in q]
        full = build.select_questions(missing_qids) if missing_qids else {}
        return [display_question(full.get(q["qid"], q)) for q in items]

    if args.purpose == "retest":
        rows = mistake_rows(read_text(LEDGER))
        require(args.mistake_id in rows, f"unknown mistake: {args.mistake_id}", "NOT_FOUND")
        mistake = enrich_mistake(rows[args.mistake_id], questions)
        source = questions.get(mistake["first_wrong_qid"], {})
        eligible = [q for q in options if eligible_retest(mistake, q, questions, seen)]
        qualified = {q["qid"] for q in eligible}
        heuristic = {q["qid"] for q in options if q["qid"] in source.get("heuristic_related_qids", [])
                     or source.get("qid") in q.get("heuristic_related_qids", [])}
        neighbors = [q for q in options if q["skill_id"] == mistake["skill_id"]
                     and q["qid"] not in qualified and q["qid"] != mistake["first_wrong_qid"]
                     and set(q["source_group_ids"]).isdisjoint(source.get("source_group_ids", []))]
        neighbors.sort(key=lambda q: (q["qid"] not in heuristic, q["qid"]))
        return {"mistake_id": args.mistake_id, "exact_archetype_shortage": not eligible,
                "eligible_retest_candidates": render_list(eligible[:args.limit]),
                "supplemental_neighbors": render_list(neighbors[:args.limit])}
    if args.purpose == "checkin":
        return checkin_questions(build, options, questions, variants, skills, seen, today)
    ordered = sorted(options, key=lambda q: (q["star"], q["score"], q["qid"]))
    return {"questions": render_list(ordered[:args.limit]),
            "unseen_count": len(ordered)}


def checkin_questions(build, options, questions, variants, skills, seen, today):
    mastery = mastery_rows(read_text(STATUS), skills)
    due = due_mistakes(today, mistake_rows(read_text(LEDGER)), questions)
    due_ids = defaultdict(list)
    for mistake in due:
        due_ids[mistake["skill_id"]].append(mistake)
    anchors = baseline()["domain_anchor_scores"]
    recent = {sid for _, main, cross in recent_training(today, skills) for sid in [main, *cross]}
    eligible = []
    for q in options:
        sid = q["skill_id"]
        if sid not in mastery:
            continue
        difficulty = q.get("score", 0) - anchors.get(q["domain"][:2], 960)
        bound = None
        for mistake in due_ids[sid]:
            if eligible_retest(mistake, q, questions, seen):
                bound = mistake["mistake_id"]
                break
        if q["qid"] not in variants or bound:
            eligible.append((q, difficulty, bound))
    held = set()
    used_domains = set()
    used_mistakes = set()
    buckets = {}

    def put(name, count, pool):
        picked = []
        for question, _, mistake_id in pool:
            qid = question["qid"]
            if qid in held or (mistake_id and mistake_id in used_mistakes):
                continue
            if mistake_id:
                used_mistakes.add(mistake_id)
            picked.append((question, mistake_id))
            held.update(expand_seen(questions, [qid]))
            used_domains.add(question["domain"])
            if len(picked) == count:
                break
        missing_qids = [q["qid"] for q, _ in picked if "stem_md" not in q]
        full = build.select_questions(missing_qids) if missing_qids else {}
        rows = []
        for question, mistake_id in picked:
            item = display_question(full.get(question["qid"], question))
            if mistake_id:
                item["mistake_id"] = mistake_id
            rows.append(item)
        buckets[name] = rows

    steady = [item for item in eligible if item[2] or
              (-50 <= item[1] <= 0 and item[0]["qid"] not in variants)]
    steady.sort(key=lambda x: (not x[2], mastery[x[0]["skill_id"]]["status"] not in LEVELS[:2],
                               x[0]["skill_id"] not in recent, abs(x[1]), x[0]["qid"]))
    put("consolidation", 3, steady)
    blind = [item for item in eligible if not item[2] and 0 <= item[1] <= 40
             and mastery[item[0]["skill_id"]]["status"] in ("⚪ 未解锁", "🟡 待实测")
             and skills[item[0]["skill_id"]]["is_core_competition"]]
    blind.sort(key=lambda x: (x[0]["domain"] in used_domains, abs(x[1] - 20), x[0]["qid"]))
    put("mixed_blind", 1, blind)
    challenge = [item for item in eligible if not item[2] and 50 <= item[1] <= 100]
    challenge.sort(key=lambda x: (x[0]["domain"] in used_domains, x[1], x[0]["qid"]))
    put("challenge", 1, challenge)
    return {"buckets": buckets,
            "bucket_shortages": {name: count - len(buckets[name]) for name, count in
                                 (("consolidation", 3), ("mixed_blind", 1), ("challenge", 1))},
            "due_retest_shortages": [m["mistake_id"] for m in due
                                     if not any(item[2] == m["mistake_id"] for item in eligible)]}


def filter_papers(papers, competition, grade):
    def matches(paper):
        actual = paper["grade"].upper()
        if grade:
            requested = grade.upper().replace("–", "-")
            if requested != actual and requested not in actual.split("-"):
                return False
        return not competition or competition.casefold() in (
            paper["competition"] + " " + paper["paper_id"]).casefold()
    return [paper for paper in papers.values() if matches(paper)]


def paper_slice(paper, scope):
    slots = paper["slots"]
    if scope == "first60":
        require(paper["collection_kind"] == "full_exam", "first60 requires a full_exam")
        slots = slots[:(3 * paper["total_original_slots"] + 4) // 5]
    return slots


def slot_diagnostics(slots, seen):
    return {
        "missing_question_nos": [s["display_no"] for s in slots if s["state"] == "missing"],
        "variant_only_question_nos": [s["display_no"] for s in slots if s["state"] == "variant_only"],
        "seen_question_nos": [s["display_no"] for s in slots if s["canonical_qid"] in seen],
        "available_slots": sum(s["canonical_qid"] is not None and s["canonical_qid"] not in seen
                               for s in slots),
    }


def paper_summary(paper, seen):
    all_diag = slot_diagnostics(paper["slots"], seen)
    whole = all_diag["available_slots"] == paper["total_original_slots"]
    prefix = paper_slice(paper, "first60") if paper["collection_kind"] == "full_exam" else []
    return {**{key: value for key, value in paper.items() if key != "slots"}, **all_diag,
            "usable_slots": sum(s["canonical_qid"] is not None for s in paper["slots"]),
            "all_clean_ready": whole, "first60_clean_ready": bool(prefix) and
            slot_diagnostics(prefix, seen)["available_slots"] == len(prefix)}


def paper_choices(papers, seen, status=None, full=False):
    choices = []
    for paper in papers:
        summary = paper_summary(paper, seen)
        if summary["all_clean_ready"]:
            ready = "ready"
        elif summary["first60_clean_ready"]:
            ready = "first60"
        else:
            ready = "partial" if summary["available_slots"] else "empty"
        if status is None or status == ready:
            row = summary if full else {key: summary[key] for key in
                                        ("paper_id", "title", "available_slots", "total_original_slots")}
            choices.append({**row, "status": ready})
    return choices


def exam_score(paper, slots, outcomes):
    """Count the base once and apply the published penalty to answered errors."""
    require(isinstance(outcomes, dict), "exam outcomes must map display_no to result")
    by_number = {s["display_no"]: s for s in slots}
    normalized = {}
    for display_no, outcome in outcomes.items():
        no = slot_number(display_no)
        require(no in by_number and no not in normalized, f"unknown or duplicate slot: {display_no}")
        require(outcome in ("correct", "wrong", "unanswered"), f"invalid outcome for slot {display_no}")
        normalized[no] = outcome
    score = Decimal(str(paper["base_points"]))
    rule = paper["scoring_rule"]
    penalty = Decimal(str(rule["wrong_penalty_value"]))
    for no, slot in by_number.items():
        outcome = normalized.get(no, "unanswered")
        if outcome == "unanswered":
            score += Decimal(str(rule["unanswered_points"]))
        else:
            require(slot["points"] is not None, f"no official point value for slot {no}")
            points = Decimal(str(slot["points"]))
            if outcome == "correct":
                score += points
            elif rule["wrong_penalty_mode"] == "fixed":
                score -= penalty
            elif rule["wrong_penalty_mode"] == "proportional":
                score -= points * penalty
    return float(score)


def papers_command(build, args):
    seen = expand_seen(build.manifest["exact_reprints"],
                       (row["qid"] for row in history_rows() if "qid" in row))
    papers = build.get("papers")
    matched = filter_papers(papers, args.competition, args.grade)
    if args.cmd == "list_papers":
        return {"papers": paper_choices(matched, seen, args.status, args.full)}
    if args.paper_id:
        require(args.paper_id in papers, f"unknown paper: {args.paper_id}", "NOT_FOUND")
        paper = papers[args.paper_id]
    else:
        require(matched, "no paper matches filters", "NOT_FOUND")
        if len(matched) != 1:
            return {"candidates": paper_choices(matched, seen, full=args.full), "slots": []}
        paper = matched[0]
    slots = paper_slice(paper, args.slice)
    end_slot = args.end_slot if args.end_slot is not None else len(slots)
    require(1 <= args.start_slot <= end_slot <= len(slots), "invalid inclusive slot range within slice")
    diag = slot_diagnostics(slots, seen)
    clean = diag["available_slots"] == len(slots)
    points = [s["points"] for s in slots]
    data = {**paper_summary(paper, seen), "slice": args.slice, "slice_size": len(slots),
            "slice_question_points": round(sum(points), 8) if None not in points else None,
            "slice_diagnostics": diag, "slots": [], "slice_clean_ready": clean,
            "slice_training_est_minutes": minutes_for_slots(len(slots))}
    if args.outcomes is not None:
        data["exam_score"] = exam_score(paper, slots, decode_json(args.outcomes))
    if clean or args.allow_partial:
        usable = [s for s in slots[args.start_slot - 1:end_slot]
                  if s["canonical_qid"] and s["canonical_qid"] not in seen]
        questions = build.select_questions(s["canonical_qid"] for s in usable)
        for slot in usable:
            question = display_question(questions[slot["canonical_qid"]])
            if not args.full:
                question = {key: question[key] for key in ("skill_id", "star", "stem_md")}
            data["slots"].append({**slot, "question": question})
    if not clean:
        alternatives = [paper_summary(other, seen) for other in matched if other != paper]
        ready = f"{'first60' if args.slice == 'first60' else 'all'}_clean_ready"
        data["alternatives"] = [p["paper_id"] for p in alternatives if p[ready]][:3]
    return data


def answers_command(build, qids):
    if any(q.startswith("VAR-") for q in qids):
        bank = build.get("questions")
        variants = variant_cards(build.get("skills"), bank)
    else:
        bank, variants = build.select_questions(qids), {}
    answers = []
    for qid in qids:
        q = bank.get(qid, variants.get(qid))
        require(q is not None, f"unknown question: {qid}", "NOT_FOUND")
        rel = q["path"]
        raw = read_text(checked_card_path(rel, qid, variant=qid in variants))
        lines, (_, _, answer, cpa) = card_sections(raw, rel)

        def rendered(begin, stop):
            text = "\n".join(lines[begin:stop]).strip()
            relative = render_images(text, rel, begin + 1, absolute=False, allow_answer=True)
            return render_images(relative, rel, begin + 1, absolute=True, allow_answer=True)

        answers.append({"qid": qid, "answer_md": rendered(answer, cpa), "cpa_md": rendered(cpa, None),
                        "traps": q.get("grading", {}).get("traps", [])})
    return {"answers": answers}


def decode_json(raw):
    def reject_constant(value):
        raise ValueError(f"invalid JSON number: {value}")

    try:
        return json.loads(raw, parse_constant=reject_constant)
    except ValueError as exc:
        raise CoachError("VALIDATION_ERROR", str(exc)) from None


def round_half_up(value):
    return int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def read_journal():
    entries = []
    ids = set()
    try:
        rows = list(json_rows(JOURNAL, optional=True))
    except CoachError as exc:
        raise CoachError("JOURNAL_CORRUPT", str(exc), 3) from None
    for line, entry in rows:
        event_id = entry.get("event_id")
        require(type(entry.get("seq")) is int and entry["seq"] == len(entries) + 1
                and isinstance(event_id, str) and event_id not in ids
                and isinstance(entry.get("payload_hash"), str)
                and isinstance(entry.get("computed_targets"), dict),
                f"{JOURNAL}:{line}:seq: invalid journal entry", "JOURNAL_CORRUPT", 3)
        ids.add(event_id)
        entries.append(entry)
    return entries


def projection_target(rel):
    direct = (HISTORY, STATUS, OVERVIEW, LEDGER, HANDOFF)
    detail = re.fullmatch(r"profile/(?:mistakes/M-\d{8}-\d{2,}|"
                          r"learning-records/\d{4}-\d{2}-\d{2}-G1-\d{2}-\d{2})\.md", rel)
    path = REPO_ROOT / rel
    require((rel in direct or detail) and Path(os.path.realpath(path)) == path,
            f"invalid journal target: {rel}", "JOURNAL_CORRUPT", 3)
    return path


def recover_pending_events(entries):
    """Replay only targets whose markers lag their journal entry."""
    applied = {}
    paths = {}
    for entry in entries:
        seq = entry["seq"]
        for rel, target in entry["computed_targets"].items():
            if rel not in paths:
                paths[rel] = projection_target(rel)
            path = paths[rel]
            if rel not in applied:
                current = read_text(rel, optional=True)
                if rel == HISTORY:
                    markers = re.findall(r'"last_applied_marker"\s*:\s*"<!-- LAST_APPLIED_SEQ: (\d+) -->"', current)
                else:
                    markers = MARKER.findall(current)
                applied[rel] = int(markers[-1]) if markers else 0
            if applied[rel] >= seq:
                continue
            if rel == HISTORY:
                current = read_text(rel, optional=True)
                existing = current + ("\n" if current and not current.endswith("\n") else "")
                record = "".join(json_text(row) + "\n" for row in target["append"])
                atomic_write(path, existing + record)
            else:
                if rel == HANDOFF:
                    current = read_text(rel, optional=True)
                    if digest(current.encode()) != entry["expected_handoff_sha256"]:
                        continue
                atomic_write(path, target["content"])
            applied[rel] = seq


def marked(text, seq):
    content = MARKER.sub("", text).rstrip()
    prefix = content + "\n\n" if content else ""
    return prefix + f"<!-- LAST_APPLIED_SEQ: {seq} -->\n"


def ck_values(row, key, allowed):
    values = row.get(key, [])
    require(isinstance(values, list) and all(isinstance(ck, str) for ck in values)
            and len(set(values)) == len(values) and set(values) <= allowed,
            f"invalid {key} for {row.get('qid')}")
    return values


def validate_attempt(raw, skills, questions):
    require(isinstance(raw, dict), "attempt must be an object")
    qid, sid, star, result = (raw.get(key) for key in ("qid", "skill_id", "star", "result"))
    require(isinstance(qid, str) and isinstance(result, str) and result in QUALITIES,
            "attempt requires a qid and one of pass, hinted, fail, unanswered")
    question = questions.get(qid)
    inline = qid == "inline-daily"
    if not inline:
        require(question is not None, f"unknown question: {qid}", "NOT_FOUND")
        require(sid == question["skill_id"] and type(star) is int and star == question["star"],
                f"{qid} requires {question['skill_id']} and {question['star']}★", "SKILL_MISMATCH")
    else:
        require(sid is None or isinstance(sid, str) and sid in skills, "invalid inline skill_id")
        require(star is None or type(star) is int and 1 <= star <= 5, "invalid inline star")
    independent, hints, quality = (raw.get(key) for key in ("independent", "hints_used", "recall_quality"))
    require(type(hints) is int and hints >= 0 and type(independent) is bool
            and isinstance(quality, str) and quality in QUALITIES[result],
            f"invalid independence, hints or recall quality for {qid}")
    require((not independent or hints == 0) and (result != "hinted" or hints > 0)
            and (result != "pass" or independent and hints == 0)
            and (quality != "hinted_self_solved" or 1 <= hints <= 2)
            and (result != "unanswered" or not independent and hints == 0),
            f"contradictory result, hints, or recall quality for {qid}")
    valid = {ck["id"] for ck in skills[sid]["checkpoints"]} if sid in skills else set()
    passed = ck_values(raw, "demonstrated_cks", valid)
    failed = ck_values(raw, "failed_cks", valid)
    require(not set(passed) & set(failed) and (not passed or result != "unanswered")
            and (not failed or result != "unanswered"), f"contradictory checkpoint evidence for {qid}")
    error_axes = raw.get("error_axes", [])
    require(isinstance(error_axes, list) and all(isinstance(axis, str)
            and re.fullmatch(r"R[1-4]", axis) for axis in error_axes), "error_axes must contain R1–R4")
    for key in ("given_answer", "note", "stem_md", "archetype"):
        require(key not in raw or isinstance(raw[key], str), f"{key} must be text")
    mistake_id = raw.get("mistake_id")
    require(mistake_id is None or isinstance(mistake_id, str)
            and re.fullmatch(r"M-\d{8}-\d{2,}", mistake_id), "invalid mistake_id")
    require(not mistake_id or not inline, "inline-daily cannot serve as a verified retest")
    return {**raw, "source": "inline-daily" if inline else ("variant" if qid.startswith("VAR-") else "vault"),
            "demonstrated_cks": passed, "failed_cks": failed, "error_axes": error_axes}


def prior_dates(sid, day, history, questions):
    found = set()
    for row in history:
        old_day = row.get("date", "")
        question = questions.get(row.get("qid"), {})
        if (row.get("skill_id", question.get("skill_id")) == sid and row.get("qid") != "inline-daily"
                and row.get("result") != "unanswered" and old_day):
            parsed = parse_date(old_day)
            if parsed < day:
                found.add(parsed)
    directory = REPO_ROOT / "profile/learning-records"
    for path in directory.glob("*.md"):
        raw = path.read_text(encoding="utf-8")
        match = re.search(r"(?m)^skill_id:\s*[`'\" ]*" + re.escape(sid) + r"\b", raw)
        if not match and sid not in path.stem:
            continue
        dated = re.search(r"(?m)^(?:date|学习日期):\s*[`'\" ]*(\d{4}-\d{2}-\d{2})", raw)
        if dated:
            parsed = parse_date(dated[1])
            if parsed < day:
                found.add(parsed)
        elif re.match(r"\d{4}-\d{2}-\d{2}", path.stem):
            parsed = parse_date(path.stem[:10])
            if parsed < day:
                found.add(parsed)
    return found


def advance_skill(old, attempts, event, prior_study_dates, seen):
    checks = dict(old["checks"])
    passed = {ck for att in attempts if att["result"] == "pass" and att["independent"]
              and att["hints_used"] == 0 for ck in att["demonstrated_cks"]}
    failed = {ck for att in attempts for ck in att["failed_cks"]}
    checks.update({ck: "✓" for ck in passed})
    checks.update({ck: "✗" for ck in failed})
    total = len(checks)
    count = sum(value == "✓" for value in checks.values())
    cn = f"C{total}"
    mastery_attempts = attempts if old["status"] == "🌟 精通" else [
        att for att in attempts if att["qid"] not in seen and 2 <= att["star"] <= 4]
    qualifying_cn_stars = [att["star"] for att in mastery_attempts
                           if att["star"] >= 2 and att["result"] == "pass" and att["independent"]
                           and att["hints_used"] == 0 and att["recall_quality"] == "pass_fluent"
                           and cn in att["demonstrated_cks"]]
    independent = [att for att in attempts if att["result"] == "pass" and att["independent"]
                   and att["hints_used"] == 0]
    passed_skill = len(independent) * 10 >= len(attempts) * 9 and not failed
    status, score = old["status"], old["score"]
    clear = event["p0_p1_p2_clear"]
    mode = event["mode"]
    starter = round_half_up(30 + Decimal(25 * count) / total)

    if status == "🌟 精通":
        if not passed_skill:
            status = "⚠️ 需回炉"
        elif max(qualifying_cn_stars, default=0) >= 3:
            score = max(score, 95)
    elif not passed_skill:
        if score >= 30:
            status = "⚠️ 需回炉"
        elif count:
            status, score = "🌱 入门", starter
    elif (clear and mode in ("daily_checkin", "full_paper") and event["is_mixed_blind"]
          and prior_study_dates and count == total and qualifying_cn_stars):
        status, score = "🌟 精通", max(score, 95 if max(qualifying_cn_stars) >= 3 else 90)
    elif (clear and len(attempts) >= 3 and mode in ("micro_quiz", "topic_exam", "full_paper")
          and all(checks[f"C{i}"] == "✓" for i in range(1, total))
          and all(att["independent"] and att["hints_used"] == 0 for att in attempts
                  if att["result"] == "pass")):
        status, score = "🔧 熟练", min(85, max(score, round_half_up(65 + Decimal(20 * count) / total)))
    elif status not in ("🔧 熟练", "⚠️ 需回炉") and count:
        status, score = "🌱 入门", min(59, max(score, starter))

    return {**old, "status": status, "score": score, "checks": checks}, {
        "status": status, "score": score, "checks": checks,
        "skill_accuracy": round(len(independent) / len(attempts), 6),
        "passed_cks": sorted(passed), "failed_cks": sorted(failed),
        "qualifying_cn_stars": qualifying_cn_stars,
        "prior_study_dates": [d.isoformat() for d in sorted(prior_study_dates)],
    }


def advance_memory(old_days, old_stage, old_streak, quality):
    if quality == "fail_or_guessed":
        return 1, STAGES[0], 0
    if quality == "hinted_self_solved":
        return max(2, round_half_up(old_days * Decimal("1.4"))), STAGES[1], 0
    stage = (old_stage if old_stage == STAGES[-1]
             else STAGES[min(STAGES.index(old_stage) + 1, STAGES.index("稳固"))])
    if quality == "pass_slow":
        return max(4, round_half_up(old_days * Decimal("2.2"))), stage, 0
    streak = old_streak + 1
    if streak >= 3:
        stage = "内化归档"
    return max(3, round_half_up(old_days * Decimal("2.8"))), stage, streak


def front_value(text, name, value):
    end = text.index("\n---\n", 4)
    prefix, suffix = text[:end], text[end:]
    pattern = re.compile(r"(?m)^" + name + r":.*$")
    new = f"{name}: {value}"
    if pattern.search(prefix):
        prefix = pattern.sub(lambda _: new, prefix, count=1)
    else:
        prefix += "\n" + new
    return prefix + suffix


def md_cell(value):
    return str(value).replace("|", "｜").replace("\r", " ").replace("\n", " ")


def new_mistake(mid, att, question, day):
    first_qid = att["qid"]
    origin = f"[`{first_qid}`](../../{question['path']})" if question else (
        att.get("stem_md") or "校内散题（题干未提供）")
    axes = ", ".join(att["error_axes"])
    failed = ", ".join(att["failed_cks"])
    sid = att.get("skill_id") or ""
    domain = question.get("domain", "inline-daily")
    title = question.get("grading", {}).get("archetype") or att.get("archetype")
    title = title or f"{sid or '校内散题'} {failed}".strip()
    title = md_cell(title)
    content = f"""---
mistake_id: {mid}
skill_id: {sid}
domain: {domain}
first_wrong_question_id: {first_qid}
failed_cks: [{failed}]
error_axes: [{axes}]
---

# 错题档案 · {title}

## 1. 关联原题
{origin}

## 2. 错误案发现场
- 作答：{md_cell(att.get('given_answer', '未记录'))}
- 要点：{failed or '待定位'}
- 观察：{md_cell(att.get('note', '未记录'))}

## 3. 当场订正与开窍点
待补充。

## 4. 历次换题复测流水
"""
    return {"mistake_id": mid, "first_wrong_qid": first_qid, "archetype": title,
            "domain": domain, "skill_id": sid, "error_axes": axes, "failed_cks": att["failed_cks"],
            "last_retest_qid": first_qid, "S_days": 1, "stage": STAGES[0], "fluent_streak": 0,
            "last_practiced": day.isoformat(), "path": f"profile/mistakes/{mid}.md"}, content


def note_mistake(mistake, text, att, day, first=False):
    stability, stage, streak = advance_memory(mistake["S_days"], mistake["stage"],
                                              mistake["fluent_streak"], att["recall_quality"])
    due = (day + timedelta(days=stability)).isoformat()
    updated = {**mistake, "S_days": stability, "stage": stage, "fluent_streak": streak,
               "last_practiced": day.isoformat(), "next_review_date": due, "last_retest_qid": att["qid"]}
    for key, value in {"mastery_stage": stage, "stability_days": stability, "fluent_streak": streak,
                       "last_practiced": updated["last_practiced"], "next_review_date": due,
                       "last_retest_qid": att["qid"]}.items():
        text = front_value(text, key, value)
    label = "首错" if first else "异卷复测"
    entry = (f"- `{day.isoformat()}` · {label} · `{att['qid']}` · "
             f"`{att['recall_quality']}` · `S_days={stability}` · 下次 `{due}`")
    return updated, MARKER.sub("", text).rstrip() + "\n" + entry + "\n"


def mistake_line(entry):
    return (f"| `{entry['mistake_id']}` | {entry['domain']} | {entry['archetype']} | "
            f"`{entry['first_wrong_qid']}` | {entry['error_axes'] or '—'} | {entry['stage']} | "
            f"{entry['S_days']} | {entry['last_practiced']} | {entry['next_review_date']} | "
            f"[详情](./mistakes/{entry['mistake_id']}.md) |")


def ledger_with_updates(text, updates):
    lines = MARKER.sub("", text).splitlines()
    additions = []
    for entry in updates.values():
        row = mistake_line(entry)
        if "line" in entry:
            lines[entry["line"] - 1] = row
        else:
            additions.append(row)
    if additions:
        for i, line in enumerate(lines):
            if line.startswith("|") and "错题档案ID" in line:
                before, after = lines[:i + 2], lines[i + 2:]
                if after and after[0].startswith("| *待录入*"):
                    after.pop(0)
                lines = before + additions + after
                break
        else:
            invalid(LEDGER, 1, "table", "missing mistake table")
    return "\n".join(lines) + "\n"


def mistake_projections(day, attempts, questions, seen, rows):
    targets = {}
    updates = {}
    for att in attempts:
        qid = att["qid"]
        mid = att.get("mistake_id")
        if mid:
            require(mid in rows and mid not in updates, f"unknown or repeated mistake: {mid}", "NOT_FOUND")
            mistake = enrich_mistake(rows[mid], questions)
            require(day.isoformat() >= mistake["last_practiced"], f"retest predates last session for {mid}",
                    "STATE_CONFLICT", 3)
            require(eligible_retest(mistake, questions.get(qid), questions, seen),
                    f"{qid} does not qualify to retest {mid}", "RETEST_INELIGIBLE")
            if att["result"] == "unanswered":
                continue
            if att["result"] == "pass":
                require(set(mistake["failed_cks"]) <= set(att["demonstrated_cks"]),
                        f"retest {qid} lacks evidence for the failed checkpoints", "RETEST_INELIGIBLE")
            old_text = read_text(mistake["path"])
        elif att["result"] in ("hinted", "fail"):
            already_open = any(row["first_wrong_qid"] == qid and row["stage"] != STAGES[-1]
                               for row in rows.values())
            if qid != "inline-daily" and already_open:
                continue
            prefix = f"M-{day:%Y%m%d}-"
            used = {int(key.removeprefix(prefix)) for key in rows.keys() | updates.keys()
                    if key.startswith(prefix)}
            mid = f"{prefix}{max(used, default=0) + 1:02}"
            mistake, old_text = new_mistake(mid, att, questions.get(qid, {}), day)
        else:
            continue
        updated, content = note_mistake(mistake, old_text, att, day, first=not att.get("mistake_id"))
        targets[updated["path"]] = content
        updates[mid] = updated
    return targets, updates


def stats_by_domain(mastery, skills):
    domains = defaultdict(list)
    for sid, row in mastery.items():
        domains[skills[sid]["domain"]].append(row)
    return {domain: {
        "score": sum(r["score"] for r in rows) / len(rows), "total": len(rows),
        "proficient": sum(r["status"] in LEVELS[:2] for r in rows),
        "stages": Counter(r["status"] for r in rows),
    } for domain, rows in domains.items()}


def percent(value):
    return f"{Decimal(str(value)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)}%"


def projected_status(raw, mastery, skills, questions, papers, day, top):
    total = sum(row["score"] for row in mastery.values())
    count = len(mastery)
    raw = re.sub(r"(?m)^(- \*\*评估基准日期\*\*[：:]\s*)`[^\n`]+`",
                 lambda m: m[1] + f"`{day.isoformat()}`", raw, count=1)
    raw = re.sub(r"(?m)^(- \*\*一年级核心技能树整体掌握度指数\*\*[：:]\s*).*",
                 lambda m: (m[1] + f"**`{percent(total / count)}`**"
                            f"（总得分 `{total} / {count * 100}`，`{count}` 个原子技能点）"), raw, count=1)
    raw = re.sub(r"(各段位分布统计（G1 )\d+( 节点）)", rf"\g<1>{count}\2", raw, count=1)
    rows = Counter(q["skill_id"] for q in questions.values())
    raw = re.sub(r"(?m)^(## 二、 八大领域原子技能点明细账本).*",
                 lambda m: (m[1] + f"（{count} Nodes · 金库已收录 `{len(questions):,}` 题 / "
                            f"`{len(papers)}` 套卷单，`{sum(bool(rows[sid]) for sid in mastery)}/{count}` 节点有题）"),
                 raw, count=1)
    domains = stats_by_domain(mastery, skills)
    for domain, stats in domains.items():
        raw = re.sub(rf"(?m)^(### \d\d [^\n]+`{re.escape(domain)}`\) · 领域均分 )`[^\n`]+`",
                     lambda m: m[1] + f"`{percent(stats['score'])}`", raw)
    for stage in LEVELS:
        sids = [sid for sid, row in mastery.items() if row["status"] == stage]
        detail = "、".join(f"`{sid}`" for sid in sids) or "—"
        pattern = rf"(?m)^\| `{re.escape(stage)}[^\n|]*\|[^\n]*$"
        raw = re.sub(pattern, lambda m: f"| {cells(m[0])[0]} | `{len(sids)} / {count}` | "
                     f"`{percent(100 * len(sids) / count)}` | {detail} |", raw, count=1)
    for sid, state in mastery.items():
        pattern = rf"(?m)^\| `{sid}` \|[^\n]+"

        def detail(match):
            row = cells(match[0])
            row[2] = f"`{state['status']}`"
            row[3] = f"`{state['score']}%`"
            row[4] = "`" + " ".join(ck + mark for ck, mark in state["checks"].items()) + "`"
            row[5] = f"`{rows[sid]} 题`"
            return "| " + " | ".join(row) + " |"

        raw = re.sub(pattern, detail, raw, count=1)
    top_text = "\n".join(f"{i}. `{item['skill_id']}` **{item['name']}** · "
                         f"`{item['priority']}` · `{item['score']}%`"
                         for i, item in enumerate(top, 1)) or "暂无推荐。"
    pattern = r"(?m)^(### 3\. 科学引擎当前 Top 3[^\n]*\n)(?:\d+\. [^\n]*\n|暂无推荐。\n|\n)*"
    return re.sub(pattern, lambda m: m[1] + top_text + "\n\n", raw, count=1)


def projected_overview(raw, mastery, skills):
    overall = percent(sum(r["score"] for r in mastery.values()) / len(mastery))
    raw = re.sub(r"(当前 G1 综合掌握度指数 \*\*`)[^`]+", lambda m: m[1] + overall, raw)
    for domain, stats in stats_by_domain(mastery, skills).items():
        pattern = rf"(?m)^\| `{domain[:2]}`[^\n]+"

        def domain_line(match):
            row = cells(match[0])
            row[1] = f"`{stats['proficient']} / {stats['total']}`"
            row[2] = f"`{percent(stats['score'])}`"
            row[4] = " / ".join(f"{stage} {stats['stages'][stage]}" for stage in LEVELS
                               if stats["stages"][stage])
            return "| " + " | ".join(row) + " |"

        raw = re.sub(pattern, domain_line, raw, count=1)
    return raw


def learning_record(day, sid, skill, evidence):
    return (f"---\ndate: {day.isoformat()}\nskill_id: {sid}\n---\n\n"
            f"# {skill['name']} · 闭卷验收\n\n"
            f"- 段位：{evidence['status']} {evidence['score']}%\n"
            f"- 独立正确率：{percent(evidence['skill_accuracy'] * 100)}\n"
            f"- 已过要点：{' '.join(ck for ck, mark in evidence['checks'].items() if mark == '✓')}\n")


def record_result(payload, entries):
    require(isinstance(payload, dict), "record_result expects a JSON object")
    event_id = payload.get("event_id")
    require(isinstance(event_id, str) and bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}", event_id)),
            "a stable event_id is required")
    payload_hash = digest(json_text(payload, sort_keys=True).encode())
    for entry in entries:
        if entry["event_id"] == event_id:
            require(payload_hash == entry["payload_hash"], f"event_id already committed: {event_id}",
                    "EVENT_CONFLICT", 3)
            return {**entry.get("receipt", {"event_id": event_id, "seq": entry["seq"]}), "replayed": True}

    day = parse_date(payload.get("date"))
    mode = payload.get("mode")
    require(mode in ("daily_checkin", "full_paper", "topic_exam", "micro_quiz", "retest",
                     "teaching", "inline-daily"), "invalid event mode")
    for key in ("p0_p1_p2_clear", "is_mixed_blind", "consume_handoff"):
        require(type(payload.get(key, False)) is bool, f"{key} must be boolean")
    event = {"mode": mode, "p0_p1_p2_clear": payload.get("p0_p1_p2_clear", False),
             "is_mixed_blind": payload.get("is_mixed_blind", False)}
    attempts_raw = payload.get("attempts")
    require(isinstance(attempts_raw, list) and bool(attempts_raw), "attempts must be a nonempty list")

    build = Build()
    bank, skills = build.get("questions"), build.get("skills")
    variants = variant_cards(skills, bank)
    questions = {**bank, **variants}
    attempts = [validate_attempt(raw, skills, questions) for raw in attempts_raw]
    qids = [att["qid"] for att in attempts if att["source"] != "inline-daily"]
    require(len(set(qids)) == len(qids), "duplicate qid in event")
    require(mode != "retest" or all(att.get("mistake_id") for att in attempts),
            "every retest attempt requires mistake_id")
    require(mode != "inline-daily" or not qids, "inline-daily mode accepts inline-daily attempts only")

    history = history_rows()
    seen = expand_seen(questions, (row["qid"] for row in history if "qid" in row))
    ledger = read_text(LEDGER)
    real_mistakes = mistake_rows(ledger)
    mistake_attempts = [att for att in attempts if not att.get("skill_id")
                        or not skills[att["skill_id"]]["is_preview_grade"]]
    require(not any(att.get("mistake_id") for att in attempts if att not in mistake_attempts),
            "preview questions cannot retest mastery mistakes", "RETEST_INELIGIBLE")
    targets, updated_mistakes = mistake_projections(day, mistake_attempts, questions, seen, real_mistakes)
    if updated_mistakes:
        targets[LEDGER] = ledger_with_updates(ledger, updated_mistakes)

    by_skill = defaultdict(list)
    for att in attempts:
        sid = att.get("skill_id")
        if att["source"] != "inline-daily" and not skills[sid]["is_preview_grade"]:
            by_skill[sid].append(att)
    changes = {}
    if by_skill:
        status_md = read_text(STATUS)
        mastery = mastery_rows(status_md, skills)
        for sid, subset in by_skill.items():
            old = mastery[sid]
            mastery[sid], evidence = advance_skill(old, subset, event, prior_dates(sid, day, history, questions), seen)
            changes[sid] = evidence
            if evidence["status"] == "🔧 熟练" and old["status"] != "🔧 熟练":
                path = f"{PROFILE}learning-records/{day.isoformat()}-{sid}.md"
                if not (REPO_ROOT / path).is_file():
                    targets[path] = learning_record(day, sid, skills[sid], evidence)
        due = due_mistakes(day, {k: v for k, v in real_mistakes.items() if k not in updated_mistakes},
                           questions)
        due.extend(m for m in updated_mistakes.values() if m["stage"] != STAGES[-1]
                   and m["next_review_date"] <= day.isoformat())
        top = recommendations(day, skills, mastery, due)
        targets[STATUS] = projected_status(status_md, mastery, skills, bank, build.get("papers"), day, top)
        targets[OVERVIEW] = projected_overview(read_text(OVERVIEW), mastery, skills)

    exam_points = None
    if mode == "full_paper" and payload.get("paper_id"):
        paper = build.get("papers").get(payload["paper_id"])
        require(paper, f"unknown paper: {payload['paper_id']}", "NOT_FOUND")
        scope = payload.get("slice", "all")
        require(scope in ("all", "first60"), "invalid exam slice")
        slots = paper_slice(paper, scope)
        by_qid = {s["canonical_qid"]: s["display_no"] for s in slots if s["canonical_qid"]}
        require(len(qids) == len(attempts) and set(qids) <= by_qid.keys(), "attempt outside original paper slice")
        if all(s["points"] is not None for s in slots):
            outcomes = {by_qid[att["qid"]]: {"pass": "correct", "unanswered": "unanswered",
                                           "hinted": "wrong", "fail": "wrong"}[att["result"]]
                        for att in attempts}
            exam_points = exam_score(paper, slots, outcomes)

    _, revision = handoff_state()
    if payload.get("consume_handoff") and revision and payload.get("expected_handoff_revision") == revision:
        targets[HANDOFF] = ""
    seq = len(entries) + 1
    marker = f"<!-- LAST_APPLIED_SEQ: {seq} -->"
    history_append = [{**att, "date": day.isoformat(), "mode": mode, "event_id": event_id,
                       "last_applied_seq": seq, "last_applied_marker": marker} for att in attempts]
    computed = {HISTORY: {"append": history_append},
                **{rel: {"content": marked(text, seq)} for rel, text in targets.items()}}
    receipt = {"event_id": event_id, "seq": seq, "replayed": False, "skill_updates": changes,
               "mistake_updates": [{k: m[k] for k in ("mistake_id", "stage", "S_days", "fluent_streak",
                                                      "next_review_date")} for m in updated_mistakes.values()],
               "exam_score": exam_points, "handoff_cleared": HANDOFF in targets}
    entry = {"seq": seq, "event_id": event_id, "payload_hash": payload_hash, "receipt": receipt,
             "date": day.isoformat(), "expected_handoff_sha256": revision,
             "computed_targets": computed}
    for rel in computed:
        projection_target(rel)
    journal = read_text(JOURNAL, optional=True)
    if journal and not journal.endswith("\n"):
        journal += "\n"
    atomic_write(REPO_ROOT / JOURNAL, journal + json_text(entry) + "\n")
    recover_pending_events([entry])
    return receipt


def handoff_command(args):
    path = projection_target(HANDOFF)
    if args.set:
        raw = sys.stdin.read() if args.stdin else args.text
        require(isinstance(raw, str) and raw.strip(), "handoff --set requires --text or --stdin")
        require(not re.search(r"(?m)^<!-- (?:HANDOFF_REVISION|LAST_APPLIED_SEQ):", raw),
                "handoff text contains a reserved marker")
        if args.expected_revision is not None:
            _, current = handoff_state()
            require(args.expected_revision == (current or "null"), "bookmark changed since it was displayed",
                    "STATE_CONFLICT", 3)
        content = raw.rstrip() + f"\n\n<!-- HANDOFF_REVISION: {time_ns()} -->\n"
        atomic_write(path, content)
        return {"handoff": raw.strip(), "handoff_revision": digest(content.encode()), "action": "set"}
    previous, revision = handoff_state()
    cleared = bool(revision and args.expected_revision == revision)
    if cleared:
        atomic_write(path, "")
    return {"handoff": previous if args.consume and cleared else None,
            "action": "consume" if args.consume else "skip", "cleared": cleared,
            "handoff_cleared": cleared}


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise CoachError("ARGUMENT_ERROR", message)


def arguments(argv):
    parser = JsonArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="cmd", required=True)
    subs.add_parser("compile").add_argument("--check", action="store_true")
    subs.add_parser("read_profile").add_argument("--as-of")
    subs.add_parser("read_skill").add_argument("skill")
    recall = subs.add_parser("recall_qs")
    recall.add_argument("--purpose", choices=("checkin", "topic", "retest"), required=True)
    recall.add_argument("--skill-id", "--skill", dest="skill_id")
    recall.add_argument("--star", type=int, choices=range(1, 6))
    recall.add_argument("--limit", type=int, default=10)
    recall.add_argument("--target-ck")
    recall.add_argument("--mistake-id")
    recall.add_argument("--as-of")
    list_parser = subs.add_parser("list_papers")
    load = subs.add_parser("load_paper")
    for command in (list_parser, load):
        command.add_argument("--competition")
        command.add_argument("--grade")
        command.add_argument("--full", action="store_true")
    list_parser.add_argument("--status", choices=("ready", "first60", "partial", "empty"))
    load.add_argument("paper_id", nargs="?")
    load.add_argument("--start-slot", type=int, default=1)
    load.add_argument("--end-slot", type=int)
    load.add_argument("--slice", choices=("all", "first60"), default="all")
    load.add_argument("--allow-partial", action="store_true")
    load.add_argument("--outcomes", help="JSON mapping slot number to correct, wrong, or unanswered")
    subs.add_parser("answers").add_argument("--qids", required=True)
    result = subs.add_parser("record_result").add_mutually_exclusive_group(required=True)
    result.add_argument("--json")
    result.add_argument("--stdin", action="store_true")
    handoff = subs.add_parser("handoff")
    action = handoff.add_mutually_exclusive_group(required=True)
    for option in ("set", "consume", "skip"):
        action.add_argument("--" + option, action="store_true")
    handoff.add_argument("--text")
    handoff.add_argument("--expected-revision")
    handoff.add_argument("--stdin", action="store_true")
    return parser.parse_args(argv)


def dispatch(args, entries):
    cmd = args.cmd
    if cmd == "record_result":
        return record_result(decode_json(sys.stdin.read() if args.stdin else args.json), entries)
    if cmd == "handoff":
        require(not (args.stdin and args.text) and (args.set or not (args.stdin or args.text)),
                "--text and --stdin are mutually exclusive and require --set")
        return handoff_command(args)
    build = Build(force=cmd == "compile")
    if cmd == "compile":
        return {key: build.manifest[key] for key in ("build_id", "counts")}
    if cmd == "read_profile":
        return read_profile(build, parse_date(args.as_of) if args.as_of else shanghai_today())
    if cmd == "read_skill":
        return read_skill(build, args.skill)
    if cmd == "recall_qs":
        require(1 <= args.limit <= 200, "--limit must be 1–200")
        require(bool(args.mistake_id) == (args.purpose == "retest"), "--mistake-id requires retest")
        return recall_questions(build, args)
    if cmd == "answers":
        qids = [qid.strip() for qid in args.qids.split(",")]
        require(all(qids), "--qids must be a comma-separated list of IDs")
        return answers_command(build, qids)
    return papers_command(build, args)


def main(argv=None):
    start = perf_counter()
    argv = sys.argv[1:] if argv is None else argv
    cmd = argv[0] if argv else ""
    data = error = None
    status = 0
    try:
        args = arguments(argv)
        cmd = args.cmd
        with file_lock(REPO_ROOT / "profile/.write.lock"):
            entries = read_journal()
            recover_pending_events(entries)
            data = dispatch(args, entries)
    except CoachError as exc:
        status, data = exc.status, exc.data
        error = {"code": exc.code, "message": str(exc)}
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as exc:
        status = 2
        error = {"code": "VALIDATION_ERROR", "message": str(exc)}
    except OSError as exc:
        status = 3
        error = {"code": "IO_ERROR", "message": str(exc)}
    print(json_text({"v": "1.0", "ok": status == 0, "cmd": cmd,
                     "elapsed_ms": round((perf_counter() - start) * 1000, 3),
                     "data": data, "error": error}))
    return status


if __name__ == "__main__":
    sys.exit(main())

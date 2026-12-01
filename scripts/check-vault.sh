#!/usr/bin/env bash
set -euo pipefail

# Deterministic guardrail for the stateful math vault (papers/, questions/, profile/).
# Catches schema errors AND enforces paper-level & question-level deduplication.

REPO="$(cd "$(dirname "$0")/.." && pwd)"
python3 - "$REPO" "$@" <<'PY'
import argparse
from datetime import date
import json
import os
import re
import runpy
import sys

parser = argparse.ArgumentParser()
parser.add_argument("repo")
parser.add_argument("--variant-index", default="profile/variants/INDEX.jsonl",
                    help="validate a candidate index before replacing the published one")
args = parser.parse_args()
repo = args.repo
errors = []

# 0. Check reference/skill-tree.md & profile/skill-tree-status.md parity
skill_tree_path = os.path.join(repo, "reference", "skill-tree.md")
skill_status_path = os.path.join(repo, "profile", "skill-tree-status.md")
valid_skill_ids = set()
g1_skill_ids = set()

if not os.path.isfile(skill_tree_path):
    errors.append("missing reference/skill-tree.md")
else:
    with open(skill_tree_path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            m = re.match(r"^\|\s*`(G[1-6]-\d{2}-\d{2})`\s*\|", raw.strip())
            if not m:
                continue
            sid = m.group(1)
            if sid in valid_skill_ids:
                errors.append(f"reference/skill-tree.md:{lineno} duplicate skill_id '{sid}'")
            valid_skill_ids.add(sid)
            if sid.startswith("G1-"):
                g1_skill_ids.add(sid)
    if len(valid_skill_ids) < 30:
        errors.append(f"reference/skill-tree.md defines only {len(valid_skill_ids)} skill_id(s); expected >= 30")

status_skill_ids = set()
if not os.path.isfile(skill_status_path):
    errors.append("missing profile/skill-tree-status.md")
else:
    with open(skill_status_path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            m = re.match(r"^\|\s*`(G[1-6]-\d{2}-\d{2})`\s*\|", raw.strip())
            if not m:
                continue
            sid = m.group(1)
            if sid in status_skill_ids:
                errors.append(f"profile/skill-tree-status.md:{lineno} duplicate skill_id '{sid}'")
            if valid_skill_ids and sid not in valid_skill_ids:
                errors.append(f"profile/skill-tree-status.md:{lineno} unknown skill_id '{sid}'")
            status_skill_ids.add(sid)
    missing_in_status = sorted(g1_skill_ids - status_skill_ids)
    for sid in missing_in_status:
        errors.append(f"profile/skill-tree-status.md missing G1 skill_id '{sid}' from reference/skill-tree.md")

# 1. Check papers/INDEX.md for duplicate paper_ids and missing PAPER.md
papers_index = os.path.join(repo, "papers", "INDEX.md")
indexed_papers = set()
if os.path.exists(papers_index):
    with open(papers_index, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            m = re.match(r"^\|\s*`(PAPER-[^`]+)`\s*\|", raw.strip())
            if not m:
                continue
            pid = m.group(1)
            if pid in indexed_papers:
                errors.append(f"papers/INDEX.md:{lineno} duplicate paper_id '{pid}'")
            indexed_papers.add(pid)
            p_md = os.path.join(repo, "papers", pid, "PAPER.md")
            if not os.path.isfile(p_md):
                errors.append(f"papers/INDEX.md:{lineno} points to missing file 'papers/{pid}/PAPER.md'")

# 2. Check questions/INDEX.jsonl for schema, skill_id, quality tier, duplicate IDs, and missing files
index_path = os.path.join(repo, "questions", "INDEX.jsonl")
indexed_paths = set()
indexed_ids = set()
indexed_skill_by_id = {}

if os.path.exists(index_path):
    with open(index_path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except Exception as e:
                errors.append(f"questions/INDEX.jsonl:{lineno} invalid JSON: {e}")
                continue
            for req in ("id", "tier", "provenance", "paper", "domain", "skill_id", "archetype", "star", "path"):
                if req not in obj:
                    errors.append(f"questions/INDEX.jsonl:{lineno} missing key '{req}'")
            if obj.get("tier") not in ("S", "A"):
                errors.append(f"questions/INDEX.jsonl:{lineno} invalid quality tier '{obj.get('tier')}' (only 'S' or 'A' allowed in Vault)")
            if not str(obj.get("provenance", "")).strip():
                errors.append(f"questions/INDEX.jsonl:{lineno} empty provenance (unverified source forbidden in Vault)")
            qid = obj.get("id")
            sid = obj.get("skill_id", "")
            dom = obj.get("domain", "")
            if sid:
                if valid_skill_ids and sid not in valid_skill_ids:
                    errors.append(f"questions/INDEX.jsonl:{lineno} invalid skill_id '{sid}' not found in reference/skill-tree.md")
                elif dom and "-" in sid and "-" in dom and sid.split("-")[1] != dom.split("-")[0]:
                    errors.append(f"questions/INDEX.jsonl:{lineno} skill_id '{sid}' domain prefix mismatches domain '{dom}'")
            rel_path = obj.get("path")
            if qid in indexed_ids:
                errors.append(f"questions/INDEX.jsonl:{lineno} duplicate question id '{qid}'")
            if qid:
                indexed_ids.add(qid)
                indexed_skill_by_id[qid] = sid
            if rel_path:
                indexed_paths.add(rel_path)
                abs_q = os.path.join(repo, rel_path)
                if not os.path.isfile(abs_q):
                    errors.append(f"questions/INDEX.jsonl:{lineno} points to missing file '{rel_path}'")

# 3. Scan all question markdown cards in questions/<domain>/*.md
#    Enforce: delimiter, index parity, skill_id parity, unique (paper_id, question_no), and unique normalized stem fingerprint
q_root = os.path.join(repo, "questions")
seen_paper_qno = {}
seen_stem_fp = {}

def extract_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta

def extract_stem_fingerprint(text):
    before_delim = text.split("<!-- QUESTION_END_DELIMITER -->", 1)[0]
    m = re.search(r"##\s*题干\s*\n(.*)", before_delim, re.S)
    if not m:
        return ""
    stem_block = m.group(1)
    # Remove markdown images and clean whitespace/punctuation for dedup comparison
    cleaned_lines = []
    for ln in stem_block.splitlines():
        s = ln.strip()
        if s.startswith("![") or not s:
            continue
        cleaned_lines.append(s)
    joined = " ".join(cleaned_lines)
    # Normalize punctuation and spaces (keep CJK, ASCII letters, and digits)
    norm = re.sub(r"[^\w\u4e00-\u9fff]+", "", joined).lower()
    return norm

for entry in sorted(os.listdir(q_root)):
    dpath = os.path.join(q_root, entry)
    if not os.path.isdir(dpath):
        continue
    for fname in sorted(os.listdir(dpath)):
        if not fname.endswith(".md"):
            continue
        rel = os.path.join("questions", entry, fname)
        fpath = os.path.join(dpath, fname)
        text = open(fpath, "r", encoding="utf-8").read()
        if "<!-- QUESTION_END_DELIMITER -->" not in text:
            errors.append(f"{rel} missing <!-- QUESTION_END_DELIMITER -->")
        if rel not in indexed_paths:
            errors.append(f"{rel} exists on disk but is missing from questions/INDEX.jsonl")

        meta = extract_frontmatter(text)
        qid_fm = meta.get("question_id", "")
        sid_fm = meta.get("skill_id", "")
        dom_fm = meta.get("domain", "")
        if not sid_fm:
            errors.append(f"{rel} missing frontmatter field 'skill_id'")
        else:
            if valid_skill_ids and sid_fm not in valid_skill_ids:
                errors.append(f"{rel} unknown frontmatter skill_id '{sid_fm}'")
            elif dom_fm and "-" in sid_fm and "-" in dom_fm and sid_fm.split("-")[1] != dom_fm.split("-")[0]:
                errors.append(f"{rel} frontmatter skill_id '{sid_fm}' mismatches domain '{dom_fm}'")
            if qid_fm and qid_fm in indexed_skill_by_id and indexed_skill_by_id[qid_fm] != sid_fm:
                errors.append(f"{rel} frontmatter skill_id '{sid_fm}' != INDEX.jsonl skill_id '{indexed_skill_by_id[qid_fm]}'")

        pid = meta.get("paper_id", "")
        qno = meta.get("question_no", "")
        if pid and qno:
            key = (pid, qno)
            if key in seen_paper_qno:
                errors.append(f"{rel} duplicates (paper_id={pid}, question_no={qno}) already in {seen_paper_qno[key]}")
            else:
                seen_paper_qno[key] = rel

        fp = extract_stem_fingerprint(text)
        if not fp:
            errors.append(f"{rel} has empty ## 题干 section")
        elif fp in seen_stem_fp:
            errors.append(f"{rel} has duplicate normalized stem matching {seen_stem_fp[fp]}")
        else:
            seen_stem_fp[fp] = rel

# 4. Validate legacy practice rows and journaled practice metadata.
def records(rel):
    path = os.path.join(repo, rel)
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            if not raw.strip():
                continue
            try:
                obj = json.loads(raw)
                if not isinstance(obj, dict):
                    raise ValueError("expected an object")
            except ValueError as exc:
                errors.append(f"{rel}:{lineno} invalid JSON row: {exc}")
                continue
            yield f"{rel}:{lineno}", obj

def is_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except (TypeError, ValueError):
        return False

last_seq = 0
for loc, obj in records("profile/practice-history.jsonl"):
    for key in ("date", "qid", "result"):
        if not isinstance(obj.get(key), str) or not obj[key]:
            errors.append(f"{loc} missing or invalid '{key}'")
    if "last_applied_seq" in obj:
        seq = obj["last_applied_seq"]
        if (type(seq) is not int or seq < max(1, last_seq)
                or obj.get("last_applied_marker") != f"<!-- LAST_APPLIED_SEQ: {seq} -->"
                or not obj.get("event_id") or not is_date(obj.get("date"))
                or obj.get("result") not in ("pass", "hinted", "fail", "unanswered")):
            errors.append(f"{loc} invalid journaled practice metadata")
        else:
            last_seq = seq

# 5. Validate optional formal variant index without requiring a particular vault size.
variant_paths = set()
if args.variant_index != "profile/variants/INDEX.jsonl" or os.path.exists(os.path.join(repo, args.variant_index)):
    # Resolve the same checkpoints, original paper memberships and mistake bindings as the CLI.
    # Compile in memory so rejection cannot replace CURRENT or the published variant index.
    coach = runpy.run_path(os.path.join(repo, "scripts/coach-tool.py"))
    try:
        skills = coach["compile_skills"]()
        questions = coach["compile_questions"](skills)
        coach["compile_papers"](questions)
        variants = coach["variant_cards"](skills, questions, args.variant_index)
        variant_paths = {row["path"] for row in variants.values()}
    except (coach["CoachError"], ValueError, TypeError, KeyError, OSError) as exc:
        errors.append(str(exc))
variants_dir = os.path.join(repo, "profile", "variants")
if os.path.isdir(variants_dir):
    for name in os.listdir(variants_dir):
        if re.fullmatch(r"VAR-.*\.md", name) and f"profile/variants/{name}" not in variant_paths:
            errors.append(f"profile/variants/{name} missing from variant index")

# 6. Every file in the vault and its stateful asset directories uses a portable format.
allowed_exts = {".md", ".svg", ".jsonl"}
asset_dirs = {"daily-logs", "visuals", "mistakes", "variants"}
raw_exts = {".png", ".jpg", ".jpeg", ".jfif", ".gif", ".webp", ".heic", ".heif", ".avif",
            ".tif", ".tiff", ".bmp", ".pdf", ".doc", ".docx", ".docm", ".html", ".htm", ".mhtml"}
roots = ("papers", "questions", "profile")
for check_root in roots:
    for dirpath, dirnames, filenames in os.walk(os.path.join(repo, check_root)):
        for name in list(dirnames):
            path = os.path.join(dirpath, name)
            if os.path.islink(path):
                errors.append(f"{os.path.relpath(path, repo)} must be a real vault directory")
        for name in filenames:
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, repo)
            ext = os.path.splitext(name)[1].lower()
            asset_area = check_root != "profile" or rel.split("/")[1] in asset_dirs
            if ext in raw_exts or (asset_area and ext not in allowed_exts
                                   and not (check_root == "profile" and ext == ".lock")):
                errors.append(f"{rel} uses a forbidden extension")
            if os.path.islink(path) and not os.path.realpath(path).startswith(os.path.realpath(repo) + "/"):
                errors.append(f"{rel} resolves outside the repository")

if errors:
    for err in errors:
        print(f"ERROR: {err}")
    print(f"FAILED vault check with {len(errors)} error(s).")
    sys.exit(1)
else:
    print(f"OK: Vault guardrail passed ({len(valid_skill_ids)} skill nodes, {len(status_skill_ids)} G1 tracked, {len(indexed_ids)} indexed question card(s) verified, 0 duplicates).")
PY

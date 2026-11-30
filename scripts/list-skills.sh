#!/usr/bin/env bash
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"

printf "%-14s %-22s %-14s\n" "BUCKET" "SKILL" "INVOCATION"
printf "%-14s %-22s %-14s\n" "------" "-----" "----------"

while IFS= read -r skill_md; do
  dir="$(dirname "$skill_md")"
  name="$(basename "$dir")"
  bucket="$(basename "$(dirname "$dir")")"
  if grep -q "^disable-model-invocation:[[:space:]]*true" "$skill_md"; then
    inv="user-invoked"
  else
    inv="model-invoked"
  fi
  printf "%-14s %-22s %-14s\n" "$bucket" "$name" "$inv"
done < <(find "$REPO/skills" -mindepth 3 -maxdepth 3 -name SKILL.md | sort)

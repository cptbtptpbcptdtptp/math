#!/usr/bin/env bash
set -euo pipefail

# Links skills in skills/<bucket>/<name> into:
#   1. Workspace local discovery: <repo>/.agents/skills/<name> (default)
#   2. Optional machine-global harnesses (--global):
#      ~/.claude/skills, ~/.agents/skills, ~/.gemini/config/skills

REPO="$(cd "$(dirname "$0")/.." && pwd)"
GLOBAL=false
if [[ "${1:-}" == "--global" ]]; then
  GLOBAL=true
fi

DESTS=("$REPO/.agents/skills")
if [[ "$GLOBAL" == "true" ]]; then
  DESTS+=("$HOME/.claude/skills" "$HOME/.agents/skills" "$HOME/.gemini/config/skills")
fi

names=()
srcs=()
while IFS= read -r -d '' skill_md; do
  src="$(dirname "$skill_md")"
  names+=("$(basename "$src")")
  srcs+=("$src")
done < <(find "$REPO/skills" -mindepth 3 -maxdepth 3 -name SKILL.md -not -path '*/deprecated/*' -print0 | sort -z)

for DEST in "${DESTS[@]}"; do
  mkdir -p "$DEST"

  # Clean stale broken symlinks inside workspace .agents/skills
  if [[ "$DEST" == "$REPO/.agents/skills" ]]; then
    find "$DEST" -maxdepth 1 -type l ! -exec test -e {} \; -delete
  fi

  for i in "${!names[@]}"; do
    name="${names[$i]}"
    src="${srcs[$i]}"
    target="$DEST/$name"

    if [[ -e "$target" && ! -L "$target" ]]; then
      rm -rf "$target"
    fi

    ln -sfn "$src" "$target"
    echo "linked $name -> $src ($DEST)"
  done
done

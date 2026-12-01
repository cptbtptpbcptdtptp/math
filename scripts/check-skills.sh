#!/usr/bin/env bash
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
errors=0

for bucket in vault coaching diagnostic workflow; do
  while IFS= read -r skill_md; do
    dir="$(dirname "$skill_md")"
    name="$(basename "$dir")"

    # 1. Check frontmatter name matches folder
    fm_name="$(awk '/^---$/{p=!p; next} p && /^name:/{sub(/^name:[[:space:]]*/, ""); print; exit}' "$skill_md")"
    if [[ "$fm_name" != "$name" ]]; then
      echo "ERROR: $skill_md frontmatter name '$fm_name' != dir '$name'"
      errors=$((errors + 1))
    fi

    # 2. Check description exists
    if ! grep -q "^description:" "$skill_md"; then
      echo "ERROR: $skill_md missing description"
      errors=$((errors + 1))
    fi

    # 3. Check agents/openai.yaml exists
    if [[ ! -f "$dir/agents/openai.yaml" ]]; then
      echo "ERROR: missing $dir/agents/openai.yaml"
      errors=$((errors + 1))
    fi

    # 4. Check mirrored docs/<bucket>/<name>.md exists
    mirror="$REPO/docs/$bucket/$name.md"
    if [[ ! -f "$mirror" ]]; then
      echo "ERROR: missing mirrored doc docs/$bucket/$name.md"
      errors=$((errors + 1))
    else
      for section in 它的作用 何时使用 常见问题 生效标志; do
        if ! grep -Fqx "## $section" "$mirror"; then
          echo "ERROR: docs/$bucket/$name.md missing H2 ## $section"
          errors=$((errors + 1))
        fi
      done
    fi

    # 5. Check referenced in top-level README.md & bucket README.md
    if ! grep -q "\`$name\`" "$REPO/README.md"; then
      echo "ERROR: $name not listed in top-level README.md"
      errors=$((errors + 1))
    fi
    if ! grep -q "\`$name\`" "$REPO/skills/$bucket/README.md"; then
      echo "ERROR: $name not listed in skills/$bucket/README.md"
      errors=$((errors + 1))
    fi

    # 6. Check symlinked in .agents/skills/<name>
    if [[ ! -L "$REPO/.agents/skills/$name" ]]; then
      echo "ERROR: $name not linked in .agents/skills/ (run scripts/link-skills.sh)"
      errors=$((errors + 1))
    fi
  done < <(find "$REPO/skills/$bucket" -mindepth 2 -maxdepth 2 -name SKILL.md | sort)
done

if [[ "$errors" -eq 0 ]]; then
  echo "OK: All promoted skills passed frontmatter, openai.yaml, mirrored docs, README, and symlink checks."
else
  echo "FAILED with $errors error(s)."
  exit 1
fi

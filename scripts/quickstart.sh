#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="497"
SKILL_SLUG="pro-reading-information-diet-curator"
REPO_URL="https://github.com/vbc-official/pro-reading-information-diet-curator.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Learning Goals & Topics" "2-4 core domains to stay sharp in (e.g., AI engineering, leadership, history, personal finance)."
  printf '  - %s: %s\n' "Current Time Leaks" "Apps/sites where doomscrolling happens and typical trigger times (morning in bed, lunch, late night)."
  printf '  - %s: %s\n' "Available Reading Time" "Realistic daily/weekly minutes for books, articles, and podcasts."
  printf '  - %s: %s\n' "Preferred Tools" "E-reader, physical books, Readwise Reader/Pocket/Instapaper, RSS reader, or note app."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] 3-Tier Information Diet blueprint tailored to learning goals."
  printf '%s\n' "2. [ ] Anti-Doomscroll phone & browser friction checklist."
  printf '%s\n' "3. [ ] Daily 20-minute reading ritual & Read-It-Later triage workflow."
  printf '%s\n' "4. [ ] 3-Bullet Book/Article synthesis note template."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac

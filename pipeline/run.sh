#!/usr/bin/env bash
# Weekly Raid meta pipeline, stages 1-3b. Stage 4 (substitute + skeptic) is done by Claude per pipeline/RUNBOOK.md.
set -euo pipefail
cd "$(dirname "$0")"
DATE="${1:-$(date -u +%F)}"
python3 scout.py "$DATE"
python3 watch.py "$DATE"
python3 feasibility.py "$DATE"
python3 kits.py                # refreshes AyumiLove kits older than 30 days (cached otherwise)
python3 roles.py "$DATE"       # role teams -> plan/role-teams.md; why + owned replacement -> runs/DATE/substitutes.md
echo "done: pipeline/runs/$DATE/feasibility.md"

#!/usr/bin/env bash
# Weekly Raid meta pipeline, stages 1-3. Stage 4 (substitute + skeptic) is done by Claude per pipeline/RUNBOOK.md.
set -euo pipefail
cd "$(dirname "$0")"
DATE="${1:-$(date -u +%F)}"
python3 scout.py "$DATE"
python3 watch.py "$DATE"
python3 feasibility.py "$DATE"
echo "done: pipeline/runs/$DATE/feasibility.md"

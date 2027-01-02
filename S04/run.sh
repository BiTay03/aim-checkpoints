#!/usr/bin/env bash
# Dùng: bash run.sh v1|v2|v3   (mỗi câu chạy 3 lần)  |  bash run.sh report
set -euo pipefail
cd "$(dirname "$0")"
case "${1:?Dùng: bash run.sh v1|v2|v3|report}" in
  report) python3 report.py ;;
  *) [ -d "skills/$1" ] || { echo "Không có skills/$1" >&2; exit 1; }
     V="$1" MODEL="${MODEL:-sonnet}" python3 run_cases.py ;;
esac

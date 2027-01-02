#!/usr/bin/env bash
# Dùng: bash run.sh trigger|baseline|skill|report
# Mỗi ca chạy trong một bản sao tạm của repo; repo thật không bị sửa.
set -euo pipefail
cd "$(dirname "$0")"
MODE="${1:?Dùng: bash run.sh trigger|baseline|skill|report}"
case "$MODE" in
  report) python3 report.py ;;
  trigger|baseline|skill) MODE="$MODE" MODEL="${MODEL:-sonnet}" python3 run_cases.py ;;
  *) echo "Không rõ chế độ: $MODE" >&2; exit 1 ;;
esac

#!/usr/bin/env bash
# Chạy lại toàn bộ: test script, chạy agent, ghi RESULT.md
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p outputs
bash test-script.sh | tee outputs/test-script.txt
python3 run_agent.py
python3 report.py

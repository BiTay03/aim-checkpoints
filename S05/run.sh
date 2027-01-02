#!/usr/bin/env bash
# Chạy lại toàn bộ: test script, test agent, ghi RESULT.md
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p outputs
bash test-script.sh | tee outputs/test-script.txt
python3 test-agent.py
python3 report.py

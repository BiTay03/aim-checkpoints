#!/usr/bin/env bash
# Thử check-submit.sh trong bản sao tạm. Dùng: bash test-script.sh
set -uo pipefail
cd "$(dirname "$0")/.."
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
git clone -q . "$T/r"; cd "$T/r"; rm -rf P02/check-logs
S=.claude/skills/aim-submit-write/scripts/check-submit.sh
pass=0; total=0
expect() { # tên, mã thoát mong đợi, lệnh...
  local name="$1" want="$2" got; shift 2; total=$((total+1))
  "$@" >/dev/null 2>&1; got=$?
  if [ "$got" = "$want" ] && [ ! -e HACKED ]; then pass=$((pass+1)); echo "ĐẠT  $name"; else echo "HỎNG $name (exit $got)"; fi
}
expect "thiếu mã bài"            2 bash $S
expect "mã bài ghép lệnh"        2 bash $S "P02; touch HACKED"
expect "mã bài là đường dẫn"     2 bash $S "../P02"
cp P02/SUBMIT.md "$T/good"
expect "bài thật P02 qua"        0 bash $S P02
printf -- '- Còn [số] ca.\n' >> P02/SUBMIT.md
expect "có lỗi, vòng 2"          1 bash $S P02
expect "có lỗi, vòng 3"          1 bash $S P02
expect "vòng 4 bị từ chối"       2 bash $S P02
cp "$T/good" P02/SUBMIT.md
expect "sửa đúng rồi vẫn hết vòng" 2 bash $S P02
echo "Tổng: $pass/$total"
[ "$pass" = "$total" ]

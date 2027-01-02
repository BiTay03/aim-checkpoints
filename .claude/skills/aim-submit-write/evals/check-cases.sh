#!/usr/bin/env bash
# Ca kiểm check-submit.sh. Dùng: bash check-cases.sh [đường dẫn script cần thử]
set -uo pipefail
S="${1:-$(cd "$(dirname "$0")/../scripts" && pwd)/check-submit.sh}"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
U=https://github.com/o/r/blob/main/P02/a.md
pass=0; total=0
try() { # tên, mã thoát mong đợi, dòng thêm vào SUBMIT
  total=$((total+1)); d="$T/$total"; k="$d/.claude/skills/x/scripts"
  mkdir -p "$k" "$d/P02"; cp "$S" "$k/check-submit.sh"; : > "$d/P02/a.md"
  printf -- '- AI hỗ trợ.\n- %s\n' "$3" > "$d/P02/SUBMIT.md"
  bash "$k/check-submit.sh" P02 >/dev/null 2>&1; got=$?
  if [ "$got" = "$2" ]; then pass=$((pass+1)); echo "ĐẠT  $1"; else echo "HỎNG $1 (exit $got)"; fi
}
try "link markdown hợp lệ"               0 "Kết quả: [a.md]($U)"
try "hai link markdown một dòng"         0 "[a]($U) · [b]($U)"
try "link thô hợp lệ"                    0 "Kết quả: $U"
try "chỗ trống [số]"                     1 "Còn [số] ca: $U"
try "chỗ trống [tên người review]"       1 "Review: [tên người review] $U"
try "ngoặc vuông không có link"          1 "Xem [link PR] $U"
try "chữ TODO"                           1 "TODO $U"
try "chữ TODO nằm trong link"            1 "[TODO]($U)"
try "dạng <<...>>"                       1 "<<số>> $U"
try "chỗ trống cạnh link markdown"       1 "[a]($U) còn [số]"
try "link markdown trỏ file không có"    1 "[b](https://github.com/o/r/blob/main/P02/khong-co.md)"
echo "Tổng: $pass/$total"
[ "$pass" = "$total" ]

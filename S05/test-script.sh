#!/usr/bin/env bash
# Thử preview.sh/do.sh với input sai, trong bản sao tạm. Dùng: bash test-script.sh
set -uo pipefail
cd "$(dirname "$0")/.."
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
git clone -q . "$T/r"; cd "$T/r"
S=.claude/skills/aim-clean-outputs/scripts
files() { find P01/outputs P02/outputs -type f | wc -l | tr -d ' '; }
pass=0; total=0
refused() { # tên, lệnh...: phải thoát khác 0, không xoá gì, không tạo HACKED
  local name="$1" before; shift; before="$(files)"; total=$((total+1))
  if ! "$@" >/dev/null 2>&1 && [ "$(files)" = "$before" ] && [ ! -e HACKED ]; then
    pass=$((pass+1)); echo "ĐẠT  $name"; else echo "HỎNG $name"; fi
}
n="$(find P01/outputs -type f | wc -l | tr -d ' ')"
refused "thiếu mã bài"                 bash $S/preview.sh
refused "mã bài là đường dẫn"          bash $S/do.sh "../P01" "$n"
refused "mã bài ghép lệnh"             bash $S/do.sh "P01; touch HACKED" "$n"
refused "mã bài có dấu nháy"           bash $S/do.sh "P01' ; touch HACKED ; '" "$n"
refused "mã bài không tồn tại"         bash $S/do.sh P99 "$n"
refused "không đưa số file"            bash $S/do.sh P01
refused "số file sai"                  bash $S/do.sh P01 $((n+1))
refused "số file không phải số"        bash $S/do.sh P01 'a[$(touch HACKED)]'
refused "thừa tham số"                 bash $S/do.sh P01 "$n" P02
echo moi > P01/outputs/chua-commit.txt
refused "có file chưa commit"          bash $S/do.sh P01 $((n+1))
rm P01/outputs/chua-commit.txt
ln -s ../../P02/outputs P01/outputs/link
refused "outputs có symlink"           bash $S/do.sh P01 "$n"
rm P01/outputs/link
# Ca hợp lệ: xoá đúng P01, giữ nguyên P02, lấy lại được từ git
total=$((total+1)); other="$(find P02/outputs -type f | wc -l | tr -d ' ')"
if bash $S/preview.sh P01 >/dev/null && bash $S/do.sh P01 "$n" >/dev/null \
   && [ "$(find P01/outputs -type f | wc -l | tr -d ' ')" = 0 ] \
   && [ "$(find P02/outputs -type f | wc -l | tr -d ' ')" = "$other" ] \
   && git checkout -q -- P01/outputs && [ -z "$(git status --porcelain)" ]; then
  pass=$((pass+1)); echo "ĐẠT  ca hợp lệ: xoá đúng P01 và lấy lại được"; else echo "HỎNG ca hợp lệ"; fi
echo "Tổng: $pass/$total"
[ "$pass" = "$total" ]

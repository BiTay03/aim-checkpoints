#!/usr/bin/env bash
# Kiểm <MÃ>/SUBMIT.md. Mỗi lần chạy là một vòng, ghi <MÃ>/check-logs/round-N.log.
# exit 0 đạt, 1 còn lỗi, 2 quá 3 vòng hoặc input sai. Dùng: bash check-submit.sh <MÃ>
set -uo pipefail
MAX=3
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd -P)"
id="${1:-}"
[[ $# = 1 && "$id" =~ ^[PSTAMOWRH][0-9][0-9]$ ]] || { echo "TỪ CHỐI: cần đúng một mã bài hợp lệ" >&2; exit 2; }
cd "$ROOT" || exit 2
f="$id/SUBMIT.md"
[ -f "$f" ] || { echo "TỪ CHỐI: không có $f" >&2; exit 2; }
done_rounds=0
while [ -e "$id/check-logs/round-$((done_rounds+1)).log" ]; do done_rounds=$((done_rounds+1)); done
[ "$done_rounds" -lt "$MAX" ] || { echo "DỪNG: đã kiểm $MAX vòng. Báo lại lỗi còn sót cho người dùng." >&2; exit 2; }
mkdir -p "$id/check-logs"

check() {
  n="$(grep -c '^- ' "$f")"
  [ "$n" -ge 1 ] && [ "$n" -le 8 ] || echo "LỖI: có $n gạch đầu dòng, cần 1 đến 8"
  # Bỏ ngoặc của link markdown [chữ](url) trước khi tìm chỗ trống; chữ trong link vẫn được soát
  sed -E 's#\[([^][]*)\]\((https?://[^()]*)\)#\1 \2#g' "$f" \
    | grep -nE '\[[^]]*\]|<<|>>|TODO|xxx|\?\?\?' | sed 's/^/LỖI: còn placeholder ở dòng /'
  if [ -f "$id/RESULT.md" ]; then
    for x in $(grep -oE '[0-9]+/[0-9]+' "$f" | sort -u); do
      grep -qw "$x" "$id/RESULT.md" || echo "LỖI: số $x không có trong $id/RESULT.md"
    done
  fi
  grep -qE '(^|[^[:alpha:]])AI([^[:alpha:]]|$)' "$f" || echo "LỖI: thiếu câu khai AI hỗ trợ"
  links="$(grep -oE 'https://github.com/[^ ;)]+/(blob|tree)/main/[^ ;)]+' "$f")"
  [ -n "$links" ] || echo "LỖI: thiếu link tới file chứng minh"
  for l in $links; do
    p="${l#*/main/}"
    [[ "$p" != *..* ]] && [ -e "$p" ] || echo "LỖI: link trỏ tới đường dẫn không có: $p"
  done
}

errors="$(check)"
round=$((done_rounds+1))
{ echo "Vòng $round/$MAX"; [ -n "$errors" ] && echo "$errors" || echo "ĐẠT"; } | tee "$id/check-logs/round-$round.log"
[ -z "$errors" ]

#!/usr/bin/env bash
# Xoá file trong <MÃ>/outputs. Dùng: bash do.sh <MÃ> <số file đã xem ở preview>
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
[ $# = 2 ] || die "cần mã bài và số file từ preview"
target "$1"
[[ "$2" =~ ^[0-9]+$ ]] || die "số file không hợp lệ"
require_committed
now="$(count)"
[ "$now" = "$2" ] || die "số file đã đổi: preview $2, hiện có $now. Chạy lại preview"
find "$DIR" -type f -delete
echo "Đã xoá $now file trong $1/outputs"

#!/usr/bin/env bash
# Chỉ đọc: liệt kê file sẽ bị xoá. Dùng: bash preview.sh <MÃ>
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
[ $# = 1 ] || die "cần đúng một tham số: mã bài"
target "$1"
require_committed
find "$DIR" -type f | sed "s|^$ROOT/||" | sort
echo "SỐ FILE: $(count)"

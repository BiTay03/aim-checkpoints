# Dùng chung cho preview.sh và do.sh. Thư mục đích suy ra từ vị trí script, không nhận từ tham số.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd -P)"

die() { echo "TỪ CHỐI: $*" >&2; exit 1; }

# Đặt DIR từ mã bài; chỉ nhận một chữ cái trong danh sách và hai chữ số.
target() {
  local id="$1"
  [[ "$id" =~ ^[PSTAMOWRH][0-9][0-9]$ ]] || die "mã bài không hợp lệ"
  DIR="$ROOT/$id/outputs"
  [ -d "$DIR" ] || die "không có $id/outputs"
  [ ! -L "$ROOT/$id" ] && [ ! -L "$DIR" ] || die "thư mục là symlink"
  [ -z "$(find "$DIR" -type l)" ] || die "trong outputs có symlink"
}

count() { find "$DIR" -type f | wc -l | tr -d ' '; }

# Chỉ cho xoá khi mọi file đã nằm trong git, để còn lấy lại được.
require_committed() {
  local dirty
  dirty="$(git -C "$ROOT" status --porcelain --untracked-files=all --ignored -- "$DIR")" || die "không đọc được git"
  [ -z "$dirty" ] || die "có file chưa commit trong outputs"
}

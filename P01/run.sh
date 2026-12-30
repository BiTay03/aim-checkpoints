#!/usr/bin/env bash
# Chạy 5 input qua model rồi sinh RESULT.md. Dùng: bash run.sh
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
MODEL="${MODEL:-sonnet}"

rm -rf outputs && mkdir -p outputs/meta
# Gọi từ thư mục trống để CLAUDE.md hay file trong repo không lọt vào request
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

for f in inputs/*.txt; do
  name="$(basename "$f" .txt)"
  echo "Đang chạy $name..." >&2
  python3 -c 'import sys; t=open(sys.argv[1],encoding="utf-8").read(); d=open(sys.argv[2],encoding="utf-8").read(); sys.stdout.write(t.replace("{{content}}", d))' \
    prompts/user_template.md "$f" > "$work/user.txt"
  (cd "$work" && claude -p --model "$MODEL" --output-format json \
    --system-prompt "$(cat "$here/prompts/system.md")" \
    --tools "" --setting-sources "" --strict-mcp-config \
    --disable-slash-commands --no-session-persistence < user.txt) > "$work/resp.json"
  # Ghi nguyên câu trả lời của model, không chỉnh sửa
  python3 - "$work/resp.json" "outputs/$name.json" "outputs/meta/$name.json" <<'PY'
import json, sys, datetime
r = json.load(open(sys.argv[1], encoding="utf-8"))
if r.get("is_error"):
    sys.exit("Gọi model lỗi: " + str(r.get("result")))
open(sys.argv[2], "w", encoding="utf-8").write(r["result"])
json.dump({"models": sorted(r.get("modelUsage", {})), "num_turns": r.get("num_turns"),
           "usage": r.get("usage"), "run_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds")},
          open(sys.argv[3], "w", encoding="utf-8"), indent=2)
PY
done

# validate.py trả mã 1 khi có ca không đạt; vẫn giữ RESULT.md
python3 validate.py > RESULT.md || true
cat RESULT.md

#!/usr/bin/env bash
# Chạy toàn bộ holdout với một phiên bản prompt. Dùng: bash run.sh v1
set -euo pipefail
cd "$(dirname "$0")"
V="${1:?Dùng: bash run.sh v1|v2}"
[ -f "prompts/$V.md" ] || { echo "Không có prompts/$V.md" >&2; exit 1; }
MODEL="${MODEL:-sonnet}" V="$V" python3 - <<'PY'
import datetime, hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path

root, v = Path.cwd(), os.environ["V"]
system = (root / f"prompts/{v}.md").read_text(encoding="utf-8")
rows = [json.loads(l) for l in (root / "holdout.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
out, models = [], set()
with tempfile.TemporaryDirectory() as work:  # thư mục trống, không để file repo lọt vào request
    for r in rows:
        print(f"{v} {r['id']}...", file=sys.stderr)
        # Chỉ gửi nội dung bug; id và nhãn không vào request
        p = subprocess.run(
            ["claude", "-p", "--model", os.environ["MODEL"], "--output-format", "json",
             "--system-prompt", system, "--tools", "", "--setting-sources", "",
             "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence"],
            input=f"<bug>\n{r['text']}\n</bug>\n", capture_output=True, text=True, cwd=work, check=True)
        res = json.loads(p.stdout)
        if res.get("is_error"):
            sys.exit(f"Gọi model lỗi ở {r['id']}: {res.get('result')}")
        models.update(res.get("modelUsage", {}))
        out.append({"id": r["id"], "raw": res["result"]})  # nguyên câu trả lời, không sửa

(root / "outputs").mkdir(exist_ok=True)
(root / f"outputs/{v}.jsonl").write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out), encoding="utf-8")
texts = json.dumps([[r["id"], r["text"]] for r in rows], ensure_ascii=False)
(root / f"outputs/{v}.meta.json").write_text(json.dumps({
    "models": sorted(models),
    "run_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
    "cases": len(out),
    "holdout_text_sha256": hashlib.sha256(texts.encode()).hexdigest(),
}, indent=2), encoding="utf-8")
print(f"Xong {len(out)} ca, ghi outputs/{v}.jsonl")
PY

#!/usr/bin/env bash
# So các phiên bản đã chạy với nhãn trong holdout.jsonl, ghi RESULT.md. Dùng: bash report.sh
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'PY'
import hashlib, json, sys
from pathlib import Path

CATS = {"UI", "API", "DATA", "PERFORMANCE", "SECURITY", "UNKNOWN"}
SEVS = {"S1", "S2", "S3", "S4"}
rows = [json.loads(l) for l in Path("holdout.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
missing = [r["id"] for r in rows if r["category"] not in CATS or r["severity"] not in SEVS]
if missing:
    sys.exit(f"Chưa chấm được: {len(missing)}/{len(rows)} ca thiếu hoặc sai nhãn: {', '.join(missing)}")
texts = json.dumps([[r["id"], r["text"]] for r in rows], ensure_ascii=False)
digest = hashlib.sha256(texts.encode()).hexdigest()

summary, wrong, n = [], [], len(rows)
for v in ("v1", "v2"):
    f = Path(f"outputs/{v}.jsonl")
    if not f.exists():
        continue
    meta = json.loads(Path(f"outputs/{v}.meta.json").read_text(encoding="utf-8"))
    if meta["holdout_text_sha256"] != digest:
        sys.exit(f"Holdout đã đổi sau khi chạy {v}. Chạy lại: bash run.sh {v}")
    raw = {o["id"]: o["raw"] for o in map(json.loads, f.read_text(encoding="utf-8").splitlines())}
    ok = cat = sev = 0
    for r in rows:
        try:
            o = json.loads(raw[r["id"]])
            valid = (set(o) == {"category", "severity", "reason"} and o["category"] in CATS
                     and o["severity"] in SEVS and isinstance(o["reason"], str))
        except (json.JSONDecodeError, KeyError, TypeError):
            valid = False
        if not valid:
            wrong.append(f"| {v} | {r['id']} | {r['category']} {r['severity']} | sai schema |")
            continue
        ok += 1
        cat += o["category"] == r["category"]
        sev += o["severity"] == r["severity"]
        if (o["category"], o["severity"]) != (r["category"], r["severity"]):
            wrong.append(f"| {v} | {r['id']} | {r['category']} {r['severity']} | {o['category']} {o['severity']} |")
    summary.append(f"| {v} | {', '.join(meta['models'])} | {ok}/{n} | {cat}/{n} | {sev}/{n} |")

if not summary:
    sys.exit("Chưa có output nào, chạy bash run.sh v1 trước")
text = "\n".join(["# Kết quả P02", "", "File này do `report.sh` sinh ra, không sửa tay.", "",
    "| Bản | Model | Đúng schema | Đúng category | Đúng severity |", "|---|---|---|---|---|", *summary,
    "", "## Câu sai", "", "| Bản | Ca | Nhãn | Model trả |", "|---|---|---|---|", *wrong, ""])
Path("RESULT.md").write_text(text, encoding="utf-8")
print(text)
PY

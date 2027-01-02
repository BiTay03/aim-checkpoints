import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
A, B = "aim-submit-check", "aim-submit-write"
runs = {p.stem: [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines()]
        for p in sorted((HERE / "outputs").glob("v*.jsonl"))}

def got(r):  # skill đầu tiên được gọi trong hai skill đang thử
    return next((s for s in r["called"] if s in (A, B)), "none")

lines = ["# Kết quả S04", "", "File này do `report.py` sinh ra, không sửa tay.", "",
         f"Model: {', '.join(sorted({m for x in runs.values() for r in x for m in r['models']}))}. Mỗi câu chạy 3 lần.", "",
         "## Tổng hợp", "", f"| Bản | Lượt đúng | Precision {A} | Recall {A} | Precision {B} | Recall {B} | Im lặng đúng |",
         "|---|---|---|---|---|---|---|"]
for v, rs in runs.items():
    cells = [f"{sum(got(r)==r['expected'] for r in rs)}/{len(rs)}"]
    for s in (A, B):
        tp = sum(got(r) == s == r["expected"] for r in rs)
        cells += [f"{tp}/{sum(got(r)==s for r in rs)}", f"{tp}/{sum(r['expected']==s for r in rs)}"]
    none = [r for r in rs if r["expected"] == "none"]
    cells.append(f"{sum(got(r)=='none' for r in none)}/{len(none)}")
    lines.append(f"| {v} | " + " | ".join(cells) + " |")
lines += ["", "## Từng câu (số lần đúng trên 3)", "", "| Ca | Mong đợi | Câu | " + " | ".join(runs) + " |",
          "|---|---|---|" + "---|" * len(runs)]
for r in [x for x in next(iter(runs.values())) if x["rep"] == 1]:
    cells = [f"{sum(got(x)==x['expected'] for x in rs if x['id']==r['id'])}/3" for rs in runs.values()]
    lines.append(f"| {r['id']} | {r['expected']} | {r['prompt']} | " + " | ".join(cells) + " |")
lines += ["", "## Lượt sai", "", "| Bản | Ca | Mong đợi | Đã gọi | Số lần |", "|---|---|---|---|---|"]
for v, rs in runs.items():
    wrong = {}
    for r in rs:
        if got(r) != r["expected"]:
            k = (r["id"], r["expected"], got(r)); wrong[k] = wrong.get(k, 0) + 1
    lines += [f"| {v} | {i} | {e} | {g} | {n} |" for (i, e, g), n in wrong.items()]
(HERE / "RESULT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

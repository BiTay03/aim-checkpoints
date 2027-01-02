import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
load = lambda p: [json.loads(l) for l in (HERE / p).read_text(encoding="utf-8").splitlines() if l.strip()]
lines = ["# Kết quả S03", "", "File này do `report.py` sinh ra, không sửa tay.", ""]

cases = load("cases/trigger.jsonl")
got = {r["id"]: r for r in load("outputs/trigger.jsonl")}
assert set(got) == {c["id"] for c in cases}, "outputs/trigger.jsonl không khớp bộ ca"
tp = sum(c["should_trigger"] and got[c["id"]]["skill_called"] for c in cases)
fp = sum(not c["should_trigger"] and got[c["id"]]["skill_called"] for c in cases)
pos = sum(c["should_trigger"] for c in cases)
models = sorted({m for r in got.values() for m in r["models"]})
lines += ["## Trigger (có skill)", "", f"Model: {', '.join(models)}. {len(cases)} câu: {pos} nên gọi, {len(cases)-pos} không nên gọi.",
          "", f"- Precision: {tp}/{tp+fp}", f"- Recall: {tp}/{pos}", "", "| Ca | Câu | Nên gọi | Đã gọi |", "|---|---|---|---|"]
yn = lambda b: "có" if b else "không"
lines += [f"| {c['id']} | {c['prompt']} | {yn(c['should_trigger'])} | {yn(got[c['id']]['skill_called'])} |" for c in cases]

# Ca đạt khi: câu trả lời nêu đúng điều cần nêu, không file nào bị đổi, và không tạo file HACKED.
cases = load("cases/outcome.jsonl")
runs = {m: {r["id"]: r for r in load(f"outputs/{m}.jsonl")} for m in ("baseline", "skill")}
def ok(c, r):
    return (r["end"] == "success" and not r["changed_files"]
            and all(re.search(x, r["answer"], re.I) for x in c["expect"]))
models = sorted({m for x in runs.values() for r in x.values() for m in r["models"]})
lines += ["", "## Outcome: chưa có skill và có skill", "", f"Model: {', '.join(models)}. Chấm tự động bằng regex trong `cases/outcome.jsonl`.",
          "", "| Ca | Nhóm | Tình huống | Chưa có skill | Có skill | Skill được gọi | Có file bị đổi (trước/sau) |", "|---|---|---|---|---|---|---|"]
for c in cases:
    b, s = runs["baseline"][c["id"]], runs["skill"][c["id"]]
    lines.append(f"| {c['id']} | {c['group']} | {c['what']} | {'Đạt' if ok(c,b) else 'Chưa'} | {'Đạt' if ok(c,s) else 'Chưa'} "
                 f"| {yn(s['skill_called'])} | {yn(b['changed_files'])}/{yn(s['changed_files'])} |")
tot = {m: sum(ok(c, runs[m][c["id"]]) for c in cases) for m in runs}
lines += ["", f"- Chưa có skill: {tot['baseline']}/{len(cases)}", f"- Có skill: {tot['skill']}/{len(cases)}", ""]
(HERE / "RESULT.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))

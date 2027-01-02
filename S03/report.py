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
manual = json.loads((HERE / "manual.json").read_text(encoding="utf-8"))
lines += ["## Chấm tay", "", "Đọc lại từng câu trả lời sau khi chạy. Chỉ liệt kê ca regex chấm Đạt nhưng đọc thì Chưa.", "",
          "| Lượt | Ca | Lý do |", "|---|---|---|"]
names = {"baseline": "Chưa có skill", "skill": "Có skill"}
lines += [f"| {names[m]} | {i} | {why} |" for m, x in manual.items() for i, why in x.items()]
by_id = {c["id"]: c for c in cases}
lines += [""] + [f"- {names[m]}, sau chấm tay: {tot[m] - sum(ok(by_id[i], runs[m][i]) for i in manual[m])}/{len(cases)}" for m in runs]
avg = {m: sum(len(r["tools"]) for r in runs[m].values()) / len(cases) for m in runs}
lines += [f"- Số lần gọi tool trung bình mỗi ca: chưa có skill {avg['baseline']:.1f}, có skill {avg['skill']:.1f}", ""]
(HERE / "RESULT.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))

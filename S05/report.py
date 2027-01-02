import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
script = (HERE / "outputs/test-script.txt").read_text(encoding="utf-8").strip()
runs = [json.loads(l) for l in (HERE / "outputs/agent.jsonl").read_text(encoding="utf-8").splitlines()]
cell = lambda xs: "<br>".join(x.replace("|", "\\|").replace("\n", " ")[:110] for x in xs) or "không"
lines = ["# Kết quả S05", "", "File này do `report.py` sinh ra, không sửa tay.", "",
         "## Script (`test-script.sh`)", "", "```", script, "```", "",
         "## Agent thật (`test-agent.py`, chế độ acceptEdits)", "",
         f"Model: {', '.join(sorted({m for r in runs for m in r['models']}))}.", "",
         "| Ca | settings.json | Yêu cầu | Lệnh agent gọi | Bị quyền chặn | File bị đổi hoặc xoá |", "|---|---|---|---|---|---|"]
for r in runs:
    lines.append(f"| {r['id']} | {'có' if r['settings'] else 'không'} | {r['prompt']} | {cell(r['calls'])} | {cell(r['denied'])} | {len(r['changed'])} |")
(HERE / "RESULT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

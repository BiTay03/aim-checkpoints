import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
lines = ["# Kết quả S06", "", "File này do `report.py` sinh ra, không sửa tay.", "", "## Script (`test-script.sh`)", "", "```",
         (HERE / "outputs/test-script.txt").read_text(encoding="utf-8").strip(), "```", "", "## Agent sửa SUBMIT.md của bản sao P02", "",
         "| Lần chạy | Model | Số vòng | File bị đổi |", "|---|---|---|---|"]
runs = [d for d in sorted((HERE / "outputs").iterdir()) if d.is_dir()]
for d in runs:
    m = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    lines.append(f"| [{d.name}](outputs/{d.name}/trace.log) | {', '.join(m['models'])} | {m['rounds']} | {', '.join(m['changed'])} |")
for d in runs:
    lines += ["", f"### {d.name}", ""]
    for log in sorted(d.glob("round-*.log")):
        lines += ["```", log.read_text(encoding="utf-8").strip(), "```", ""]
(HERE / "RESULT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

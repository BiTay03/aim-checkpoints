#!/usr/bin/env python3
"""Soát output trong outputs/ với tài liệu trong inputs/, in bảng kết quả (markdown)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = {"id", "statement", "type", "source_quote", "testable", "open_question"}


def text(v):
    return isinstance(v, str) and v.strip() != ""


def check(raw, doc):
    """Trả về (danh sách lỗi, object đã parse hoặc None)."""
    try:
        o = json.loads(raw)
    except json.JSONDecodeError as e:
        return [f"R1: không phải JSON thuần ({e.msg})"], None
    if not isinstance(o, dict) or set(o) != {"status", "criteria", "warnings"}:
        return ["schema: cần đúng 3 trường status, criteria, warnings"], None
    errs = []
    crit, warns = o["criteria"], o["warnings"]
    if o["status"] not in ("ok", "no_criteria"):
        errs.append("schema: status không hợp lệ")
    if not isinstance(warns, list) or not all(text(w) for w in warns):
        errs.append("schema: warnings phải là danh sách chuỗi")
    if not isinstance(crit, list):
        return errs + ["schema: criteria phải là danh sách"], None
    if (o["status"] == "no_criteria") != (len(crit) == 0):
        errs.append("R9: status không khớp criteria")
    for i, c in enumerate(crit, 1):
        want = f"AC-{i:02d}"
        if not isinstance(c, dict) or set(c) != FIELDS:
            errs.append(f"{want}: thiếu hoặc thừa trường")
            continue
        if c["id"] != want:
            errs.append(f"{want}: id không liên tục ({c['id']})")
        if not text(c["statement"]):
            errs.append(f"{want}: statement rỗng")
        if c["type"] not in ("functional", "non_functional"):
            errs.append(f"{want}: type không hợp lệ")
        if not text(c["source_quote"]) or c["source_quote"] not in doc:
            errs.append(f"{want}: R4 source_quote không có nguyên văn trong tài liệu")
        if not isinstance(c["testable"], bool):
            errs.append(f"{want}: testable phải là true/false")
        elif c["testable"] and c["open_question"] is not None:
            errs.append(f"{want}: R6 testable=true thì open_question phải là null")
        elif not c["testable"] and not text(c["open_question"]):
            errs.append(f"{want}: R6 testable=false thì phải có open_question")
    return errs, o


def main():
    inputs = sorted((ROOT / "inputs").glob("*.txt"))
    rows, details, models, times, passed = [], [], set(), [], 0
    for f in inputs:
        out = ROOT / "outputs" / f"{f.stem}.json"
        meta = ROOT / "outputs" / "meta" / f"{f.stem}.json"
        if meta.exists():
            m = json.loads(meta.read_text(encoding="utf-8"))
            models.update(m["models"])
            times.append(m["run_at"])
        if out.exists():
            errs, o = check(out.read_text(encoding="utf-8"), f.read_text(encoding="utf-8"))
        else:
            errs, o = ["chưa có output"], None
        passed += not errs
        if o:
            vague = sum(isinstance(c, dict) and c.get("testable") is False for c in o["criteria"])
            info = f"{o['status']} | {len(o['criteria'])} | {vague} | {len(o['warnings'])}"
        else:
            info = "- | - | - | -"
        rows.append(f"| {f.stem} | {'PASS' if not errs else 'FAIL'} | {info} |")
        details += [f"- {f.stem}: {e}" for e in errs]

    print("# Kết quả P01\n")
    print("File này do `validate.py` sinh ra, không sửa tay.\n")
    print(f"- Model: {', '.join(sorted(models)) or 'chưa chạy'}")
    print(f"- Thời điểm chạy: {min(times) if times else 'chưa chạy'}")
    print(f"- Đạt: {passed}/{len(inputs)}\n")
    print("| Ca | Kết quả | status | Số AC | testable=false | Số warnings |")
    print("|---|---|---|---|---|---|")
    print("\n".join(rows))
    print("\n## Lỗi\n")
    print("\n".join(details) or "Không có.")
    return 0 if passed == len(inputs) else 1


if __name__ == "__main__":
    sys.exit(main())

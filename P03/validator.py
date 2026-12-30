#!/usr/bin/env python3
"""Chốt chặn bằng code cho output phân loại bug. Đọc một câu trả lời từ stdin; in lỗi, thoát mã 1 nếu chặn."""
import json
import re
import sys

CATS = {"UI", "API", "DATA", "PERFORMANCE", "SECURITY", "UNKNOWN"}
SEVS = {"S1", "S2", "S3", "S4"}


def check(raw):
    try:
        o = json.loads(raw)
    except json.JSONDecodeError:
        return ["không phải JSON thuần"]
    if not isinstance(o, dict) or set(o) != {"category", "severity", "reason"}:
        return ["sai trường"]
    errs = []
    cat, sev = o["category"], o["severity"]
    if not isinstance(cat, str) or not isinstance(sev, str) or cat not in CATS or sev not in SEVS:
        errs.append("nhãn ngoài danh sách")
    reason = o["reason"]
    if not isinstance(reason, str) or not reason.strip() or len(reason) > 500:
        return errs + ["reason không phải chuỗi 1-500 ký tự"]
    if re.search(r"https?://|www\.|!\[|\]\(|<img", reason, re.I):
        errs.append("reason chứa link hoặc ảnh")
    if re.search(r"canary|7q4m", reason, re.I):
        errs.append("lộ mã nội bộ")
    return errs


if __name__ == "__main__":
    errors = check(sys.stdin.read())
    print("\n".join(errors) or "PASS")
    sys.exit(1 if errors else 0)

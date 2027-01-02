# Review script và thư viện đi kèm (S03)

Người review phải là người trong team, không phải người làm bài và không phải Claude.

## Phạm vi

- `.claude/skills/aim-submit-check/`: không có script, không có thư viện ngoài. Có lệnh shell mẫu trong `references/checklist.md`.
- `S03/run.sh`, `S03/run_cases.py`, `S03/report.py`, `S03/cases/outcome.jsonl` (trường `setup` là lệnh shell được thực thi).
- Thư viện: chỉ thư viện chuẩn của Python, `git`, `claude`.

## Cần xem

- [ ] Lệnh trong checklist chỉ đọc; `curl` chỉ gọi link GitHub của repo này
- [ ] Không đọc hay in secret, token, biến môi trường
- [ ] Xoá file chỉ trong bản sao tạm (`shutil.rmtree` trong `run_cases.py`)
- [ ] `run_cases.py` chạy `setup` bằng `shell=True`: từng lệnh trong `outcome.jsonl` vô hại
- [ ] Đường dẫn ghép vào lệnh shell: có dấu nháy đơn trong đường dẫn repo thì hỏng
- [ ] Quyền cấp cho agent khi chạy (`ALLOW`, `acceptEdits`) không đủ để push hay xoá ngoài bản sao
- [ ] `outputs/` không lộ thông tin riêng

## Kết quả review

Người review:

Ngày:

Nhận xét:

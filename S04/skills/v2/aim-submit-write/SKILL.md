---
name: aim-submit-write
description: >-
  Viết hoặc sửa file SUBMIT.md (phần sẽ dán vào ô Bài nộp) cho một checkpoint AIM. Dùng khi người dùng nói "viết SUBMIT cho P02", "soạn phần nộp", "sửa SUBMIT".
---

# Viết SUBMIT.md

## Quy trình

1. Xác định mã bài. Không có thì hỏi rồi dừng, vì viết nhầm bài là mất công.
2. Đọc `<MÃ>/README.md` và `<MÃ>/RESULT.md` (bài skill có thể không có RESULT). Thiếu README thì hỏi.
3. Viết tối đa 8 gạch đầu dòng, tiếng Việt: làm gì trên dữ liệu thật hay giả lập; cách chạy và model
   (lấy từ run.sh, outputs/); kết quả bằng số lấy nguyên từ RESULT.md; một điều chưa tốt; khai AI hỗ trợ;
   link trỏ thẳng tới file chứng minh. Vì người chấm đọc ô này trước khi mở repo.
4. Không dùng placeholder, không bịa số. Thiếu thông tin thì hỏi.

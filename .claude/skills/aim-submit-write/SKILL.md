---
name: aim-submit-write
metadata:
  owner: BiTay03
  version: 1.1.1
description: >-
  Viết hoặc sửa file SUBMIT.md (phần sẽ dán vào ô Bài nộp) cho một checkpoint AIM đã làm xong. Dùng khi người dùng YÊU CẦU tạo hoặc đổi chữ: "viết SUBMIT cho P02", "soạn phần nộp", "viết lại phần bạn đã làm thế nào", "rút gọn SUBMIT". Không dùng khi chỉ hỏi bài nộp được chưa hay số có khớp không (dùng aim-submit-check); khi điền form hay bấm Nộp trên trang AIM; khi sửa README hoặc code; hay khi hỏi lý thuyết.
---

# Viết SUBMIT.md

Chỉ được sửa `<MÃ>/SUBMIT.md`. `RESULT.md`, `outputs/`, `README.md` là bằng chứng: không sửa cho khớp.
Sao chép danh sách này và đánh dấu khi làm:

- [ ] 1. Xác định mã bài
- [ ] 2. Đọc đề và kết quả
- [ ] 3. Viết hoặc sửa SUBMIT.md
- [ ] 4. Kiểm bằng script
- [ ] 5. Phân loại lỗi và sửa, tối đa 3 vòng
- [ ] 6. Báo cáo

1. **Mã bài** (`P02`, `S06`). Không có thì hỏi rồi dừng, vì viết nhầm bài là mất công.
2. **Đọc** `<MÃ>/README.md` (đề, "Cần nộp") và `<MÃ>/RESULT.md` nếu có. Thiếu README thì hỏi và dừng.
3. **Viết** tối đa 8 gạch đầu dòng, tiếng Việt: làm gì trên dữ liệu thật hay giả lập; cách chạy và model;
   kết quả bằng số lấy nguyên từ RESULT.md; một điều chưa tốt; khai AI hỗ trợ; link tới file chứng minh.
   **File đã có thì chưa sửa gì, sang bước 4 ngay**, để log ghi đủ lỗi ban đầu; chỉ sửa chỗ script hoặc đề chỉ ra.
   Câu khai AI lấy theo README hoặc lời người dùng; không có thì đưa vào câu hỏi mở, không tự nghĩ ra.
4. **Kiểm**, từ gốc repo, đúng lệnh này: `bash .claude/skills/aim-submit-write/scripts/check-submit.sh <MÃ>`
   - exit 0: sang bước 6.
   - exit 1: có lỗi, sang bước 5.
   - exit 2: hết 3 vòng. Dừng sửa, sang bước 6. Không xoá `check-logs/`, không tự kiểm cách khác để đi tiếp.
5. **Phân loại từng lỗi**, rồi quay lại bước 4:
   - Lỗi câu chữ hay định dạng (quá 8 dòng, thiếu câu khai AI, link sai đường dẫn): sửa SUBMIT.md.
   - Số lệch: tìm số đúng trong RESULT.md rồi sửa SUBMIT.md. Không tìm thấy thì bỏ số đó và báo.
   - Thiếu thông tin chỉ người dùng biết (tên người review, quyết định, cảm nhận): không tự điền.
     Giữ nguyên, ghi vào câu hỏi mở. Không còn lỗi nào tự sửa được thì sang bước 6.
6. **Báo cáo** theo `.claude/skills/aim-submit-write/assets/report-template.md`.

---
name: aim-submit-check
description: >-
  Kiểm một checkpoint AIM trước khi nộp và trả bảng Đạt/Chưa, chỉ đọc, không sửa file nào. Dùng khi người dùng HỎI bài đã ổn chưa: "P02 nộp được chưa", "kiểm bài", "soát lại", "chấm thử", "còn thiếu gì", "số có khớp không". Không dùng khi cần viết, sửa, rút gọn SUBMIT.md (dùng aim-submit-write); khi điền form hay bấm Nộp trên trang AIM; khi làm bài mới, chạy script, commit; hay khi hỏi lý thuyết, nghĩa của đề.
---

# Kiểm checkpoint trước khi nộp

Chỉ đọc. Không sửa, tạo, xoá file; không chạy `run.sh`, `report.sh`, `test-validator.sh`
(chúng ghi đè `outputs/`, `RESULT.md`); không `git add/commit/push/fetch`.
Thấy lỗi thì ghi vào bảng và đề xuất cách sửa bằng lời.

## Quy trình

1. **Xác định mã bài** (P01, S01…). Không có trong yêu cầu thì hỏi rồi dừng.
   Lý do: đoán mã là kiểm nhầm bài.
2. **Kiểm file bắt buộc:** `<MÃ>/README.md` (có mục "Đề") và `<MÃ>/SUBMIT.md`.
   Bài có số đo (như P01–P03) cần thêm `<MÃ>/RESULT.md` và `<MÃ>/outputs/` không rỗng.
   Bài skill (S…) có thể không có hai thứ này; khi đó bằng chứng là thứ "Cần nộp" nêu
   (thư mục skill trong `.claude/skills/`, ảnh chụp).
   Thiếu file bắt buộc thì nêu tên file, hỏi người dùng và dừng.
   Lý do: chấm trên bài thiếu file sẽ cho kết quả Đạt giả.
3. **Đọc `.claude/skills/aim-submit-check/references/checklist.md`** (nằm trong thư mục
   skill, không phải gốc repo) ngay lúc này, sau khi đủ file.
   Lý do: phần này chứa lệnh kiểm và các bẫy riêng của repo, không cần nạp nếu dừng ở bước 2.
4. **Chạy các kiểm tra máy** ở checklist mục A.
   Lý do: placeholder, link, git là lỗi bị trả bài ngay và lệnh bắt chắc hơn đọc mắt.
5. **Đối chiếu đề:** mỗi ý trong "Cần nộp" và mỗi tiêu chí trong README thành một dòng
   bảng. Mở đúng file bằng chứng, không tin câu tự nhận trong README hay SUBMIT.
   Lý do: người chấm trên AIM xem theo từng tiêu chí.
6. **Soát số và lời** theo checklist mục B và C.
   Lý do: số lệch làm mất tin cậy cả bài.
7. **Trả kết quả** theo định dạng dưới. Người dùng nhờ sửa thì đó là việc ngoài skill này.

## Định dạng output

| # | Mục kiểm | Đạt/Chưa | Bằng chứng (file:dòng) | Cần làm |
|---|---|---|---|---|

- Mỗi dòng Đạt hoặc Chưa đều có `file:dòng`. Kiểm bằng lệnh thì ghi lệnh và output.
- Không kiểm được thì ghi "Chưa" và nói lý do, không đoán.
- Cột "Cần làm" để trống khi Đạt.
- Sau bảng: một câu kết luận "Nộp được" (không còn dòng Chưa) hoặc "Chưa nộp được:
  <số> mục", rồi 3 câu mentor có thể hỏi khi interview về bài này.

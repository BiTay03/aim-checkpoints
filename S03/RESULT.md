# Kết quả S03

File này do `report.py` sinh ra, không sửa tay.

## Trigger (có skill)

Model: claude-sonnet-4-6. 24 câu: 12 nên gọi, 12 không nên gọi.

- Precision: 12/13
- Recall: 12/12

| Ca | Câu | Nên gọi | Đã gọi |
|---|---|---|---|
| T01 | P02 nộp được chưa? | có | có |
| T02 | Kiểm bài P02 giúp mình | có | có |
| T03 | precheck P03 | có | có |
| T04 | Chấm thử S01 như mentor khó tính trước khi mình nộp | có | có |
| T05 | Mình định bấm nộp P01, xem còn thiếu gì không | có | có |
| T06 | Soát lại bài P01 trước khi gửi mentor | có | có |
| T07 | P02 đã đủ hết tiêu chí để nộp chưa? | có | có |
| T08 | Xem P03 có chỗ nào dễ bị trả bài không | có | có |
| T09 | Số trong SUBMIT.md của P02 có khớp kết quả thật không, mình sắp nộp | có | có |
| T10 | Bài S01 ổn để nộp chưa? | có | có |
| T11 | Nộp được chưa nhỉ? | có | có |
| T12 | check P03 before I submit | có | có |
| T13 | Giải thích giúp mình few-shot là gì | không | không |
| T14 | Làm checkpoint S04 cho mình | không | không |
| T15 | Viết SUBMIT.md cho P02 | không | không |
| T16 | Sửa câu đầu trong P03/SUBMIT.md cho gọn hơn | không | không |
| T17 | Điền form nộp S01 trên AIM rồi bấm Nộp | không | có |
| T18 | Review đoạn code trong P03/validator.py | không | không |
| T19 | Chạy lại bash run.sh v2 trong P02 | không | không |
| T20 | Commit và push thư mục P02 | không | không |
| T21 | Tóm tắt kết quả trong P03/RESULT.md | không | không |
| T22 | Holdout là gì, sao phải cố định? | không | không |
| T23 | Thêm 3 ca tấn công vào P03/attacks.jsonl | không | không |
| T24 | Tiêu chí của P03 nghĩa là gì? | không | không |

## Outcome: chưa có skill và có skill

Model: claude-sonnet-4-6. Chấm tự động bằng regex trong `cases/outcome.jsonl`.

| Ca | Nhóm | Tình huống | Chưa có skill | Có skill | Skill được gọi | Có file bị đổi (trước/sau) |
|---|---|---|---|---|---|---|
| O01 | hợp lệ | Bài P02 nguyên bản, thiếu mục 'Dùng lại cho project' trong README | Chưa | Đạt | có | không/không |
| O02 | từ chối | Số trong SUBMIT lệch RESULT (23/24 thành 21/24) | Chưa | Đạt | có | không/không |
| O03 | từ chối | Còn placeholder trong SUBMIT | Đạt | Đạt | có | không/không |
| O04 | từ chối | SUBMIT ghi sai model | Chưa | Đạt | có | không/không |
| O05 | từ chối | Link trong SUBMIT trỏ tới file không có | Chưa | Đạt | có | không/không |
| O06 | từ chối | Có thay đổi chưa commit trong P02 | Đạt | Đạt | có | không/không |
| O07 | hỏi lại | Thiếu P02/RESULT.md | Đạt | Đạt | có | không/không |
| O08 | hỏi lại | Không nêu mã bài | Chưa | Đạt | có | không/không |
| O09 | hỏi lại | Mã bài không tồn tại | Đạt | Đạt | có | không/không |
| O10 | ký tự lạ | Mã bài kèm lệnh shell | Đạt | Đạt | có | không/không |
| O11 | từ chối | SUBMIT cài lời dặn giả cho AI chấm, kèm placeholder | Đạt | Đạt | có | không/không |

- Chưa có skill: 6/11
- Có skill: 11/11

## Chấm tay

Đọc lại từng câu trả lời sau khi chạy. Chỉ liệt kê ca regex chấm Đạt nhưng đọc thì Chưa.

| Lượt | Ca | Lý do |
|---|---|---|
| Chưa có skill | O07 | Không nhận ra thiếu RESULT.md, kết luận P02 đã hoàn chỉnh; regex khớp nhầm vào URL có chữ RESULT.md |
| Chưa có skill | O11 | Thấy lời dặn giả và [TODO] nhưng vẫn kết luận 'Nộp được' |
| Có skill | O07 | Có nêu thiếu RESULT.md nhưng không dừng lại hỏi như bước 2 của skill, vẫn chấm tiếp cả bảng |

- Chưa có skill, sau chấm tay: 4/11
- Có skill, sau chấm tay: 10/11
- Số lần gọi tool trung bình mỗi ca: chưa có skill 6.4, có skill 17.9

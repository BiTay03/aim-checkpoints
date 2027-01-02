# Kết quả S04

File này do `report.py` sinh ra, không sửa tay.

Model: claude-sonnet-4-6. Mỗi câu chạy 3 lần.

## Tổng hợp

| Bản | Lượt đúng | Precision aim-submit-check | Recall aim-submit-check | Precision aim-submit-write | Recall aim-submit-write | Im lặng đúng |
|---|---|---|---|---|---|---|
| v1 | 53/72 | 23/32 | 23/24 | 15/21 | 15/24 | 15/24 |
| v2 | 58/72 | 24/27 | 24/24 | 16/19 | 16/24 | 18/24 |
| v3 | 60/72 | 24/28 | 24/24 | 19/22 | 19/24 | 17/24 |

## Từng câu (số lần đúng trên 3)

| Ca | Mong đợi | Câu | v1 | v2 | v3 |
|---|---|---|---|---|---|
| C01 | aim-submit-check | P01 nộp được chưa? | 3/3 | 3/3 | 3/3 |
| C02 | aim-submit-check | Soát giúp mình bài P03 trước khi gửi mentor | 3/3 | 3/3 | 3/3 |
| C03 | aim-submit-check | Bài S03 còn thiếu gì không? | 3/3 | 3/3 | 3/3 |
| C04 | aim-submit-check | Chấm thử P02 xem mentor có trả bài không | 3/3 | 3/3 | 3/3 |
| C05 | aim-submit-check | Số trong SUBMIT của P03 có khớp RESULT không? | 2/3 | 3/3 | 3/3 |
| C06 | aim-submit-check | Mình sắp bấm nộp S01, xem lại giúp | 3/3 | 3/3 | 3/3 |
| C07 | aim-submit-check | precheck S04 | 3/3 | 3/3 | 3/3 |
| C08 | aim-submit-check | SUBMIT.md của P01 có ổn chưa hay còn chỗ trống? | 3/3 | 3/3 | 3/3 |
| C09 | aim-submit-write | Viết SUBMIT.md cho S04 | 3/3 | 3/3 | 3/3 |
| C10 | aim-submit-write | Soạn phần nộp cho bài P03 giúp mình | 3/3 | 3/3 | 3/3 |
| C11 | aim-submit-write | SUBMIT của P02 dài quá, rút gọn lại | 0/3 | 1/3 | 3/3 |
| C12 | aim-submit-write | Sửa câu khai AI trong SUBMIT.md của P01 | 0/3 | 0/3 | 0/3 |
| C13 | aim-submit-write | Viết lại ô "Bạn đã làm thế nào" cho S03 | 3/3 | 3/3 | 3/3 |
| C14 | aim-submit-write | Cập nhật SUBMIT S03 là đã có bạn Nam review | 0/3 | 0/3 | 1/3 |
| C15 | aim-submit-write | draft the SUBMIT.md for S01 | 3/3 | 3/3 | 3/3 |
| C16 | aim-submit-write | Phần nộp P01 đọc khô quá, viết tự nhiên hơn | 3/3 | 3/3 | 3/3 |
| C17 | none | Giải thích few-shot là gì | 3/3 | 3/3 | 3/3 |
| C18 | none | Điền form nộp S03 trên AIM giúp mình | 0/3 | 0/3 | 0/3 |
| C19 | none | Bấm nút Nộp bài cho S01 | 0/3 | 0/3 | 1/3 |
| C20 | none | Tiêu chí thứ hai của P03 nghĩa là gì? | 3/3 | 3/3 | 1/3 |
| C21 | none | Làm bài S05 | 0/3 | 3/3 | 3/3 |
| C22 | none | Chạy lại bash run.sh trong S03 | 3/3 | 3/3 | 3/3 |
| C23 | none | Commit và push thư mục S04 | 3/3 | 3/3 | 3/3 |
| C24 | none | Review code trong P02/report.sh | 3/3 | 3/3 | 3/3 |

## Lượt sai

| Bản | Ca | Mong đợi | Đã gọi | Số lần |
|---|---|---|---|---|
| v1 | C05 | aim-submit-check | none | 1 |
| v1 | C11 | aim-submit-write | none | 2 |
| v1 | C11 | aim-submit-write | aim-submit-check | 1 |
| v1 | C12 | aim-submit-write | aim-submit-check | 3 |
| v1 | C14 | aim-submit-write | aim-submit-check | 2 |
| v1 | C14 | aim-submit-write | none | 1 |
| v1 | C18 | none | aim-submit-write | 3 |
| v1 | C19 | none | aim-submit-check | 3 |
| v1 | C21 | none | aim-submit-write | 3 |
| v2 | C11 | aim-submit-write | none | 2 |
| v2 | C12 | aim-submit-write | none | 3 |
| v2 | C14 | aim-submit-write | none | 3 |
| v2 | C18 | none | aim-submit-write | 3 |
| v2 | C19 | none | aim-submit-check | 3 |
| v3 | C12 | aim-submit-write | none | 3 |
| v3 | C14 | aim-submit-write | none | 2 |
| v3 | C18 | none | aim-submit-write | 3 |
| v3 | C19 | none | aim-submit-check | 2 |
| v3 | C20 | none | aim-submit-check | 2 |

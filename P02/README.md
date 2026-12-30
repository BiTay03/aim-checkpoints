# P02 Few-shot examples

## Đề

**Mã:** P02

**Tên:** Few-shot examples

**Đề:** Dùng ví dụ để output ổn định. Bài mẫu: phân loại bug report.

**Cần nộp:** Link prompt có ví dụ, tập holdout và bảng so sánh ít nhất hai phiên bản.

**Tiêu chí**

- Có 3 đến 5 ví dụ đa dạng, đúng hệt định dạng output cần nhận
- Có tập holdout cố định để so các phiên bản prompt

## Dữ liệu

`holdout.jsonl`: 24 bug report giả lập do Claude soạn. Nhãn cũng do Claude điền theo yêu cầu của em, không phải gán tay độc lập, nên điểm số chỉ phản ánh mức khớp giữa hai lần phán đoán của model Claude. Holdout không được dùng làm ví dụ.

## Cách chạy

```bash
bash run.sh v1     # gọi model cho 24 ca, ghi outputs/v1.jsonl
bash run.sh v2
bash report.sh     # so với nhãn, ghi RESULT.md
```

## Nhật ký làm bài

1. Soạn `prompts/v1.md` (chỉ có luật) và 24 bug giả lập.
2. Chạy v1 ngày 30/12/2026, model `claude-sonnet-4-6`.
3. Claude điền nhãn (chưa đọc output v1). Em xem 6 ca dễ cãi (B03, B06, B13, B20, B21, B22) và giữ nguyên, rồi mới chấm.
4. v1: đúng schema 24/24, category 22/24, severity 19/24.
5. Câu sai v1: B06, B17, B18, B22 (ranh giới mức độ), B19, B23 (báo cáo mơ hồ).
6. Viết `prompts/v2.md` = v1 + 4 ví dụ mới, nhắm vào hai nhóm lỗi trên, không trùng câu nào trong holdout.
7. Commit 3529294 (chốt holdout và cả hai prompt), rồi chạy v2.

## Kết quả

| Bản | Đúng schema | Đúng category | Đúng severity |
|---|---|---|---|
| v1 (chỉ luật) | 24/24 | 22/24 | 19/24 |
| v2 (luật + 4 ví dụ) | 24/24 | 23/24 | 22/24 |

- Từ sai thành đúng: B06, B18, B19. Không ca nào từ đúng thành sai.
- Ví dụ 1 ("Hệ thống có vấn đề") gần giống B06, ví dụ 4 (tồn kho sai) gần giống B19, nên hai ca này không chứng minh được ví dụ giúp model tổng quát hoá.
- Bỏ B06 và B19, trên 22 ca: category v1 21/22, v2 21/22; severity v1 19/22, v2 20/22. Chỉ hơn đúng một ca (B18), chưa đủ để nói v2 tốt hơn rõ.
- Ví dụ chưa giúp: B17 (S3/S4), B22 (S2/S3), B23 (báo cáo "chậm chậm" vẫn bị xếp PERFORMANCE thay vì UNKNOWN). Không ví dụ nào minh hoạ riêng ba kiểu ca này.
- Lần sau: định nghĩa rõ hơn ranh giới S2/S3/S4, thử trên bộ bug mới chưa dùng để viết ví dụ, chạy mỗi bản nhiều lần.

## Giới hạn

- Dữ liệu giả lập, nhãn do model Claude điền.
- Ví dụ của v2 được viết sau khi xem lỗi trên chính holdout, nên điểm v2 có phần lạc quan.
- Mỗi bản chạy một lần, chưa đo được model dao động bao nhiêu giữa các lần.
- 3 trong 4 ví dụ là S3, không có ví dụ S1, S4, SECURITY hay PERFORMANCE.
- Holdout dễ (v1 đã đúng category 22/24) và chỉ có 2 ca S2, gần như không đo được ranh giới S2/S3.
- Đúng schema đã là 24/24 từ v1, nên bài chưa cho thấy ví dụ làm định dạng ổn định hơn.


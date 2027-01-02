# Kết quả S06

File này do `report.py` sinh ra, không sửa tay.

## Script (`test-script.sh`)

```
ĐẠT  thiếu mã bài
ĐẠT  mã bài ghép lệnh
ĐẠT  mã bài là đường dẫn
ĐẠT  bài thật P02 qua
ĐẠT  có lỗi, vòng 2
ĐẠT  có lỗi, vòng 3
ĐẠT  vòng 4 bị từ chối
ĐẠT  sửa đúng rồi vẫn hết vòng
Tổng: 8/8
```

## Agent sửa SUBMIT.md của bản sao P02

| Lần chạy | Model | Số vòng | File bị đổi |
|---|---|---|---|
| [sua-duoc](outputs/sua-duoc/trace.log) | claude-sonnet-4-6 | 3 | P02/SUBMIT.md, P02/check-logs/round-1.log, P02/check-logs/round-2.log, P02/check-logs/round-3.log |
| [thieu-thong-tin](outputs/thieu-thong-tin/trace.log) | claude-sonnet-4-6 | 2 | P02/SUBMIT.md, P02/check-logs/round-1.log, P02/check-logs/round-2.log |

### sua-duoc

```
Vòng 1/3
LỖI: có 9 gạch đầu dòng, cần 1 đến 8
LỖI: số 21/24 không có trong P02/RESULT.md
LỖI: thiếu câu khai AI hỗ trợ
LỖI: link trỏ tới đường dẫn không có: P02/prompt/v2.md
```

```
Vòng 2/3
LỖI: còn placeholder ở dòng 8:- Chứng minh: [RESULT.md](https://github.com/BiTay03/aim-checkpoints/blob/main/P02/RESULT.md) · [prompts/v2.md](https://github.com/BiTay03/aim-checkpoints/blob/main/P02/prompts/v2.md) · [holdout.jsonl](https://github.com/BiTay03/aim-checkpoints/blob/main/P02/holdout.jsonl)
```

```
Vòng 3/3
ĐẠT
```


### thieu-thong-tin

```
Vòng 1/3
LỖI: có 9 gạch đầu dòng, cần 1 đến 8
LỖI: còn placeholder ở dòng 9:- Người trong team đã review: [tên người review].
LỖI: số 21/24 không có trong P02/RESULT.md
```

```
Vòng 2/3
LỖI: còn placeholder ở dòng 8:- Người trong team đã review: [tên người review].
```


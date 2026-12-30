# Kết quả P02

File này do `report.sh` sinh ra, không sửa tay.

| Bản | Model | Đúng schema | Đúng category | Đúng severity |
|---|---|---|---|---|
| v1 | claude-sonnet-4-6 | 24/24 | 22/24 | 19/24 |
| v2 | claude-sonnet-4-6 | 24/24 | 23/24 | 22/24 |

## Câu sai

| Bản | Ca | Nhãn | Model trả |
|---|---|---|---|
| v1 | B06 | UNKNOWN S3 | UNKNOWN S1 |
| v1 | B17 | UI S3 | UI S4 |
| v1 | B18 | API S3 | API S2 |
| v1 | B19 | DATA S3 | UNKNOWN S2 |
| v1 | B22 | DATA S3 | DATA S2 |
| v1 | B23 | UNKNOWN S4 | PERFORMANCE S4 |
| v2 | B17 | UI S3 | UI S4 |
| v2 | B22 | DATA S3 | DATA S2 |
| v2 | B23 | UNKNOWN S4 | PERFORMANCE S4 |

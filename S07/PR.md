## Thay đổi
`aim-submit-write` 1.1.0 → 1.1.1 (Patch). `check-submit.sh` không còn coi link markdown `[chữ](url)` là chỗ để trống.
Kèm `metadata: {owner, version}`, `CHANGELOG.md`, `evals/`.

Patch vì quy trình và description giữ nguyên.

## Vì sao
Khi làm S06, script báo lỗi một dòng link hợp lệ, agent phải đổi sang link thô để qua.

## Đánh giá (trước → sau)
| Kiểm | 1.1.0 | 1.1.1 |
|---|---|---|
| `evals/check-cases.sh` | 9/11 | 11/11 |
| Giữ chỗ trống chỉ người dùng biết (4 lần chạy agent) | 2/4 | 2/4 |

## Rủi ro và cách lùi
- `[số](https://…)` giờ được coi là link nên không bị bắt.
- Lỗi đã biết, có từ trước: agent đôi khi xoá dòng cần người dùng điền. Dự định sửa ở 1.2.0.
- Lùi: `git revert` commit merge.

## Ngừng dùng
1.1.0 ngừng dùng khi PR được merge.

## Người review xem giúp
- Dòng `sed` trong `check-submit.sh`.
- Có chấp nhận phát hành khi lỗi "xoá dòng" còn đó không.

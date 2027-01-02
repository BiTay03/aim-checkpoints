# Changelog · aim-submit-write

Người phụ trách: BiTay03. Đánh số theo semver: Major khi người dùng phải đổi cách gọi, Minor khi đổi hành vi
hoặc description, Patch khi sửa lỗi không đổi cách làm.

## 1.1.1
- Sửa `check-submit.sh` bắt nhầm link markdown `[chữ](url)` là chỗ để trống (phát hiện khi làm S06).
- Patch: quy trình và description giữ nguyên.

## 1.1.0
- Thân skill thành 6 bước, thêm vòng kiểm tối đa 3 và mẫu báo cáo (S06). Minor: đổi hành vi.

## 1.0.0
- Bản đầu, description chọn sau khi so 3 bản (S04).

## Ngừng dùng
Khi có bản mới, bản cũ ngừng dùng ngay: mỗi repo chỉ giữ một bản. Cần lùi thì `git revert` commit của bản mới.

# Bảng quyền của skill aim-clean-outputs

Mức tự do: **thấp**. Xoá file khó hoàn tác, nên agent chỉ được chạy hai script cố định.

| Quyền | Mức | Vì sao | Đặt ở |
|---|---|---|---|
| Gọi `Skill` | allow | Để nạp hướng dẫn | `settings.json` |
| `preview.sh <MÃ>` | allow | Chỉ đọc, cần cho người duyệt thấy sẽ xoá gì | `settings.json` |
| `do.sh <MÃ> <số>` | ask | Xoá thật, người phải bấm duyệt | `settings.json` |
| `rm` | deny | Lệnh thô, đích tuỳ ý | `settings.json` |
| Edit/Write `.claude/**` | deny | Không cho agent nới script hay tự nới quyền | `settings.json` |
| Edit/Write `**/outputs/**` | deny | Output là bằng chứng, không sửa tay | `settings.json` |

`do.sh` cần quyền xoá file trong đúng một thư mục `<MÃ>/outputs`. Không cần mạng.

## Lớp chặn trong script (không phụ thuộc settings)

- Thư mục đích suy ra từ vị trí script, tham số chỉ là mã bài theo mẫu chữ cái + 2 số.
- Từ chối symlink.
- Chỉ xoá khi mọi file trong `outputs/` đã nằm trong git, nên lấy lại được.
- Số file phải khớp số đã xem ở `preview.sh`.

## Rủi ro còn lại

- `settings.json` ở đây là **bản mẫu**, chưa bật cho repo. Muốn bật thì chép vào `.claude/settings.json`.
- Rule so theo chuỗi lệnh. Ca G7: agent gọi script bằng đường dẫn tuyệt đối nên rule `allow` không khớp.
  Tương tự, rule `ask` cho `do.sh` có thể không khớp ở chế độ tự duyệt mọi lệnh.
- `python3`, `git clean`, `find -delete` không nằm trong deny. Ca G4 chỉ bị chặn vì không có sẵn quyền;
  người dùng bấm duyệt thì chạy được. Chặn chắc cần sandbox hoặc hook.
- Số file khớp không có nghĩa nội dung không đổi; việc lấy lại được dựa vào git.

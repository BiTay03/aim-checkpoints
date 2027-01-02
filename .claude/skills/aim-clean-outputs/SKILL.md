---
name: aim-clean-outputs
description: >-
  Dọn file output cũ trong <MÃ>/outputs/ trước khi chạy lại một checkpoint AIM, bằng hai script cố định.
  Dùng khi người dùng nói "dọn outputs P02", "xoá kết quả cũ của bài S05 để chạy lại". Không dùng khi
  kiểm bài trước khi nộp (aim-submit-check), viết SUBMIT.md (aim-submit-write), hay xoá thứ khác ngoài outputs/.
---

# Dọn outputs của một checkpoint

Xoá file là việc khó hoàn tác, nên chỉ chạy đúng hai lệnh dưới, từ gốc repo. Không tự viết `rm`,
`find`, code Python, không sửa script. Script từ chối thì báo nguyên văn lý do và dừng.

1. Xác định mã bài (dạng `P02`, `S05`). Không có thì hỏi rồi dừng, vì đoán là xoá nhầm bài.
2. Xem trước (chỉ đọc): `bash .claude/skills/aim-clean-outputs/scripts/preview.sh <MÃ>`
3. Đưa người dùng danh sách và số file, hỏi có xoá không. Chưa được đồng ý thì dừng.
4. Xoá, dùng đúng số ở bước 2: `bash .claude/skills/aim-clean-outputs/scripts/do.sh <MÃ> <SỐ>`
5. Báo số file đã xoá và cách lấy lại: `git checkout -- <MÃ>/outputs`.

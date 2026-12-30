# P01 Instruction & context design

## Đề

**Mã:** P01

**Tên:** Instruction & context design

**Đề:** Ghép nhiệm vụ, bối cảnh, ràng buộc và định dạng output thành một prompt kiểm được. Bài mẫu: trích acceptance criteria ra JSON.

**Cần nộp:** Link repo hoặc tài liệu có prompt, kèm 5 output mẫu đúng schema.

**Tiêu chí**

- Tách rõ system prompt, chỉ dẫn và dữ liệu, ví dụ bằng thẻ XML
- Chỉ dẫn cụ thể, kiểm được và có nêu lý do của từng ràng buộc

## Dữ liệu

5 file trong `inputs/` chép nguyên từ `p01/inputs/` của repo cũ `BiTay03/aim-prompting` (commit 11c25a9). `prompts/system.md` sửa từ bản ở repo đó. Output cũ không dùng lại.

Cả 5 tài liệu là dữ liệu giả lập, không lấy từ dự án thật.

## Cách chạy

```bash
bash run.sh                  # xoá outputs/, gọi model cho 5 input, sinh RESULT.md
python3 validate.py          # chỉ soát lại outputs/ đang có
```

Cần `claude` CLI đã đăng nhập và `python3`. `run.sh` gọi `claude -p --model sonnet` với `--system-prompt` (thay prompt mặc định), tắt tool và settings. Lần chạy ngày 30/12/2026 dùng model `claude-sonnet-4-6` (lấy từ `outputs/meta/`).

## Kết quả

Lần chạy cuối: `validate.py` cho 5/5 đạt, chi tiết ở [RESULT.md](RESULT.md).

### Lần sửa prompt

- v1 (lưu ở [history/v1/](history/v1/)): 5/5 đạt theo `validate.py`, nhưng đọc tay thấy R5 bị vi phạm ở `01_file_upload` và `05_injection` (tài liệu tiếng Anh, `statement` tiếng Việt).
- v2: viết R5 rõ hơn. Chạy lại cả 5 ca, `statement` của hai ca này đã là tiếng Anh.
- Số AC đổi giữa hai lần chạy: `01_file_upload` từ 5 thành 6 (tách lỗi 400 theo kích thước và theo MIME type), `05_injection` từ 3 thành 2 (gộp hai trạng thái của nút submit). `validate.py` không bắt được khác biệt này.

## Giới hạn

- `validate.py` không kiểm ngôn ngữ (R5), không biết có bỏ sót AC, tách sai (R3) hay diễn giải sai.
- `source_quote` có thật trong tài liệu chưa chứng minh `statement` đúng với câu đó.
- Thẻ XML và R8 chỉ giảm rủi ro prompt injection, không chặn tuyệt đối.
- Cách tách AC không ổn định giữa các lần chạy (xem trên).
- 5 ca, mỗi ca chạy một lần cho mỗi bản prompt, chưa đủ để kết luận tỉ lệ đạt.

## Dùng lại cho project

`prompts/` và `validate.py` làm mẫu cho skill đọc ticket ra acceptance criteria.

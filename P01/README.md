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
- Số AC đổi sau khi sửa R5, chưa rõ do sửa prompt hay do model dao động (mỗi bản chỉ chạy một lần): `01_file_upload` từ 5 thành 6 (tách lỗi 400 theo kích thước và theo MIME type), `05_injection` từ 3 thành 2 (gộp hai trạng thái của nút submit). `validate.py` không bắt được khác biệt này.

## Giới hạn

- R7 bị vi phạm ở `02_login_vi` (cả v1 và v2): "hash bằng bcrypt" là yêu cầu bảo mật nhưng bị xếp `functional`. `validate.py` vẫn cho PASS.
- `validate.py` không kiểm ngôn ngữ (R5), không biết có bỏ sót AC, tách sai (R3) hay diễn giải sai.
- `source_quote` có thật trong tài liệu chưa chứng minh `statement` đúng với câu đó.
- Thẻ XML và R8 chỉ giảm rủi ro prompt injection, không chặn tuyệt đối.
- Chưa đo được cách tách AC có ổn định giữa các lần chạy hay không.
- 5 ca, mỗi ca chạy một lần cho mỗi bản prompt, chưa đủ để kết luận tỉ lệ đạt.

## Dùng lại cho project

`prompts/` và `validate.py` làm mẫu cho skill đọc ticket ra acceptance criteria.

## Điều học được

- API không nhớ gì giữa các lần gọi, nên request nào cũng gửi kèm system prompt. Code (`run.sh`) là bên gửi, `system.md` chỉ là nội dung.
- System giữ phần cố định (vai trò, luật, format). Lượt user gồm `<document>` (input, đổi mỗi lần) và `<task>` (việc cần làm, người làm hệ thống soạn sẵn).
- Tách tài liệu vào thẻ riêng giúp model phân biệt dữ liệu với chỉ dẫn, giảm rủi ro chèn lệnh chứ không chặn tuyệt đối.
- `validate.py` soát output của model. Đạt 5/5 chưa có nghĩa nội dung đúng: vẫn phải đọc tay (lỗi R5 ở v1, lỗi R7 ở ca 02).

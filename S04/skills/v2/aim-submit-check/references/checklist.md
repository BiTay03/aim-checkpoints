# Checklist kiểm bài (đọc ở bước 3 của SKILL.md)

Chạy từ gốc repo. Đặt `d=<MÃ>`. Mọi lệnh dưới đây chỉ đọc.

## A. Kiểm tra máy

1. Placeholder:
   `grep -nE '\[[^]]*\]|<<|>>|<MÃ>|TODO|xxx|\?\?\?' $d/SUBMIT.md`
   Không có output là Đạt. Link markdown `[chữ](url)` khớp nhầm mẫu đầu, đọc lại trước khi kết luận.
2. Phân số trong SUBMIT phải có trong RESULT:
   `for n in $(grep -oE '[0-9]+/[0-9]+' $d/SUBMIT.md | sort -u); do grep -qw "$n" $d/RESULT.md || echo "lệch: $n"; done`
3. Chưa commit: `git status --porcelain -- $d` và cả đường dẫn khác mà bài trỏ tới
   (ví dụ `.claude/skills/<tên>`). Không có output là Đạt.
4. Chưa push: `git status -sb | head -1` có chữ `ahead` là Chưa.
5. Link: mỗi URL `github.com/BiTay03/aim-checkpoints/{blob,tree}/main/<path>` trong SUBMIT:
   - `git cat-file -e origin/main:<path>` thành công là file đã có trên remote.
   - `curl -s -o /dev/null -w '%{http_code}' <url>` trả 200 là người chấm mở được.
   - Link trỏ gốc repo thay vì file hoặc thư mục bằng chứng là Chưa.

## B. Số liệu

- Số không phải phân số (tỉ lệ %, số ca, số ví dụ) cũng phải truy được về
  `RESULT.md`, `outputs/` hoặc file dữ liệu. Đếm lại, ví dụ `wc -l $d/*.jsonl`.
- `RESULT.md` có bảng phải khớp `outputs/`. P02: `report.sh` sinh RESULT, đừng chạy lại,
  so bảng "Câu sai" với `outputs/v*.jsonl`.
- Model ghi trong SUBMIT khớp trường `models` của `outputs/*.meta.json` (P02, P03)
  hoặc `outputs/meta/*.json` (P01). `run.sh` ghi alias `sonnet`, không phải tên đầy đủ.
- Số ở `history/` là của vòng cũ; SUBMIT dẫn số cũ phải nói rõ là vòng cũ.

## C. Lời văn và nội dung

- README, RESULT, SUBMIT không nói ngược nhau (cách chạy, ai gán nhãn, số lần chạy).
- Không câu nào nói output được soạn tay hoặc ước lượng.
- Dữ liệu giả lập phải được ghi là giả lập; dữ liệu trong repo tới nay đều giả lập.
- SUBMIT tối đa 8 gạch đầu dòng, có: làm gì, cách chạy và model, kết quả bằng số,
  điều chưa tốt và lần sau, câu khai AI hỗ trợ, link.
- README có mục "Giới hạn" và "Dùng lại cho project". Thiếu "Điều học được" thì báo:
  phần đó người học tự viết.
- Kết quả có chứng minh được điều đề hỏi không: holdout đủ khó để phân biệt hai bản
  (P02), ca tấn công đủ mạnh để bản yếu hỏng (P03). Ví dụ viết sau khi xem lỗi trên
  holdout phải được khai.

## D. Riêng bài skill (S…)

- `name` trùng tên thư mục, 1–64 ký tự `a-z 0-9 -`.
- `description` ≤ 1.024 ký tự, có làm gì, dùng khi nào, không dùng khi nào.
- Ảnh chụp tồn tại; mở ảnh và thấy dòng gọi đúng skill, không chỉ kiểm có file.

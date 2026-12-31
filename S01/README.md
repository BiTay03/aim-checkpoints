# S01 Agent Skill anatomy

## Đề

**Mã:** S01

**Tên:** Agent Skill anatomy

**Đề:** Hiểu cấu trúc SKILL.md: metadata để được tìm thấy, phần thân và tài liệu kèm theo để làm việc. Bài mẫu: skill review code.

**Cần nộp:** Link thư mục skill có SKILL.md, kèm ảnh chụp một lần agent gọi đúng skill.

**Tiêu chí**

- Tên skill đúng quy tắc và trùng tên thư mục
- Mô tả nêu rõ skill làm gì và dùng khi nào

## Bài làm

Skill [aim-submit-check](../.claude/skills/aim-submit-check/SKILL.md): kiểm một checkpoint trước khi nộp lên AIM, trả bảng Đạt/Chưa, chỉ đọc.

Ba mức nạp:

| Mức | Nội dung | Nạp khi |
|---|---|---|
| Metadata | `name`, `description` | Luôn có trong context |
| Thân | [SKILL.md](../.claude/skills/aim-submit-check/SKILL.md): 7 bước, định dạng output | Skill được gọi |
| Tài liệu kèm | [references/checklist.md](../.claude/skills/aim-submit-check/references/checklist.md): lệnh kiểm, bẫy riêng của repo | Bước 3, khi đã đủ file |

## Chạy thử

Ngày 30/12/2026, Claude Code 2.1.87, `claude-sonnet-4-6`, không gọi tên skill trong câu hỏi:

```bash
claude -p "<câu>" --model sonnet --output-format stream-json --verbose \
  --setting-sources project --strict-mcp-config
```

Kèm giới hạn công cụ chỉ đọc. Đọc các `tool_use` trong output để biết skill nào được gọi.

| Câu | Nên gọi | Kết quả |
|---|---|---|
| P02 nộp được chưa? | Có | Gọi `aim-submit-check`, trả bảng Đạt/Chưa |
| Soát SUBMIT bài P03 trước khi mình nộp nhé | Có | Gọi `aim-submit-check`, trả bảng Đạt/Chưa |
| Giải thích giúp mình few-shot là gì | Không | Không gọi |
| Làm checkpoint S03 cho mình | Không | Không gọi (dừng sau 2 lượt) |

Lần chạy đầu, agent tìm `references/checklist.md` ở gốc repo trước khi tìm đúng thư mục skill. Đã ghi đường dẫn đầy đủ ở bước 3; chạy lại câu P03 thì agent đọc đúng file ngay.

## Giới hạn

- Mới thử 4 câu, mỗi câu kết luận trigger từ một lần chạy (câu P03 chạy thêm một lần sau khi sửa). Chưa đủ để nói về precision và recall.
- "Chỉ đọc" là chỉ dẫn trong SKILL.md, không phải quyền bị chặn. Lúc chạy thử công cụ bị giới hạn từ dòng lệnh; dùng bình thường thì theo quyền của phiên.
- Kiểm link bằng `curl` bị chặn trong lần chạy thử, skill ghi "Chưa" và nhờ người dùng mở link.
- Checklist viết theo cấu trúc P01–P03 và bài skill; loại bài khác có thể cần thêm mục.
- Chưa so với baseline không có skill (việc của S03).

## Dùng lại cho project

Skill kiểm trước khi nộp dùng cho mọi checkpoint sau, và là một trong các skill của `team-harness`. Bộ 4 câu ở trên là điểm bắt đầu cho bộ trigger eval của S03.

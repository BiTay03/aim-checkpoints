# S04 Description & trigger engineering

## Đề

**Mã:** S04

**Tên:** Description & trigger engineering

**Đề:** Viết mô tả để agent chọn đúng skill cho đúng việc. Bài mẫu: skill review file .jmx im lặng khi được hỏi lý thuyết load testing.

**Cần nộp:** Link mô tả skill, kèm danh sách câu hỏi đã thử và skill có kích hoạt hay không.

**Tiêu chí**

- Mô tả có: làm gì, dùng khi nào, không dùng khi nào nếu có skill gần giống
- Skill im lặng với các câu hỏi không liên quan

## Bài làm

Hai skill gần nhau: `aim-submit-check` (kiểm bài, chỉ đọc) và `aim-submit-write` (viết `SUBMIT.md`).

| Phần | File |
|---|---|
| Mô tả đang dùng (bản v3) | [aim-submit-check](../.claude/skills/aim-submit-check/SKILL.md), [aim-submit-write](../.claude/skills/aim-submit-write/SKILL.md) |
| Ba bản mô tả | [skills/](skills/) (chỉ khác dòng `description`) |
| 24 câu thử, kèm skill mong đợi | [cases.txt](cases.txt): 8 cho kiểm, 8 cho viết, 8 phải im lặng |
| Đã gọi gì | [RESULT.md](RESULT.md), [outputs/](outputs/) |

Câu thử và ba bản mô tả được commit (`98314ea`) trước khi chạy.

## Cách chạy

```bash
bash run.sh v1      # tương tự v2, v3: mỗi câu 3 lần, trong bản sao tạm của repo
bash run.sh report  # ghi RESULT.md
```

## Kết quả

| Bản | Mô tả | Lượt đúng | Im lặng đúng |
|---|---|---|---|
| v1 | một câu sơ sài | 53/72 | 15/24 |
| v2 | có "dùng khi nào" | 58/72 | 18/24 |
| v3 | thêm "không dùng khi nào", chỉ sang skill kia | 60/72 | 17/24 |

- v3 hơn v2 hai lượt, chênh lệch nhỏ so với nhiễu giữa các lần chạy.
- C11 (rút gọn SUBMIT) tốt lên rõ: v3 đúng 3/3.
- C21 (làm bài mới) bị v1 gọi nhầm, v2 và v3 im lặng.
- C18, C19 (điền form, bấm Nộp) vẫn gọi nhầm, dù v3 đã ghi rõ không dùng. Ghi "không dùng khi" không bảo đảm skill im lặng.
- C20 (hỏi nghĩa tiêu chí) v3 tệ đi: 1/3, trong khi v1 và v2 đúng 3/3.
- C12, C14 (sửa một câu trong SUBMIT) hầu như không gọi skill viết.

## Giới hạn

- Claude soạn cả mô tả lẫn câu thử; bản v3 viết sau khi biết lỗi gọi nhầm ở S03.
- Mỗi lượt tối đa 3 vòng và chỉ có công cụ đọc, không có Edit. Câu yêu cầu sửa (C12, C14) có thể bị ảnh hưởng; chưa kiểm.
- 3 lần mỗi câu, một model.

## Dùng lại cho project

Cách tách cặp skill "soát" và "viết", cùng `run.sh` để so nhiều bản description.

## Việc còn lại

Với việc không được tự làm như bấm Nộp, cần chặn bằng quyền chứ không chỉ bằng mô tả (S05).

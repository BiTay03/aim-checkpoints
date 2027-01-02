# S06 Skill instructions: workflows & feedback loops

## Đề

**Mã:** S06

**Tên:** Skill instructions: workflows & feedback loops

**Đề:** Viết phần thân skill như cách một người giỏi làm việc đó. Bài mẫu: skill sinh test case.

**Cần nộp:** Link SKILL.md có đủ các bước, kèm log một lần chạy có vòng sửa lỗi.

**Tiêu chí**

- Có các bước theo thứ tự và điểm ra quyết định
- Vòng kiểm tra rồi sửa có giới hạn số lần

## Bài làm

Nâng skill `aim-submit-write` (tạo ở S04, chỉ đổi thân, không đổi description).

| Phần | File |
|---|---|
| 6 bước, điểm quyết định | [SKILL.md](../.claude/skills/aim-submit-write/SKILL.md) |
| Vòng kiểm, trần 3 vòng | [check-submit.sh](../.claude/skills/aim-submit-write/scripts/check-submit.sh) |
| Mẫu báo cáo | [report-template.md](../.claude/skills/aim-submit-write/assets/report-template.md) |
| Log có vòng sửa lỗi | [outputs/sua-duoc/trace.log](outputs/sua-duoc/trace.log) |
| Log dừng để hỏi | [outputs/thieu-thong-tin/trace.log](outputs/thieu-thong-tin/trace.log) |
| Bảng kết quả | [RESULT.md](RESULT.md) |

Điểm quyết định: thiếu mã bài hoặc README thì hỏi; script trả 0, 1 hay 2 thì đi ba hướng; mỗi lỗi được phân loại thành tự sửa, tra RESULT.md, hoặc hỏi người dùng.

## Cách chạy

```bash
bash run.sh   # test script, chạy agent trên bản sao P02 đã cài lỗi, ghi RESULT.md
```

## Kết quả

- Script: 8/8, gồm ca vòng thứ 4 bị từ chối.
- Ca sửa được: vòng 1 báo 4 lỗi, vòng 2 còn 1, vòng 3 đạt.
- Ca thiếu thông tin: sửa phần sửa được, giữ nguyên chỗ cần tên người review, đưa vào câu hỏi mở.

## Lần chạy đầu (giữ ở [history/v1/](history/v1/))

- Câu "…cho nộp được" kéo `aim-submit-check` vào trước; một ca không chạy vòng sửa nào.
- Agent sửa trước khi chạy script nên log thiếu lỗi ban đầu, và tự viết câu khai AI.

Đã sửa: bước 3 bắt chạy script trước, câu khai AI không được tự nghĩ; đổi câu yêu cầu thành "Sửa SUBMIT của P02 giúp mình". Việc đổi câu có nghĩa là lỗi định tuyến kia vẫn còn.

## Giới hạn

- Script coi link `[chữ](url)` là chỗ để trống. Ở vòng 2 agent phải đổi sang link thô.
- Script chỉ kiểm số có xuất hiện trong RESULT.md, không kiểm đúng cột.
- Số vòng đếm bằng file trong `check-logs/`; xoá file là đếm lại. Muốn chặn phải dùng quyền (như S05).
- Mỗi ca chạy một lần. Trần 3 vòng mới được thử bằng test script, agent chưa lần nào chạm trần.
- Script chưa được người khác review.

## Dùng lại cho project

Mẫu "script đếm vòng + phân loại lỗi + mẫu báo cáo" dùng lại cho skill sinh test hay sửa lint.

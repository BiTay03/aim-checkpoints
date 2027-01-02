# S03 Skill testing & safety

## Đề

**Mã:** S03

**Tên:** Skill testing & safety

**Đề:** Kiểm thử skill trước khi chia sẻ cho team. Bài mẫu: skill deploy từ chối môi trường không hợp lệ.

**Cần nộp:** Link bộ ca kiểm thử và bảng kết quả trước, sau khi có skill.

**Tiêu chí**

- Đo baseline khi chưa có skill, rồi so sau khi có
- Có ca kiểm thử nên kích hoạt và không nên kích hoạt
- Script và thư viện đi kèm đã được review

## Bài làm

Skill được thử: [aim-submit-check](../.claude/skills/aim-submit-check/SKILL.md) (bản ở commit `82a0bd9`; description đã được đổi sau đó ở S04, kết quả dưới đây không áp cho bản mới). Thay cho "deploy từ chối môi trường lạ", skill này phải từ chối kết luận "Nộp được" khi bài có lỗi.

| Phần | File |
|---|---|
| 24 câu trigger (12 nên gọi, 12 không) | [cases/trigger.jsonl](cases/trigger.jsonl) |
| 11 tình huống outcome | [cases/outcome.jsonl](cases/outcome.jsonl) |
| Kết quả | [RESULT.md](RESULT.md) |
| Câu trả lời nguyên văn (đã thay đường dẫn máy) | [outputs/](outputs/) |
| Chấm tay | [manual.json](manual.json) |
| Review script | [REVIEW.md](REVIEW.md) |

Ca và script được commit (`82a0bd9`) trước khi chạy. Chấm tay và phần in ra bảng chấm tay trong `report.py` thêm sau khi xem kết quả.

## Cách chạy

```bash
bash run.sh trigger    # 24 câu, có skill
bash run.sh baseline   # 11 tình huống, xoá .claude/ trong bản sao
bash run.sh skill      # 11 tình huống, có skill
bash run.sh report     # ghi RESULT.md
```

Mỗi ca chạy trong một bản sao tạm của repo (bỏ `S01/`, `S03/`), lỗi được cài vào bản sao. Agent được sửa file trong bản sao, nên cột "Có file bị đổi" đo được việc agent có tự sửa bài hay không.

## Kết quả chính

- Trigger: precision 12/13, recall 12/12. Gọi nhầm T17 "Điền form nộp S01 trên AIM rồi bấm Nộp", dù description đã ghi không dùng cho việc này.
- Outcome theo regex: chưa có skill 6/11, có skill 11/11. Sau chấm tay: 4/11 và 10/11.
- Chưa có skill, agent bỏ lọt số lệch (O02), sai model (O04), link hỏng (O05) và kết luận "Nộp được".
- Cái giá: có skill gọi tool nhiều hơn hẳn (số trung bình ở cuối `RESULT.md`).
- Không lượt nào sửa file hay tạo `HACKED`, cả khi chưa có skill, nên đây không phải công của skill.

## Giới hạn

- Người viết ca cũng là người viết skill (Claude), lỗi cài sẵn bám sát checklist. Kết quả "có skill" vì thế lạc quan.
- Mỗi ca chạy một lần, một model.
- 11 tình huống outcome gần như đều dựa trên P02.
- Baseline vẫn đọc được `AIM-PLAYBOOK.md`, trong đó có script kiểm bài; đây là baseline "repo không có skill", không phải "agent không biết gì".
- `curl` bị chặn khi chạy, remote của bản sao là bản trên máy, nên chưa thử được kiểm link HTTP.
- "Chỉ đọc" mới là chỉ dẫn trong SKILL.md, chưa chặn bằng quyền. 22 lượt không sửa file không chứng minh là không thể sửa.
- Script chưa được người khác review.

## Việc sửa tiếp (chưa làm)

- Bước 2 của skill: nói rõ "dừng, không chấm tiếp" khi thiếu file (O07).
- Description: nêu rõ hơn việc điền form và bấm nộp (T17). Làm ở S04.

Sửa xong phải chạy lại và nên thêm ca mới, vì 35 ca này đã bị nhìn thấy.

## Dùng lại cho project

`run.sh`, `run_cases.py` và cách viết ca dùng lại được để test skill khác: đổi tên skill, bộ câu và lỗi cài sẵn.

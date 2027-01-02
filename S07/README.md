# S07 Skill distribution & lifecycle

## Đề

**Mã:** S07

**Tên:** Skill distribution & lifecycle

**Đề:** Quản lý skill như quản lý code: có chủ, có phiên bản, có ngày ngừng dùng.

**Cần nộp:** Link PR thay đổi skill, có changelog và kết quả đánh giá.

**Tiêu chí**

- Skill có người phụ trách, phiên bản và changelog
- Thay đổi đi qua PR review kèm kết quả đánh giá

## Bài làm

Phát hành `aim-submit-write` 1.1.1.

| Phần | File |
|---|---|
| Người phụ trách, phiên bản | [SKILL.md](../.claude/skills/aim-submit-write/SKILL.md) |
| Changelog, chính sách ngừng dùng | [CHANGELOG.md](../.claude/skills/aim-submit-write/CHANGELOG.md) |
| Đánh giá từng bản | [evals/](../.claude/skills/aim-submit-write/evals/) |
| Mô tả PR | [PR.md](PR.md) |
| Output thật | [outputs/](outputs/) |

## Cách chạy

```bash
bash .claude/skills/aim-submit-write/evals/check-cases.sh   # ca kiểm script
bash S06/test-script.sh
```

Lần chạy lặp: clone repo ở từng bản rồi chạy `python3 S06/run_agent.py` ba lần, chép ca `thieu-thong-tin` vào `outputs/lap/`.

## Giới hạn

- Mỗi bản mới chạy agent vài lần, một model.
- Chỉ `aim-submit-write` có owner, version và changelog; ba skill còn lại chưa.
- Phân phối mới ở mức `.claude/skills/` của repo, chưa đóng plugin.

## Dùng lại cho project

Khung `metadata` + `CHANGELOG.md` + `evals/<bản>.md` + mô tả PR dùng cho mọi skill của `team-harness`.

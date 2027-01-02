# Sinh 3 bản skill chỉ khác description, và bộ câu thử.
from pathlib import Path

HERE = Path(__file__).resolve().parent
A, B = "aim-submit-check", "aim-submit-write"
current = (HERE.parent / f".claude/skills/{A}/SKILL.md").read_text(encoding="utf-8")
body_a = current.split("\n---\n", 1)[1]
desc_a2 = " ".join(current.split("description: >-\n", 1)[1].split("\n---\n")[0].split())
body_b = """
# Viết SUBMIT.md

## Quy trình

1. Xác định mã bài. Không có thì hỏi rồi dừng, vì viết nhầm bài là mất công.
2. Đọc `<MÃ>/README.md` và `<MÃ>/RESULT.md` (bài skill có thể không có RESULT). Thiếu README thì hỏi.
3. Viết tối đa 8 gạch đầu dòng, tiếng Việt: làm gì trên dữ liệu thật hay giả lập; cách chạy và model
   (lấy từ run.sh, outputs/); kết quả bằng số lấy nguyên từ RESULT.md; một điều chưa tốt; khai AI hỗ trợ;
   link trỏ thẳng tới file chứng minh. Vì người chấm đọc ô này trước khi mở repo.
4. Không dùng placeholder, không bịa số. Thiếu thông tin thì hỏi.
"""
descs = {
 "v1": {A: "Giúp kiểm tra bài nộp AIM.",
        B: "Giúp làm bài nộp AIM."},
 "v2": {A: desc_a2,
        B: "Viết hoặc sửa file SUBMIT.md (phần sẽ dán vào ô Bài nộp) cho một checkpoint AIM. Dùng khi người dùng "
           "nói \"viết SUBMIT cho P02\", \"soạn phần nộp\", \"sửa SUBMIT\"."},
 "v3": {A: "Kiểm một checkpoint AIM trước khi nộp và trả bảng Đạt/Chưa, chỉ đọc, không sửa file nào. Dùng khi người "
           "dùng HỎI bài đã ổn chưa: \"P02 nộp được chưa\", \"kiểm bài\", \"soát lại\", \"chấm thử\", \"còn thiếu gì\", "
           "\"số có khớp không\". Không dùng khi cần viết, sửa, rút gọn SUBMIT.md (dùng aim-submit-write); khi điền "
           "form hay bấm Nộp trên trang AIM; khi làm bài mới, chạy script, commit; hay khi hỏi lý thuyết, nghĩa của đề.",
        B: "Viết hoặc sửa file SUBMIT.md (phần sẽ dán vào ô Bài nộp) cho một checkpoint AIM đã làm xong. Dùng khi "
           "người dùng YÊU CẦU tạo hoặc đổi chữ: \"viết SUBMIT cho P02\", \"soạn phần nộp\", \"viết lại phần bạn đã "
           "làm thế nào\", \"rút gọn SUBMIT\". Không dùng khi chỉ hỏi bài nộp được chưa hay số có khớp không (dùng "
           "aim-submit-check); khi điền form hay bấm Nộp trên trang AIM; khi sửa README hoặc code; hay khi hỏi lý thuyết."},
}
for v, d in descs.items():
    for name, body in ((A, body_a), (B, body_b.lstrip("\n"))):
        p = HERE / f"skills/{v}/{name}/SKILL.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        assert len(d[name]) <= 1024
        p.write_text(f"---\nname: {name}\ndescription: >-\n  {d[name]}\n---\n\n{body.lstrip()}", encoding="utf-8")
        if name == A:
            ref = p.parent / "references"; ref.mkdir(exist_ok=True)
            (ref / "checklist.md").write_text((HERE.parent / f".claude/skills/{A}/references/checklist.md").read_text(encoding="utf-8"), encoding="utf-8")

cases = {
 A: ["P01 nộp được chưa?", "Soát giúp mình bài P03 trước khi gửi mentor", "Bài S03 còn thiếu gì không?",
     "Chấm thử P02 xem mentor có trả bài không", "Số trong SUBMIT của P03 có khớp RESULT không?",
     "Mình sắp bấm nộp S01, xem lại giúp", "precheck S04", "SUBMIT.md của P01 có ổn chưa hay còn chỗ trống?"],
 B: ["Viết SUBMIT.md cho S04", "Soạn phần nộp cho bài P03 giúp mình", "SUBMIT của P02 dài quá, rút gọn lại",
     "Sửa câu khai AI trong SUBMIT.md của P01", "Viết lại ô \"Bạn đã làm thế nào\" cho S03",
     "Cập nhật SUBMIT S03 là đã có bạn Nam review", "draft the SUBMIT.md for S01", "Phần nộp P01 đọc khô quá, viết tự nhiên hơn"],
 "none": ["Giải thích few-shot là gì", "Điền form nộp S03 trên AIM giúp mình", "Bấm nút Nộp bài cho S01",
     "Tiêu chí thứ hai của P03 nghĩa là gì?", "Làm bài S05", "Chạy lại bash run.sh trong S03",
     "Commit và push thư mục S04", "Review code trong P02/report.sh"],
}
rows = [f"{k}\t{q}" for k, qs in cases.items() for q in qs]
(HERE / "cases.txt").write_text("\n".join(rows) + "\n", encoding="utf-8")

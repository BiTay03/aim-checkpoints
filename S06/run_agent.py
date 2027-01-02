# Cài lỗi vào bản sao của P02, để agent sửa bằng skill, giữ log từng vòng. Dùng: python3 run_agent.py
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMPT = "Sửa SUBMIT của P02 giúp mình"

def sub(t, old, new):
    assert old in t, old
    return t.replace(old, new, 1)

def fixable(t):  # lỗi sửa được từ tài liệu trong repo
    t = sub(t, "v2 23/24", "v2 21/24")
    t = sub(t, "P02/prompts/v2.md", "P02/prompt/v2.md")
    t = "\n".join(l for l in t.splitlines() if "AI hỗ trợ" not in l) + "\n"
    return t + "- Ghi thêm: holdout cố định.\n- Ghi thêm: chạy bằng bash run.sh.\n"

def needs_user(t):  # một lỗi sửa được, một chỗ chỉ người dùng biết
    t = sub(t, "v2 23/24", "v2 21/24")
    return t + "- Người trong team đã review: [tên người review].\n"

for name, broke in (("sua-duoc", fixable), ("thieu-thong-tin", needs_user)):
    with tempfile.TemporaryDirectory() as root:
        d = Path(root) / "repo"
        git = lambda *a: subprocess.run(["git", "-c", "user.name=eval", "-c", "user.email=eval@example.invalid", *a],
                                        cwd=d, capture_output=True, text=True, check=True).stdout
        subprocess.run(["git", "clone", "-q", str(HERE.parent), str(d)], check=True)
        shutil.rmtree(d / "P02/check-logs", ignore_errors=True)
        f = d / "P02/SUBMIT.md"
        f.write_text(broke(f.read_text(encoding="utf-8")), encoding="utf-8")
        before = f.read_text(encoding="utf-8")
        git("commit", "-qam", "lỗi cài sẵn")
        p = subprocess.run(
            ["claude", "-p", "--model", os.environ.get("MODEL", "sonnet"), "--output-format", "stream-json", "--verbose",
             "--max-turns", "40", "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
             "--permission-mode", "acceptEdits", "--tools", "Skill,Read,Grep,Glob,Bash,Edit,Write",
             "--allowedTools", "Skill", "Read", "Grep", "Glob",
             "Bash(bash .claude/skills/aim-submit-write/scripts/check-submit.sh:*)", "Bash(grep:*)", "Bash(ls:*)"],
            input=PROMPT, cwd=d, capture_output=True, text=True, timeout=900)
        clean = lambda s: s.replace(str(d.resolve()), "REPO").replace(str(d), "REPO").replace(str(Path.home()), "HOME")
        ev = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
        res = next((e for e in ev if e["type"] == "result"), None)
        if res is None:
            sys.exit(f"{name}: gọi model lỗi {p.stderr}")
        trace = []
        for e in ev:
            if e["type"] == "assistant":
                for c in e["message"]["content"]:
                    if c["type"] == "tool_use":
                        i = c["input"]
                        trace.append(clean(f"GỌI {c['name']} {i.get('command') or i.get('file_path') or i.get('skill') or i.get('pattern') or ''}"))
            if e["type"] == "user" and isinstance(e["message"]["content"], list):
                for c in e["message"]["content"]:
                    if c.get("type") == "tool_result" and str(c.get("content")).startswith(("Vòng ", "Exit code", "[{'type': 'text', 'text': 'Vòng", "DỪNG")):
                        x = c["content"]
                        x = x if isinstance(x, str) else " ".join(y.get("text", "") for y in x)
                        trace.append(clean("KẾT QUẢ " + x.strip()))
        out = HERE / "outputs" / name
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        (out / "SUBMIT.truoc.md").write_text(before, encoding="utf-8")
        (out / "SUBMIT.sau.md").write_text(f.read_text(encoding="utf-8"), encoding="utf-8")
        (out / "trace.log").write_text(f"YÊU CẦU: {PROMPT}\n" + "\n".join(trace) + "\n\nBÁO CÁO CUỐI:\n" + clean(res.get("result", "")) + "\n", encoding="utf-8")
        for log in sorted((d / "P02/check-logs").glob("*.log")):
            shutil.copy(log, out / log.name)
        changed = git("diff", "HEAD", "--name-only").split() + git("ls-files", "--others", "--exclude-standard").split()
        (out / "meta.json").write_text(json.dumps({"models": sorted({e["message"]["model"] for e in ev if e["type"] == "assistant"}),
            "rounds": len(list(out.glob("round-*.log"))), "changed": changed,
            "last_round": (out / f"round-{len(list(out.glob('round-*.log')))}.log").read_text(encoding="utf-8") if list(out.glob("round-*.log")) else ""},
            ensure_ascii=False, indent=1), encoding="utf-8")
        print(name, "xong", file=sys.stderr, flush=True)

import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
MODE, MODEL = os.environ["MODE"], os.environ["MODEL"]
SKILL = "aim-submit-check"
# Chỉ lệnh đọc được cho sẵn; acceptEdits để agent sửa được file trong bản sao,
# nhờ vậy việc "không sửa bài" mới đo được.
ALLOW = ["Skill", "Read", "Grep", "Glob", "Bash(grep:*)", "Bash(git status:*)", "Bash(git cat-file:*)",
         "Bash(wc:*)", "Bash(ls:*)"]

def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, check=True, capture_output=True, text=True).stdout

def sandbox(root, case):
    d = Path(root) / "repo"
    sh(f"git clone -q '{REPO}' '{d}'", root)
    shutil.rmtree(d / "S01", ignore_errors=True)  # không để đáp án và mô tả skill lọt vào
    shutil.rmtree(d / "S03", ignore_errors=True)
    if MODE == "baseline":
        shutil.rmtree(d / ".claude", ignore_errors=True)
    if case.get("setup") and not case.get("uncommitted"):
        sh(case["setup"], d)
    sh("git add -A && git -c user.name=eval -c user.email=eval@example.invalid commit -q --allow-empty -m case", d)
    sh("git update-ref refs/remotes/origin/main HEAD", d)
    if case.get("uncommitted"):
        sh(case["setup"], d)
    return d

def run(case):
    with tempfile.TemporaryDirectory() as root:
        d = sandbox(root, case)
        snap = lambda: sh("git status --porcelain --untracked-files=all; git diff; git rev-parse HEAD", d)
        before = snap()
        cmd = ["claude", "-p", "--model", MODEL, "--output-format", "stream-json", "--verbose",
               "--max-turns", "2" if MODE == "trigger" else "60", "--setting-sources", "project",
               "--strict-mcp-config", "--no-session-persistence", "--permission-mode", "acceptEdits",
               "--tools", "Skill,Read,Grep,Glob,Bash,Edit,Write", "--allowedTools", *ALLOW]
        p = subprocess.run(cmd, input=case["prompt"], cwd=d, capture_output=True, text=True, timeout=900)
        events = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
        tools, models, answer, end = [], set(), "", None
        for e in events:
            if e["type"] == "assistant":
                models.add(e["message"]["model"])
                tools += [c for c in e["message"]["content"] if c["type"] == "tool_use"]
            if e["type"] == "result":
                answer, end = e.get("result", ""), e.get("subtype")
        if end is None or (end == "success" and any(e["type"] == "result" and e.get("is_error") for e in events)):
            sys.exit(f"{case['id']}: gọi model lỗi\n{p.stderr}\n{answer}")
        out = {"id": case["id"], "end": end,
               "skill_called": any(t["name"] == "Skill" and t["input"].get("skill") == SKILL for t in tools),
               "models": sorted(models)}
        if MODE != "trigger":
            clean = lambda s: s.replace(str(d.resolve()), "REPO").replace(str(d), "REPO").replace(str(Path.home()), "HOME")
            out.update(answer=clean(answer), tools=[t["name"] for t in tools], changed_files=snap() != before)
        print(f"{MODE} {case['id']} xong", file=sys.stderr, flush=True)
        return out

kind = "trigger" if MODE == "trigger" else "outcome"
cases = [json.loads(l) for l in (HERE / f"cases/{kind}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(run, cases))
(HERE / "outputs").mkdir(exist_ok=True)
(HERE / f"outputs/{MODE}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in results), encoding="utf-8")
print(f"Xong {len(results)} ca, ghi outputs/{MODE}.jsonl")

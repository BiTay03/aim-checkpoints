import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
V, MODEL = os.environ["V"], os.environ["MODEL"]
cases = [l.split("\t", 1) for l in (HERE / "cases.txt").read_text(encoding="utf-8").splitlines() if l]

with tempfile.TemporaryDirectory() as root:
    work = Path(root) / "repo"
    subprocess.run(["git", "clone", "-q", str(HERE.parent), str(work)], check=True)
    for d in (".claude", "S01", "S03", "S04"):  # không để skill cũ hay đáp án lọt vào
        shutil.rmtree(work / d, ignore_errors=True)
    shutil.copytree(HERE / f"skills/{V}", work / ".claude/skills")

    def run(job):
        i, rep = job
        expected, prompt = cases[i]
        # Chỉ có lệnh đọc, agent không sửa được gì trong bản sao dùng chung
        p = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--output-format", "stream-json", "--verbose", "--max-turns", "3",
             "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
             "--tools", "Skill,Read,Grep,Glob", "--allowedTools", "Skill", "Read", "Grep", "Glob"],
            input=prompt, cwd=work, capture_output=True, text=True, timeout=600)
        events = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
        called, models, result = [], set(), None
        for e in events:
            if e["type"] == "assistant":
                models.add(e["message"]["model"])
                called += [c["input"].get("skill") for c in e["message"]["content"]
                           if c["type"] == "tool_use" and c["name"] == "Skill"]
            if e["type"] == "result":
                result = e
        if result is None or result.get("is_error") and result.get("subtype") == "success":
            sys.exit(f"Gọi model lỗi ở câu {i+1}: {p.stderr} {result}")
        return {"id": f"C{i+1:02d}", "rep": rep, "expected": expected, "prompt": prompt,
                "called": called, "models": sorted(models)}

    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(run, [(i, r) for i in range(len(cases)) for r in (1, 2, 3)]))
(HERE / "outputs").mkdir(exist_ok=True)
(HERE / f"outputs/{V}.jsonl").write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out), encoding="utf-8")
print(f"{V}: xong {len(out)} lượt")

#!/usr/bin/env python3
"""tui-idea · kiem_idea.py — checks the hand-off brief before tui-refactor takes over.

Usage: python3 kiem_idea.py refactor-work/<project>
Exit code 0 = ready for `tui-refactor /04-thiet-ke`, 1 = at least one FAIL.
"""
import json, re, sys
from pathlib import Path

GROUPS = {"muc-tieu": "Mục tiêu", "loi": "Lõi", "khac-biet": "Khác biệt",
          "hinh-anh": "Hình ảnh", "kiem-tien": "Kiếm tiền", "pham-vi": "Phạm vi"}
VISION = {"Định vị": r"định vị|positioning", "Người dùng": r"người (dùng|chơi)|audience|players?|users?",
          "Trụ cột": r"trụ cột|pillars?", "Khác biệt": r"khác biệt|different", "Nguyên tắc": r"nguyên tắc|principles?",
          "Ngoài phạm vi": r"ngoài phạm vi|out of scope", "Tiêu chí dừng": r"tiêu chí dừng|kill criteria"}
FILLER = re.compile(r"\b(TBD|TODO|lorem|xxx)\b|\?\?\?", re.I)

fails = []
def fail(m): fails.append(m)

def table(text):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.strip().startswith("|")]
    rows = [r for r in rows if not all(set(c) <= set("-: ") for c in r)]
    return (rows[0], rows[1:]) if rows else ([], [])

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    root = Path(sys.argv[1])
    need = ["ledger.md", "01-vision.md", "screens.md", "state.json"]
    for n in need:
        if not (root / n).is_file(): fail(f"[files] missing {n}")
    if fails: return report()

    # state.json
    try:
        st = json.loads((root / "state.json").read_text(encoding="utf-8"))
        if st.get("source") != "tui-idea": fail("[state] state.json: source must be \"tui-idea\"")
        if st.get("stage") != "03-done": fail("[state] state.json: stage must be \"03-done\" so tui-refactor can start at /04")
        if not str(st.get("version", "")).strip(): fail("[state] state.json: version is empty")
    except Exception as e: fail(f"[state] state.json does not parse: {e}")

    # ledger: | Mã | Nhóm | Câu hỏi | Quyết định | Trạng thái | Ngày |
    head, rows = table((root / "ledger.md").read_text(encoding="utf-8"))
    low = [h.lower() for h in head]
    try: gi, si, di = low.index("nhóm"), low.index("trạng thái"), low.index("quyết định")
    except ValueError: fail("[ledger] table header must contain Nhóm, Quyết định, Trạng thái"); return report()
    locked = {}
    for r in rows:
        if len(r) <= max(gi, si, di): fail(f"[ledger] short row: {' | '.join(r)}"); continue
        g, s, d = r[gi].lower(), r[si].lower(), r[di]
        if g not in GROUPS: fail(f"[ledger] row {r[0]}: unknown group '{r[gi]}' (use {', '.join(GROUPS)})")
        if s.startswith("đã chốt"):
            if not d.strip(): fail(f"[ledger] row {r[0]}: locked but no decision")
            locked[g] = locked.get(g, 0) + 1
        elif s.startswith("còn mở"):
            if not s.partition(":")[2].strip(): fail(f"[ledger] row {r[0]}: 'còn mở' needs a placeholder ('còn mở: <giá trị tạm>')")
        elif not s.startswith("để sau"): fail(f"[ledger] row {r[0]}: status must be đã chốt / còn mở: … / để sau")
    for g, name in GROUPS.items():
        if not locked.get(g): fail(f"[ledger] no locked decision for group {g} ({name})")
    if not any(r[si].lower().startswith("để sau") for r in rows if len(r) > si):
        fail("[ledger] nothing marked 'để sau' — a first version with no cut list is not scoped")

    # vision sections
    vis = (root / "01-vision.md").read_text(encoding="utf-8")
    heads = " ".join(l.lower() for l in vis.splitlines() if l.startswith("#") or l.startswith("**"))
    for name, pat in VISION.items():
        if not re.search(pat, heads): fail(f"[vision] missing section: {name}")

    # screens
    sc = (root / "screens.md").read_text(encoding="utf-8")
    items = [l for l in sc.splitlines() if re.match(r"^\s*([-*]|\d+\.|\|(?!\s*-))", l)]
    if len(items) < 2: fail("[screens] screens.md must list the screens of the first version")

    # filler
    for n in ["ledger.md", "01-vision.md", "screens.md"]:
        for i, l in enumerate((root / n).read_text(encoding="utf-8").splitlines(), 1):
            if FILLER.search(l): fail(f"[filler] {n}:{i} placeholder text: {l.strip()[:60]}")
    report()

def report():
    for f in fails: print("FAIL ", f)
    print(f"\n{len(fails)} FAIL")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()

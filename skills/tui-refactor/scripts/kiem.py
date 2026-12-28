#!/usr/bin/env python3
"""tui-refactor · kiem.py — mechanical checks for a version design pack.

Usage: python3 kiem.py <docs/vN> [--banned "term1,term2"] [--langs "vi,en,..."]
Exit code 0 = all checks pass, 1 = at least one FAIL.
"""
import argparse, json, re, sys
from pathlib import Path

LANG_CODES = {"vi","en","zh","ja","ko","es","pt","fr","de","id","ru","th","it","tr","ar","hi","pl","nl","ms","tl"}
REQUIRED = ["README.md", "AGENT_GUIDE.md", "10-roadmap.md", "12-decisions.md", "13-backlog.md", "tokens"]
REQUIRED_ALT = {"12-decisions.md": ["12-open-questions.md"]}
CANVAS_MARK = re.compile(r"(chưa có trên canvas|not on (the )?canvas)", re.I)
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
LINK = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")

fails, warns = [], []
def fail(msg): fails.append(msg)
def warn(msg): warns.append(msg)

def walk(o):
    yield o
    if isinstance(o, dict):
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)

def shape(o):
    if isinstance(o, dict): return {k: shape(v) for k, v in o.items()}
    if isinstance(o, list): return [shape(v) for v in o]
    return type(o).__name__

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root"); ap.add_argument("--banned", default=""); ap.add_argument("--langs", default="")
    a = ap.parse_args()
    root = Path(a.root)
    if not root.is_dir(): print(f"FAIL: {root} is not a folder"); sys.exit(1)

    # 1. required files
    for r in REQUIRED:
        if not (root / r).exists() and not any((root / x).exists() for x in REQUIRED_ALT.get(r, [])):
            fail(f"[files] missing {r}")

    # 2. JSON parses
    data = {}
    for p in sorted(root.rglob("*.json")):
        try: data[p] = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e: fail(f"[json] {p.relative_to(root)}: {e}")

    # 3. every hex color in docs exists in tokens
    token_hex = set()
    for p, d in data.items():
        if "tokens" in p.parts:
            for v in walk(d):
                if isinstance(v, str): token_hex |= {h.upper() for h in HEX.findall(v)}
    mds = sorted(root.rglob("*.md"))
    for p in mds:
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for h in HEX.findall(line):
                if h.upper() not in token_hex: fail(f"[color] {p.relative_to(root)}:{i} {h} not in tokens/")

    # 4. relative links resolve
    for p in mds:
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in LINK.finditer(line):
                t = m.group(1)
                if re.match(r"^[a-z]+:", t): continue
                t = t.replace("&lt;", "<").replace("&gt;", ">")
                if "<" in t: continue
                if not (p.parent / t).exists(): fail(f"[link] {p.relative_to(root)}:{i} → {t} does not exist")

    # 5. "not on canvas" must point to the backlog on the same line
    for p in mds:
        if p.name.startswith("13-"): continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if CANVAS_MARK.search(line) and "13-backlog" not in line:
                fail(f"[canvas] {p.relative_to(root)}:{i} says not on canvas but does not link 13-backlog.md")

    # 6. open points carry a placeholder value
    dec = next((root / n for n in ["12-decisions.md", "12-open-questions.md"] if (root / n).exists()), None)
    if dec:
        txt = dec.read_text(encoding="utf-8")
        m = re.search(r"^##\s*(Còn mở|Open)\b.*?(?=^##\s|\Z)", txt, re.S | re.M)
        if m:
            for row in m.group(0).splitlines():
                cells = [c.strip() for c in row.strip().strip("|").split("|")]
                if row.startswith("|") and len(cells) >= 3 and not set(cells[0]) <= set("-: ") and cells[0] not in ("#",):
                    if not cells[-1]: fail(f"[open] {dec.name}: open point {cells[0]} has no placeholder value")
        else: warn(f"[open] {dec.name}: no '## Còn mở' / '## Open' section found")

    # 7. banned terms (removed features) only in the backlog
    for term in [t.strip() for t in a.banned.split(",") if t.strip()]:
        for p in list(mds) + list(data):
            if p.name.startswith("13-"): continue
            for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if term.lower() in line.lower() and "13-backlog" not in line: fail(f"[banned] {p.relative_to(root)}:{i} mentions removed '{term}'")

    # 8. language maps complete (dicts keyed by language codes, 2+ keys)
    want = set(a.langs.split(",")) - {""}
    for p, d in data.items():
        maps = [v for v in walk(d) if isinstance(v, dict) and len(v) >= 2 and set(v) <= LANG_CODES]
        if not maps: continue
        full = want or set().union(*map(set, maps))
        bad = [m for m in maps if set(m) != full or any(not str(x).strip() for x in m.values())]
        if bad: fail(f"[i18n] {p.relative_to(root)}: {len(bad)} name maps miss languages {sorted(full - set(bad[0]))} or have empty values")

    # 9. translated content has the same structure as its source
    groups = {}
    for p in data:
        m = re.match(r"^(.*)\.([a-z]{2})\.json$", p.name)
        if m and m.group(2) in LANG_CODES: groups.setdefault((p.parent, m.group(1)), {})[m.group(2)] = p
    for (folder, base), files in groups.items():
        src = next((files[l] for l in ("vi", "en") if l in files), next(iter(files.values())))
        ref = shape(data[src].get("pages", data[src]))
        for l, p in files.items():
            if shape(data[p].get("pages", data[p])) != ref:
                fail(f"[i18n] {p.relative_to(root)} structure differs from {src.name}")
        if want and set(files) != want: warn(f"[i18n] {base}.*.json has {sorted(files)}, launch languages are {sorted(want)}")

    for w in warns: print("WARN ", w)
    for f in fails: print("FAIL ", f)
    print(f"\n{len(fails)} FAIL · {len(warns)} WARN · {len(mds)} md · {len(data)} json")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()

---
name: tui-idea
description: Cùng chủ dự án xây một ý tưởng app hoặc game mới từ đầu — gieo hạt mầm, soi đối thủ trên store, toả nhiều concept, thử vòng lặp chính bằng prototype, cắt phạm vi bản đầu, rồi chốt thành brief đúng định dạng để tui-refactor làm tiếp canvas và bộ tài liệu. PASSIVE / EXPLICIT-INVOCATION ONLY - chỉ chạy khi user gọi đích danh `/tui-idea`, `@tui-idea`, nhắc rõ "tui-idea", hoặc gõ một lệnh có số của nó như `/01-gieo`, `/01-seed`. KHÔNG tự trigger khi user chỉ brainstorm, hỏi ý kiến về một ý tưởng, hay nhờ nghiên cứu thị trường nói chung.
---

# tui-idea

Biến **một ý tưởng thô** thành **một brief đã chốt** cho app hoặc game mới. Brief này là đầu vào để `tui-refactor` bắt đầu thẳng từ `/04-thiet-ke`, bỏ qua bước dựng lại vì chưa có bản cũ.

```
tui-idea:      gieo → soi → toả → thử → cắt → chốt
                                                │  ledger.md, 01-vision.md, screens.md, state.json
tui-refactor:                                   └→ /04-thiet-ke → /05-viet → /06-goi → /07-duyet
```

- **Đầu vào:** ý tưởng thô (một câu cũng được). Tuỳ chọn thêm: link đối thủ, ảnh tham khảo, ràng buộc (một mình làm, engine, thời gian).
- **Đầu ra:** thư mục `refactor-work/<tên-dự-án>/` đúng định dạng `tui-refactor` cần, kèm prototype nếu đã làm.

## Bất biến

1. **Hạt mầm là của chủ dự án.** Concept nào cũng phải giữ cái lõi chủ dự án nói ở `01`. Skill mở rộng ý tưởng, không thay nó bằng ý tưởng của mình. Muốn đề xuất bỏ lõi thì nói thẳng là đề xuất bỏ lõi, kèm lý do.
2. **Mọi nhận định trỏ về bằng chứng.** Bằng chứng gồm hai loại: lời chủ dự án nói, và dữ liệu đối thủ ở `02`, có link. Không bịa số (lượt tải, doanh thu, retention). Không biết thì ghi "không rõ".
3. **Toả trước, thu sau.** Chưa có ít nhất 3 concept khác nhau thật sự thì không chọn. Khác nhau thật sự nghĩa là khác vòng lặp chính, không chỉ khác bề ngoài.
4. **Nói thẳng điểm yếu.** Mỗi concept có một rủi ro lớn nhất. Chưa có tiêu chí dừng (khi nào bỏ hoặc xoay hướng) thì chưa được chốt.
5. **Bản đầu phải nhỏ.** Danh sách "để sau" không được rỗng. Thứ gì không phục vụ vòng lặp chính thì mặc định đưa vào "để sau".
6. **Chốt là giao đúng định dạng.** `06-chot` chỉ xong khi `kiem_idea.py` trả về 0 FAIL.
7. **Không làm việc của `tui-refactor`.** Skill không vẽ canvas thiết kế, không viết bộ tài liệu `docs/vN/`, không mở PR. Prototype ở `04` chỉ để cảm nhận vòng lặp chính, không phải thiết kế.

## Lệnh

Mỗi lệnh có số thứ tự, một tên tiếng Việt và một tên tiếng Anh. Hai tên làm cùng một việc. Gõ không dấu cũng được.

| Lệnh (vi) | Lệnh (en) | Làm gì | Đầu ra |
|---|---|---|---|
| `/00-huong-dan` | `/00-help` | Menu và trạng thái hiện tại | Menu |
| `/01-gieo` | `/01-seed` | Tách ý tưởng thô thành giả định cốt lõi | `seed.md` |
| `/02-soi` | `/02-scan` | Quét đối thủ trên store, tìm khoảng trống | `scan.md` |
| `/03-toa` | `/03-diverge` | Toả 3–5 concept, so sánh, chọn hoặc ghép | `concepts.md` |
| `/04-thu` | `/04-prototype` | Viết vòng lặp chính; game thì có prototype chơi được | `core-loop.md`, prototype |
| `/05-cat` | `/05-scope` | Cắt phạm vi bản đầu, danh sách màn, tiêu chí dừng | `scope.md`, `screens.md` |
| `/06-chot` | `/06-lock` | Chốt brief, giao sang `tui-refactor` | Thư mục bàn giao |
| `/07-kiem` | `/07-check` | Chạy `kiem_idea.py` | PASS/FAIL |

- Gọi `/tui-idea` kèm ý tưởng mà không có lệnh: chạy `01`.
- Gọi `/tui-idea` không kèm gì: chạy `00`.
- Có thể bỏ qua `04` khi chủ dự án nói rõ là bỏ (ví dụ app tiện ích có vòng lặp hiển nhiên). Ghi lý do bỏ vào sổ.
- Gọi lệnh khi bước trước chưa xong: nói thiếu bước nào trong một dòng, rồi đề nghị chạy bước đó.
- Cuối mỗi lệnh có một dòng gợi ý lệnh tiếp theo, ghi cả hai tên, ví dụ: `Tiếp: /02-soi (/02-scan)`.

## Nơi để file

- Thư mục làm việc: `idea-work/<tên-dự-án>/`, gồm `seed.md`, `scan.md`, `concepts.md`, `core-loop.md`, `prototype/`, `scope.md`, `ledger.md`.
- Thư mục bàn giao, do `06` tạo: `refactor-work/<tên-dự-án>/`, gồm `ledger.md`, `01-vision.md`, `screens.md`, `state.json`.
- **Sổ quyết định `ledger.md`** dùng chung định dạng với `tui-refactor`:

```
| Mã | Nhóm | Câu hỏi | Quyết định | Trạng thái | Ngày |
|---|---|---|---|---|---|
| D1 | muc-tieu | Ai chơi? | Người 18–35, 5 phút lúc đi xe | đã chốt | 2026-12-02 |
| D7 | kiem-tien | Giá mua một lần | | còn mở: 2.99 USD | 2026-12-02 |
| D8 | loi | Chế độ vô tận | | để sau | 2026-12-02 |
```

  - Nhóm là một trong: `muc-tieu`, `loi`, `khac-biet`, `hinh-anh`, `kiem-tien`, `pham-vi`.
  - Trạng thái là một trong: `đã chốt`, `còn mở: <giá trị tạm>`, `để sau`.

---

## 00 · huong-dan / help

In bảng lệnh, kèm bước hiện tại (đoán từ những file đã có trong `idea-work/`) và lệnh nên chạy tiếp.

## 01 · gieo / seed: hạt mầm

1. Đọc ý tưởng thô. Viết lại thành **một câu hạt mầm**: *[ai]* muốn *[cảm giác hoặc việc cần làm]* khi *[khoảnh khắc]*, và *[sản phẩm]* mang lại điều đó bằng *[cách]*.
2. Tách ra **giả định cốt lõi** (3–6 giả định). Mỗi giả định ghi rõ nó là lời chủ dự án nói, hay suy ra từ lời đó.
3. Hỏi tối đa 4 câu cho những chỗ hạt mầm còn trống. Có công cụ hỏi trắc nghiệm thì dùng. Thứ tự ưu tiên:
   - Ai dùng hoặc ai chơi, và vào khoảnh khắc nào.
   - Cảm giác (game) hoặc vấn đề (app) muốn tạo ra hoặc giải quyết.
   - Nền tảng, engine, ràng buộc nguồn lực (một mình làm, bao lâu).
   - Vì sao là ý tưởng này, vì sao lúc này. Có thể là một trải nghiệm riêng hay một thứ thích từ trước.
4. Sau khi có câu trả lời, viết `seed.md`: câu hạt mầm, giả định cốt lõi, ràng buộc, rồi đưa những dòng đầu tiên vào sổ.
5. **Trả lời:** câu hạt mầm, các giả định, rồi `Tiếp: /02-soi (/02-scan)`.

## 02 · soi / scan: đối thủ

1. Tìm 5–10 sản phẩm gần nhất trên App Store và Google Play: tìm theo thể loại, theo vòng lặp, theo cảm giác. Có link chủ dự án đưa thì dùng trước.
2. Ghi vào `scan.md`, mỗi sản phẩm một dòng: tên, link, vòng lặp chính, điểm mạnh, lời phàn nàn lặp lại trong review, cách kiếm tiền. Số liệu nào không thấy trên trang thì ghi "không rõ".
3. Rút ra **3 khoảng trống**: thứ người dùng muốn mà chưa ai làm tốt, mỗi khoảng trống trỏ về review hoặc tính năng cụ thể. Kèm **2 cái bẫy**: thứ mọi đối thủ đều làm, nên bản này không thể thiếu, hoặc không thể khác.
4. Hỏi 1–2 câu nếu một khoảng trống mâu thuẫn với hạt mầm.
5. **Trả lời:** bảng đối thủ rút gọn, 3 khoảng trống, 2 cái bẫy, rồi `Tiếp: /03-toa (/03-diverge)`.

## 03 · toa / diverge: các concept

1. Đưa 3–5 concept. Mỗi concept giữ hạt mầm nhưng đi một hướng khác. Mỗi concept gồm:
   - Tên, kèm một câu nói nó là gì.
   - **Vòng lặp chính** ba tầng. Game: 30 giây (một thao tác), 5 phút (một lượt), 1 tuần (lý do quay lại). App: tác vụ chính, thói quen hằng ngày, lý do ở lại.
   - **Cái móc:** điều người ta kể lại cho bạn bè.
   - Nhắm vào khoảng trống nào ở `02`.
   - Rủi ro lớn nhất, công làm (thấp / vừa / cao).
2. Đặt các concept vào một bảng so sánh: hợp hạt mầm, khác đối thủ, rủi ro, công làm. Đánh dấu concept đề xuất. Nói rõ có thể ghép phần nào của concept này với concept kia.
3. Nếu nhìn mới dễ chọn, vẽ phác nhanh ngay trong cuộc trò chuyện (một khung cảnh, một màn chính). Đây chưa phải thiết kế.
4. Chủ dự án chọn hoặc ghép. Ghi lựa chọn vào sổ (nhóm `loi`, `khac-biet`), lưu `concepts.md`.
5. **Trả lời:** bảng so sánh, concept đề xuất, rồi `Tiếp: /04-thu (/04-prototype)`.

Khi phân tích lựa chọn của chủ dự án, mở đầu bằng điều mạnh của lựa chọn đó, sau đó mới tới điều cần bù. Viết theo tinh thần cùng xây, nhưng không giấu rủi ro.

## 04 · thu / prototype: thử vòng lặp chính

1. Viết `core-loop.md`, dài một trang:
   - Thao tác của người chơi hoặc người dùng.
   - Phản hồi của hệ thống.
   - Phần thưởng.
   - Độ khó hoặc độ sâu tăng ra sao.
   - Điều gì khiến người ta làm thêm một lần nữa.
2. **Game:** làm một prototype HTML một file, chơi được khoảng 1 phút, chỉ có vòng lặp 30 giây và 5 phút. Hình khối đơn giản, không cần đẹp. Có công cụ Artifact thì đăng thành trang để thử được trên điện thoại; không có thì gửi file.
3. **App:** phác luồng tác vụ chính, 3–5 màn, có thể bấm qua lại, theo cùng cách. Hoặc mô tả từng bước nếu chủ dự án không cần bấm thử.
4. Hỏi đúng 3 câu sau khi chủ dự án thử:
   - Vui hoặc có ích ở chỗ nào?
   - Chán hoặc vướng ở chỗ nào?
   - Có muốn làm lại thêm một lần không?
5. Sửa tối đa 3 vòng. Sau 3 vòng mà câu thứ ba vẫn là "không" thì nói thẳng, và đề nghị quay lại `03` để chọn concept khác. Không ép chốt.
6. **Trả lời:** link prototype, tóm tắt cảm nhận, những gì đổi trong vòng lặp, rồi `Tiếp: /05-cat (/05-scope)`.

## 05 · cat / scope: phạm vi bản đầu

1. Liệt kê mọi tính năng đã nhắc tới. Chia ba cột: **bản 1** (phục vụ trực tiếp vòng lặp chính), **để sau**, **bỏ**. Đề xuất cách chia, chủ dự án duyệt.
2. Viết `screens.md`: danh sách màn của bản 1, mỗi màn một dòng (tên, mục đích, đi tới màn nào). Đây là danh sách `tui-refactor /04` sẽ vẽ.
3. Chốt các nhóm còn thiếu trong sổ, tối đa 4 câu mỗi vòng:
   - Hình ảnh: phong cách, mức chữ.
   - Kiếm tiền.
   - Phạm vi: nền tảng, ngôn ngữ phát hành.
4. **Tiêu chí dừng.** Đề xuất 2–3 tín hiệu đo được, cùng mốc thời gian, ví dụ: "sau 2 tuần chơi thử, dưới 3 trên 10 người chơi lại ngày thứ hai thì xoay hướng". Con số do chủ dự án chọn. Skill chỉ đề xuất khung và giá trị tạm.
5. Lưu `scope.md`. **Trả lời:** ba cột, danh sách màn, tiêu chí dừng, rồi `Tiếp: /06-chot (/06-lock)`.

## 06 · chot / lock: chốt và bàn giao

1. Viết `01-vision.md`, dài một trang, đủ các mục:
   - Tên, kèm một câu **định vị**.
   - **Người dùng** hoặc **người chơi**.
   - **Trụ cột** (3–5).
   - **Khác biệt** so với đối thủ, trỏ về `scan.md`.
   - **Nguyên tắc thiết kế.**
   - **Ngoài phạm vi.**
   - **Tiêu chí dừng.**
2. Tạo `refactor-work/<tên-dự-án>/`:
   - `ledger.md`: sổ đầy đủ.
   - `01-vision.md`.
   - `screens.md`.
   - `state.json`: `{"source": "tui-idea", "stage": "03-done", "version": "v1", "project": "<tên>", "platforms": [...], "prototype": "<link hoặc đường dẫn>"}`.
3. Chạy `/07-kiem` và sửa tới khi 0 FAIL.
4. Trả lời bằng brief rút gọn (5–8 dòng), rồi hỏi một câu duy nhất: "Chốt như trên?" Có câu trả lời đồng ý thì in:
   `Tiếp: /tui-refactor /04-thiet-ke (/04-design) với refactor-work/<tên-dự-án>/`

## 07 · kiem / check

Lần đầu chạy thì ghi script ở Phụ lục A ra `idea-work/kiem_idea.py`. Sau đó chạy:

```
python3 idea-work/kiem_idea.py refactor-work/<tên-dự-án>
```

Script kiểm:
- Đủ 4 file bàn giao. `state.json` hợp lệ, có `source` là `tui-idea` và `stage` là `03-done`.
- Sổ đúng định dạng. Cả 6 nhóm đều có ít nhất một quyết định đã chốt.
- Mọi dòng còn mở đều có giá trị tạm. Có ít nhất một dòng "để sau".
- `01-vision.md` đủ 7 mục, có cả tiêu chí dừng.
- `screens.md` có ít nhất 2 màn.
- Không còn chữ giữ chỗ như "TBD" hay "lorem".

Trả lời: số FAIL và từng dòng FAIL.

## Cách trả lời

- Không kể quá trình. Mỗi câu trả lời gồm: thứ vừa làm ra, vài dòng điều quan trọng, lệnh tiếp theo.
- Trả lời bằng ngôn ngữ của chủ dự án. Tên file và định danh viết bằng tiếng Anh, không dấu.
- Thiếu thứ gì (store không đọc được, không đăng được prototype) thì nói đúng một dòng và làm tiếp phần còn lại.

## Ngoài phạm vi

- Canvas thiết kế, bộ tài liệu, PR: việc của `tui-refactor`, bắt đầu từ `/04-thiet-ke`.
- Viết code sản phẩm thật. Prototype ở `04` dùng xong là bỏ.
- Định giá, nghiên cứu thị trường có số liệu trả phí, kế hoạch marketing.

## Phụ lục A · kiem_idea.py

```python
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
```

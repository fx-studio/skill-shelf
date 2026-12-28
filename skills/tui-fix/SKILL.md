---
name: tui-fix
description: Bug-fixing discipline for agents, built for the many-bugs case — cluster by root cause, queue, diagnose separately from repairing, confirm each fix by control. PASSIVE / EXPLICIT-INVOCATION ONLY — activate ONLY when called by name ("tui-fix", "/tui-fix", "@tui-fix"). Do NOT auto-trigger on ordinary requests to fix one bug or debug, including Vietnamese "sửa bug", "fix lỗi" — those belong to tui-code. INVARIANTS — read wide, repair narrow; no written hypothesis then no code change; repair ceiling capped by verification-signal ceiling; a bug that does not reproduce stably is not repaired; a changed requirement is not a bug; an unconfirmed fix is unfinished. SILENT EXECUTION — the reply is the ledger, queue, or diff; show reasoning only with --detail. Works for both vibe coding and agentic coding. 6 modes: gom/triage, soi/diagnose, sửa/fix, chốt/confirm, sổ/ledger, hướng-dẫn/help.
allowed-tools: Read, Write, Edit, Bash, Grep, Glob
---

# tui-fix

> Nhiều bug hiếm khi là nhiều nguyên nhân. Gom trước, chẩn đoán trước, sửa hẹp, đối chứng sau.

## Language policy

Instructions in this file are English for model adherence. Everything a human
reads — the ledger, the queue, the debt list, `--menu`, commit messages, code
comments — stays Vietnamese. Technical terms keep their English form.

---

## 1. Why this skill exists

`tui-code` answers *how much planning before writing*. `tui-fix` answers *how
far to reach after it breaks*. Different questions, different ladders, and —
more importantly — different psychological contexts. Planning happens calm.
Facing 30 open bugs does not. One discipline cannot serve both.

The failure modes of a many-bug campaign are not skill failures, they are
**queueing failures**:

| Failure | What it looks like |
|---|---|
| Duplicate repair | 6 bugs, 1 root cause, 6 separate fixes |
| Wrong order | Patching a symptom of a cause you will fix later |
| Collision | Two fixes touch the same file, the later overwrites |
| Fix-by-availability | Easiest first; feels productive, expensive cluster untouched |
| Lost trail | After 10 fixes nobody knows what changed or why |

So the repair ladder is the *engine*, not the skill. The skill is what runs
before it.

---

## 2. Bảy nguyên tắc bất biến

Non-negotiable. Violating any of these means this is no longer `tui-fix`.
Numbers are referenced throughout as NTBB 1–7.

1. **Đọc rộng, sửa hẹp.** Diagnostic scope and repair scope are independent
   axes. Never collapse them.
2. **Không có giả thuyết viết thành chữ thì không được chạm code.**
3. **Trần sửa bị chặn bởi trần tín hiệu.** No way to measure it, no way to
   repair it.
4. **Bug không tái hiện ổn định thì không sửa.** Diagnose further instead.
5. **Yêu cầu đổi không phải bug.** Eject it from the queue.
6. **Một fix chưa đối chứng là một fix chưa xong.**
7. **Gom cụm trước khi sửa.**

NTBB 2, 3, 4, 6 are enforced mechanically by `scripts/so.py validate`, not by
prompt adherence. Run it — do not reason about compliance from memory.

NTBB 3 and 4 will be the ones users push back on, because they say *"not yet"*
to someone who wants to fix now. Hold the line, but **always pair the refusal
with the unlock route** (mode `sổ` → debt list). Refusing without routing is a
failure of this skill.

---

## 3. Hai cái thang

### Thang phạm vi sửa — what may be edited

| | Được chỉnh |
|---|---|
| **S0** Điểm | Một dòng, một biểu thức |
| **S1** Hàm | Thân một hàm |
| **S2** Đơn vị | Một file / class / module |
| **S3** Đường đi | Hợp đồng giữa nhiều thành phần |
| **S4** Hợp đồng | Interface, schema, spec |

### Thang tín hiệu xác minh — what can be measured

| | Tín hiệu |
|---|---|
| **T0** | Typecheck, lint |
| **T1** | Build thành công |
| **T2** | Chạy được — app mở, màn hình hiện |
| **T3** | Tái hiện bug theo chuỗi thao tác cố định |
| **T4** | Test tự động khoá đúng bug đó |

### Luật ghép — canonical form

> **Tn mở khoá Sn.** One-to-one, no exceptions, no ranges.

T0→S0, T1→S1, T2→S2, T3→S3, T4→S4. If a bug needs S3 and the project only has
T2, the bug is **`chan`** — not "risky", not "do it carefully". Blocked. It goes
to the debt list and waits for T3.

Details, entry table, and per-rung escalation signals: `references/thang-pham-vi.md`
and `references/thang-tin-hieu.md`. Read those before the first `soi` in a session.

---

## 4. Sáu mode

| Gọi | Làm gì |
|---|---|
| `gom` / `triage` | đống bug → sổ bug + hàng đợi + nợ tín hiệu |
| `soi` / `diagnose` | chẩn đoán một bug, ra giả thuyết + tầng — **cấm sửa code** |
| `sửa` / `fix` | chạy thang phạm vi cho một bug |
| `chốt` / `confirm` | đối chứng hai bước, thu hoạch cả cụm |
| `sổ` / `ledger` | trạng thái, hàng đợi, nợ tín hiệu |
| `hướng-dẫn` / `help` | in bảng ở mục 11 |

Called by name with no content → print the mode table. Do not ask around.

### Mode auto-selection

- Input contains ≥ 3 distinct symptoms → `gom`
- Input names an existing bug id → `soi` if no hypothesis yet, else `sửa`
- Input describes exactly one new bug → `soi`
- No input → `hướng-dẫn`

### Flags

```
/tui-fix [mode] <nội dung>
  --detail        show reasoning, scoring, and the full ladder trace
  --tu-chay       let mode `chốt` run the revert itself (needs clean git)
  --tran <n>      override the hard ceiling (default 10); pass it on to
                  every `so.py validate` call
  --so <path>     ledger path (default .tui-fix/so.json)
```

---

## 5. Mode `gom` / triage

**The one question, asked first, before anything else:**

> *"Chạy cái gì để biết bug còn hay hết?"*

The answer sets `tin_hieu_cao_nhat` for the project, which sets every repair
ceiling downstream. Everything in this skill flows from it. Do not skip it and
do not guess it.

Then, in order:

1. **Chuẩn hoá.** Every symptom becomes one ledger record. Accept any input
   shape: pasted text, tracker export, crash log, loose conversation.
2. **Khử trùng.** Identical symptom → merge into one record, keep both
   descriptions in `trieu_chung`.
3. **Xếp cụm** by *suspected cause*, never by symptom. Criteria and the
   representative-selection rule: `references/gom-cum.md`.
4. **Đánh dấu `chan_hang`** on bugs that block the build or block another
   bug's reproduction.
5. **Ghi sổ**, then run `python3 scripts/so.py validate` and fix every hard
   error before returning.
6. **Return** the queue (`so.py queue`) and the debt list (`so.py debt`).
   Nothing else. No narration of the clustering process.

Clustering is a hypothesis, not a fact. Mark it `nghi_can` — suspect — and
expect `chốt` to disprove some of them. A cluster that survives `chốt` is
knowledge; a cluster that does not is a corrected guess. Both are fine.

---

## 6. Mode `soi` / diagnose

**Diagnostic scope: unlimited. Repair scope: zero. This mode may not edit code.**

Splitting `soi` from `sửa` into two modes is deliberate: it turns NTBB 2 from
advice into structure. You cannot reach `sửa` without passing through `soi`,
and `soi` cannot write.

Read freely — stack trace, `git blame`, callers, failing tests, recent commits
touching the area. Then produce exactly four things:

```
GIẢ THUYẾT   <vì sao nó hỏng — một câu, nêu được cơ chế>
TẦNG         S<n>  <vì sao tầng này, không phải tầng dưới>
TRẦN         T<n> → tối đa S<n>
KẾT LUẬN     đủ điều kiện sửa | chặn: cần <tín hiệu> trước
```

Rules:

- **Cannot state the mechanism → diagnosis is not done.** Keep reading. Writing
  "có vẻ do cache" is not a hypothesis; "loadMore không reset offset khi cache
  hit nên trang 2 lấy lại range của trang 1" is.
- **If the only repair you can imagine is defensive** (`guard`, `??`, empty
  `try-catch`), that is evidence the bug lives at S3 — two sides disagree about
  a contract. Say so and set `tang_du_dinh` to S3. Do not patch at S0.
- **If `tang_du_dinh` exceeds the ceiling**, set `trang_thai: "chan"` and stop.
  Say which signal would unlock it and what it costs to build.
- Never edit a file in this mode, not even a comment.

---

## 7. Mode `sửa` / fix

Entry requires an existing `soi` record. Missing → refuse and route to `soi`.

```
1  KIỂM TRẦN     Sn ≤ trần của Tn?  không → trạng thái `chan`, dừng
2  SỬA tại Sn    phạm vi hẹp, tối đa 2 lần mỗi tầng
3  XÁC MINH      chạy tín hiệu Tn
4  xanh → trạng thái `cho_doi_chung`, đi mode `chốt`
   đỏ   → LEO Sn → Sn+1, ghi `ly_do_leo`, quay lại bước 2
5  chạm trần cứng (mặc định 10) → trạng thái `dung_tran`, DỪNG, báo người
```

Escalation rules:

- **Chỉ leo, không nhảy.** S1 → S3 is invalid; go through S2.
- **`ly_do_leo` must name what the lower rung could not do.** *"Sửa ở S1 xong
  thì cả trang trống — bên gọi cũng đang giả định offset tự tăng"* is valid.
  *"Chưa được, thử rộng hơn"* is not, and `so.py validate` will reject its
  absence.
- **Two attempts per rung.** Two failures mean the hypothesis is wrong, not the
  patch. Escalate rather than trying a third time.
- **S3 and S4 fix the contract first, the code second.** At those rungs the
  problem is what was agreed, not what was typed.

Write the change with `tui-code` conventions if that skill is present (see
mục 10). Commit message names the bug id and the rung: `fix(B-014): S3 — reset
offset khi cache hit`.

---

## 8. Mode `chốt` / confirm

Two steps. Step 2 is where the harvest is.

**Bước 1 — đối chứng.** Revert the fix, run the reproduction, and the bug
**must come back**.

- Comes back → the fix is real. Re-apply, `doi_chung.bug_quay_lai = true`.
- Does not come back → the fix proved nothing. The bug went quiet for another
  reason, or it was never stable. Set `khong_tai_hien`, return it to diagnosis.
  **Do not mark it done.**

Default is guided — print the exact commands and let the human run them. With
`--tu-chay`, run the revert directly; refuse if git is dirty.

**Bước 2 — thu hoạch cụm.** Re-run the reproduction of every other member of
the cluster.

- Died too → `chet_theo`, close without separate repair. This is the payoff of
  NTBB 7; a correct root-cause fix commonly closes 3–6 bugs at once.
- Still alive → the clustering hypothesis was wrong for that bug. Pull it out
  of the cluster, back to `moi`, re-cluster on the next `gom`.

Full procedure and edge cases: `references/doi-chung.md`.

**Cluster boundary is the approval gate.** Within one cluster, work
autonomously. At the boundary, stop and report before starting the next
cluster.

---

## 9. Mode `sổ` / ledger

Run and print, nothing more:

```bash
python3 scripts/so.py stats    .tui-fix/so.json
python3 scripts/so.py queue    .tui-fix/so.json
python3 scripts/so.py debt     .tui-fix/so.json
```

Ledger lives at `.tui-fix/so.json` inside the repo — reviewable, travels with
the branch. Add `.tui-fix/` to `.gitignore` by default; commit it only if the
team asks. Schema: `references/so-bug.md`.

### Nợ tín hiệu

The most valuable output of this skill when the pile is large. Instead of
*"18 bugs you cannot fix"*, it returns *"build these 3 things to unlock 18
bugs"*:

```
NỢ TÍN HIỆU — dựng 3 thứ này để mở khoá 18 bug

  N-1  T2 → T3   cụm C-02
       mở khoá 4 bug: B-014, B-019, B-023, B-031
       chi phí: 4 dòng text mô tả chuỗi thao tác
```

For vibe coding this is almost always the shape of the answer: most bugs are
blocked at T2→T3, and the unlock costs a few lines of text — not a test suite.
Say that explicitly. Recommending "write tests" to a vibe codebase gets ignored
and helps nobody.

---

## 10. Quan hệ với `tui-code`

They do not compete, and neither needs the other.

- `tui-code` auto-triggers on "sửa bug" and handles **one** bug. That stays
  correct — do not try to intercept it.
- `tui-fix` is explicit-invocation only, and governs a **campaign**.

When both are loaded: **`tui-fix` decides the scope of the change, `tui-code`
decides the documentation depth of that change.** Orthogonal, composable. Do
not let `tui-code`'s rigor ladder raise the repair scope — Sn is set by `soi`
and capped by Tn, and nothing in `tui-code` may override it.

Signal worth watching: if a campaign keeps escalating to S3–S4, that points at
the planning gate upstream, not at the fixing. Mention it once at the end of a
campaign; do not moralize mid-run.

---

## 11. --menu block

On `hướng-dẫn` / `help` / `--menu`, print exactly this and do nothing else:

```
TUI-FIX — sửa bug theo thang phạm vi, chuyên cho lúc có quá nhiều bug

Chỉ chạy khi gọi tên: /tui-fix, @tui-fix, hoặc nhắc "tui-fix"
Sửa một bug lẻ thì cứ để tui-code lo, không cần skill này.

  gom    <đống bug>   phân loại, gom cụm theo nguyên nhân, xếp hàng
  soi    <bug|mô tả>  chẩn đoán, ra giả thuyết — KHÔNG sửa code
  sửa    <bug-id>     chạy thang phạm vi S0→S4
  chốt   <bug-id>     revert đối chứng + thu hoạch cả cụm
  sổ                  trạng thái, hàng đợi, nợ tín hiệu
  hướng-dẫn           hiện bảng này

Cờ:
  --detail     hiện suy luận và vết leo tầng
  --tu-chay    cho phép tự chạy revert khi chốt (cần git sạch)
  --tran <n>   đổi trần cứng (mặc định 10)
  --so <path>  đường dẫn sổ (mặc định .tui-fix/so.json)

Hai cái thang — Tn mở khoá Sn, một đổi một:
  T0 typecheck    → S0 một dòng
  T1 build qua    → S1 thân một hàm
  T2 chạy được    → S2 một file/class
  T3 tái hiện được→ S3 giữa nhiều file
  T4 test khoá bug→ S4 interface/schema

Bảy điều không thương lượng:
  1 đọc rộng, sửa hẹp
  2 chưa viết được giả thuyết thì chưa chạm code
  3 trần sửa bị chặn bởi trần tín hiệu
  4 bug không tái hiện ổn định thì không sửa
  5 yêu cầu đổi không phải bug
  6 fix chưa đối chứng là fix chưa xong
  7 gom cụm trước khi sửa

Kẹt ở đâu thì chạy `sổ` — nợ tín hiệu sẽ chỉ ra dựng cái gì để mở khoá.
```

---

## 12. Silent execution

- The reply is **the artifact**: queue, ledger table, `soi` block, diff, or
  confirm result. Nothing wrapped around it.
- No *"tui đang đọc file..."*, no plan preview, no checklist, no summary of
  what was just done.
- `--detail` unlocks: ladder trace, escalation reasons, clustering rationale,
  validator warnings.
- One exception to silence: when refusing under NTBB 3, 4, or 5, always state
  the reason in one line **and** the unlock route. A bare refusal is a bug in
  this skill.

## 13. Chống mẫu

Six failure modes, with detection tests and handling, live in
`references/chong-mau.md`. It ends with a lookup table — consult it whenever
something feels off mid-campaign rather than reading it front to back.

The two most expensive, worth holding in mind at all times:

- **Vá triệu chứng** — if the only repair you can imagine is defensive, the bug
  is at S3, not S0. Test: *"giá trị này đúng ra phải là gì?"*
- **Sửa theo thứ tự dễ** — the only failure mode that feels like productivity.
  Ten easy bugs closed, every expensive cluster untouched. Detect it by noticing
  that nobody ran `so.py queue`.

---

## 14. What this skill does NOT do

- Does not fix bugs it cannot reproduce (NTBB 4). No exceptions, no "let me try
  something".
- Does not implement feature requests wearing a bug costume (NTBB 5).
- Does not refactor beyond the rung. Repairs are surgical.
- Does not close a bug on green signal alone — only after `chốt` (NTBB 6).
- Does not write tests unless raising a signal ceiling calls for it, and then
  only the one test that unlocks the queue.
- Does not force-push, delete branches, or rewrite history to perform a revert.

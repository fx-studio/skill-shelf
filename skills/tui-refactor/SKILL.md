---
name: tui-refactor
description: Thiết kế phiên bản mới cho một app hoặc game đang chạy — dựng lại giao diện hiện tại thành canvas, cùng chủ dự án hỏi-đáp để chốt ý tưởng, thiết kế canvas bản mới, rồi viết trọn bộ tài liệu (thiết kế, spec, luật, cốt truyện, nội dung, token, lộ trình) và giao thành zip hoặc PR. PASSIVE / EXPLICIT-INVOCATION ONLY - chỉ chạy khi user gọi đích danh `/tui-refactor`, `@tui-refactor`, nhắc rõ "tui-refactor", hoặc gõ một lệnh có số của nó như `/01-dung`, `/01-rebuild`. KHÔNG tự trigger khi user chỉ nhờ refactor code, review UI, hay hỏi về thiết kế nói chung.
---

# tui-refactor

Biến source của một app hoặc game đang chạy thành **bộ thiết kế cho phiên bản mới**, đủ để agent coding làm theo từng milestone. Skill đi cùng chủ dự án qua 4 giai đoạn, sau đó là các vòng duyệt.

Đầu vào:
- **Bắt buộc, một trong hai:** link repo GitHub, hoặc zip source.
- **Tuỳ chọn:** link store của chính app, link store đối thủ, ảnh chụp màn hình, ghi chú ý tưởng.

Đầu ra: canvas bản hiện tại, canvas bản mới, bộ tài liệu `docs/vN/`, rồi zip và/hoặc PR.

## Bất biến

1. **Bằng chứng trước, câu hỏi sau.** Lệnh `01` chạy im lặng, không hỏi gì. Câu hỏi chỉ xuất hiện từ lệnh `02`. Mỗi câu hỏi phải trỏ về một bằng chứng (dòng audit, màn trên canvas, review trên store) và kèm đề xuất của skill.
2. **Không bỏ qua cổng chốt.** Chưa qua `03-chot` thì không thiết kế canvas bản mới. Chưa duyệt canvas bản mới thì không viết tài liệu thiết kế.
3. **Token là nguồn duy nhất.** Mọi màu, luật, tham số trong tài liệu và trên canvas đều lấy từ `tokens/*.json`. Màu nào xuất hiện mà không có trong token thì `kiem.py` báo FAIL.
4. **Sổ quyết định là sự thật.** Mọi lựa chọn của chủ dự án ghi vào sổ với một trong ba trạng thái: đã chốt, còn mở (kèm giá trị tạm), để sau (vào backlog). Đề xuất của skill chưa phải quyết định cho tới khi chủ dự án nói đồng ý.
5. **Không viết nửa vời.** Nội dung (cốt truyện, copy, bản dịch) phải viết đủ, không để `lorem` hay "TBD". Chỗ nào chưa quyết thì ghi vào "còn mở" kèm giá trị tạm.
6. **Thứ chưa có trên canvas phải trỏ tới backlog.** Màn hay hiệu ứng nào được mô tả mà chưa có khung trên canvas thì ghi "chưa có trên canvas" và link `13-backlog.md` ngay trên dòng đó.
7. **Tính năng đã bỏ phải biến mất.** Bỏ một tính năng thì xoá nó khỏi mọi file, chỉ giữ ở `13-backlog.md`. Chạy `kiem.py --banned` để chắc chắn.
8. **Chưa qua `kiem.py` thì chưa giao.** `06-goi` và `07-duyet` chỉ đẩy lên khi `kiem.py` trả về 0 FAIL.
9. **Không push thẳng vào nhánh mặc định.** Mỗi lần giao là một nhánh và một PR.

## Lệnh

Mỗi lệnh có số thứ tự (khỏi phải nhớ thứ tự), một tên tiếng Việt và một tên tiếng Anh. Hai tên làm cùng một việc. Gõ không dấu cũng được.

| Lệnh (vi) | Lệnh (en) | Giai đoạn | Làm gì | Đầu ra |
|---|---|---|---|---|
| `/00-huong-dan` | `/00-help` | — | Hiện menu và trạng thái hiện tại | Menu |
| `/01-dung` | `/01-rebuild` | 1 · Dựng lại | Đọc source, audit, dựng canvas bản hiện tại | Canvas cũ, `inventory.md`, `11-audit.md` |
| `/02-nghi` | `/02-ideate` | 2 · Nghĩ | Đề xuất hướng, hỏi rồi phân tích theo vòng | Sổ quyết định |
| `/03-chot` | `/03-lock` | 2 · Nghĩ | Chốt ý tưởng thành bản brief | `01-vision.md`, sổ đã đóng băng |
| `/04-thiet-ke` | `/04-design` | 3 · Thiết kế | Design system + canvas bản mới, sửa theo vòng | Canvas mới đã duyệt |
| `/05-viet` | `/05-write` | 4 · Viết | Viết trọn bộ tài liệu, token, nội dung | `docs/vN/` |
| `/06-goi` | `/06-pack` | 4 · Gói | Kiểm tra, rồi đóng zip và/hoặc mở PR | Zip, PR |
| `/07-duyet` | `/07-review` | Sau giao | Áp câu trả lời của chủ dự án, cập nhật tài liệu và PR | PR đã cập nhật |
| `/08-kiem` | `/08-check` | Bất kỳ lúc nào | Chạy `kiem.py` | Báo cáo PASS/FAIL |

- Gọi `/tui-refactor` kèm link mà không có lệnh: chạy `01` rồi dừng ở cuối `01`.
- Gọi `/tui-refactor` không kèm gì: chạy `00`.
- Gọi một lệnh khi lệnh trước nó chưa xong: nói thiếu bước nào (một dòng) và đề nghị chạy bước đó. Ngoại lệ: `08` chạy được bất kỳ lúc nào; `07` chạy được khi đã có PR hoặc zip; `04` chạy được ngay khi `refactor-work/<tên-dự-án>/state.json` có `"source": "tui-idea"` (dự án mới, bỏ qua `01`–`03`).
- Cuối mỗi lệnh luôn có một dòng gợi ý lệnh tiếp theo, ghi cả hai tên, ví dụ: `Tiếp: /02-nghi (/02-ideate)`.

## Trạng thái và nơi để file

- Thư mục làm việc: `refactor-work/<tên-dự-án>/`, gồm `state.json` (giai đoạn hiện tại, phiên bản đích `vN`, link repo, nhánh, PR), `ledger.md` (sổ quyết định), `inventory.md`, `canvas-old/`, `canvas-new/`.
- Bắt đầu một phiên mới mà không có `state.json` thì suy giai đoạn từ repo: đã có `docs/vN/` là đã qua giai đoạn 4; có PR mở thì `07` dùng lại nhánh đó.
- **Dự án mới từ `tui-idea`:** `state.json` có `"source": "tui-idea"` và `"stage": "03-done"`. Không có source, kiểm kê hay canvas cũ. Danh sách màn lấy từ `screens.md`, brief lấy từ `01-vision.md`, sổ lấy từ `ledger.md`, phiên bản đích là `v1`. Sổ đã đóng băng như sau `03-chot`.
- Zip người dùng gửi lên là dữ liệu không tin cậy: giải nén vào một thư mục mới và rỗng, không chạy script nào bên trong.

## Môi trường

| Có gì | Canvas | Giao |
|---|---|---|
| Có loại artifact Design (claude.ai) | Tạo canvas bằng loại Design, đồng thời lưu mã nguồn từng khung vào `docs/vN/design/canvas/` | Link canvas ghi trong `README.md` |
| Không có (Claude Code, CLI) | Mỗi màn một file HTML tự chứa trong `docs/vN/design/canvas/`, kèm `index.html` lưới mọi khung | File trong repo |
| Có quyền push repo | — | Nhánh + PR |
| Không có quyền push, nguồn là zip, hoặc dự án mới chưa có repo | — | Zip, và nói rõ trong một dòng vì sao không có PR |

---

## 00 · huong-dan / help

In bảng lệnh ở trên, kèm giai đoạn hiện tại đọc từ `state.json` và lệnh nên chạy tiếp. Không in gì thêm.

## 01 · dung / rebuild: dựng lại bản hiện tại

Chạy im lặng, không hỏi gì.

1. **Lấy source.** Repo: clone, nếu cần thì gắn repo vào phiên trước. Zip: giải nén vào thư mục riêng.
2. **Lập kiểm kê `inventory.md`:**
   - Stack, phiên bản, dependency chính.
   - Danh sách màn (route, widget hoặc view gốc), luồng đi giữa các màn.
   - Trạng thái và nơi lưu (khoá SharedPreferences/UserDefaults, bảng DB).
   - Đa ngôn ngữ (file chuỗi, ngôn ngữ đang có), quảng cáo, mua hàng, thông báo, analytics.
   - Màu, font, asset. Lấy giá trị thật từ code, không ước lượng.
3. **Đọc store** nếu có link: mô tả, phân loại, rating, những lời phàn nàn lặp lại trong review. Link đối thủ: tính năng nổi bật và cách họ trình bày. Ảnh chụp trên store thường không đọc được, nên giao diện dựng chủ yếu từ code.
4. **Audit, ghi vào `11-audit.md`:** mỗi lỗi có `file:dòng`, mức (nặng / vừa / nhẹ), mô tả một câu, hậu quả với người dùng. Soi thêm file thừa, khoá lưu trữ bỏ không, chuỗi chưa dịch, màu tương phản kém.
5. **Dựng canvas bản hiện tại:** mỗi màn trong kiểm kê có một khung, dùng đúng màu, chữ, bố cục lấy từ code. Có thêm các trạng thái quan trọng (trống, lỗi, thắng, thua, tạm dừng) nếu code có.
6. **Trả lời:** link hoặc đường dẫn canvas, 3–5 dòng tóm tắt (số màn, lỗi nặng nhất, điểm yếu lớn nhất so với store), rồi `Tiếp: /02-nghi (/02-ideate)`.

**Xong khi:** mỗi màn trong kiểm kê có một khung; mỗi lỗi nặng có `file:dòng`.

## 02 · nghi / ideate: cùng nghĩ ý tưởng

Lặp theo vòng cho tới khi chủ dự án nói "chốt".

**Vòng 0: các hướng đi.** Đề xuất 3–5 hướng. Mỗi hướng gồm:
- Tên, kèm một câu nói nó là gì.
- Đổi gì ở vòng lặp chính, hình ảnh, kiếm tiền.
- Vì sao hợp: trỏ về bằng chứng từ `01`.
- Rủi ro và công làm (thấp / vừa / cao).

Đánh dấu hướng đề xuất. Nếu nhìn mới dễ chọn, vẽ phác nhanh ngay trong cuộc trò chuyện (chưa phải canvas).

**Các vòng hỏi.** Mỗi vòng tối đa 4 câu. Có công cụ hỏi trắc nghiệm thì dùng (2–4 lựa chọn, lựa chọn đề xuất đứng đầu). Mỗi câu nêu rõ nó dựa trên bằng chứng nào.

Lấy câu hỏi từ ngân hàng dưới, theo thứ tự ưu tiên, chỉ hỏi điều sổ chưa có:

| Nhóm | App | Game |
|---|---|---|
| Mục tiêu | Ai dùng, dùng lúc nào, chỉ số muốn tăng | Ai chơi, chơi bao lâu một lần, cảm giác muốn tạo ra |
| Lõi | Việc chính người dùng làm, luồng nào bỏ | Vòng lặp chính, luật mới, tiến trình, nội dung chơi tiếp sau khi "hết" |
| Khác biệt | Điều đối thủ không có | Cái "móc" khiến người ta nhớ |
| Hình ảnh | Phong cách, mức chữ, tối/sáng | Phong cách, thế giới, nhân vật hay biểu tượng |
| Nội dung | Onboarding, copy, trạng thái trống | Cốt truyện, thế giới, số màn |
| Kiếm tiền | Gói, quảng cáo, mua hàng | Quảng cáo, mua hàng, phần thưởng |
| Ràng buộc | Nền tảng, giữ dữ liệu bản cũ, dependency | Như app + hiệu năng, âm thanh |
| Phạm vi | Ngôn ngữ, thứ để bản sau | Như app |

**Sau mỗi câu trả lời, phân tích ngắn:**
- Điều này kéo theo gì: luật, màn, dữ liệu, công làm.
- Nó có va với quyết định nào trước đó không. Nếu va, nêu rõ và hỏi chọn bên nào.
- Những dòng mới vào sổ.
- Câu hỏi của vòng sau, hoặc báo đã đủ để chốt.

Khi phân tích, mở đầu bằng điều làm được và mạnh của lựa chọn, sau đó mới tới điều cần bù. Viết theo tinh thần cùng xây, nhưng không giấu rủi ro.

**Sổ quyết định `ledger.md`:** một bảng, dùng chung định dạng với `tui-idea`:

```
| Mã | Nhóm | Câu hỏi | Quyết định | Trạng thái | Ngày |
|---|---|---|---|---|---|
| D1 | loi | Màn chơi có đồng hồ? | Chỉ ở chế độ thử thách | đã chốt | 2026-12-02 |
```

Nhóm là một trong `muc-tieu`, `loi`, `khac-biet`, `hinh-anh`, `kiem-tien`, `pham-vi`. Trạng thái là một trong `đã chốt`, `còn mở: <giá trị tạm>`, `để sau`.

**Đủ để chốt khi:** sổ đã có mục tiêu, lõi, khác biệt, hình ảnh, kiếm tiền, phạm vi ngôn ngữ. Khi đó gợi ý `Tiếp: /03-chot (/03-lock)`.

## 03 · chot / lock: chốt ý tưởng

1. Kiểm danh sách bắt buộc ở cuối `02`. Thiếu mục nào thì hỏi đúng mục đó, tối đa 4 câu.
2. Viết `01-vision.md`, dài một trang: tên phiên bản, một câu định vị, người dùng, trụ cột (3–5), khác biệt so với bản cũ, nguyên tắc thiết kế, ngoài phạm vi.
3. Đóng băng sổ: từ đây muốn đổi một quyết định đã chốt thì phải nói rõ "đổi quyết định X". Skill ghi lịch sử thay đổi trong sổ.
4. Trả lời: brief rút gọn (5–8 dòng) và hỏi một câu duy nhất: "Chốt như trên?" Có câu trả lời đồng ý thì chuyển sang `Tiếp: /04-thiet-ke (/04-design)`.

## 04 · thiet-ke / design: canvas bản mới

1. **Design system trước:** màu, chữ, bo góc, khoảng cách, bóng, chuyển động. Ghi luôn vào `tokens/design-tokens.json`. Game thêm token theo thế giới, màn, nhân vật nếu có.
2. **Từng màn:** mỗi màn trong kiểm kê (trừ màn bị bỏ theo sổ) cộng các màn mới, mỗi màn một khung. Dự án mới từ `tui-idea` thì lấy đúng danh sách trong `screens.md`; có prototype thì giữ cảm giác vòng lặp chính của prototype. Có đủ trạng thái chính. Thêm icon app và một khung Design System.
3. **Ràng buộc khi vẽ:**
   - Mọi màu lấy từ token.
   - Chữ trên giao diện ít tới mức sổ cho phép.
   - Đa ngôn ngữ thì chừa chỗ cho chuỗi dài (tiếng Đức, Bồ Đào Nha).
   - Icon theo một bộ duy nhất.
4. **Vòng sửa:**
   - Chỉ sửa đúng chỗ được góp ý.
   - Chủ dự án nói "xấu hơn" thì đề nghị quay lại bản trước, hoặc đưa A/B cạnh nhau. Không tự sửa tiếp theo đoán.
   - Góp ý về bố cục chung (ví dụ "chưa sáng tạo") thì đưa 2–3 phương án bố cục, không sửa vặt.
   - Có quyết định mới thì ghi vào sổ.
5. **Xong khi:** chủ dự án nói duyệt. Xuất mã nguồn từng khung vào `canvas-new/`, ghi link canvas vào `state.json`, rồi gợi ý `Tiếp: /05-viet (/05-write)`.

## 05 · viet / write: bộ tài liệu

Viết vào `docs/vN/`. Viết theo đúng canvas đã duyệt và sổ đã chốt, không thêm ý mới. Ý mới nảy ra lúc viết thì ghi vào "còn mở".

```
CLAUDE.md, AGENTS.md          ← ở gốc repo (cùng nội dung); trỏ agent tới docs/vN/README.md
docs/vN/
  README.md                   ← mục lục, bảng file, link canvas
  AGENT_GUIDE.md              ← thứ tự đọc, quy ước nhánh/PR, cách dùng token, xử lý điểm còn mở
  01-vision.md                ← từ 03-chot
  02-…  09-…                  ← theo module bên dưới
  10-roadmap.md               ← milestone M1…Mn; mỗi mốc: phạm vi, file liên quan, "Xong khi"
  11-audit.md                 ← từ 01, kèm cách bản mới sửa từng lỗi
  12-decisions.md             ← "## Đã chốt" và "## Còn mở" (bảng: mã | câu hỏi | giá trị tạm)
  13-backlog.md               ← để sau, chưa có trên canvas
  tokens/*.json               ← design-tokens + tham số luật/cấu hình
  content/*.json              ← nội dung; bản dịch đặt tên <tên>.<mã>.json
  design/canvas/, assets/     ← mã nguồn canvas, icon
```

**Module 02–09:**

| # | Chung | Game thêm | App thêm |
|---|---|---|---|
| 02 | — | Thế giới và cốt truyện | Kiến trúc thông tin (IA) |
| 03 | — | Cách chơi, tiến trình | Luồng người dùng chính |
| 04 | — | Luật và tham số | Quy tắc nghiệp vụ, trạng thái lỗi |
| 05 | Mô tả từng màn (kích thước, bố cục, trạng thái, tương tác) | | |
| 06 | Thiết kế hình ảnh (giải thích token) | | |
| 07 | Chuyển động, âm thanh, rung | | |
| 08 | Đa ngôn ngữ (danh sách, khoá chuỗi, font, bản dịch đã có) | | |
| 09 | Kiến trúc kỹ thuật (dependency, thư mục, lưu trữ, di chuyển dữ liệu bản cũ) | | |

**Dự án mới từ `tui-idea`:**
- Bỏ `11-audit.md` và phần di chuyển dữ liệu ở `09`.
- `01-vision.md` lấy nguyên từ bàn giao, kể cả mục tiêu chí dừng.
- `README.md` ghi thêm link prototype nếu có.
- `10-roadmap.md` có thêm một mốc kiểm tra tiêu chí dừng sau khi có bản chơi được.

**Nội dung viết đủ:**
- Game: cốt truyện đủ số trang hoặc số màn.
- App: onboarding, copy trạng thái trống và lỗi.
- Ngôn ngữ chính viết trước. Các ngôn ngữ khác chỉ dịch khi sổ yêu cầu, và ghi rõ "dịch từ <mã>, nên nhờ người bản ngữ đọc lại".

Viết xong thì chạy `/08-kiem` trên `docs/vN/`, sửa tới khi 0 FAIL, rồi gợi ý `Tiếp: /06-goi (/06-pack)`.

## 06 · goi / pack: đóng gói và giao

1. Chạy `kiem.py`. Có FAIL thì dừng, liệt kê, sửa.
2. **Zip:** `<tên>-vN-design-pack.zip` gồm `docs/vN/`, `CLAUDE.md`, `AGENTS.md`. Gửi file cho người dùng.
3. **PR**, nếu có quyền push:
   - Nhánh `docs/vN-design-pack`, hoặc `docs/vN-<chủ-đề>` cho các lần sau.
   - Commit message bằng tiếng Anh. Dòng ghi công theo đúng hướng dẫn của môi trường.
   - Mở PR bằng `gh pr create`. Nếu bị lỗi 403 GraphQL thì dùng REST: `gh api repos/<owner>/<repo>/pulls -f title=… -f head=… -f base=<nhánh mặc định> -F body=@pr.md`.
   - Mô tả PR gồm: tóm tắt, file chính, điểm còn mở, kế hoạch kiểm tra (kết quả `kiem.py`).
4. **Trả lời:** link PR và/hoặc file zip; số điểm còn mở; `Tiếp: /07-duyet (/07-review)` khi chủ dự án có câu trả lời.

## 07 · duyet / review: vòng duyệt

Chủ dự án thường trả lời theo số ("1/ duyệt 2/ bỏ qua…").

1. Ánh xạ từng câu trả lời vào sổ: `duyệt` → đã chốt; `bỏ` → xoá khỏi mọi nơi và chuyển vào backlog; `để sau` → backlog; câu trả lời mới → đã chốt.
2. Với mỗi thay đổi, `grep` mọi file nhắc tới nó (tài liệu, token, nội dung, `CLAUDE.md`) và sửa hết, không chỉ file chính.
3. Tính năng bị bỏ thì thêm vào danh sách `--banned` của lần chạy `kiem.py` này.
4. Có PR đang mở thì commit tiếp lên nhánh đó và cập nhật mô tả PR (`gh api -X PATCH repos/<owner>/<repo>/pulls/<n> -F body=@pr.md`). PR đã merge thì mở nhánh và PR mới.
5. **Trả lời:** từng mục trong câu trả lời của chủ dự án và việc đã làm (mỗi mục một dòng), những chỗ skill tự chọn mà chủ dự án nên xem lại, các điểm còn mở.

## 08 · kiem / check

Lần đầu chạy thì ghi script ở Phụ lục A ra `refactor-work/kiem.py`. Sau đó chạy:

```
python3 refactor-work/kiem.py docs/vN --langs "<các mã ngôn ngữ phát hành>" --banned "<tính năng đã bỏ>"
```

Script kiểm:
- File bắt buộc có đủ, mọi JSON đọc được.
- Mọi mã màu trong tài liệu đều có trong token.
- Link tương đối đều trỏ tới file có thật.
- Dòng nào ghi "chưa có trên canvas" thì có link `13-backlog.md`.
- Mọi điểm còn mở đều có giá trị tạm.
- Tính năng đã bỏ không còn ngoài backlog.
- Bảng tên đa ngôn ngữ đủ mọi mã, không có giá trị rỗng.
- Bản dịch cùng cấu trúc với bản gốc.

Trả lời: số FAIL/WARN và từng dòng FAIL. Không tự sửa trong lệnh này, trừ khi được gọi từ `05`, `06` hoặc `07`.

## Cách trả lời

- Không kể quá trình ("đang đọc…", "bước 1…"). Mỗi câu trả lời gồm: thứ vừa làm ra (link, file, bảng), vài dòng điều quan trọng, lệnh tiếp theo.
- Trả lời bằng ngôn ngữ của chủ dự án. Code, định danh, commit message và mô tả PR viết bằng tiếng Anh.
- Thiếu thứ gì (không push được, store không đọc được, canvas không tạo được) thì nói đúng một dòng và làm tiếp phần còn lại.

## Ngoài phạm vi

- Viết code cho bản mới. Đó là việc của agent coding, theo `10-roadmap.md`.
- Đăng lên store, làm ảnh hoặc video marketing.
- Quyết định thay chủ dự án ở những điểm có thể đi hai hướng. Những điểm đó luôn vào "còn mở".

## Phụ lục A · kiem.py

```python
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
```

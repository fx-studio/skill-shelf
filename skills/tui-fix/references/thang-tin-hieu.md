# Thang tín hiệu xác minh — T0 đến T4

Thang phạm vi chỉ có nghĩa khi có cách biết mình đã sửa được hay chưa. File này
định nghĩa cách đo đó, và luật ghép hai thang.

---

## Năm bậc

| Bậc | Tín hiệu | Trả lời câu hỏi |
|---|---|---|
| **T0** | Parse, typecheck, lint | Code có hợp lệ không |
| **T1** | Build thành công | Code có ghép được với nhau không |
| **T2** | Chạy được — app mở, màn hình hiện | Nó có sống không |
| **T3** | Tái hiện bug theo chuỗi thao tác cố định | Bug có còn không |
| **T4** | Test tự động khoá đúng bug đó | Bug có quay lại không |

---

## Luật ghép

> ## Tn mở khoá Sn. Một đổi một, không có ngoại lệ.

| Tín hiệu cao nhất | Trần sửa |
|---|---|
| T0 | S0 |
| T1 | S1 |
| T2 | S2 |
| T3 | S3 |
| T4 | S4 |

Lý do: sửa ở S3 là đổi cách hai thành phần nói chuyện. Nếu tín hiệu duy nhất là
"build qua", thì build qua **sau** khi sửa không nói lên gì — nó qua từ trước
rồi. Sửa mà không có cách xác nhận không phải sửa, là đổi.

Luật này cũng chỉ hướng khi bị kẹt: **đừng cố thêm ở tầng sửa, leo thang tín
hiệu trước.**

`so.py validate` kiểm luật này bằng code. Bug ở `dang_sua` với `tang_du_dinh`
vượt trần là **lỗi cứng**, không phải cảnh báo.

---

## Cách leo từng bậc

### T0 → T1

Thường đã có sẵn. Nếu build không chạy được bằng một lệnh, đó là việc đầu tiên
của cả campaign — không phải bug nào cũng sửa được khi không build được.

### T1 → T2

Đưa app tới trạng thái chạy được và mở đúng màn hình có bug. Nếu cần dữ liệu
đặc biệt, ghi lại cách tạo dữ liệu đó — nó là một phần của tín hiệu.

### T2 → T3 — bậc quan trọng nhất

Đây là bậc mở khoá phần lớn bug trong một campaign, và **rẻ nhất** trong cả
thang. Không cần framework, không cần CI, không cần đổi thói quen. Một file text:

```
B-014
Bước:     mở app → tab Lịch sử → kéo xuống cuối → bấm "Tải thêm"
Thấy:     danh sách nhân đôi từ item 20
Đúng ra:  thêm 20 item mới, không trùng
Dữ liệu:  tài khoản test có ≥ 40 mục lịch sử
```

Năm dòng. Nó nâng trần sửa từ S2 lên S3 — tức là mở khoá toàn bộ nhóm bug do
bất đồng hợp đồng, thường là nhóm lớn nhất và đắt nhất.

**Bug không tái hiện ổn định thì không lên được T3, và theo NTBB 4 thì không
được sửa.** Chẩn đoán tiếp — thêm log, thu hẹp điều kiện, cố định dữ liệu — cho
tới khi tái hiện được. Sửa một bug chập chờn là cách chắc chắn nhất để tạo ra
hai bug.

### T3 → T4

Nếu bug tái hiện được ổn định thì gần như luôn tự động hoá được. Nhưng đây là
phần thưởng, không phải điều kiện — chỉ leo lên T4 khi có bug thật sự cần S4.

**Đừng đề xuất "viết test đi" cho codebase vibe.** Quá lớn, sẽ bị bỏ giữa chừng,
và làm người dùng mất tin vào skill. Đề xuất T3 thay thế: rẻ hơn hai bậc độ
lớn, mở khoá gần hết.

---

## Đọc bối cảnh

| | Vibe coding | Agentic coding |
|---|---|---|
| Trần tín hiệu điển hình | T1–T2 | T3–T4 |
| Trần sửa mở tới | S1–S2 | S3–S4 |
| Việc đầu tiên `gom` đề xuất | Dựng T3 cho cụm lớn nhất | Xếp hàng và sửa luôn |
| `chốt` làm bằng gì | Thao tác tay theo `buoc` | Chạy lại test |
| Rủi ro chính | Sửa vượt tầng, bug quay lại dạng khác | Sửa trùng trong cụm |

**Vibe codebase hay có hiện tượng bug quay lại ở dạng khác.** Không phải model
kém — là mỗi lần sửa đều diễn ra ở tầng vượt quá tầng tín hiệu, nên không lần
nào xác nhận được gì. Nói điều này ra khi gặp; nó thường là lúc người dùng hiểu
vì sao skill lại khó tính.

---

## Một câu hỏi duy nhất để xác định trần

Ở đầu mode `gom`, hỏi đúng một câu:

> **"Chạy cái gì để biết bug còn hay hết?"**

| Câu trả lời nghe như | Trần |
|---|---|
| "chạy `npm test` / `xcodebuild test`" | T4 |
| "làm theo mấy bước này rồi xem" | T3 |
| "mở app lên xem còn không" | T2 |
| "build lại xem có lỗi không" | T1 |
| "không biết" | T0 — bắt đầu bằng việc dựng tín hiệu, chưa sửa gì cả |

Đừng đoán. Đừng suy ra từ việc repo có thư mục `tests/` — có test không có
nghĩa là test đó bắt được bug đang nói tới.

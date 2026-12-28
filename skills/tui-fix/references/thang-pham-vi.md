# Thang phạm vi sửa — S0 đến S4

Đọc file này trước lần `soi` đầu tiên trong một phiên.

---

## Hai trục, đừng gộp

| | Nghĩa | Rộng hay hẹp |
|---|---|---|
| **Phạm vi chẩn đoán** | Đọc bao xa để hiểu | Rộng tùy ý, **chỉ đọc** |
| **Phạm vi sửa** | Được chỉnh bao xa | Hẹp nhất có thể |

ScopeRefine của Code2Video gộp hai cái này làm một, vì trong bối cảnh của họ
chúng trùng nhau — section là code sinh mới, độc lập, không chia state, nên chỗ
báo lỗi luôn là chỗ có lỗi. **Tính cục bộ ở đó được chế tạo, không phải tìm thấy.**

Trong repo có tuổi, khoảng cách giữa triệu chứng và nguyên nhân là mặc định.
Crash dòng 400 vì giả định sai ở dòng 40 file khác. Ép sửa hẹp lúc chưa hiểu là
mời agent vá triệu chứng.

Chốt chặn giữa hai pha: **viết giả thuyết thành chữ trước khi chạm code.** Đọc
rộng sinh ra ham muốn sửa rộng; viết ra là hành vi cam kết, buộc phân biệt
"tôi biết vì sao" với "tôi thấy chỗ này khả nghi".

---

## Năm bậc

| Bậc | Được chỉnh | Ví dụ điển hình |
|---|---|---|
| **S0** Điểm | Một biểu thức, một dòng | Sai toán tử, off-by-one, sai hằng số |
| **S1** Hàm | Thân một hàm / method | Logic nhánh sai, thiếu early return |
| **S2** Đơn vị | Một file / class / module | Sai vòng đời, state nội bộ không nhất quán |
| **S3** Đường đi | Hợp đồng giữa nhiều thành phần | Hai bên hiểu khác nhau về nil, thứ tự, đơn vị |
| **S4** Hợp đồng | Interface, schema, spec | Mô hình dữ liệu sai từ gốc |

---

## Dấu hiệu đúng tầng / sai tầng

Cột phải là cột dùng nhiều nhất — mỗi dòng là một **tín hiệu leo tầng**, không
phải một chỗ để lách.

| Bậc | Dấu hiệu ĐÚNG tầng | Dấu hiệu SAI tầng — phải leo |
|---|---|---|
| S0 | Nêu được chính xác giá trị nào sai và đúng ra phải là gì | Phải thêm phòng thủ để lỗi biến mất |
| S1 | Diff nằm gọn trong một hàm, tên hàm không đổi nghĩa | Phải sửa cả bên gọi cho khớp |
| S2 | Không file nào khác cần chỉnh | Phải đổi chữ ký public |
| S3 | Sửa được bằng cách làm rõ hợp đồng, không đổi hợp đồng | Phải đổi kiểu dữ liệu hoặc thêm field |
| S4 | Viết lại spec thành một đoạn rõ ràng được trước khi chạm code | Không nói được spec mới khác spec cũ ở đâu |

### Ca quan trọng nhất: `guard let` ở S0

Nếu ở S0 mà cách sửa duy nhất nghĩ ra được là thêm `guard let`, `??`, hoặc
`try-catch` rỗng — **đó không phải sửa**. Đó là bằng chứng bug sống ở S3: có
hai bên đang bất đồng về việc giá trị này có được phép nil hay không. Vá ở S0
chỉ chọn phe một cách im lặng, và bug sẽ quay lại ở dạng khác.

Phép kiểm nhanh: hỏi *"giá trị này đúng ra phải là gì?"* Không trả lời được là
đang vá triệu chứng.

---

## Bảng vào tầng

Không phải lỗi nào cũng bắt đầu từ S0. Cho phép vào thẳng khi loại lỗi đã rõ:

| Loại lỗi | Vào tầng | Vì sao |
|---|---|---|
| Cú pháp, thiếu import, sai tên | S0 | Luôn cục bộ, không cần chẩn đoán |
| Sai kiểu, nil/optional | S0 | Nhưng cảnh giác: hay là mặt nạ của S3 |
| Logic sai rõ ràng trong một hàm | S1 | Cần thấy cả luồng của hàm |
| Test đỏ mà code có vẻ đúng | S1 | Có thể test sai, phải đọc cả hai |
| Sai vòng đời, state rò rỉ | S2 | Cần thấy cả đơn vị |
| Hai thành phần bất đồng giả định | S3 | S0–S2 chỉ chọn phe, không giải quyết |
| Bug tái xuất hiện ở dạng khác sau khi đã sửa | S3 | Lần sửa trước vá triệu chứng |
| Không mô tả được hành vi đúng là gì | S4 | Chưa phải bug, là spec thiếu |
| **Yêu cầu đổi** | **không phải bug** | NTBB 5 — đá ra khỏi hàng đợi |

Vào thẳng tầng cao theo bảng này **không** tính là nhảy tầng. Nhảy tầng là leo
từ S1 lên S3 trong lúc đang chạy vòng sửa.

---

## Luật leo

1. **Chỉ leo, không nhảy** — mỗi lần đúng một bậc.
2. **Mỗi lần leo phải nêu lý do tầng dưới không đủ**, cụ thể. Không có nó thì
   thang thành cầu thang cuốn: agent leo thẳng lên S4 vì ở đó dễ thở nhất.
   `so.py validate` từ chối `lich_su` thiếu `ly_do_leo`.
3. **Hai lần thử mỗi tầng.** Hai lần không xong nghĩa là giả thuyết sai, không
   phải cách sửa sai.
4. **S3–S4 sửa spec trước, code sau.**
5. **Trần cứng 10 lần**, rồi `dung_tran` và báo người.

Điều 5 tiết kiệm nhiều nhất trong thực tế. Hành vi tốn kém nhất của agent không
phải sửa sai — là **vòng dao động** A→B→A, mỗi vòng một lần build.

---

## Con số gốc

Code2Video đo ba chiến lược trên cùng pipeline, chỉ khác ở phạm vi sửa:

| Chiến lược | Thời gian | Token |
|---|---|---|
| ScopeRefine — vá tại chỗ, mở dần | 15.4 phút | 30.8K |
| Retry — sinh lại cả section | 42.9 phút (2.8×) | 49.8K (1.6×) |
| Full-code Debug — cả file + log | 39.2 phút (2.5×) | 42.1K (1.4×) |

Nguồn: arXiv:2510.01174, mục 4.2 (ii) và Bảng 3.

---

## Điều kiện tiên quyết

ScopeRefine rẻ **vì section của họ độc lập** — hệ quả của song song hoá, mà
chính paper đo được: bỏ song song thì 15.4 phút thành 86.6 phút.

Nghĩa là **khả năng sửa hẹp là hệ quả của việc chia nhỏ tốt từ đầu.** Trong
codebase mọi thứ đụng nhau, S1 và S2 trùng nhau, S2 và S3 gần trùng; thang xẹp
còn hai bậc và agent sống ở S3–S4 vĩnh viễn — tức là quay về đúng Full-code
Debug, chỉ khác là giờ có thêm nghi thức.

Khi phát hiện điều này trong một campaign, nói ra một lần ở cuối. Đừng giảng
giữa chừng.

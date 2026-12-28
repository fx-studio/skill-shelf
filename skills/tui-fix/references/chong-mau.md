# Chống mẫu

Sáu kiểu hỏng. Năm cái đầu xảy ra khi sửa một bug; cái cuối chỉ xảy ra khi có
nhiều bug — và là cái tốn kém nhất.

---

## 1. Vá triệu chứng

**Là gì.** Sửa ở S0–S1 một bug sống ở S3.

**Nhận ra.** Cách sửa là thêm phòng thủ — `guard`, `??`, `if x != nil`,
`try-catch` rỗng, `optional chaining` — chứ không phải làm cho giá trị đúng
ngay từ đầu.

**Phép kiểm.** Hỏi: *"giá trị này đúng ra phải là gì?"* Không trả lời được là
đang vá triệu chứng.

**Vì sao tệ.** Lỗi biến mất, bug ở lại, và giờ còn khó tìm hơn vì đã bị bọc
kín. Bug sẽ quay lại ở dạng khác, thường ở màn hình khác, và không ai nối được
hai lần xuất hiện với nhau.

**Xử lý.** Đặt `tang_du_dinh = S3` và nói rõ: có hai bên đang bất đồng về hợp
đồng, cần chọn phe một cách tường minh chứ không im lặng.

---

## 2. Leo trốn

**Là gì.** Nhảy lên S3–S4 vì chẩn đoán khó, không vì bằng chứng.

**Nhận ra.** `ly_do_leo` mơ hồ: *"chưa được, thử rộng hơn"*, *"cần nhìn tổng
thể"*, *"có lẽ nên refactor chỗ này"*.

**Vì sao hấp dẫn.** Ở tầng cao được phép viết lại nhiều, và viết lại luôn cho
cảm giác đang tiến triển. Đây là cách kỷ luật sụp trong một bước — thang thành
cầu thang cuốn.

**Chốt chặn.** `ly_do_leo` phải nêu **tầng dưới đã thử gì và kết quả ra sao**.
`so.py validate` từ chối bản ghi thiếu trường này khi có leo tầng.

---

## 3. Sửa mù

**Là gì.** Chỉnh code trước khi có giả thuyết.

**Nhận ra.** Cách diễn đạt: *"thử xem cái này có được không"*, *"để tui đổi chỗ
này xem sao"*.

**Chốt chặn.** Tách `soi` khỏi `sửa` thành hai mode. `soi` không được ghi file;
`sửa` không vào được nếu `gia_thuyet` rỗng. Đây là NTBB 2 dưới dạng cấu trúc,
không phải lời khuyên.

---

## 4. Vòng dao động

**Là gì.** Sửa A sinh ra B, sửa B sinh lại A.

**Nhận ra.** `lich_su` có hai bản ghi cùng tầng, cùng vùng, kết quả đỏ xen kẽ.

**Nghĩa là gì.** Gần như luôn là bằng chứng bug ở S3: có hai ràng buộc mâu
thuẫn, sửa cho bên này thì hỏng bên kia.

**Xử lý.** Đừng sửa lần thứ ba. Leo lên tầng nói được rằng hai ràng buộc đó
xung đột, rồi chọn một cách tường minh. Trần cứng 10 lần tồn tại chủ yếu để
chặn kiểu hỏng này — đây là hành vi tốn kém nhất của agent, mỗi vòng một lần
build.

---

## 5. Nhận yêu cầu đổi làm bug

**Là gì.** *"Sao nó không làm X"* trong khi chưa bao giờ ai yêu cầu X.

**Nhận ra.** Không viết được `tai_hien.buoc` với phần *"đúng ra phải là"* dựa
trên một thoả thuận có sẵn. Nếu "đúng ra" chỉ là mong muốn mới, đó là tính
năng.

**Vì sao quan trọng ở campaign lớn.** Yêu cầu đổi trà trộn vào hàng đợi bug làm
hỏng mọi con số: cụm phình ra, nợ tín hiệu sai, và thời gian dự kiến vô nghĩa.

**Xử lý.** `trang_thai: "khong_phai_bug"`, đá ra khỏi hàng đợi, nói một câu về
việc nó cần đi cửa khác. Không tranh luận.

---

## 6. Sửa theo thứ tự dễ

**Là gì.** Chọn bug theo độ dễ thay vì theo hàng đợi.

**Nhận ra.** Bug được chọn mà không ai chạy `so.py queue`. Hoặc: nhiều bug đóng
trong ngày nhưng đều là bug đơn lẻ, không cụm nào bị động tới.

**Vì sao khó nhận ra.** Nó cho cảm giác năng suất mạnh nhất trong tất cả các
kiểu hỏng — mười bug đóng trong một buổi. Nhưng mười bug dễ thường là mười
triệu chứng ở rìa; cụm đắt ở giữa vẫn nguyên và tiếp tục đẻ bug mới. Cuối tuần
backlog không ngắn đi, và không ai hiểu tại sao.

**Xử lý.** Nói một lần, ngắn, kèm số:

> *"Cụm C-02 có 6 thành viên, chưa ai động vào. 4 bug vừa đóng đều là bug đơn lẻ."*

Không giảng đạo đức, không lặp lại ở lượt sau. Người dùng có thể có lý do chính
đáng — demo gấp, cần thấy tiến độ. Nêu sự thật rồi để họ quyết.

---

## Bảng tra nhanh

| Thấy gì | Nghi gì | Đọc thêm |
|---|---|---|
| Cách sửa là thêm `guard`/`??` | Vá triệu chứng, bug ở S3 | `thang-pham-vi.md` |
| `ly_do_leo` mơ hồ | Leo trốn | `thang-pham-vi.md` |
| Sửa mà không có `gia_thuyet` | Sửa mù | SKILL.md mục 6 |
| Hai lần đỏ cùng tầng, xen kẽ | Vòng dao động, bug ở S3 | `thang-pham-vi.md` |
| Không viết được "đúng ra phải là" | Yêu cầu đổi | SKILL.md NTBB 5 |
| Toàn đóng bug đơn lẻ | Sửa theo thứ tự dễ | `gom-cum.md` |
| Không bug nào chết theo | Cụm gom sai, hoặc vẫn vá triệu chứng | `doi-chung.md` |
| Nhiều bug `khong_tai_hien` | Thiếu T3, không phải thiếu kỹ năng | `thang-tin-hieu.md` |

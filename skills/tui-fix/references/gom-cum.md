# Gom cụm và xếp hàng

Phần này là lý do `tui-fix` tồn tại tách khỏi việc sửa một bug. Trong ngữ cảnh
nhiều bug, thắng thua nằm ở đây chứ không ở kỹ năng sửa.

---

## Nguyên tắc gốc — NTBB 7

> **Nhiều bug hiếm khi là nhiều nguyên nhân.**

30 triệu chứng thường là 5–8 nguyên nhân. Sửa từng cái một là trả giá 30 lần
cho 8 việc. Chuyển thể từ cơ chế cache asset dùng chung giữa các section của
Code2Video: gom một lần, dùng cho cả cụm.

Hệ quả thực hành: **chẩn đoán cũng phải cache được.** Phần lớn công sức đọc
code trong một campaign bị lặp — cùng file, cùng luồng, đọc lại cho từng bug.
Cụm là đơn vị chẩn đoán, bug chỉ là đơn vị triệu chứng.

---

## Khử trùng trước, gom cụm sau

Hai thao tác khác nhau, đừng lẫn:

| | Khi nào | Kết quả |
|---|---|---|
| **Khử trùng** | Triệu chứng giống hệt nhau | Gộp thành **một** bản ghi, giữ cả hai mô tả trong `trieu_chung` |
| **Gom cụm** | Triệu chứng khác nhau, nghi cùng nguyên nhân | Giữ **nhiều** bản ghi, gắn cùng `cum` |

Gộp nhầm hai bug khác nhau làm mất một bug. Tách nhầm một bug thành hai chỉ tốn
công. Khi phân vân, **tách** — cụm sẽ gom lại, và `chốt` sẽ đóng cái thừa.

---

## Xếp cụm theo nguyên nhân, không theo triệu chứng

Sai — gom theo bề mặt:

```
Cụm "lỗi ở màn Lịch sử"   ← đây là gom theo nơi nhìn thấy
Cụm "crash"               ← đây là gom theo mức nghiêm trọng
Cụm "bug UI"              ← đây là gom theo loại
```

Đúng — gom theo cơ chế nghi ngờ:

```
Cụm C-02  nghi_can: "offset không reset khi cache hit"
          thành viên: B-014 (nhân đôi), B-019 (thiếu trang cuối),
                     B-023 (kéo lên rồi xuống mất mục)
```

Ba triệu chứng khác hẳn nhau, ba màn hình khác nhau, một nguyên nhân.

**Cụm là giả thuyết, không phải sự thật.** Trường tên là `nghi_can` — nghi can.
Mong đợi `chốt` bác bỏ một số cụm. Cụm sống sót qua `chốt` là kiến thức; cụm bị
bác là một phỏng đoán đã được sửa. Cả hai đều tốt.

---

## Chọn đại diện

Đại diện là bug sẽ được `soi` và `sửa` thay cho cả cụm. Chọn theo thứ tự:

1. **Tín hiệu cao nhất** — bug nào tái hiện chắc nhất. Đây là tiêu chí áp đảo.
2. **Chuỗi tái hiện cụ thể nhất** — nhiều bước, ít mơ hồ.
3. **Chạm ít file nhất** — dễ cô lập hơn khi sửa.
4. Id nhỏ nhất, để kết quả xác định.

**Không chọn theo độ dễ.** Bug dễ nhất trong cụm thường là bug ở rìa nguyên
nhân, sửa nó chỉ vá được một nhánh. Bug tái hiện chắc nhất mới dẫn thẳng tới
nguyên nhân.

`so.py validate` cảnh báo khi có thành viên tín hiệu cao hơn đại diện.

---

## Thứ tự hàng đợi

Xét từ trên xuống:

| Hạng | Ai | Vì sao |
|---|---|---|
| 0 | **Bug chặn hàng** (`chan_hang`) | Chặn build, hoặc chặn việc tái hiện bug khác. Không sửa thì cả hàng đứng |
| 1 | **Đại diện của cụm lớn nhất** | Sửa một chết sáu. Giá trị nằm ở đây |
| 2 | **Bug đơn lẻ có trần đủ** | Sửa được thì sửa |
| — | **Thành viên không phải đại diện** | Không vào hàng. Chờ `chốt` của đại diện |
| — | **`chan`, `khong_tai_hien`, `dung_tran`** | Không vào hàng. Sang danh sách nợ tín hiệu |

`so.py queue` tính bảng này. Đừng xếp tay.

---

## Luật song song

Chuyển thể trực tiếp từ điều kiện song song hoá của Code2Video — họ song song
hoá được vì section độc lập, không chia state.

> **Hai bug không giao nhau ở `cham_file` thì sửa song song được.
> Giao nhau thì nối tiếp, cụm lớn hơn đi trước.**

`so.py queue` gom sẵn thành lô. Trong một lô làm song song; giữa các lô nối
tiếp.

Điều kiện: `cham_file` phải được điền đúng ở bước `soi`. Bug chưa `soi` thì
`cham_file` rỗng, và bug có `cham_file` rỗng được coi là **giao với tất cả** —
tức là không song song được. Đây là mặc định an toàn, cố ý.

---

## Chống mẫu: sửa theo thứ tự dễ

Kiểu hỏng phổ biến nhất khi có nhiều bug, và là kiểu khó nhận ra nhất vì nó
**cho cảm giác năng suất**: mười bug đóng trong một buổi.

Nhưng mười bug dễ thường là mười triệu chứng ở rìa, còn cụm đắt ở giữa vẫn
nguyên vẹn và tiếp tục đẻ bug mới. Cuối tuần backlog không ngắn đi.

Dấu hiệu nhận biết: hàng đợi được xếp mà không ai nhìn `so.py queue`, hoặc bug
được chọn theo cảm giác "cái này nhanh".

Khi phát hiện, nói một lần, ngắn gọn, kèm số: *"Cụm C-02 có 6 thành viên và
chưa ai động vào; 4 bug vừa đóng đều là bug đơn lẻ."* Không giảng đạo đức.

---

## Khi cụm bị bác bỏ

`chốt` bước 2 chạy lại tái hiện của các thành viên còn lại:

- **Chết theo** → `chet_theo`, đóng luôn. Đây là thu hoạch.
- **Còn sống** → giả thuyết cụm sai với bug đó. Kéo nó ra khỏi cụm, đưa về
  `moi`, gom lại ở lần `gom` sau.

Không cố giữ cụm. Một cụm bị bác là thông tin — nó nói rằng hai triệu chứng
tưởng cùng gốc thật ra khác gốc, và đó là thứ đáng biết trước khi sửa tiếp.

# Đối chứng — mode `chốt`

> **Một fix chưa đối chứng là một fix chưa xong.** (NTBB 6)

---

## Gốc của cơ chế

Trong TeachQuiz, để chắc rằng cải thiện đến từ video chứ không từ nhiễu,
Code2Video chạy thêm một lượt với **video không liên quan**. Kết quả sập về mức
nền — 4.0 so với mức unlearn 5.0. Phép đo có hiệu lực.

Nhóm đối chứng là thứ phân biệt *đo* với *tin*. Chuyển sang sửa bug: tín hiệu
xanh sau khi sửa **không** chứng minh fix đúng. Nó chỉ chứng minh tín hiệu đang
xanh. Bug có thể đã tự im vì lý do khác, hoặc vốn chập chờn.

Cách kiểm rẻ nhất: **bỏ fix đi, bug phải quay lại.**

---

## Bước 1 — đối chứng

```
1. Ghi lại diff của fix
2. Revert fix
3. Chạy đúng chuỗi tái hiện trong `tai_hien.buoc`
4. Quan sát
```

| Kết quả | Nghĩa | Làm gì |
|---|---|---|
| Bug quay lại | Fix là thật | Áp lại fix, `doi_chung.bug_quay_lai = true`, sang bước 2 |
| Bug **không** quay lại | Fix chưa chứng minh được gì | `trang_thai: "khong_tai_hien"`, trả về chẩn đoán. **Không đánh dấu xong** |

Trường hợp thứ hai gây khó chịu vì trông như đang lùi. Nhưng nó chính xác: hoặc
bug đã tự khỏi vì một thay đổi khác, hoặc nó chập chờn ngay từ đầu và chuỗi tái
hiện chưa đủ chặt. Cả hai đều nghĩa là fix vừa rồi không có bằng chứng.

**Mặc định là hướng dẫn, không tự chạy.** In ra đúng các lệnh cần chạy và để
người thực hiện. Với cờ `--tu-chay` thì tự chạy revert — nhưng **từ chối nếu
git bẩn**, và không bao giờ dùng force-push hay xoá branch để revert.

Với vibe coding, "revert" thường là undo thủ công hoặc `git stash`. Vẫn hợp lệ.
Điều cần là bỏ được thay đổi và quan sát lại, không phải công cụ nào.

---

## Bước 2 — thu hoạch cụm

Đây là chỗ giá trị của NTBB 7 hiện ra bằng số.

```
Với mỗi thành viên còn lại trong cụm:
    chạy chuỗi tái hiện của nó
```

| Kết quả | Trạng thái | Ghi chú |
|---|---|---|
| Bug đã hết | `chet_theo` | Đóng, không sửa riêng. Ghi id vào `doi_chung.chet_theo` của đại diện |
| Bug còn nguyên | về `moi`, gỡ khỏi cụm | Giả thuyết cụm sai với bug này. Gom lại ở lần `gom` sau |

Một fix đúng ở cấp nguyên nhân thường đóng 3–6 bug cùng lúc. Nếu **không** bug
nào chết theo, đó là tín hiệu đáng chú ý: hoặc cụm gom sai, hoặc fix vừa rồi
vẫn ở tầng triệu chứng dù đã leo. Đọc lại `lich_su` — nếu tầng cuối là S0–S1
trong khi cụm có 5 thành viên ở 5 màn hình khác nhau, gần như chắc là vá triệu
chứng.

---

## Ranh giới cụm là cổng duyệt

Trong một cụm: làm tự chủ, không hỏi giữa chừng.
Hết một cụm: **dừng, báo cáo, chờ duyệt** trước khi sang cụm tiếp theo.

Lý do là nhịp. Hỏi sau mỗi bug thì skill thành phiền toái và người dùng sẽ bấm
duyệt mù. Không hỏi bao giờ thì một giả thuyết cụm sai có thể kéo theo cả chục
thay đổi trước khi ai đó nhìn thấy. Ranh giới cụm là điểm cân bằng: đủ thưa để
không phiền, đủ dày để bắt lỗi sớm.

Báo cáo ở ranh giới gồm đúng bốn dòng:

```
Cụm C-02 — offset không reset khi cache hit
  sửa:       B-014 tại S3, leo 1 lần từ S1
  chết theo: B-019, B-023
  còn lại:   B-031 (bug vẫn còn → đã gỡ khỏi cụm)
```

---

## Ca đặc biệt

**Fix chạm nhiều cụm.** Hiếm nhưng có. Chạy bước 2 cho tất cả cụm bị chạm, và
cân nhắc gộp hai cụm làm một ở lần `gom` sau — chúng có thể cùng một nguyên
nhân sâu hơn.

**Bug chết theo mà không ai sửa nó.** Đây là kết quả tốt nhất của skill, nhưng
phải ghi rõ trong `doi_chung.chet_theo` để sau này truy được. Bug biến mất
không có lời giải thích là bug sẽ quay lại mà không ai hiểu vì sao.

**Không revert được** (fix đã bị trộn vào commit khác, hoặc là thay đổi cấu
hình ngoài repo). Ghi `doi_chung.bug_quay_lai = null` với ghi chú lý do, và
**không** đánh dấu `xong` — để ở `cho_doi_chung`. `so.py validate` sẽ giữ nó
hiện lên. Thà một bug treo còn hơn một bug đóng sai.

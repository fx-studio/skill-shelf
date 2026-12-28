# Sổ bug — schema và máy trạng thái

Nguồn chân lý của một campaign. Chuyển thể từ `occupancy table` của Code2Video:
bảng đó map phần tử → ô neo → dòng code để truy ngược từ triệu chứng về nguồn.
Sổ bug map triệu chứng → giả thuyết → tầng → file, cùng mục đích.

Vị trí mặc định: `.tui-fix/so.json` trong repo. Thêm `.tui-fix/` vào
`.gitignore` mặc định; chỉ commit khi team yêu cầu.

---

## Schema

```json
{
  "phien_ban": 1,
  "du_an": "tên repo hoặc campaign",
  "tin_hieu_cao_nhat": "T2",

  "bug": [
    {
      "id": "B-014",
      "trieu_chung": "danh sách nhân đôi từ item 20 khi bấm Tải thêm",
      "tai_hien": {
        "on_dinh": true,
        "buoc": ["mở app", "tab Lịch sử", "kéo xuống cuối", "bấm Tải thêm"],
        "tin_hieu": "T3",
        "du_lieu": "tài khoản test có ≥ 40 mục lịch sử"
      },
      "cum": "C-02",
      "vai": "dai_dien",
      "chan_hang": false,
      "gia_thuyet": "loadMore không reset offset khi cache hit nên trang 2 lấy lại range của trang 1",
      "tang_du_dinh": "S3",
      "trang_thai": "dang_sua",
      "cham_file": ["HistoryVM.swift", "PageCache.swift"],
      "lich_su": [
        {
          "tang": "S1", "lan": 1, "ket_qua": "do",
          "ly_do_leo": "sửa xong thì cả trang trống — bên gọi cũng đang giả định offset tự tăng"
        }
      ],
      "doi_chung": null
    }
  ],


  "cum": [
    {
      "id": "C-02",
      "nghi_can": "offset không reset khi cache hit",
      "thanh_vien": ["B-014", "B-019", "B-023"],
      "dai_dien": "B-014",
      "cham_file": ["HistoryVM.swift", "PageCache.swift"]
    }
  ]
}
```

### Trường `doi_chung` sau khi `chốt` chạy xong

Trước khi `chốt`, trường này là `null`. Sau đó:

```json
"doi_chung": {
  "bug_quay_lai": true,
  "chet_theo": ["B-019", "B-023"],
  "ghi_chu": null
}
```

| Giá trị `bug_quay_lai` | Nghĩa | Trạng thái đi kèm |
|---|---|---|
| `true` | Revert làm bug quay lại — fix là thật | `xong` |
| `false` | Revert không làm bug quay lại — fix chưa chứng minh được gì | `khong_tai_hien` |
| `null` | Không revert được, phải ghi lý do vào `ghi_chu` | giữ ở `cho_doi_chung` |

`chet_theo` là danh sách bug cùng cụm đã đóng nhờ fix này. Đây là chỗ duy nhất
đo được giá trị thật của việc gom cụm — cuối campaign, tổng số phần tử trong
mọi `chet_theo` chính là số bug không phải sửa riêng.

---

## Giải thích các trường không hiển nhiên

| Trường | Ghi chú |
|---|---|
| `tin_hieu_cao_nhat` | Mức của cả dự án, đặt ở mode `gom` từ câu hỏi duy nhất. Là mặc định khi bug không có `tai_hien.tin_hieu` riêng |
| `tai_hien.tin_hieu` | Mức riêng của bug này. Một bug có thể có T3 trong khi dự án chỉ T2 — nếu ai đó đã viết chuỗi tái hiện cho riêng nó |
| `tai_hien.on_dinh` | `false` khoá mọi trạng thái từ `da_tai_hien` trở lên. Đây là NTBB 4 dưới dạng dữ liệu |
| `chan_hang` | Chặn build, hoặc chặn việc tái hiện bug khác. Đẩy lên hạng 0 của hàng đợi |
| `gia_thuyet` | Phải nêu được **cơ chế**. "Có vẻ do cache" không đạt. Trường rỗng khoá `dang_sua` — NTBB 2 dưới dạng dữ liệu |
| `tang_du_dinh` | So với `tin_hieu` để kiểm NTBB 3 |
| `cham_file` | Điền ở bước `soi`. Rỗng nghĩa là **giao với tất cả** — không song song được. Mặc định an toàn |
| `lich_su[].ly_do_leo` | Bắt buộc khi bản ghi kế tiếp ở tầng cao hơn. Trường đáng đọc nhất khi nhìn lại cả campaign |
| `doi_chung.bug_quay_lai` | `true` là điều kiện duy nhất để vào `xong` — NTBB 6 dưới dạng dữ liệu |
| `doi_chung.chet_theo` | Danh sách bug cùng cụm đã đóng nhờ fix này. Đây là chỗ đo được giá trị của việc gom cụm |

---

## Máy trạng thái

```
moi
 ├──▶ khong_phai_bug          NTBB 5 — là yêu cầu đổi, đá ra
 ├──▶ khong_tai_hien          chưa tái hiện ổn định, NTBB 4 khoá
 └──▶ da_tai_hien
       └──▶ da_gom                     đã vào cụm
             └──▶ co_gia_thuyet        qua `soi`
                   ├──▶ chan           tầng cần > trần tín hiệu, NTBB 3
                   └──▶ dang_sua
                         ├──▶ dung_tran        chạm trần cứng, báo người
                         └──▶ cho_doi_chung    tín hiệu xanh
                               └──▶ [chốt]
                                     ├──▶ xong
                                     └──▶ khong_tai_hien   revert không làm bug quay lại

chet_theo   ◀── từ bất kỳ trạng thái sau `da_gom`, khi fix của đại diện đóng luôn bug này
```

### Đường quay ngược hợp lệ

| Từ | Về | Khi nào |
|---|---|---|
| `khong_tai_hien` | `da_tai_hien` | Đã dựng được chuỗi tái hiện ổn định |
| `chan` | `co_gia_thuyet` | Đã leo được thang tín hiệu |
| `dung_tran` | `co_gia_thuyet` | Người duyệt cho giả thuyết mới |
| `da_gom` | `moi` | Cụm bị `chốt` bác bỏ, cần gom lại |

Mọi đường khác là không hợp lệ. Không có đường nào đi thẳng vào `xong` mà không
qua `cho_doi_chung`.

---

## Điều kiện bắt buộc theo trạng thái

`so.py validate` kiểm bảng này. Đây là chỗ bốn nguyên tắc bất biến được thi
hành bằng code thay vì bằng trí nhớ của model.

| Trạng thái | Bắt buộc phải có |
|---|---|
| `da_tai_hien` | `tai_hien.on_dinh = true` |
| `da_gom` | trên, và thuộc một cụm |
| `co_gia_thuyet` | trên, và `gia_thuyet` không rỗng |
| `chan` | `on_dinh`, `gia_thuyet` |
| `dang_sua` | trên, và `tang_du_dinh` ≤ trần của `tin_hieu` |
| `dung_tran` | `on_dinh`, `gia_thuyet` |
| `cho_doi_chung` | trên, và `lich_su` không rỗng |
| `xong` | `doi_chung.bug_quay_lai = true` |
| `chet_theo` | thuộc một cụm |

---

## Lệnh

```bash
python3 scripts/so.py init      .tui-fix/so.json    # tạo sổ rỗng
python3 scripts/so.py validate  .tui-fix/so.json    # lỗi cứng + cảnh báo
python3 scripts/so.py queue     .tui-fix/so.json    # hàng đợi + lô song song
python3 scripts/so.py debt      .tui-fix/so.json    # nợ tín hiệu
python3 scripts/so.py stats     .tui-fix/so.json    # bảng trạng thái

python3 scripts/so.py validate  .tui-fix/so.json --tran 5   # đổi trần cứng, mặc định 10
```

`validate` trả exit code 1 khi có lỗi cứng. **Chạy nó sau mỗi lần sửa sổ, và
sửa hết lỗi cứng trước khi trả kết quả cho người dùng.** Cảnh báo thì cân nhắc
từng cái — đừng bỏ qua chỉ vì nó là cảnh báo.

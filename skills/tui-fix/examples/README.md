# Ví dụ sổ bug

Hai sổ mẫu để xem `so.py` hoạt động mà không cần mở campaign thật. Chạy từ thư mục `skills/tui-fix/`.

| File | Có gì | `validate` phải ra |
|---|---|---|
| `so-mau.json` | 7 bug, 3 cụm, dự án có tín hiệu T2 | 1 lỗi cứng (sửa ở S3 khi mới có T2), 4 cảnh báo |
| `so-vi-pham.json` | 6 bug, mỗi bug phạm một luật | 6 lỗi cứng, 6 cảnh báo |

```bash
python3 scripts/so.py validate examples/so-mau.json
python3 scripts/so.py queue    examples/so-mau.json
python3 scripts/so.py debt     examples/so-mau.json
python3 scripts/so.py stats    examples/so-mau.json

python3 scripts/so.py validate examples/so-vi-pham.json
```

`validate` trả exit code 1 khi có lỗi cứng, nên cả hai sổ này đều "đỏ" có chủ đích.

# Ví dụ bộ tài liệu

`ngon-hai-dang/docs/v1/` là bản **rút gọn** của bộ tài liệu mà `/05-viet` tạo ra, tiếp nối brief mẫu cùng tên trong [`tui-idea`](../../tui-idea/examples/). Dự án là tưởng tượng. Mẫu chỉ giữ những file script bắt buộc, cộng token và một file nội dung hai ngôn ngữ. Bộ thật có thêm các file 01 đến 09 và canvas.

Chạy từ thư mục `skills/tui-refactor/`:

```bash
# phải ra 0 FAIL
python3 scripts/kiem.py examples/ngon-hai-dang/docs/v1 --langs "vi,en" --banned "bảng xếp hạng"

# thử một từ vẫn còn trong tài liệu: phải ra FAIL
python3 scripts/kiem.py examples/ngon-hai-dang/docs/v1 --langs "vi,en" --banned "bến đêm"
```

# 13 — Ảnh có chữ (vẽ lại chữ trong ảnh, nút, logo)

## 1. Liệt kê trước, làm sau
- GĐ2: xuất mọi texture/sprite **có thể** có chữ → `texture/goc/` + danh sách (tên, kích thước, atlas, vị trí sprite, đoán màn hình).
- **Đưa người dùng xem**, cùng quyết: ảnh nào dịch, ảnh nào để nguyên, ưu tiên.
- Thường để nguyên (ghi rõ lý do trong báo cáo):
  - chữ trong ảnh chụp game cỡ 8–9 px, không đủ chỗ;
  - chữ là một phần tranh vẽ (biển hiệu, ruy băng cong);
  - tiếng Anh sẵn có (Skip, NEW, No Data);
  - ảnh người dùng muốn tự sửa → chuẩn bị `anh_tu_dich/chua_dich/`, `da_sua/`, hướng dẫn + .bat chèn ảnh.

## 2. Vẽ bằng script, không vẽ tay (làm lại được 100%)
Đường ống đã dùng (23/23 ảnh tái tạo giống hệt khi chạy lại):
1. `atlas_map.py`: vị trí từng sprite trong atlas → `atlas_map.tsv`.
2. `anh_spec.py`: quy tắc theo **tên sprite** (áp cho mọi bản sao ở mọi atlas) + mô tả viết tay `spec_tay/<ảnh>.json` (vùng xóa, chữ, font, cỡ, màu, viền, căn lề, có thể chỉ định ảnh nguồn đã chỉnh).
3. `anh_viet.py`:
   - **Xóa chữ Nhật**: nội suy nền theo cột ("interp") để giữ gradient, hoặc tô màu nền phẳng.
   - **Vẽ chữ Việt** bằng font gốc của game, vẽ ở **4× rồi thu nhỏ** (mịn như chữ gốc), giữ viền/bóng.
   - Ra `texture/viet/` + thư mục ảnh thay thế trong game.
4. Ảnh cần nới tab/nhãn cho vừa chữ Việt: chỉnh nền trước (`keo_gian.py` → `texture/goc_sua/`), spec trỏ tới ảnh đã chỉnh.

## 3. Đưa ảnh vào game
- Unity: plugin thay texture lúc chạy — tìm Texture2D có tên khớp file PNG → `ImageConversion.LoadImage` đè vào chính texture đó (mọi sprite dùng chung tự đổi). Hoặc AutoTranslator `TextureTranslation`.
- **Khớp cả tên VÀ kích thước** (`<tên>@<rộng>x<cao>.png`): đã gặp 2 ảnh cùng tên khác kích thước → bản 0.1 thay nhầm, méo hình.
- PNG thay thế **phải cùng kích thước** ảnh gốc.
- Quét định kỳ (vài giây) để bắt texture nạp muộn; log "Anh: da thay '<tên>'".
- UE: thay texture `.uasset` trong mod pak (cook đúng định dạng nén, đúng kích thước, mipmap).

- **Ảnh bị game nạp lại khi đổi cảnh** (về màn tiêu đề, vào lại scene): Unity nạp lại ảnh gốc vào ĐÚNG đối tượng cũ (cùng InstanceID) → plugin nhớ "đã thay theo ID" sẽ bỏ qua, chữ Nhật quay lại (đã gặp: 3 banner màn tiêu đề sau lệnh "về tiêu đề"). → Mỗi lần đổi cảnh xóa danh sách đã thay và quét lại; khi quét, ảnh đã thay mà `isReadable == false` (ảnh gốc nạp lại thường không đọc được, ảnh `LoadImage` thì đọc được) → thay lại. ✅

## 4. Logo
- Mặc định: **giữ logo gốc**, thêm phụ đề tiếng Việt.
- Logo sát mép ảnh không còn chỗ → phụ đề là **chữ thật** đặt dưới logo (canvas riêng), nhưng **không được đè nút** của game. Đã gặp: phụ đề đè nút "Bắt đầu" → người dùng bỏ.

## 5. Nút dạng ảnh
- Chữ Việt dài hơn: được mở rộng vùng nút trong atlas nếu còn chỗ; không thì thu nhỏ chữ trong ảnh; hoặc phủ chữ thật (TMP) lên nút và xóa chữ trong ảnh.

## 6. Checklist
- [ ] Danh sách ảnh đã được người dùng duyệt.
- [ ] Chữ Việt cùng font/viền/màu với chữ gốc.
- [ ] Đúng kích thước, đúng tên, không thay nhầm ảnh trùng tên.
- [ ] Xem trong game từng ảnh (plugin thường chỉ nạp khi khởi động lại game).

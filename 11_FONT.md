# 11 — Font tiếng Việt

Làm **trước khi dịch nhiều**: không hiện được dấu thì mọi thứ sau vô nghĩa.

## 1. Kiểm tra
1. Xác định hệ chữ: Unity UGUI Text, **TextMeshPro**, IMGUI, TextMesh; UE Slate/UMG composite font.
2. Xuất font nguồn (ttf/otf) → kiểm tra cmap có đủ **134 chữ cái có dấu** (a ă â e ê i o ô ơ u ư y × 5 dấu + đ, cả hoa/thường) và dấu câu “ ” ‘ ’ – — … « » • · °.
3. Font Nhật hay có sẵn dấu tiếng Việt (đã gặp: Rounded M+ 2c, Noto Sans JP, Liberation Sans đủ 178/178). **Ưu tiên giữ font gốc** — đẹp, đúng phong cách, không phải build.
4. Hiển thị thử trong game: file test ~60 chuỗi ở màn tiêu đề, cài đặt, lưu/tải, chụp ảnh lại.

## 2. Lỗi đã gặp (TextMeshPro)
| Hiện tượng | Nguyên nhân | Sửa |
|---|---|---|
| Chữ đứng cạnh chữ có dấu bị **vỡ/đè viền** ("B" trong "Bắt") | Atlas tĩnh `tmp_default` chỉ có 16 chữ có dấu; chữ thiếu lấy từ font fallback vẽ thành **lớp riêng**, viền lớp sau đè lên chữ bên cạnh | Thêm glyph tiếng Việt vào **chính atlas gốc** |
| Thêm glyph xong nút menu **mất viền màu** | Thay atlas texture trước khi material đổi theo → TMP tự chuyển sang material mặc định | Giữ nguyên atlas + material gốc; TMP vẽ glyph mới vào atlas nháp, rồi `Graphics.CopyTexture` chép đúng vùng glyph sang atlas gốc **trên GPU** |
| Mất ~8,5 s mỗi font khi khởi động | Đọc ngược atlas 8192² về CPU | CopyTexture GPU → ~0,25 s |
| Game có 2 bản cùng tên font (Addressables + bundle riêng của Maker) | | Plugin xử lý **mọi** bản được nạp |

Plugin mẫu: `VietHoa.FontFix` — log "Xu ly font 'tmp_default'" ×số bản, "Da chep N glyph … con thieu=''". `con thieu` khác rỗng = font nguồn thiếu chữ.

## 3. Khi font gốc không dùng được
- Chọn font OFL đẹp, đủ dấu, hợp phong cách anime: Be Vietnam Pro, Nunito, Quicksand, Mali (thoại); Montserrat, Baloo 2, Lexend (tiêu đề).
- Unity: build TMP Font Asset bằng **đúng phiên bản Unity** của game, gắn qua fallback/override (AutoTranslator `OverrideFontTextMeshPro`/`FallbackFontTextMeshPro`) — kiểm tra lại lỗi lớp viền ở trên.
- UE: thay/ thêm font face trong composite font, cook bằng editor đúng phiên bản.
- Phát hành công khai: kiểm tra giấy phép font.

## 4. Checklist
- [ ] Dấu không bị cắt trên/dưới (line height, padding atlas).
- [ ] Độ đậm, viền, bóng khớp chữ gốc.
- [ ] Chữ đậm/nghiêng, cỡ nhỏ vẫn đọc được.
- [ ] Ký tự đặc biệt: “ ” – … ♪ ♥.
- [ ] Ảnh chụp kiểm tra lưu vào báo cáo.

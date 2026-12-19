# 12 — Tràn khung và chữ bị cắt

Tiếng Việt thường dài hơn tiếng Nhật **2–3 lần** về số ký tự. Đây là vấn đề "khá phiền và nhức đầu" — phải có kế hoạch riêng từ sớm.

## 1. Các dạng lỗi
| Dạng | Ví dụ thật |
|---|---|
| Bị cắt cuối chữ | "Khôi phục mặc địn", "Âm thanh môi trườn" |
| Xuống 2 dòng, tràn khỏi nút | "Điều khoản sử dụng", "Về màn hình tiêu đề" |
| Xuống dòng đè lên ô bên dưới | Ô tick "Độ sâu trường ảnh" |
| Chữ đè lên ô tick/nút bên cạnh | "Của người khác" |
| Tràn ra ngoài khung | "※Có thể đặt biệt danh riêng…" |
| Dấu bị cắt trên/dưới | (do line height — xem [11](11_FONT.md)) |

## 2. Quyết định cần hỏi người dùng (từ đầu)
- Được **thu nhỏ cỡ chữ**? Sàn bao nhiêu %?
- Được **nới khung** / cho xuống dòng?
- **Rút gọn câu**: mặc định KHÔNG.

Bài học: ban đầu "không thu nhỏ, nới khung". Plugin v0.1 nới khung/xuống dòng → **chữ đè lên nhau** ở nhiều chỗ (Tùy chọn, ô Cá tính, cột trái). Người dùng đổi sang **thu nhỏ chữ, sàn 55%, không rút câu**. → **Quy tắc (đã duyệt 2026-11-28):** mặc định đề xuất **thu nhỏ chữ có sàn** (gợi ý sàn 55%); nới khung / xuống dòng chỉ áp cho từng ô cụ thể bằng quy tắc tay. Vẫn hỏi người dùng ở đầu dự án.

## 3. Cách làm đã chạy tốt — plugin tự động (Unity TMP, `VietHoa.Khung` 0.2)
- Định kỳ (0,5 s) duyệt các ô chữ đang hiện có chữ Việt; **chỉ tính lại khi chữ đổi**; trước khi tính **trả ô về trạng thái gốc** (tránh thu nhỏ chồng).
- **Ô 1 dòng** (cao < 2,2 × cỡ chữ): giữ 1 dòng, thu nhỏ theo tỉ lệ cho vừa bề rộng.
- **Ô nhiều dòng**: thu nhỏ dần 6% mỗi bước tới khi vừa chiều cao.
- **Sàn 55%**: chạm sàn vẫn hiện đủ chữ (không cắt "…"), ghi `[cham san]` vào log.
- **Bỏ qua khung thoại / đoạn văn lớn** (cao > 260 px) — khung thoại đã tự xuống dòng.
- Log `extract/khung_log.tsv`: đường dẫn ô, chữ, cách sửa, cỡ chữ.
- **Quy tắc tay** theo đuôi đường dẫn ô (`khung.tsv`): `skip`, `wrap`, `w+N`, `h+N`, `pw+N` (nới cha), `ph+N`, `font=keep`.
- Kết quả: 109 ô được thu nhỏ, 16 ô chạm sàn (sửa bằng quy tắc tay nếu xấu).

Unity có sẵn `enableAutoSizing` của TMP — có thể dùng, nhưng phải kiểm tra `fontSizeMin` và không phá layout; plugin tự viết kiểm soát tốt hơn.

UE: Scale Box / AutoWrapText / giảm font size widget — nguyên tắc như trên.

## 4. Quy trình
1. Khi test, ghi mọi chỗ tràn vào `docs/tran_khung.md`: # | Màn hình | Chữ | Hiện tượng | Ngày (kèm ảnh chụp).
2. Bật plugin tự động → chơi lại các màn đó → đọc log.
3. Ô chạm sàn / còn xấu → quy tắc tay.
4. Kiểm tra ở 1920×1080 và ít nhất một độ phân giải khác.

## 5. Đừng
- Đừng rút gọn câu để vừa khung (trừ khi người dùng cho phép).
- Đừng bật xuống dòng hàng loạt cho ô 1 dòng — đè chữ.
- Đừng đụng khung thoại chính khi nó đã tự xuống dòng.
- Đừng đặt thêm chữ (credit, phụ đề logo) đè lên nút của game — đã từng có phụ đề logo đè nút "Bắt đầu" → bỏ.

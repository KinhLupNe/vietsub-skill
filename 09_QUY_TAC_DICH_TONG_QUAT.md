# 09 — Quy tắc dịch tổng quát (mọi ngôn ngữ → Việt)

Áp dụng cho mọi game trừ khi `GHI_CHU_DU_AN.md` của game ghi ngoại lệ. **Phần riêng của từng ngôn ngữ nguồn** (tên riêng, dấu câu, xưng hô, cảm thán, kiểm tra tự động) nằm ở [ngon_ngu/](ngon_ngu/README.md): `ja.md` (Nhật), `es.md` (Tây Ban Nha), `en.md` (Anh). Mỗi game có `QUY_TAC_DICH.md` riêng kế thừa file này + file ngôn ngữ + bảng xưng hô, thuật ngữ riêng. **Thấy quy tắc nào sai với game đang làm → báo người dùng.**

## 0. Xác định ngôn ngữ nguồn (đầu dự án)
- Ngôn ngữ **gốc** của game (bản nhà phát triển viết) và bản **nguồn dịch** (bản agent đọc để dịch) có thể khác nhau. Mặc định: dịch từ bản gốc. Dùng bản trung gian thì làm theo [ngon_ngu/README.md](ngon_ngu/README.md) mục "Dịch qua bản trung gian".
- Chưa có file cho ngôn ngữ đó → tạo theo khung 9 mục ở [ngon_ngu/README.md](ngon_ngu/README.md) **trước khi dịch câu đầu tiên** (nghiên cứu, đánh dấu ○), đưa người dùng duyệt cùng mẫu dịch.

## 1. Nguyên tắc chung
1. **Dịch từ ngôn ngữ nguồn đã chốt**, sát nghĩa, câu Việt tự nhiên như người Việt nói. Không dịch từng chữ. Không dùng bản dịch cũ của người khác (trừ khi người dùng cho phép).
2. **Dựa vào bối cảnh và tính cách**: đọc cột Cảnh, Quan hệ, Người nói, Câu trước/sau, và hồ sơ nhân vật trước khi dịch.
3. **Không rút gọn câu** để vừa khung: tràn khung xử lý bằng kỹ thuật ([12](12_TRAN_KHUNG.md)). Khi có hai cách nói tương đương thì chọn cách gọn hơn.
4. **Giữ giọng riêng** của từng nhân vật: tự xưng, đuôi câu, câu cửa miệng, mức lịch sự.
5. **Một thuật ngữ một cách dịch**: theo bảng thuật ngữ; đổi thì đổi đồng loạt.
6. **Chơi chữ**: chuyển thành chơi chữ tiếng Việt tương đương, đọc lên phải tự nhiên với người Việt; không được thì dịch ý, ghi vào Ghi chú, trạng thái "Cần xem lại". **Thơ, lời hát, câu vần**: giữ số dòng; ưu tiên nhịp và hình ảnh hơn vần.
7. **Lỗi gõ của bản gốc**: dịch theo nghĩa đúng. **Bất nhất logic** của bản gốc: giữ nguyên, không tự sửa.
8. **Bản vá lỗi gõ** (gói cập nhật chứa câu gần giống câu gốc): dịch **giống hệt** câu gốc tương ứng.
9. **Dịch hết** mọi chuỗi, kể cả nhãn nội bộ, ghi chú dev, trừ chữ rác, biến, mã nguồn script, và nội dung người dùng đã quyết không dịch.
10. **Chọn đúng hệ từ vựng theo bối cảnh** (tôn giáo, thời đại, thể loại): lẫn hệ từ (Phật giáo/kiếm hiệp vào bối cảnh Công giáo, khẩu ngữ hiện đại vào cổ trang) là lỗi hàng loạt, người đọc nhận ra ngay. Chốt hệ từ trong `QUY_TAC_DICH.md`, có danh sách từ cấm để script cảnh báo (ví dụ `ngon_ngu/es.md` mục 6, 8).

## 2. Tuyệt đối giữ nguyên
- **Biến/placeholder**: `[H名]`, `{0}`, `{0:00}`, `%s`, `%d`, `$1`, `<color=…>`, `<br>`, `\n`, `<sprite…>`, `{player}`, `[c](…)`… Chỉ được đổi vị trí trong câu. Thiếu/thừa → script chặn.
- **Lệnh/nhãn kịch bản** (điều kiện, nhảy cảnh): không dịch.
- Ngôn ngữ nguồn có giống/số (es, fr, de…): placeholder đứng sau mạo từ hoặc tính từ đã chia (`el {0}`, `la {0}`, `{0} muertos`) → câu Việt không được phụ thuộc giống của giá trị chèn vào; kiểm với giá trị dài nhất và cả hai giống.
- **Số thứ tự, mã**: A/B/01.

## 3. Tên riêng
- Cách xử lý tên (giữ, phiên âm, dịch nghĩa) theo file ngôn ngữ mục 2; chốt ở câu hỏi đầu dự án.
- Danh hiệu, biệt hiệu có nghĩa (kiểu "Kẻ Sám Hối", "Vua Bóng Tối") thường dịch nghĩa; tên người, tên vùng thường giữ. Ghi hết vào bảng thuật ngữ.
- Tên giữ nguyên có ký tự ngoài bảng chữ Việt (ñ, ü, ç, ß, ō…) → **kiểm font có glyph** ([11](11_FONT.md)), hoặc chốt bỏ dấu.
- Một tên chỉ một cách viết: kiểm theo số lần xuất hiện trong bản dịch.

## 4. Dấu câu
- Bảng Gốc → Dịch theo file ngôn ngữ mục 3. **Chốt bảng dấu câu TRƯỚC khi dịch hàng loạt** và biến thành kiểm tra tự động.
- Chung cho mọi ngôn ngữ, trong **giao diện**: dấu nối " – " (gạch dài, cách hai bên); tên/khái niệm được nhấn → "X".
- Không đổi kiểu dấu ba chấm so với gốc (… giữ …, ... giữ ...).

## 5. Xưng hô
- Xưng hô thay đổi theo **mức quan hệ** và **bối cảnh**; mỗi nhân vật một bảng riêng ([10](10_HO_SO_NHAN_VAT.md)). Ánh xạ đại từ, kính ngữ của ngôn ngữ nguồn: file ngôn ngữ mục 4.
- Câu không rõ mức → mức trung tính, hoặc **bỏ đại từ**. Câu dùng chung nhiều mức: ưu tiên bỏ đại từ.
- Bước ngoặt quan hệ (tỏ tình, kết nghĩa, phản bội): đổi xưng hô **đúng lúc** sự kiện xảy ra.
- Cùng nhân vật cùng mức phải **nhất quán**. Dùng `xung_ho.py` kiểm.
- Cảm xúc thay đổi (giận, ngượng) có thể đổi xưng hô có chủ ý: ghi trong hồ sơ.
- Cần xưng hô khác nhau cho cùng một câu nguồn → tách bằng khóa theo cảnh.

## 6. Từ cảm thán
Bảng gợi ý theo file ngôn ngữ mục 5; hồ sơ nhân vật có thể ghi đè.

## 7. Giao diện
- Ngắn, rõ, **viết hoa chữ đầu**: "Lưu", "Cài đặt màn hình".
- Mẫu lặp dịch thống nhất: "Ô 01 – Màu 01".
- Chữ tiếng Anh sẵn có trong UI game không phải tiếng Anh (Skip, NEW, No Data…): giữ nguyên trừ khi người dùng muốn dịch. Game có nguồn là tiếng Anh thì dịch hết.
- Chữ ghép lúc chạy (`{0}` + chữ) → regex hoặc plugin, kiểm tra trong game.
- Số: dùng kiểu Việt (1.000,5). Nguồn tiếng Anh (1,000.5) phải đổi. Số do game định dạng lúc chạy thì xem có đổi được theo văn hóa (culture) không, kiểm trong game.
- Tựa đề, tên mục viết hoa từng chữ kiểu Anh (Title Case) → tiếng Việt chỉ viết hoa chữ đầu và tên riêng.

## 8. Phần không dịch
- Phần không dịch → trạng thái "Bỏ qua", game giữ chữ gốc; liệt kê vị trí trong `GHI_CHU_DU_AN.md` §2 và `docs/PHAN_KHONG_DICH.md` ([08](08_EXCEL_VA_QUY_TRINH_DICH.md) mục 7).
- **Phần không dịch chỉ ghi đúng "Không dịch"** ở MỌI nơi: Excel, `GHI_CHU_DU_AN.md`, `docs/PHAN_KHONG_DICH.md`, hồ sơ nhân vật, bảng thuật ngữ, báo cáo, comment trong code, brief giao agent, tin nhắn báo người dùng. Không ghi lý do, không mô tả nội dung đoạn đó (không "vị thành niên", "trẻ em", "học sinh"…). Chỉ ghi vị trí (file, dòng, khoảng STT) + "Không dịch" (Kính Lúp yêu cầu, 2026-12-01).

## 9. Nút lựa chọn
- Là lời của nhân vật chính → đúng xưng hô với người đang nói chuyện.
- Lệnh hành động → mô tả hành động ("Đáp lại tình cảm", "Bỏ đi").

## 10. Đề xuất bổ sung
Quy tắc mới phát hiện trong lúc dịch → [DE_XUAT_QUY_TAC.md](DE_XUAT_QUY_TAC.md) → người dùng duyệt → chép vào đây (nếu chung) hoặc vào `ngon_ngu/<mã>.md` (nếu riêng một ngôn ngữ).

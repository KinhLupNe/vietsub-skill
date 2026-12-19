# 17 — Kiểm thử

> Nguyên tắc: **Claude tự kiểm trước** (tĩnh → tự chạy game → plugin tự chụp màn hình, tự ghi chữ sót/tràn khung), chỉ phần thật sự không tự kiểm được mới đưa người dùng chơi thử, gom thành một lần ([22](22_TU_DONG_HOA.md) mục 5).

## 1. Kiểm thử liên tục (không đợi cuối dự án)
- Sau GĐ3: font hiện đúng trong game.
- Sau GĐ4: **10 câu từ Excel hiện trong game** (thoại, lựa chọn, menu, chữ code). Không qua → không dịch hàng loạt.
- Sau mỗi đợt dịch: xuất + xem vài câu trong game.
- Sau mỗi plugin mới: đọc log lần chạy.

## 2. Kiểm tra tự động — `kiem_tra_tong.py` (không cần chơi)
| Mục | Đạt khi |
|---|---|
| Xuất bản dịch, kiểm lỗi từng dòng | 0 lỗi |
| Độ phủ chữ Nhật trong dữ liệu game | Chỉ còn chuỗi có lý do (mã nguồn, bảng ký tự) |
| Thoại | 0 dòng sai định dạng / còn chữ Nhật |
| Giao diện | 0 khóa trùng, 0 rỗng (lưu ý escape `\=` gây báo trùng giả) |
| Bảng tên | Đủ |
| Ảnh thay thế | Đúng kích thước, đúng tên |
| Plugin + file cấu hình | Đủ, đúng mức log |
| Log lần chạy gần nhất | 0 Error/Fatal (trừ lỗi vô hại đã biết) |

Ghi kết quả ra `extract/kiem_tra_tong.txt`.

## 2b. Tour tự động trong game (plugin dev) — ✅ Unity Mono VN
Plugin dev có chế độ `TuDongKiemTra = tour` / `nhanh`: tự đi qua các màn bằng **chính hàm nút của game** (đọc code đã dịch ngược: vd `Title.LangageSetting()`, `DataLoad()`, `Gallery()`, `ClickDifficulty(0)`), chụp `ScreenCapture` từng màn, tua kịch bản (`ReadLine(i+1)` khi đứng yên, `ClickSelectionButton(0)` khi có lựa chọn), rồi tự thoát. Claude xem ảnh, không cần người chơi.
- **Bẫy đã gặp:** bảng cài đặt đặt `Time.timeScale = 0` khi mở → mọi fade/kịch bản đứng im, tour kẹt. → Đóng bảng bằng **hàm Close() của game** (để nó tự trả timeScale), không chỉ ẩn object; sau đó đặt `Time.timeScale = 1`.
- Đoạn mở đầu dài → tua nhanh (0,15 s/dòng), chỉ chụp mỗi ~60 bước; chụp dày khi đã vào màn chơi.
- **Bắt buộc có vòng quay lại**: tiêu đề → game mới → lệnh "về tiêu đề" của game (`MenuBar.MenuGoTitle()`), lặp 2 lần, chụp ở 5/10/15/20 giây sau khi về (cảnh tiêu đề có thể chạy lại logo trước) — bắt lỗi ảnh/chữ/credit mất hoặc hiện sai lúc nạp lại ([18](18_BAI_HOC_XUONG_MAU.md) mục 44).
- Bật chế độ này qua config **dev trong gói cài**, chạy xong phải trả về trống rồi cài lại — để game người chơi không tự chạy tour.

## 3. Chơi thử ngắn (~20 phút, người dùng làm) — `docs/kiem_thu.md`
Plugin bắt chữ chưa dịch đang bật, đi qua:
1. Màn tiêu đề: credit, các nút, cài đặt (mọi tab).
2. Tạo nhân vật: **nhập tên chữ Hán/kana → lưu → thoát → tải lại**: tên trong ô nhập vẫn là chữ gốc (plugin không được ghi đè dữ liệu thật).
3. Tải một save cũ (trước khi Việt hóa).
4. Hướng dẫn/trợ giúp: ảnh không méo, chữ Việt.
5. Hồ sơ nhân vật: ngày tháng, nhóm máu, biệt danh.
6. Thoại + nút lựa chọn + tên người nói với vài nhân vật, vài mức quan hệ.
7. Lưu → về màn chính → tải lại.
8. DLC: vào mỗi chế độ DLC một lần (để plugin bắt khóa/chữ).

## 4. Ghi lỗi — `docs/loi.xlsx`
Cột: # | Màn hình | Loại (Chưa dịch / Dịch sai / Sai xưng hô / Tràn khung / Lỗi font / Ảnh / Crash) | Mô tả | Ảnh chụp | Trạng thái (Mới / Đã sửa / Không sửa) | Ghi chú.
Người dùng có thể chỉ cần chụp màn hình gửi Claude.

## 6. Hiệu chỉnh theo ảnh chụp của người dùng (GĐ14, sau phát hành) — ✅ Unity Mono VN
Người dùng chơi bản đã cài và gửi ảnh chụp. Với mỗi ảnh:
1. **Đọc ảnh, liệt kê hết lỗi thấy được** — không chỉ chỗ người dùng khoanh/nhắc: đè chữ, tràn, chữ Nhật sót, dịch dở/ngô nghê, tên không khớp nơi khác.
2. **Tìm câu gốc**: tìm theo bản dịch đang hiện trong tất cả file Excel → ra khóa + chữ Nhật. Cùng một chữ thường có nhiều bản (SystemText, giao diện trong scene, chuỗi trong code) → sửa **tất cả** cho khớp.
3. **Phân loại và sửa**:
   - Đè chữ vì nhãn có số/giá trị đặt cố định ngay sau → rút ngắn nhãn về độ rộng ≤ chữ gốc (1 chữ Nhật toàn khổ ≈ 2 chữ Latin). Cột tên trong bảng (tên mã, tên đồ) → rút gọn tên tới khi vừa với giá trị dài nhất có thể (vd giá 4 chữ số).
   - Dịch dở, ngô nghê, chơi chữ hỏng → dịch lại theo [09](09_QUY_TAC_DICH_TONG_QUAT.md) mục chơi chữ: ưu tiên thành ngữ/meme Việt tương đương mà người chơi hiểu ngay.
   - Không sửa được bằng chữ (khung cứng, font) → [12](12_TRAN_KHUNG.md).
4. **Soát cả nhóm cùng kiểu**, không chỉ một dòng: các nhãn khác cùng màn, cả danh sách tên kênh/kỹ năng/đồ cùng loại, cùng quy ước viết (có dấu/không dấu).
5. Xuất (0 lỗi) → cài qua bộ cài; game đang mở thì `-ChiDuLieu`, dặn người dùng vào lại màn đó (chữ màn đang mở thường chỉ đổi khi nạp lại).
6. Trả lời ngắn: đã sửa gì (cũ → mới), màn nào cần xem lại. Ghi `soat_thay.log`; bảng thuật ngữ đổi theo nếu quy ước đổi.

## 5. Trước khi phát hành
- [ ] Cài trên bản sạch, gỡ, cài lại ([16](16_BO_CAI_VA_GO_CAI.md)).
- [ ] Độ phân giải khác 1920×1080.
- [ ] Log release không có lỗi, game không chậm.

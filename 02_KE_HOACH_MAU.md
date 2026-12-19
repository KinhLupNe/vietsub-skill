# 02 — Kế hoạch mẫu (plan.md)

Chép khung này thành `_VietHoa/plan.md`, sửa theo game. Thứ tự đã được chỉnh lại từ kinh nghiệm dự án trước: **font và kiểm tra đường ống end-to-end đứng TRƯỚC dịch hàng loạt**.

```markdown
# Kế hoạch Việt hóa <Tên game>
**Việt hóa bởi <credit>** · Lập ngày YYYY-MM-DD
Quyết định nền tảng: GHI_CHU_DU_AN.md

## 0. Tổng quan
Mục tiêu · Hiện trạng kỹ thuật (bảng: engine, phiên bản, mod loader, mã hóa, voice, DLC)
Các nhóm dữ liệu chứa chữ (dự kiến) — bảng thư mục | nội dung đoán | ghi chú
```

## Giai đoạn 0 — Hỏi và chốt quyết định
- [ ] Khảo sát sơ bộ (việc nhẹ), đặt câu hỏi theo [00](00_PROMPT_KHOI_DONG.md).
- [ ] Gom **một** bảng câu hỏi có đáp án đề xuất, gồm cả **tiêu chuẩn chất lượng** và **quyền làm sẵn** ([22](22_TU_DONG_HOA.md)).
- [ ] Ghi `GHI_CHU_DU_AN.md` (quyết định, tiêu chuẩn chất lượng, quyền làm sẵn).
**Xong khi:** người dùng trả lời bảng câu hỏi. Từ đây Claude **tự chạy** các giai đoạn, chỉ dừng ở điểm bắt buộc.

## Giai đoạn 1 — Chuẩn bị và sao lưu
- [ ] Thư mục dự án **ngoài** thư mục game + `game_path.txt` ([01](01_QUY_TAC_LAM_VIEC.md) mục 5), script `backup.ps1` một lệnh.
- [ ] Môi trường: Python + thư viện (UnityPy/openpyxl…), công cụ engine ([20](20_CONG_CU.md)).
- [ ] **Bộ cài + gỡ cài (script) dựng ngay tại đây** ([16](16_BO_CAI_VA_GO_CAI.md) mục 0): chụp `goc_manifest` game gốc → gói `build/goi/` → cài **mod loader qua bộ cài** → thử gỡ, so khớp gốc → cài lại. Từ đây **không tool nào ghi thẳng vào thư mục game**.
- [ ] Mod loader (BepInEx/MelonLoader/UE4SS) chạy được, game vẫn vào được.
- [ ] **Bật log tổng quát chế độ dev** ngay từ đầu ([15](15_LOG_VA_DEBUG.md)).
**Xong khi:** backup chạy thử OK, mod loader cài **qua bộ cài**, gỡ ra khớp `goc_manifest`, cài lại game + mod loader chạy, log ghi được.

## Giai đoạn 2 — Khảo sát và trích xuất TOÀN BỘ
- [ ] Quét mọi gói asset tìm chữ Nhật (giới hạn 4 tiến trình, ưu tiên thấp — xin phép nếu lâu).
- [ ] Quét cả: scene/level/prefab, resources, Addressables, **chữ cứng trong code**, file cấu hình, CSV/JSON.
- [ ] Xác định định dạng từng nhóm; viết bộ đọc/ghi; **kiểm tra ghi lại khớp 100% byte**.
- [ ] Liệt kê **ảnh có chữ, nút dạng ảnh, logo** → danh sách để người dùng xem.
- [ ] Liệt kê **gói mã hóa / DLC không đọc được** → thảo luận riêng.
- [ ] Liệt kê **voice không có phụ đề** (nếu có) → hỏi người dùng.
- [ ] Thống kê khối lượng (dòng, ký tự) theo nhóm.
**Xong khi:** có danh sách đầy đủ câu gốc kèm ngữ cảnh, biết định dạng từng nhóm, có 3 danh sách "thảo luận riêng".

## Giai đoạn 3 — Font tiếng Việt
- [ ] Font gốc có đủ 134 chữ cái có dấu (67 thường + 67 hoa) không? Hiển thị thử trong game.
- [ ] Kiểm tra: dấu không bị cắt, không vỡ chữ cạnh chữ có dấu, giữ viền/màu ([11](11_FONT.md)).
**Xong khi:** ảnh chụp trong game chữ Việt đẹp ở menu chính + một màn thoại.

## Giai đoạn 4 — Đường ống đưa bản dịch vào game + TEST END-TO-END
- [ ] Chọn cách (thay chữ lúc chạy / redirect asset / pak mod / sửa file).
- [ ] **10 câu thật từ Excel → script xuất → vào game THẤY ĐÚNG** ở: thoại, nút lựa chọn, menu, chữ cứng trong code.
- [ ] Kiểm tra trường hợp câu Nhật trùng nhưng cần dịch khác (khóa theo cảnh/nhân vật).
**Xong khi:** người dùng chụp màn hình thấy 10 câu tiếng Việt. **KHÔNG sang giai đoạn dịch hàng loạt khi chưa qua bước này** (điều kiện chặn cứng, đã duyệt 2026-11-28).

## Giai đoạn 5 — Quy trình Excel
- [ ] Excel theo nhóm/nhân vật, cột chuẩn ([08](08_EXCEL_VA_QUY_TRINH_DICH.md)); tạo lại an toàn (giữ bản dịch cũ).
- [ ] `export.py` + kiểm lỗi (ghi vào gói `build/goi/`); `CAP_NHAT_GAME.bat` = xuất → dựng gói → **cài qua bộ cài**; `TIEN_DO.xlsx`; **`TIEN_DO.md` tự sinh cho người dùng** ([03](03_BAO_CAO_VA_NGU_CANH.md) §3).
**Xong khi:** người dùng sửa 1 ô Excel → bấm .bat → thấy trong game.

## Giai đoạn 6 — Tài liệu dịch
- [ ] Đọc TOÀN BỘ thoại từng nhân vật → hồ sơ `docs/nhan_vat/<mã>.md` ([10](10_HO_SO_NHAN_VAT.md)).
- [ ] Bảng xưng hô tổng hợp, bảng thuật ngữ, `QUY_TAC_DICH.md` (quy tắc CHÍNH của game này, kế thừa [09](09_QUY_TAC_DICH_TONG_QUAT.md) + `ngon_ngu/<mã>.md` của ngôn ngữ nguồn).
- [ ] Danh sách chờ duyệt (văn phong lớn, chơi chữ).
**Xong khi:** người dùng duyệt (hoặc chấp nhận đề xuất mặc định).

## Giai đoạn 7 — Dịch
- [ ] Dịch mẫu 1 nhân vật → người dùng xem văn phong → mới dịch tiếp.
- [ ] Dịch theo thứ tự cảnh, mỗi đợt 200–400 câu, có ngữ cảnh (câu trước/sau, mức quan hệ).
- [ ] Sau mỗi đợt: kiểm lỗi, xuất, **xem vài câu trong game**, backup.
**Xong khi:** 0 dòng "Chưa dịch", kiểm lỗi 0 lỗi.

## Giai đoạn 8 — Chữ trong ảnh ([13](13_ANH_CO_CHU.md))
## Giai đoạn 9 — Tràn khung ([12](12_TRAN_KHUNG.md))
## Giai đoạn 10 — Phụ đề cho voice (nếu người dùng muốn) ([14](14_PHU_DE_VOICE.md))
## Giai đoạn 11 — Credit (tiêu đề / loading / cài đặt) — CHUẨN CỦA KÍNH LÚP (bắt buộc, cập nhật 2026-12-02)
- **Dùng ảnh banner chuẩn** [mau/credit/credit_kinhlup.png](mau/credit/credit_kinhlup.png) (1080×320, pixel art): "Việt hóa bởi **Kính Lúp**" + "Ai có nhu cầu Việt hóa cá nhân, liên hệ →" + icon nhân vật tóc xanh bên phải. **Không tự vẽ khung chữ, không đổi ảnh**, trừ khi Kính Lúp gửi ảnh mới.
- Đặt ở **góc trống** của màn tiêu đề (không đè nút, logo, số phiên bản), đủ to để đọc dòng 2 (Mansha300 3: rộng 660/1920, góc dưới trái). Chỉ hiện khi menu tiêu đề đã hiện (không hiện lúc cảnh tiêu đề chạy logo, kể cả khi quay lại tiêu đề).
- **Trỏ chuột vào**: viền sáng quanh banner + banner nhích to + **icon nhân vật nảy to, lắc nhẹ** (mượt). **Nhấn** (cả banner): mở `https://web.facebook.com/KinhLupNe` (`Application.OpenURL`).
- Icon được cắt từ chính ảnh (ô 784–1056 × 48–272 px tính từ trên) và đè đúng chỗ, nên phóng to/lắc riêng được mà không lệch.
- Ảnh đi vào game **qua bộ cài** (gói `BepInEx/VietHoa/credit/`), không để chung thư mục ảnh thay thế của game.
- Mẫu code: [mau/credit/CreditKhung.cs](mau/credit/CreditKhung.cs) (Unity UGUI ✅). Engine khác: làm tương đương (UE: widget UMG dùng cùng ảnh).
- Chụp màn tiêu đề thường + lúc trỏ chuột để người dùng duyệt (chế độ tự kiểm `tieude` của plugin dev).
## Giai đoạn 12 — Kiểm thử toàn bộ ([17](17_KIEM_THU.md))
## Giai đoạn 13 — Đóng gói phát hành từ bộ cài đã dùng suốt dự án (gói release → exe Inno Setup, cảnh báo 18+ nếu có; test cài/gỡ trên bản game sạch), bản release: gỡ debug, tối ưu plugin, tắt log, dọn thư mục game ([15](15_LOG_VA_DEBUG.md) mục 4, [16](16_BO_CAI_VA_GO_CAI.md) mục 3b)
## Giai đoạn 14 — Hiệu chỉnh: người dùng chơi, chụp ảnh gửi, Claude sửa ([17](17_KIEM_THU.md) mục 6)
- Bắt đầu khi bản release đã cài. Người dùng chơi bình thường, gặp chỗ dịch dở/sai, đè chữ, tràn khung, chưa dịch thì chụp màn hình gửi (có thể kèm một câu, có thể không).
- Mỗi ảnh: tìm câu gốc trong Excel → sửa → **soát cả nhóm cùng kiểu** (cùng màn, cùng cột, cùng loại tên) → xuất → cài qua bộ cài (`-ChiDuLieu` nếu game đang mở) → báo người dùng đã sửa gì, cần vào lại màn nào để xem.
- Giai đoạn mở, kéo dài tới khi người dùng chốt xong. Mỗi lỗi ghi vào `docs/bao_cao/soat_thay.log`; lỗi lặp lại kiểu mới → bài học ở [18](18_BAI_HOC_XUONG_MAU.md).

## Cuối plan
- Bảng **Rủi ro | Cách xử lý**.
- Bảng **Mốc tiến độ** (M1: có dữ liệu + font; M2: đường ống chạy; M3: menu tiếng Việt; …).
- **Bước tiếp theo ngay** (1–3 việc).

## Ghi chú về thứ tự
- **Bộ cài + gỡ cài dựng ở GĐ1**, trước khi đụng vào game; mọi thay đổi vào game đi qua nó, lúc nào cũng gỡ sạch được ([16](16_BO_CAI_VA_GO_CAI.md) mục 0).
- Font (GĐ3) và test end-to-end (GĐ4) phải xong trước khi dịch nhiều — không hiện được dấu hay không hiện được bản dịch thì mọi thứ phía sau vô nghĩa.
- Tràn khung, ảnh có thể làm song song với dịch, nhưng nên test sớm vài màn để biết mức độ.
- Mỗi giai đoạn kết thúc bằng báo cáo + tổng hợp ngữ cảnh ([03](03_BAO_CAO_VA_NGU_CANH.md)) + rà đề xuất cho Vietsub skill ([21](21_CAP_NHAT_SKILL.md)).
- Giai đoạn cuối thêm việc: **rà lại toàn bộ Vietsub skill** — thêm điều đã học, sửa/xóa điều sai hoặc lỗi thời, đánh dấu ✅ phần đã kiểm chứng.

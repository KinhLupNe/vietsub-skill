# 03 — Báo cáo cuối giai đoạn và tổng hợp ngữ cảnh

Hai file khác nhau, **đều bắt buộc** cuối mỗi giai đoạn:
- **Báo cáo giai đoạn** — `docs/bao_cao/giai_doan_N.md`: giai đoạn đó làm được gì.
- **Tổng hợp ngữ cảnh** — `docs/ngu_canh/ngu_canh_N.md`: toàn bộ những gì một phiên chat mới cần biết để làm tiếp **mà không phải đọc lại lịch sử chat**. Viết từ đầu dự án tới hiện tại (cộng dồn), không chỉ giai đoạn vừa xong.

Lý do: phiên chat dài sẽ bị tóm tắt/mất ngữ cảnh; chuyển máy, chuyển phiên, chuyển người là mất. File ngữ cảnh là "bộ nhớ" của dự án.

---

## 1. Mẫu báo cáo giai đoạn

```markdown
# Báo cáo Giai đoạn N — <tên>
**Trạng thái:** ✅ Hoàn thành / ⏳ Còn chờ X · YYYY-MM-DD

## Cần bạn làm / duyệt
Gom MỌI việc cần người dùng vào đây, xếp theo mức quan trọng (thường là "Không có").
Kèm: những gì đã làm theo đề xuất mặc định (để người dùng sửa nếu muốn).

## Chất lượng
Số lỗi tự kiểm tra tìm ra / đã sửa · kết quả lấy mẫu kiểm định · số câu "Cần xem lại" · số lần phải can thiệp trong giai đoạn.

## 1. Đã làm
Bảng: Việc | Công cụ/file | Kết quả

## 2. Kết quả / số liệu
Số dòng, số ảnh, số lỗi, thời gian chạy… (số thật, không ước lượng mơ hồ)

## 3. Phát hiện kỹ thuật quan trọng
Định dạng, khóa, cấu trúc… — đánh số, mỗi mục ngắn gọn

## 4. Vấn đề gặp phải và cách xử lý
Lỗi gì → nguyên nhân → cách sửa → đã xác nhận trong game chưa

## 5. Quyết định (của người dùng / chờ duyệt)
## 6. File kết quả
Bảng: File | Nội dung
## 7. Ảnh hưởng tới giai đoạn sau
## 8. Đề xuất cho Vietsub skill
Chỉ những điều qua 4 câu hỏi lọc (21_CAP_NHAT_SKILL.md mục 2): nội dung | file đích | lý do/dẫn chứng. Không có thì ghi "Không có".
## 9. Tiếp theo
```

Quy tắc viết báo cáo:
- Ghi rõ cái gì **đã xác nhận trong game**, cái gì **chưa**.
- Lỗi do giai đoạn trước để lọt → ghi rõ "lỗi của GĐ X, lọt vì …" (ví dụ: báo cáo GĐ7 ghi rõ lỗi AdvText của GĐ4 lọt vì không chơi thử). Đây là nguồn cho [18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md).
- Có số liệu cụ thể.

---

## 2. Mẫu tổng hợp ngữ cảnh

```markdown
# Tổng hợp ngữ cảnh — sau Giai đoạn N (YYYY-MM-DD)

## 1. Dự án là gì
Game, engine, phiên bản, đường dẫn, người làm, credit, mục đích.

## 2. Quyết định đã chốt (bản rút gọn, link GHI_CHU_DU_AN.md)
Kể cả quyết định ĐÃ ĐỔI: "Tràn khung: ban đầu không thu nhỏ → từ 2026-11-26 thu nhỏ, sàn 55%".

## 3. Sửa lưng / mong muốn của người dùng trong lúc chat
Những câu người dùng nhắc, phàn nàn, yêu cầu ("dịch hết đi", "đừng làm lag máy", "bỏ hẳn phụ đề, xóa hết").
Ghi kèm lý do và cách áp dụng.

## 4. Kiến trúc hiện tại
Đường ống: Excel → script → file trong game → plugin/mod → màn hình.
Bảng plugin/mod: tên | phiên bản | làm gì | log ra đâu.

## 5. Lệnh hay dùng
Cập nhật game, backup, build plugin, kiểm tra tổng.

## 6. Tiến độ
Bảng giai đoạn: ✅/⏳/⏭️. Số dòng đã dịch / còn lại.

## 7. Lỗi đã biết và cách sửa / lỗi vô hại trong log

## 8. Việc đang dở và bước tiếp theo
Chính xác đang dừng ở đâu (file nào, dòng nào, agent nào chưa xong).

## 9. Đề xuất quy tắc tổng quát đang chờ duyệt
```

Quy tắc:
- Viết sao cho **một phiên mới chỉ đọc file này + GHI_CHU_DU_AN.md** là làm tiếp được.
- Đầu phiên mới: đọc file ngữ cảnh mới nhất trước tiên.
- Không chép nguyên văn chat dài; tóm tắt quyết định và lý do.

---

## 3. File tiến độ cho người dùng — `TIEN_DO.md` (bắt buộc, người dùng yêu cầu 2026-12-01)
Báo cáo giai đoạn viết cho từng mốc; người dùng còn cần **một file nhìn là biết đang ở đâu**, bất cứ lúc nào.
- Đặt ở **gốc thư mục dự án**: `TIEN_DO.md`, tiếng Việt, đọc được không cần mở Excel.
- **Tự sinh bằng script** (`tools/viet_tien_do.py`, mẫu: `mau/viet_tien_do.py`), không viết tay. Chạy lại sau **mỗi lần nạp bản dịch** và **mỗi lần bấm `CAP_NHAT_GAME.bat`**.
- Nội dung tối thiểu:
  1. Dòng thời gian cập nhật.
  2. **Tổng**: đã dịch / cần dịch (dòng, %), thanh tiến độ; số dòng "Không dịch" (trỏ `docs/PHAN_KHONG_DICH.md`); số câu "Cần xem lại".
  3. Bảng **theo nhân vật / nhóm** (tên đọc được, không phải mã file): đã dịch, tổng, %, trạng thái ✅ Xong / ⏳ Đang dịch / ⬜ Chưa bắt đầu / ⛔ Không dịch.
  4. Bảng **ngoài kịch bản** (UI, hệ thống, mạng xã hội trong game, tên…).
  5. **Các giai đoạn** lấy từ tiêu đề `## Giai đoạn N — …` trong `plan.md` — vì vậy tiêu đề giai đoạn phải gắn ký hiệu rõ: ✅ xong · ⏳ đang làm · ⏭️ bỏ · (không ký hiệu) = chưa làm.
  6. "Xem ở đâu": Excel, .bat, GHI_CHU_DU_AN, QUY_TAC_DICH, báo cáo.
- Nguồn sự thật: Excel (ô Tiếng Việt / Trạng thái). "Đang dịch" lấy từ thư mục việc của agent (`extract/dich/<nhóm>/pNN.out.tsv` đã có) và danh sách `extract/dich/_dang_giao.txt` (Claude cập nhật mỗi lần giao/xong việc).
- `TIEN_DO.xlsx` (chi tiết theo file, sinh khi xuất) vẫn giữ — `TIEN_DO.md` là bản tổng quan.

# 08 — Excel và quy trình dịch

Excel là **nguồn chính** của bản dịch. Người dùng chỉ thao tác Excel + bấm file .bat.

## 1. Cấu trúc file
- Mỗi nhân vật / nhóm một file: `excel/adv/<mã>.xlsx`, `excel/ui.xlsx`, `excel/TIEN_DO.xlsx` (tổng hợp, tự sinh lại mỗi lần xuất).
- File lớn (> 10.000 dòng) nên tách — Excel mở nhanh, agent dịch song song dễ.

### Cột file thoại
| Cột | Ghi chú |
|---|---|
| STT | Không sửa |
| Gói / Cảnh / Quan hệ / Loại (Thoại/Lựa chọn) / Người nói / Số lần | Ngữ cảnh, không sửa |
| Câu trước (JP) / Câu sau (JP) | Ngữ cảnh — rất cần khi xem lại câu khó |
| **Tiếng Nhật** (hoặc tên ngôn ngữ nguồn) | **Khóa, không sửa** |
| Đối chiếu (bản gốc) | Chỉ khi dịch qua bản trung gian ([ngon_ngu/README.md](ngon_ngu/README.md)). Khóa, không sửa |
| **Tiếng Việt** | Bản dịch |
| **Trạng thái** | Danh sách chọn: Chưa dịch / Đã dịch / Đã duyệt / Cần xem lại / Bỏ qua / Bỏ qua? |
| **Ghi chú** | Chơi chữ, xưng hô, gợi ý — script có thể dùng cột này để kiểm tra |

- Trang phụ "Thông tin": tên nhân vật, đường dẫn hồ sơ.
- `ui.xlsx` có thêm cột **Nguồn** (bundle/asset) và **Cờ** (`ghi_chu_dev?`, `nhan_noi_bo?`).
- Dòng "Bỏ qua": **tô màu**, giữ đủ cột ngữ cảnh. Cột Ghi chú chỉ ghi đúng **"Không dịch"** (Kính Lúp yêu cầu, 2026-11-28). **Phần không dịch chỉ ghi đúng "Không dịch"** — ở MỌI nơi: Excel, `GHI_CHU_DU_AN.md`, `docs/PHAN_KHONG_DICH.md`, hồ sơ nhân vật, bảng thuật ngữ, báo cáo, comment trong code, brief giao agent, tin nhắn báo người dùng. Không ghi lý do, không mô tả nội dung đoạn đó (không "vị thành niên", "trẻ em", "học sinh"…). Chỉ ghi vị trí (file, dòng, khoảng STT) + "Không dịch" (Kính Lúp yêu cầu, 2026-12-01).

### Trạng thái
- `Bỏ qua`: cố ý không dịch theo quyết định của người dùng. Game giữ gốc.
- `Không lời` (phụ đề voice): clip không nghe ra lời — không đoán, không dịch ([14](14_PHU_DE_VOICE.md)).
- `Bỏ qua?`: chỉ cho chữ rác, biến tên, mã nguồn script. **Không** dùng cho "chắc không hiện".
- Script không bao giờ đổi một dòng đã có bản dịch về "Bỏ qua".

## 2. Script (Python, trong `_VietHoa/tools/`)
| Script | Việc |
|---|---|
| `make_excel.py` | Dữ liệu trích xuất → Excel. **Chạy lại an toàn**: giữ bản dịch/trạng thái/ghi chú cũ (khớp theo câu Nhật + khóa) |
| `export.py` | Excel → file dịch trong game + **kiểm lỗi** → `extract/kiem_tra.txt` + `TIEN_DO.xlsx` |
| `viet_tien_do.py` | Sinh `TIEN_DO.md` cho người dùng ([03](03_BAO_CAO_VA_NGU_CANH.md) §3); `.bat` và script nạp bản dịch tự gọi |
| `mark_skip.py` | Đánh dấu "Bỏ qua" theo danh sách người dùng đã duyệt `docs/bo_qua_them.tsv` |
| `make_worklist.py` | Tạo danh sách việc cho agent: chỉ dòng "Chưa dịch", có STT, theo thứ tự cảnh, kèm ngữ cảnh |
| `fill_excel.py` | Gộp bản dịch agent (`extract/dich/<mã>.p*.tsv`) vào Excel |
| `kiem_tra_phu.py` | Độ phủ: chuỗi Nhật trong game chưa có bản dịch |
| `kiem_tra_tong.py` | Kiểm tra tổng (xem [17](17_KIEM_THU.md)) |
| `xung_ho.py` | Đếm đại từ trong câu đã dịch → bảng xưng hô thực tế, gợi ý cho dòng chưa dịch |
| `backup.ps1` | Backup một lệnh |

## 3. Kiểm lỗi khi xuất
**LỖI — dòng bị chặn, không xuất:**
- Biến tên/placeholder khác bản gốc (`[H名]`, `{0}`, `%s`, `<color=…>`, `\n` có trong gốc).
- Ô dịch chỉ có khoảng trắng.

**CẢNH BÁO — vẫn xuất:**
- Còn sót kana/kanji.
- Số ngoặc 「」 lệch so với gốc.
- Dấu câu nguồn còn sót: theo `ngon_ngu/<mã>.md` mục 8 (Nhật: 、。！？：　０-９Ａ-Ｚ; TBN: ¿ ¡ « »).
- "..." (3 chấm) thay vì "…"; chữ trường âm ō/ū; 『』 giữa câu.
- Xưng hô khác gợi ý (so với cột Ghi chú).
- Thuật ngữ không khớp bảng thuật ngữ.

**Cân ngoặc cả dòng sau khi ghép** (tiền tố + dịch + hậu tố) so với dòng gốc — gốc cân mà bản dịch lệch là LỖI ([18](18_BAI_HOC_XUONG_MAU.md) mục 42). Dấu câu giao diện (「X」→ “X”, （）→ ( )) đổi lúc xuất, Excel giữ như gốc để còn kiểm số ngoặc. Script quét theo bảng dấu câu của file ngôn ngữ ([ngon_ngu/<mã>.md](ngon_ngu/README.md) mục 3, 8): mẫu `mau/kiem_quy_tac.py`.

Mục tiêu: phần đã dịch **0 lỗi, 0 cảnh báo** — để mọi cảnh báo mới chắc chắn đến từ câu vừa sửa.

## 4. File `CAP_NHAT_GAME.bat` cho người dùng
- `chcp 65001` đầu file (tiếng Việt trong console).
- Kiểm tra Python + thư viện, báo lỗi tiếng Việt kèm lệnh cài.
- Chạy: mark_skip → export (vào gói `build/goi/`) → (tên) → **cài vào game qua bộ cài** ([16](16_BO_CAI_VA_GO_CAI.md) mục 0) → in 25 dòng đầu báo cáo kiểm lỗi → độ phủ. Không ghi thẳng vào thư mục game.
- Cuối: nói rõ cái gì cập nhật ngay (UI khi game đang mở), cái gì phải khởi động lại game (thoại).

## 5. Dịch hàng loạt bằng agent song song
- Mỗi agent: đọc `QUY_TAC_DICH.md`, bảng xưng hô, hồ sơ nhân vật, thuật ngữ → dịch worklist **theo thứ tự cảnh**.
- Đầu ra theo STT vào file riêng (`<mã>.p1.tsv`…); câu chưa chắc cách dịch ghi vào `<mã>.hoi.tsv` để hỏi lại người dùng.
- Agent **tự chạy script kiểm tra** đầu ra: đủ STT, không trùng, ngoặc khớp, biến giữ nguyên.
- **Chạy tiếp được**: hết hạn mức giữa chừng (đã gặp) → agent mới đọc file đầu ra, làm tiếp từ STT chưa có.
- Giới hạn số agent đồng thời (không làm máy lag, không cháy hạn mức).
- Đợt 200–400 câu, có tóm tắt cảnh trước.
- 3 lượt: agent dịch → agent/Claude tự soát (nghĩa, xưng hô, mượt) → người dùng đọc lướt đánh dấu "Cần xem lại".

### Chọn model và mức effort (○ chưa kiểm chứng trên dự án thật, chốt 2026-12-01)
Khi gọi agent, **luôn truyền rõ `model` và `effort`**, không để mặc định. Mục này là chỉ thị cho phép đặt effort cho agent.

| Việc | Model | Effort |
|---|---|---|
| Lập hồ sơ nhân vật, bảng xưng hô ([10](10_HO_SO_NHAN_VAT.md)) | Mạnh nhất (`fable`) | `high` |
| Dịch thoại hàng loạt | Opus (`opus`) | `high` |
| Lượt soát thứ 2 | Mạnh nhất (`fable`) | `high` |
| UI, menu, tên vật phẩm, mô tả ngắn | `sonnet` hoặc `opus` | `medium` |
| Việc cơ học (đếm, lọc, kiểm format) | bất kỳ | `low` |

- **Không dùng `low` để dịch**, kể cả chuỗi ngắn: chuỗi UI ít ngữ cảnh nhất, cần nghĩ mới chọn đúng nghĩa (「戻る」 → "Quay lại" hay "Trở về").
- **Không dùng `xhigh`/`max`**: chất lượng tăng không đều, chậm và cháy hạn mức nhanh.
- Opus mặc định `medium`, phải đặt `high` cho thoại.
- Effort gần như không đổi độ dài câu dịch → đặt `high` không làm tràn khung thêm.
- Model mạnh nhất tốn hạn mức gấp khoảng 2 lần Opus → chỉ dùng ở chỗ sai thì hỏng cả bản dịch (hồ sơ, soát), không dùng dịch hàng loạt.
- **Thử trước khi chốt**: đầu giai đoạn dịch, lấy ~50 câu thoại khó (cảnh cảm xúc, nhiều kiểu xưng hô), dịch ở `medium` và `high`, so. Không khác biệt thì dùng `medium` cho dự án đó; ghi kết quả vào `GHI_CHU_DU_AN.md` và đề xuất cập nhật bảng này.
- Tên model thay đổi theo thời gian: giữ nguyên **tầng** (mạnh nhất / Opus / Sonnet), đổi sang bản mới nhất của tầng đó.

## 6. Sau mỗi đợt
- Chạy kiểm lỗi, xuất, **xem vài câu trong game**.
- Cập nhật hồ sơ nhân vật / thuật ngữ nếu phát hiện điều mới.
- Backup.
- Chỉ người dùng tới file Excel + `TIEN_DO.md` (tổng quan, tự sinh — [03](03_BAO_CAO_VA_NGU_CANH.md) §3) + TIEN_DO.xlsx.

## 7. Phần không dịch và người dùng tự dịch thêm (Kính Lúp yêu cầu, 2026-12-01)
- Mọi phần không dịch (trạng thái `Bỏ qua`, file/ảnh/gói không xử lý) phải liệt kê trong **`docs/PHAN_KHONG_DICH.md`**: file Excel + trang + khoảng STT (hoặc file/ảnh), số dòng, ghi chú "Không dịch" (không ghi lý do). Người dùng nhìn là biết chỗ nào để tự dịch.
- Dòng `Bỏ qua` vẫn có đủ cột ngữ cảnh và **ô Tiếng Việt để trống** cho người dùng tự điền.
- `export.py` xuất **mọi dòng có ô Tiếng Việt khác rỗng, kể cả dòng `Bỏ qua`** (vẫn qua kiểm lỗi như mọi dòng khác). Người dùng điền xong chỉ cần bấm `CAP_NHAT_GAME.bat` là vào game.
- Tóm tắt cuối của `.bat` in thêm: "N dòng trong phần không dịch đã có bản dịch của bạn, đã nhập vào game".
- Script và agent **không bao giờ ghi đè** ô người dùng đã tự điền; `make_excel.py` chạy lại phải giữ nguyên.
- Test khi giao: điền thử 1 dòng `Bỏ qua` → bấm `.bat` → thấy trong game → xóa dòng thử.

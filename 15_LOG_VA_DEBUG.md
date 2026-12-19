# 15 — Bộ log tổng quát

Mục tiêu: **chạy game có lỗi gì, đọc log là biết ngay** — không cần viết log nhỏ lẻ cho từng thằng, không cần người dùng chụp màn hình. Bản dev được phép chậm; bản release tắt log chi tiết.

## 1. Thiết kế
- **Một logger chung** cho mọi plugin/mod Việt hóa (một class dùng chung, ví dụ `VietHoaLog`), ghi vào **một file**: `_VietHoa/log/viethoa_YYYY-MM-DD_HHmmss.log` (giữ 5 lần chạy gần nhất), đồng thời ra console của mod loader.
- **Mức log** đọc từ một file cấu hình (`viethoa.cfg`): `TAT` / `LOI` / `THONG_TIN` / `CHI_TIET`. Dev: `CHI_TIET`. Release: `LOI` (hoặc tắt).
- Mỗi dòng: `thời gian | plugin vX.Y | mức | màn hình/scene hiện tại | nội dung`.
- Đầu file log: phiên bản game, engine, mod loader, danh sách plugin + phiên bản, đường dẫn bản dịch, số dòng dịch nạp được từng file.

## 2. Ghi những gì (dev)
| Nhóm | Nội dung |
|---|---|
| Khởi động | Plugin nào nạp OK/lỗi; font xử lý; số glyph thêm, còn thiếu |
| Bản dịch | Số dòng nạp mỗi file; dòng lỗi định dạng (số dòng, lý do) |
| **Chữ chưa dịch** | Mọi chữ Nhật hiện trên màn hình mà chưa có bản dịch: chữ + đường dẫn object + scene (đồng thời ghi TSV riêng để gộp vào Excel) |
| Thoại | Kịch bản/cảnh đang chạy; câu không tìm thấy bản dịch ("CHUA CO BAN DICH […]"), giới hạn số dòng để log không phình |
| Ảnh | Ảnh đã thay; ảnh có file thay nhưng khác kích thước |
| Khung | Ô bị thu nhỏ, ô chạm sàn |
| Scene | Đổi scene, tên canvas gốc (để nhận diện màn hình) |
| Lỗi | Mọi exception kèm stack trace, **không nuốt lỗi im lặng** |
| Khóa (dev) | Khóa giải mã bắt được |

## 3. Thói quen
- Người dùng báo lỗi → **đọc file log trước** (Unity BepInEx: `BepInEx/LogOutput.log`; UE: `Saved/Logs/*.log`, `UE4SS.log`), rồi mới hỏi.
- Ghi danh sách **lỗi vô hại** đã biết (để không mất công điều tra lại) và **lỗi đã biết + cách sửa** vào memory / `GHI_CHU_DU_AN.md`.
- Script `kiem_tra_tong.py` đọc log lần chạy gần nhất, đếm Error/Fatal, báo cáo.

## 4. Release (bản cuối) — ✅ đã kiểm chứng 2026-11-28
Người dùng muốn bản cuối "mượt, nhẹ nhất, không cần cập nhật" → **gỡ hẳn** code debug, không chỉ tắt:
- **Plugin**: xóa mọi `LogInfo`/chuỗi log tạo ở đường chạy thường xuyên (mỗi câu thoại, mỗi lần hook), mọi chỗ ghi file debug (ảnh glyph, TSV dò khung/màn hình/clip), bộ theo dõi file cấu hình, plugin chỉ dùng khi dev (bắt chữ chưa dịch, dump khóa). Giữ log lỗi một lần (khởi tạo thất bại).
- **Tối ưu việc quét định kỳ** ([18](18_BAI_HOC_XUONG_MAU.md) mục 36): nhớ theo `GetInstanceID()`, ưu tiên hook, giãn chu kỳ, dùng lại kết quả.
- **BepInEx.cfg**: `[Logging] UnityLogListening=false`; `[Logging.Console] Enabled=false`; `[Logging.Disk] Enabled=false` (hoặc chỉ `Fatal, Error`). `doorstop_config.ini`: `redirect_output_log=false` (không sinh `output_log.txt`).
- **AutoTranslator**: tắt `EnableTextureTranslation`, `EnableTextureScanOnSceneLoad`, `EnableSpriteHooking` khi thư mục `Texture` rỗng (ảnh do plugin riêng thay).
- **Kiểm chứng**: tạm bật log ra file → chạy game → mọi plugin nạp đúng phiên bản, không lỗi, không tạo lại file/thư mục debug → tắt log, xóa log + `BepInEx/cache` của lần chạy thử.
- Ghi vào `GHI_CHU_DU_AN.md` cách bật lại log khi cần gỡ lỗi.

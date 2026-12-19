# Mẫu bộ cài + gỡ cài (Unity BepInEx) — dựng ở Giai đoạn 1 (skill 16 mục 0) ✅
Đã dùng thật: Unity 2022.3 Mono + BepInEx 5 + XUnity.AutoTranslator — cài 645 file, gỡ ra khớp 100% danh sách game gốc (kể cả log/cache sinh lúc chạy).

| File | Đặt ở | Việc |
|---|---|---|
| `CaiDat.ps1` | `installer/` | Cài gói `build/goi/` vào game; manifest `<game>\_VietHoa\manifest.tsv` (them / thay / thumuc); cài đè xóa file cũ không còn trong gói; `-ChiDuLieu` khi game đang mở |
| `GoCaiDat.ps1` + `GoCaiDat_VietHoa.bat` | `installer/` (gói chép vào game) | Gỡ theo manifest: xóa file thêm, trả file gốc từ `_VietHoa\backup`, xóa thư mục bộ cài tạo; không đụng savedata |
| `dung_goi.py` | `tools/` | Dựng gói: mod loader + AutoTranslator từ kho công cụ, plugin, `installer/config/<dev|release>/`, bộ gỡ cài |
| `VietHoa.iss` + `canh_bao_18.txt` | `installer/` | Đóng file `.exe` (Inno Setup 7): cảnh báo 18+, kiểm exe + phiên bản, gọi `CaiDat.ps1`/`GoCaiDat.ps1`. ○ chưa biên dịch thử |
| `kiem_goc.py` | `tools/` | So thư mục game với `installer/goc_manifest.tsv`: sau gỡ phải khớp hoàn toàn |

Sửa theo game: tên exe (`<Game>.exe`), đường dẫn zip trong `dung_goi.py`, thư mục dữ liệu được cập nhật khi game đang mở (`$laDuLieu`).
**Lưu ý:** `.ps1` có tiếng Việt phải lưu **UTF-8 có BOM** — Windows PowerShell 5 đọc file không BOM thành ANSI → lỗi "string is missing the terminator" (đã gặp).
Chụp `goc_manifest.tsv` TRƯỚC khi cài gì vào game: `find . -type f -not -path './savedata/*' -printf '%P\t%s\t%T@\n' | sort`.

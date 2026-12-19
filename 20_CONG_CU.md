# 20 — Công cụ

Đánh dấu: ✅ đã dùng thật · ○ kiến thức chung, chưa dùng thật.

## Kho công cụ dùng chung — `D:\Viethoa\CongCu\`
- **Trước khi tải bất cứ công cụ nào** (BepInEx, MelonLoader, XUnity.AutoTranslator, UE4SS, FModel, Inno Setup…): mở `D:\Viethoa\CongCu\DANH_SACH.md`. Có sẵn đúng bản cần → dùng luôn từ đó, không tải lại.
- Chưa có / cần bản khác → tải từ nguồn chính thức vào `D:\Viethoa\CongCu\<Tên công cụ>\`, giữ nguyên tên file gốc, rồi ghi một dòng vào `DANH_SACH.md`: file, phiên bản, link nguồn, SHA-256, ngày tải, đã chạy được với engine/phiên bản game nào.
- Công cụ cài vào máy (dotnet tool, pip, scoop) ghi ở mục "Công cụ cài sẵn trên máy" của cùng file.
- Dự án chỉ **chép từ kho** vào thư mục game/dự án; không để file tải về nằm rải rác trong từng dự án.

## Chung
| Công cụ | Dùng để | |
|---|---|---|
| Python 3 + `openpyxl` | Excel, mọi script trích/xuất/kiểm | ✅ |
| PowerShell 7 | Backup zip, build plugin bằng Roslyn có sẵn (không cần .NET SDK) | ✅ |
| `.bat` cho người dùng | Cập nhật game một click | ✅ |
| **REA** (MCP reverse engineering) | Phân tích binary/IL2CPP/.NET khi bí: tìm hàm giải mã, hàm hiển thị chữ, cấu trúc dữ liệu | ○ |
| Inno Setup 7 (ISCC.exe) | Đóng file cài `.exe` từ bộ cài script ([16](16_BO_CAI_VA_GO_CAI.md) mục 0); tải từ jrsoftware.org (bản trên GitHub jrsoftware/issrc), kiểm chữ ký Pyrsys B.V., cất vào kho; cài portable `/PORTABLE=1 /DIR=…` — **người dùng tự chạy trình cài** (lệnh cài im lặng bị hệ thống quyền chặn, đã gặp) | ○ |
| **faster-whisper + `kotoba-whisper-v2.0-faster`** (offline, GPU) | Nhận dạng giọng Nhật cho voice không phụ đề; env conda riêng; ~2 giây/clip trên GTX 1650 ([14](14_PHU_DE_VOICE.md)) | ✅ |
| Pillow (Python) | Xóa chữ, vẽ chữ Việt lên ảnh (vẽ 4× rồi thu nhỏ) | ✅ |
| fontTools | Kiểm tra cmap font có đủ dấu | ○ |

## Unity
| Công cụ | Dùng để | |
|---|---|---|
| **UnityPy** | Đọc bundle/asset, TextAsset, MonoBehaviour, Texture2D (`FALLBACK_UNITY_VERSION` khi header bị xóa) | ✅ |
| **BepInEx 6** (IL2CPP) / BepInEx 5 (Mono) | Mod loader | ✅ (6 IL2CPP; 5.4.23.6 Mono, Unity 2022.3) |
| **XUnity.AutoTranslator** | Thay chữ UI/code theo file `JP=VI`, regex, texture | ✅ |
| XUnity.ResourceRedirector | Chuyển hướng asset lúc nạp (cẩn thận: game có thể không dùng bản sửa) | ✅ |
| HarmonyX | Hook hàm game trong plugin | ✅ |
| Il2CppInterop (BepInEx sinh `interop/`) | Tham chiếu class game khi viết plugin IL2CPP | ✅ |
| Il2CppDumper / Cpp2IL | Dummy DLL, tìm class/hàm, chuỗi metadata | ○ |
| dnSpy / ILSpy | Đọc code Mono | ○ |
| AssetStudio / UABEA | Xem/xuất asset bằng giao diện | ○ |
| MelonLoader | Mod loader thay thế | ○ |

## Unreal Engine
| Công cụ | Dùng để | |
|---|---|---|
| FModel | Duyệt pak/IoStore, xuất asset, locres, texture (cần AES + `.usmap`) | ○ |
| UE4SS | Mod lúc chạy (Lua), dump `.usmap`, console, hook | ○ |
| AES key finder (AESDumpster…) | Tìm AES key trong exe | ○ |
| repak | Pak cũ: giải nén/đóng gói | ○ |
| retoc / UnrealReZen / ZenTools | IoStore `.utoc/.ucas` | ○ |
| UAssetGUI / UAssetAPI | Sửa DataTable, StringTable, uasset | ○ |
| UnrealLocres | locres ↔ CSV | ○ |
| Unreal Editor (đúng phiên bản) | Cook font/texture/widget | ○ |

## Âm thanh / video (voice, phụ đề)
| Công cụ | Dùng để | |
|---|---|---|
| vgmstream | Giải mã `.acb/.awb/.hca/.wem/.bank` để nghe/nhận dạng | ○ |
| ffmpeg | Chuyển đổi âm thanh/video | ○ |

## Script mẫu nên có trong mỗi dự án (`_VietHoa/tools/`)
`backup.ps1` · `scan_*.py` · `extract.py` · `make_excel.py` · `export.py` · `mark_skip.py` · `make_worklist.py` · `fill_excel.py` · `kiem_tra_phu.py` · `kiem_tra_tong.py` · `xung_ho.py` · `ten_romaji.py` · `atlas_map.py` · `anh_spec.py` · `anh_viet.py` · `plugin/build.ps1`

Mọi script bulk: dùng `low_priority()` + `WORKERS = min(4, max(1, cpu_count()//3))` ([01](01_QUY_TAC_LAM_VIEC.md)).

Script/plugin của dự án trước (nếu người dùng còn giữ) dùng để tham khảo khi viết lại cho game mới.
Có thêm `sub_voice_scan.py`, `sub_stt.py`, `sub_work.py` (phụ đề voice), `duong_dan.py` (đường dẫn dùng chung). Plugin bản 1.0 đã gỡ debug; bản có phần dò lỗi nằm trong các file backup zip cũ.

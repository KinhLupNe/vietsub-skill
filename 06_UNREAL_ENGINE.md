# 06 — Game Unreal Engine 4 / 5

> ⚠️ **Chưa kiểm chứng trên dự án thật của Kính Lúp.** Đây là kiến thức chung về modding UE. Khi làm game UE đầu tiên: đánh dấu ✅ mục nào đúng, sửa mục sai, thêm kinh nghiệm thật (qua [DE_XUAT_QUY_TAC.md](DE_XUAT_QUY_TAC.md)).

## 1. Nhận diện
| Dấu hiệu | Ý nghĩa |
|---|---|
| `<Game>/Content/Paks/*.pak` | Asset đóng gói |
| Có thêm `*.utoc` + `*.ucas` | **IoStore** (UE4.26+, UE5 mặc định) — mod phải đóng gói theo IoStore |
| `*.sig` cạnh pak | Có thể bật kiểm tra chữ ký (pak lạ bị từ chối) |
| `Binaries/Win64/<Game>-Win64-Shipping.exe` | File thực thi; thuộc tính file cho biết phiên bản UE |
| `Content/Localization/Game/<mã ngôn ngữ>/Game.locres` (trong pak) | Hệ thống dịch chuẩn của UE |

## 2. Công cụ
| Công cụ | Dùng để |
|---|---|
| **FModel** | Duyệt pak/IoStore, xuất asset, xem DataTable/StringTable/locres, xuất texture. Cần **AES key** nếu mã hóa và **mappings `.usmap`** cho UE5 (unversioned properties) |
| **UE4SS** | Mod lúc chạy (Lua/C++), console, **dump `.usmap`**, dump object; hook hàm để bắt chữ/khóa |
| **AES key finder** (AESDumpster…) | Quét file `.exe` tìm AES key của pak |
| **repak** | Giải nén / đóng gói `.pak` (định dạng cũ) |
| **retoc** / ZenTools | Giải nén / đóng gói IoStore (`.utoc/.ucas`) |
| **UAssetGUI / UAssetAPI** | Sửa DataTable, StringTable, chuỗi trong `.uasset` (cần đúng phiên bản UE + mappings) |
| UnrealLocres / LocRes builder | Đọc/ghi `.locres` ↔ CSV |
| Unreal Editor đúng phiên bản | Cook font, texture, widget khi cần thay asset phức tạp |
| REA | Phân tích `.exe` khi bí (tìm hàm giải mã, hàm hiển thị text) |

## 3. Chữ nằm ở đâu
1. **`.locres`** — mọi `FText` có namespace+key (UI widget, DataTable dùng FText, Blueprint dùng NSLOCTEXT/LOCTEXT). Nguồn chính, dễ nhất.
2. **StringTable** (`.uasset`) — bảng chữ do dev tạo.
3. **DataTable** — cột FText (đi qua locres) hoặc **FString** (KHÔNG đi qua locres → phải sửa asset).
4. **Chữ cứng**: FString trong Blueprint/C++, `FText::AsCultureInvariant`, `FText::FromString` → không có key, không dịch qua locres. Cần sửa asset hoặc hook lúc chạy (UE4SS).
5. Dialogue/subtitle asset của game, plugin bên thứ ba (Articy, Yarn…).
6. Texture có chữ, font (UFont/UFontFace).

## 4. Đưa bản dịch vào game
**Cách khuyến nghị: mod pak ưu tiên cao, không sửa pak gốc.**
- Đặt mod trong `Content/Paks/~mods/` (hoặc cạnh pak gốc), tên kết thúc `_P` (ví dụ `zzz_VietHoa_P.pak`) để được nạp sau và đè lên.
- Game IoStore: mod thường cần bộ ba `_P.pak` + `_P.utoc` + `_P.ucas` (đóng gói bằng retoc/UnrealReZen). Kiểm tra trong game.
- Mount point và đường dẫn trong pak phải **giống hệt** đường dẫn asset gốc.
- **Ngôn ngữ**: thường game chỉ nạp các culture có sẵn. Hai hướng:
  - **Đè lên một ngôn ngữ có sẵn** (ví dụ `ja` hoặc `en`) bằng `Game.locres` tiếng Việt — đơn giản, chắc ăn. Hỏi người dùng đè ngôn ngữ nào.
  - Thêm culture `vi` — cần game cho chọn ngôn ngữ theo danh sách động, thường phải sửa config/code. Chỉ làm khi đơn giản.
- Locres: đọc bản `ja` (nguồn), giữ **nguyên namespace + key**, chỉ thay chữ, ghi lại `.locres`. Hash nguồn trong locres có thể phải khớp — giữ nguyên trường hash nguồn.
- Chữ ký `.sig`: nếu game chặn pak lạ, cần bypass bằng mod loader (UE4SS/ sig bypass) — hỏi người dùng trước.

## 5. Font
- UE dùng **Composite Font** (UFont) gồm các UFontFace; chữ thiếu glyph sẽ ra ô vuông hoặc lấy fallback hệ thống.
- Kiểm tra font gốc có đủ dấu tiếng Việt không (xuất `.ufont`/ttf bằng FModel → kiểm tra cmap).
- Thiếu dấu → thay font face trong mod pak (cook bằng Unreal Editor đúng phiên bản), hoặc thêm sub-font range cho Vietnamese.
- Kiểm tra dấu bị cắt trên/dưới do line height.

## 6. Tràn khung trong UMG
- TextBlock có `AutoWrapText`, `Justification`, Size Box, Scale Box. Sửa widget asset (UAssetGUI) hoặc hook lúc chạy bằng UE4SS (đặt font size / bật Scale Box).
- Nguyên tắc chung giữ như [12](12_TRAN_KHUNG.md).

## 7. Log UE
- Log game: `%LOCALAPPDATA%/<Game>/Saved/Logs/<Game>.log` (hoặc `<Game>/Saved/Logs`).
- UE4SS: `UE4SS.log` cạnh `UE4SS.dll`. Bật console UE4SS khi dev, tắt khi release.
- Lệnh console hữu ích (nếu mở được): `culture=vi`, `LOCALIZATION` debug.

## 8. Checklist game UE
- [ ] Phiên bản UE, IoStore hay không, có `.sig` không.
- [ ] AES key (nếu pak mã hóa) — lưu vào `GHI_CHU_DU_AN.md`.
- [ ] `.usmap` (UE5) — dump bằng UE4SS.
- [ ] Liệt kê các culture có sẵn trong `Content/Localization`.
- [ ] Trích locres `ja` → Excel (key | namespace | JP | VI).
- [ ] Tìm FString cứng (DataTable, Blueprint) → Excel riêng.
- [ ] **Test end-to-end**: 10 câu → mod pak → vào game thấy đúng.
- [ ] Font có đủ dấu.

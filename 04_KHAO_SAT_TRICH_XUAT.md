# 04 — Khảo sát và trích xuất MỌI chữ của ngôn ngữ nguồn

> Viết theo game Nhật. Game ngôn ngữ khác: thay regex nhận diện bằng mục 8 của `ngon_ngu/<mã>.md`. Ngôn ngữ dùng chữ Latin (es, en…) không lọc được bằng bảng chữ: trích **theo khóa/bảng ngôn ngữ** của game (I2, locres, CSV ngôn ngữ) rồi đối chiếu độ phủ theo khóa, không theo ký tự.

Mục tiêu: **không sót chữ nào**. Người dùng không có thời gian chơi hết game để tìm chỗ sót, nên trích xuất tĩnh phải bao phủ tối đa, rồi bổ sung bằng bắt chữ lúc chạy.

## 1. Danh sách nơi có thể chứa chữ (kiểm từng mục)

| # | Nguồn | Unity | Unreal |
|---|---|---|---|
| 1 | Kịch bản thoại | TextAsset (txt/csv/json/binary), ScriptableObject, engine VN (Utage, Naninovel, Fungus, ADV riêng) | DataTable, StringTable, Dialogue asset, `.locres` |
| 2 | Bảng dữ liệu (tên đồ, kỹ năng, mô tả) | MonoBehaviour/ScriptableObject, CSV | DataTable `.uasset`, CurveTable |
| 3 | **Chữ gõ thẳng trong UI** | Prefab, **scene/level (`levelN`, `sharedassets`)** — đã từng SÓT 202 chữ ở đây | Widget Blueprint (UMG) — FText có key → nằm trong locres |
| 4 | **Chữ cứng trong code** | Mono: `Assembly-CSharp.dll` (dnSpy/ILSpy). IL2CPP: `global-metadata.dat` (chuỗi literal) | Blueprint bytecode, C++ trong `.exe` (FString/TEXT("…")) |
| 5 | Hệ thống ngôn ngữ của game | I2 Localization (`I2Languages`), Unity Localization (StringTable), LanguagePack riêng | `Content/Localization/Game/<mã>/Game.locres` |
| 6 | Chữ ghép lúc chạy | `{0}月{1}日`, `「X」編集中`, `…の設定` → cần regex | `FText::Format` `{0}` |
| 7 | Tên ngẫu nhiên, biệt danh | Bảng tên trong data | DataTable |
| 8 | Ảnh có chữ | Texture2D, Sprite atlas, logo | Texture2D `.uasset` |
| 9 | Video có chữ / phụ đề cứng | `.mp4/.usm` trong StreamingAssets | `Content/Movies` |
| 10 | Voice không phụ đề | `.acb/.awb`, `.bank`, `.wem` | Wwise/FMOD/SoundWave |
| 11 | DLC / gói mã hóa | Gói số hiệu khác, entropy ~7,8–8 | pak/utoc mã hóa AES |
| 12 | File cấu hình, launcher | `.ini/.json/.xml`, launcher riêng (WinForms/Electron) | `DefaultGame.ini`, launcher |
| 13 | Font map / bảng ký tự | Không dịch, nhưng phải biết để không phá | |

## 2. Quy trình

1. **Quét tổng** toàn bộ gói asset (4 tiến trình, ưu tiên thấp, **xin phép nếu > vài phút**): liệt kê mọi asset chứa ký tự Nhật (`[぀-ヿ一-鿿]`), xuất CSV/TSV/MD.
2. **Xác định định dạng** từng nhóm. Viết bộ đọc **và** bộ ghi. **Kiểm tra đọc→ghi lại khớp 100% byte** trên toàn bộ file (đã làm: 486/486 kịch bản khớp).
3. **Hiểu cấu trúc lệnh** trong kịch bản: lệnh nào là thoại/lựa chọn (dịch), lệnh nào là nhãn, điều kiện, nhảy cảnh (**tuyệt đối không dịch** — dịch vào là hỏng logic game). Ghi bảng lệnh vào báo cáo.
4. **Trích kèm ngữ cảnh**: `ID | Gói | Asset | Đường dẫn trường | Cảnh | Quan hệ | Người nói | Loại | Câu Nhật`. Có ngữ cảnh mới dịch đúng xưng hô.
5. **Gộp câu trùng** trong cùng nhân vật để đỡ dịch lặp, nhưng giữ danh sách vị trí xuất hiện (để tách khi cần dịch khác nhau).
6. **Biến tên trong câu** (`[H名]`, `{0}`, `%s`, `<color>`…): thống kê, đưa vào bảng "tuyệt đối giữ nguyên".
7. **Chữ cứng trong code**: trích, phân loại `co_the_UI` / `debug?`. Nhưng **vẫn dịch hết** trừ khi người dùng nói khác.
8. **Đối chiếu độ phủ** (script kiểu `kiem_tra_phu.py`): mọi chuỗi Nhật đã trích (data + UI + code) so với bảng dịch → in danh sách còn sót. Chạy lại sau mỗi lần cập nhật.
9. **Bắt chữ lúc chạy** để vá phần tĩnh không thấy: plugin ghi mọi chữ Nhật **thực sự hiện trên màn hình** mà chưa dịch (plugin `VietHoa.ChuaDich` — hook setter + quét mọi ô chữ đang hiện mỗi 2 giây, vì có chữ tĩnh trong prefab không bao giờ đi qua setter).

## 3. Ba danh sách phải đưa người dùng xem (thảo luận riêng)

### 3.1 Ảnh có chữ, nút dạng ảnh, logo
- Xuất ảnh gốc ra `texture/goc/`, danh sách `texture/danh_sach_anh.xlsx`: tên ảnh, kích thước, atlas, vị trí trong game (đoán), chữ gốc, có chữ? (người dùng điền), ưu tiên.
- Ghi chú các trường hợp khó: chữ cong/xoay, chữ trong ảnh chụp game cỡ nhỏ, chữ là một phần tranh vẽ.
- **Tên ảnh trùng nhưng kích thước khác** → ghi rõ (đã gặp: hai ảnh cùng tên khác kích thước, plugin thay nhầm).

### 3.2 Gói mã hóa / DLC không đọc được
- Danh sách gói, kích thước, entropy, đoán nội dung.
- Kế hoạch lấy khóa ([07](07_MA_HOA_VA_KHOA.md)). Quyết định làm ngay hay để sau.

### 3.3 Voice không phụ đề
- Danh sách cảnh/nhóm voice không có dòng chữ tương ứng. Hỏi người dùng có muốn phụ đề không ([14](14_PHU_DE_VOICE.md)).

## 4. Đầu ra chuẩn (`extract/`)
| File | Nội dung |
|---|---|
| `scan_*.csv/tsv/md` | Kết quả quét tổng |
| `<nhom>_lines.tsv` | Mọi câu kèm ngữ cảnh |
| `<nhom>_unique.tsv` | Đã gộp trùng — nguồn cho Excel |
| `other_strings.tsv` | Chữ ngoài kịch bản, kèm cờ `ghi_chu_dev?` / `nhan_noi_bo?` |
| `code_strings.tsv` | Chữ trong code |
| `ui_text.tsv` | Chữ gõ thẳng trong prefab/scene |
| `extract_summary.md` | Thống kê dòng/ký tự theo nhóm |

## 5. Đừng
- Đừng tự đánh dấu "không hiển thị" rồi bỏ qua. Đã từng phải dịch lại ~3.000 chuỗi đã bị gắn "Bỏ qua?" sai (menu hành động, mức quan hệ, tên nhóm, địa điểm nằm trong nhóm tưởng là nội bộ).
- Đừng chỉ dựa vào dump lúc chạy (chưa chơi hết thì dump thiếu). Tĩnh trước, động sau.
- Đừng quét thư mục animation/voice vài GB chỉ để tìm chữ, trừ khi có lý do.

# 14 — Phụ đề cho voice không có chữ

Đôi khi game có voice mà **không có phụ đề** (câu hô khi chiến đấu, câu chào, phản ứng khi tương tác, câu nói vu vơ trên bản đồ…). Có thể tạo phụ đề tiếng Việt **không có hộp nền** (chữ màu, viền tương phản, như phụ đề phim).

✅ Đã làm thật (2026-11-28): 5.463 clip → STT → dịch → 4.381 câu phụ đề trong game, người dùng giữ lại. (Một lần trước đó người dùng từng bỏ tính năng này → vẫn **cho xem số lượng câu + ví dụ, chốt nhóm nào làm** trước khi đầu tư.)

## 1. Khảo sát
1. Liệt kê voice: định dạng (Unity AudioClip, CRI `.acb/.awb`, FMOD `.bank`, Wwise `.bnk/.wem`, UE SoundWave), số clip, nhóm (theo nhân vật/cảnh).
2. **Loại clip đã có khung chữ**: trong kịch bản, lệnh phát voice mà **ngay sau nó** (trước nhãn/nhảy/voice khác) có lệnh hiện thoại → đã có chữ, bỏ. Clip không kịch bản nào gọi → không bao giờ phát, bỏ. (đã làm: 10.691 clip có khung, 477 không được gọi.)
3. Lọc phần người dùng quyết không dịch ([09](09_QUY_TAC_DICH_TONG_QUAT.md) mục 8) **theo cảnh**, không chỉ theo từ khóa (mục 4).

## 2. Nhận dạng giọng nói (STT) — ✅ đã kiểm chứng
- `faster-whisper` + model tiếng Nhật **`kotoba-tech/kotoba-whisper-v2.0-faster`**, GPU `int8_float16` (GTX 1650 4 GB: ~2 giây/clip, 5.463 clip ≈ 3 giờ). Cài trong **env conda riêng** (Python 3.11 + `nvidia-cublas-cu12`, `nvidia-cudnn-cu12`), không đụng env khác.
- Giải mã audio **trong bộ nhớ** (UnityPy: `AudioClip.samples` → WAV bytes → `io.BytesIO`), không ghi file .wav ra ổ.
- **Chạy tiếp được** (bỏ clip đã có trong file kết quả), ưu tiên tiến trình thấp, 1 tiến trình GPU, chạy nền. Báo trước thời gian ước tính.
- `language="ja"`, `beam_size=5`, `condition_on_previous_text=False`.
- **Dịch song song với STT**: nhóm nào nghe xong thì giao dịch ngay, không chờ nghe hết.
- **Không chạy model STT thứ hai để "nghe lại"** — Kính Lúp gạt bỏ; sửa bằng ngữ cảnh (mục 3).

## 3. Dịch từ kết quả STT
- Câu STT **không có dấu câu** và hay **nghe nhầm đồng âm / giọng địa phương** (Kansai nhầm nhiều nhất). Người dịch (agent):
  - câu có lời nhưng nghe nhầm → **sửa luôn cột tiếng Nhật** cho đúng, ghi chú `STT gốc: <câu máy nghe>` (+ `| chưa chắc` nếu chưa chắc);
  - câu **không nghe ra lời** (rác, thở, hắt hơi) → **không đoán, không dịch**, để "Không lời", ghi chú trống;
  - clip **cùng số** ở các nhân vật khác thường là **cùng tình huống** → dùng để đoán ngữ cảnh và giữ thống nhất.
- Đã làm: 264 câu được sửa tiếng Nhật, 47 câu "chưa chắc", 351 "Không lời".

## 4. Lọc phần không dịch
- Bộ lọc **từ khóa** sót câu có **hàm ý** (câu nghe vô hại nhưng phát đúng lúc cảnh người dùng đã quyết không dịch). → Xác định **mã cảnh** đó (thường cùng mã ở mọi nhân vật) và bỏ qua **cả cảnh**.
- Viết quy tắc này **thành code** (danh sách cảnh trong script), chạy lại sau khi agent dịch xong — các agent tự diễn giải sẽ lệch nhau ([18](18_BAI_HOC_XUONG_MAU.md) mục 30).

## 5. Hiển thị (plugin)
- Hook hàm phát voice của game (Harmony postfix) để biết clip nào đang phát — chính xác, gần như không tốn. Quét mọi `AudioSource` chỉ làm **lưới an toàn, thưa** (≤ 2 lần/giây); bản đầu quét ~15 lần/giây là phí.
- Canvas overlay riêng, **không hộp nền**: chữ màu + viền SDF + bóng nhẹ, giữa dưới màn hình, không đè khung thoại gốc. Màu/cỡ/viền để trong file cấu hình — người dùng sẽ đổi nhiều lần.
- TMP: **bật object trước rồi mới đo** `GetPreferredValues` (đo khi đang ẩn trả về ~0 → khung hẹp, mỗi dòng 2–3 chữ).
- Plugin khác quét/chỉnh **mọi** TMP (chống tràn khung…) phải **bỏ qua overlay của mod** (theo tên root), nếu không nó ép ô phụ đề về kích thước cũ ([18](18_BAI_HOC_XUONG_MAU.md) mục 35).
- Lúc dev: tự nạp lại file cấu hình khi lưu (đổi màu không cần mở lại game). Bản phát hành: gỡ.

## 6. Dữ liệu
- Excel riêng: Mã clip | Nhân vật | Nhóm | Quan hệ | Ngữ cảnh | Tiếng Nhật (nghe) | Tiếng Việt | Trạng thái | Ghi chú.
- Xuất TSV `clip<TAB>câu Việt`; nối vào `.bat` cập nhật game chung.

## 7. Kiểm tra
- [ ] Phụ đề hiện đúng lúc, đúng câu, đủ lâu để đọc; bề rộng khung đúng (không bị ép hẹp).
- [ ] Không đè UI gốc, đọc được trên nền sáng và tối.
- [ ] Clip "Bỏ qua"/"Không lời" không hiện gì (tắt hiện mã clip chưa dịch).

# 21 — Làm skill này tốt lên qua từng dự án

Bộ skill này **chưa xong và không bao giờ xong**. Mỗi game mới sẽ dạy thêm điều gì đó. Khi đọc skill ở một dự án mới, phải **linh hoạt**:
- áp dụng cái đúng;
- **nói ra** cái không hợp;
- **bổ sung** cái thật sự hữu ích cho nhiều game.

Nhưng phải giữ skill **gọn**. Skill phình ra bởi những chi tiết chỉ đúng với một game thì sẽ khó đọc và dễ dẫn sai.

## 1. Linh hoạt khi áp dụng
- Skill là **mặc định**, không phải luật cứng. Game mới khác thì làm theo game. Ghi ngoại lệ vào `GHI_CHU_DU_AN.md` của game đó, kèm lý do.
- Quy tắc trong skill không hợp với game đang làm → báo người dùng ngay. Nói rõ quy tắc nào (file + mục), vì sao không hợp, đề xuất làm thế nào.
- Phần ghi "○ chưa kiểm chứng" (ví dụ Unreal Engine) phải **thử trước khi tin**. Đúng thì đánh dấu ✅; sai thì sửa.

## 2. Thế nào là "thật sự hữu ích và tổng quát"
Một điều chỉ được đưa vào skill khi qua **đủ 4 câu hỏi**:

| # | Câu hỏi | Nếu "không" |
|---|---|---|
| 1 | **Áp dụng cho nhiều game?** Ít nhất cho mọi game cùng engine, cùng engine VN, hoặc cùng loại dữ liệu (không chỉ một game) | Ghi vào `GHI_CHU_DU_AN.md` của game đó, không đưa vào skill |
| 2 | **Đã xảy ra thật / đã kiểm chứng?** Có lỗi thật, có số liệu, có kết quả trong game | Chưa thử thì chỉ ghi kèm dấu ○ "chưa kiểm chứng" |
| 3 | **Bỏ qua thì tốn kém?** Mất nhiều giờ làm lại, hỏng game, dịch sai hàng loạt, máy lag, người dùng phải chơi lại để tìm lỗi | Chuyện nhỏ, ai cũng tự biết → không cần ghi |
| 4 | **Viết thành hành động được?** Đọc xong biết phải làm gì, kiểm tra gì | Viết lại cho cụ thể, hoặc bỏ |

**Thứ tự ưu tiên khi bổ sung: chất lượng > ít can thiệp > ít bước.** Điều giúp **nâng chất lượng** luôn được ưu tiên nhất, kể cả khi nó thêm bước. Kế đến là điều giúp **giảm số lần người dùng phải can thiệp** mà vẫn giữ chất lượng. Đề xuất bỏ hoặc gộp bước chỉ được chấp nhận khi có bằng chứng chất lượng không đổi ([22](22_TU_DONG_HOA.md)), ví dụ: một kiểm tra tự động mới, một bước tự kiểm trong game, một đáp án mặc định tốt cho câu hỏi hay gặp.

**Ví dụ NÊN đưa vào:**
- "Test 10 câu trong game trước khi dịch hàng loạt": mọi game; đã mất 51.257 câu; tốn kém cực lớn.
- "Khớp ảnh thay thế theo cả tên và kích thước": mọi game thay texture lúc chạy.
- "Hàm giải mã có thể chỉ chạy khi vào đúng chế độ chơi": mọi game có dữ liệu mã hóa theo chế độ.
- Công cụ, mẹo xử lý một định dạng phổ biến (engine VN Utage/Naninovel, I2 Localization, locres, CRI audio…).

**Ví dụ KHÔNG đưa vào:**
- **Tên game**, tên nhân vật, mã cảnh, đường dẫn, số dòng của một game cụ thể. Skill là tổng quát: dẫn chứng chỉ ghi loại game/engine + số liệu.
- Cấu trúc lệnh kịch bản riêng của một game (chỉ ghi **cách** tìm ra cấu trúc).
- Sở thích văn phong riêng của một game (ghi vào `QUY_TAC_DICH.md` của game đó).
- Điều đã có sẵn trong skill, chỉ khác câu chữ.

## 3. Loại bổ sung và nơi đặt
| Loại | Đặt vào |
|---|---|
| Lỗi đã mắc → hậu quả → quy tắc | [18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md) |
| Kỹ thuật engine (định dạng, hook, mod loader) | [05](05_UNITY.md) / [06](06_UNREAL_ENGINE.md), hoặc file mới cho engine mới (`22_<ENGINE>.md`: RPG Maker, Ren'Py, Godot, KiriKiri…) |
| Nơi chứa chữ mới, cách trích xuất | [04](04_KHAO_SAT_TRICH_XUAT.md) |
| Cách giải mã, cách tìm khóa | [07](07_MA_HOA_VA_KHOA.md) |
| Quy tắc dịch dùng được cho mọi ngôn ngữ | [09](09_QUY_TAC_DICH_TONG_QUAT.md), [10](10_HO_SO_NHAN_VAT.md) |
| Quy tắc riêng một ngôn ngữ nguồn (tên, dấu câu, xưng hô, cảm thán, thuật ngữ, regex kiểm) | `ngon_ngu/<mã>.md`; ngôn ngữ mới → tạo theo khung ở [ngon_ngu/README.md](ngon_ngu/README.md) |
| Câu hỏi đầu dự án mà lần này quên hỏi, sau phải sửa | [00](00_PROMPT_KHOI_DONG.md) |
| Bước thiếu trong kế hoạch | [02](02_KE_HOACH_MAU.md) |
| Công cụ mới đã dùng thật | [20](20_CONG_CU.md), đánh dấu ✅ |
| Script/plugin dùng lại được cho nhiều game | Thư mục `mau/` trong skill. Mã nguồn đã bỏ hết phần riêng của game, kèm README ngắn |

## 4. Quy trình
1. **Trong lúc làm**: gặp điều đáng ghi thì ghi nháp ngay vào [DE_XUAT_QUY_TAC.md](DE_XUAT_QUY_TAC.md) (kèm dẫn chứng), đừng đợi nhớ lại.
2. **Cuối mỗi giai đoạn**: rà nháp theo 4 câu hỏi ở mục 2. Loại bỏ cái không qua. Gộp các điều trùng nhau.
3. **Báo người dùng** trong báo cáo giai đoạn, mục "Đề xuất cho Vietsub skill". Liệt kê ngắn gọn từng điều: nội dung, file đích, lý do.
4. **Người dùng duyệt** ✅ thì mới sửa skill. Các sửa nhỏ không đổi ý nghĩa (lỗi chính tả, link gãy, cập nhật phiên bản công cụ) được làm luôn, nhưng vẫn phải báo.
5. Ghi vào **Nhật ký thay đổi** ở cuối file này.
6. **Cuối dự án**: rà lại toàn bộ skill một lượt:
   - điều nào đã lỗi thời;
   - điều nào dự án này chứng minh là sai;
   - phần ○ nào đã kiểm chứng được.

## 5. Sửa và xóa, không chỉ thêm
- Quy tắc cũ bị dự án mới chứng minh là sai hoặc thừa → đề xuất **sửa hoặc xóa**, đừng để hai quy tắc mâu thuẫn cùng tồn tại.
- Hai mục nói cùng một ý → gộp lại.
- File quá dài (trên khoảng 150 dòng) → tách, hoặc rút phần chi tiết sang phụ lục.
- Mỗi lần thêm một mục, tự hỏi có mục nào đã cũ, có thể bỏ được không.

## 6. Cách viết
- Tiếng Việt, ngắn, dạng gạch đầu dòng hoặc bảng. Mỗi mục một ý.
- Có **dẫn chứng** ngắn, **không ghi tên game**: loại game/engine, chuyện gì, số liệu. Ví dụ: "(đã gặp, Unity IL2CPP: 3.000 dòng phải dịch lại)".
- Ghi rõ độ tin cậy: ✅ đã kiểm chứng · ○ kiến thức chung, chưa thử.
- Không ghi thông tin cá nhân, khóa bản quyền hay đường dẫn riêng của máy, trừ khi thật sự cần cho dự án.

## 7. Nhật ký thay đổi skill
| Ngày | Dự án | Thay đổi | File |
|---|---|---|---|
| 2026-11-28 | — | Tạo bộ skill từ kinh nghiệm của Kính Lúp + báo cáo dự án đầu tiên | Toàn bộ |
| 2026-12-17 | Unity Mono, game TBN | **Tách quy tắc dịch theo ngôn ngữ nguồn** (người dùng yêu cầu): 09 chỉ giữ phần chung; thêm `ngon_ngu/` (README + khung 9 mục, `ja.md` chuyển từ 09 cũ, `en.md` khung ○, `es.md` + thuật ngữ Công giáo ○ do agent nghiên cứu); quy trình dịch qua bản trung gian; câu hỏi đầu dự án về ngôn ngữ nguồn; 09 thêm: chọn hệ từ vựng theo bối cảnh, thơ giữ số dòng, placeholder sau mạo từ có giống, số kiểu Việt, Title Case | 09, ngon_ngu/, SKILL, 00, 04, 08, 10, 21, 22 |
| 2026-11-28 | — | Chỉnh sửa nội dung nhiều file | SKILL, 00, 08, 09, 10, 13, 14, 18 |
| 2026-11-28 | — | Thêm quy trình tự cập nhật skill | 21, SKILL, 02, 03, DE_XUAT |
| 2026-11-28 | — | Thêm mục tiêu tối thượng: tự động hóa tối đa, ít can thiệp, chất lượng vẫn đúng ý người dùng | 22, SKILL, 00, 01, 02, 03, 17 |
| 2026-11-28 | — | Chốt thứ tự ưu tiên: chất lượng > ít can thiệp > ít bước | SKILL, 22, 21, 00 |
| 2026-11-28 | — | Duyệt 3 đề xuất đầu: thu nhỏ chữ mặc định, test end-to-end chặn cứng, UE chưa kiểm chứng | 12, 02, DE_XUAT |
| 2026-11-28 | — | Phụ đề voice làm thật (STT kotoba-whisper, sửa câu nghe nhầm, lọc theo cảnh, hiển thị); sửa ghi chép sai "người dùng bỏ phụ đề" | 14, 18, 20 |
| 2026-12-01 | — | 09 mục 8 đổi thành "Phần không dịch"; bỏ mọi tên game cụ thể, dẫn chứng chỉ ghi loại game/engine + số liệu (21 mục 2, 6) | Toàn bộ |
| 2026-12-01 | — | Đáp án đề xuất đầu dự án phải theo mặc định skill (ghi "Mặc định" cho hậu tố, tràn khung, bộ cài); luôn làm bộ cài + gỡ cài; `PHAN_KHONG_DICH.md` + `.bat` nhập cả dòng `Bỏ qua` người dùng tự dịch | 00, 08, 16, 21 |
| 2026-12-01 | Unity Mono VN 18+ | Kho công cụ dùng chung `D:\Viethoa\CongCu\` + `DANH_SACH.md`: lấy từ kho trước, tải mới thì cất vào kho (người dùng yêu cầu) | 20 |
| 2026-12-01 | — | Bảng chọn model + mức effort cho agent dịch (○ chưa kiểm chứng; có bước thử 50 câu `medium`/`high` đầu giai đoạn dịch) | 08 |
| 2026-12-01 | Unity Mono VN 18+ | File tiến độ cho người dùng `TIEN_DO.md` tự sinh (tổng, theo nhân vật, ngoài kịch bản, giai đoạn) sau mỗi lần nạp/xuất; tiêu đề giai đoạn trong plan gắn ✅/⏳/⏭️ (người dùng yêu cầu) | 03, 08, 02, mau/ |
| 2026-12-02 | Unity Mono VN 18+ | **Chuẩn credit mới: ảnh banner** `mau/credit/credit_kinhlup.png` (Kính Lúp gửi) thay khung chữ tự vẽ; hover: viền sáng + icon nhân vật nảy to, lắc; nhấn mở Facebook; mẫu `CreditKhung.cs` viết lại ✅ | 02, SKILL, 00, mau/credit/ |
| 2026-12-01 | Unity Mono VN 18+ | **GĐ14 Hiệu chỉnh** (người dùng chơi, chụp ảnh gửi, Claude sửa theo quy trình 17 §6); bài học 45 (đè chữ: soát cả nhóm nhãn cùng màn), 46 (tên kênh lệch giữa các file, chơi chữ ngô nghê) | 02, 17, 18 |
| 2026-12-01 | Unity Mono VN 18+ | Bài học 44 + 13 §3 (ảnh thay mất khi scene nạp lại → quét lại khi đổi cảnh, kiểm `isReadable`); 17 §2b bắt buộc vòng "về tiêu đề" khi tự kiểm | 13, 17, 18 |
| 2026-12-01 | Unity Mono VN 18+ | Bài học 43 (thay bảng chữ lúc game đọc file, không postfix hàm nạp có dựng dữ liệu) | 18 |
| 2026-12-01 | Unity Mono VN 18+ | Bài học 42 (ngoặc đóng bị bỏ trong ô dịch → kiểm cân ngoặc cả dòng); 08 §3 kiểm cân ngoặc + đổi dấu câu giao diện lúc xuất; mẫu `mau/kiem_quy_tac.py` | 18, 08, mau/ |
| 2026-12-01 | Unity Mono VN 18+ | **Chuẩn credit**: khung chữ to 2 dòng "Việt hóa bởi Kính Lúp · bản X.Y" / "Có nhu cầu Việt hóa cá nhân, liên hệ" + icon Facebook, trỏ chuột sáng lên, nhấn mở Facebook (người dùng yêu cầu); mẫu `mau/credit/CreditKhung.cs` | 02, 00, mau/ |
| 2026-12-01 | Unity Mono VN 18+ | Tour tự động trong game (17 §2b); bài học 38–41 (chữ ghép trật tự Nhật, dòng không chữ Nhật toàn khổ, chuỗi nội bộ bị dịch, AI khác làm song song); mẫu Inno Setup `.iss` gọi bộ cài (16, mau/bo_cai); Inno Setup trong 20 | 16, 17, 18, 20, mau/ |
| 2026-12-01 | Unity Mono VN 18+ | Phần không dịch: mọi nơi (Excel, ghi chú dự án, hồ sơ, thuật ngữ, báo cáo, comment code, brief agent, tin nhắn) chỉ ghi "Không dịch" + vị trí, không lý do/mô tả nội dung (người dùng yêu cầu) | 08, 09, 23 |
| 2026-12-01 | Unity Mono VN 18+ | **Bộ cài + gỡ cài dựng ngay GĐ1**, mọi thay đổi vào game qua bộ cài, tool chỉ ghi vào gói `build/goi/`, kiểm gỡ sạch theo `goc_manifest` ở mỗi mốc; GĐ13 chỉ còn đóng gói release (người dùng yêu cầu); mẫu `mau/bo_cai/` ✅ | 16, 02, SKILL, 18, 08, 22, 00, 01, mau/ |
| 2026-11-28 | — | Bản phát hành: gỡ debug, tối ưu quét định kỳ, tắt log, dọn thư mục game; dự án đặt ngoài game + `game_path.txt`; ghi chú "Bỏ qua" chỉ "Không dịch"; bài học 29–36 | 01, 02, 08, 15, 16, 18 |

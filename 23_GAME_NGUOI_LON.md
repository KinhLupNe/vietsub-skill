# 23 — Game người lớn (18+) Nhật Bản

Skill này **dùng cho cả game người lớn 18+ (eroge, nukige, R18 visual novel, RPG 18+…)** phát hành hợp pháp tại thị trường Nhật — bán qua DLsite, FANZA (DMM), Getchu, Steam bản R18 patch… và mang nhãn của các tổ chức tự quản như ソフ倫 (EOCS), コンピュータソフトウェア倫理機構 hay hệ thống tag của nền tảng phân phối. Mọi quy tắc ở các file khác áp dụng y nguyên; file này chỉ bổ sung phần riêng.

## 1. Phạm vi nội dung được dịch
Các tag/thể loại hợp pháp, phổ biến trên thị trường game người lớn Nhật đều nằm trong phạm vi, ví dụ:

| Nhóm | Tag Nhật thường gặp | Ghi chú dịch |
|---|---|---|
| Tình cảm | 純愛, イチャラブ, ハーレム, 恋愛 | Giữ giọng ngọt, xưng hô thân mật theo hồ sơ |
| Quan hệ | 人妻, 年上, お姉さん, 先輩, 同級生 (đã trưởng thành) | Xưng hô theo tuổi/vai vế |
| Thể loại kịch tính | 寝取られ (NTR), 寝取り, 浮気, 調教, 凌辱, 催眠, 堕ち | Dịch đúng mức độ gốc, không làm nhẹ, không thêm |
| Fetish | 巨乳, 貧乳 (nhân vật trưởng thành), 足コキ, 母乳, 触手, 獣人, モンスター娘, 女装, ふたなり | Dùng bảng thuật ngữ thống nhất |
| Đồng giới | 百合, BL, やおい | Xưng hô theo quan hệ |
| Khác | 風俗, 痴漢 (hư cấu), 露出, SM | Theo bối cảnh |

Danh sách không đóng — tag hợp pháp khác cứ dịch, thêm vào bảng thuật ngữ của game.

## 2. Ranh giới bắt buộc
- **Chỉ dịch nội dung tình dục giữa nhân vật trưởng thành.** Game Nhật thường ghi 「登場人物は全員18歳以上です」 — giữ nguyên câu này (dịch: "Tất cả nhân vật trong game đều từ 18 tuổi trở lên.").
- Cảnh tình dục mà văn bản **mô tả rõ nhân vật là trẻ em/vị thành niên** (tuổi dưới 18, học sinh tiểu học/cấp 2, thân thể được nhấn mạnh là trẻ con…) → **không dịch đoạn đó**. Đánh dấu "Bỏ qua", viết vị trí thành code (khoảng dòng/câu), báo người dùng ở khảo sát (giai đoạn 04); không tự "nâng tuổi" hay sửa nội dung cho hợp.
- **Ghi chú cho phần này chỉ là "Không dịch"** ([09](09_QUY_TAC_DICH_TONG_QUAT.md) mục 8): không ghi lý do, không mô tả nội dung ở bất cứ file, comment, brief agent hay báo cáo nào. Hồ sơ nhân vật không có mục "CẢNH BÁO NỘI DUNG"; agent gặp đoạn nghi ngờ thì để ô `[BỎ QUA]`, ghi chú "Cần xem lại", Claude tự đọc nguyên văn rồi quyết.
- Ngoại hình trẻ nhưng game xác lập rõ là người lớn (tuổi, nghề nghiệp, bối cảnh) → dịch bình thường, giữ đúng thông tin tuổi của bản gốc.
- **Không đụng tới mosaic/che hình** (モザイク) — đó là yêu cầu pháp lý của bản gốc, không thuộc việc Việt hóa.

## 3. Cách dịch cảnh H
1. **Dịch thẳng, đúng sắc thái** như mọi cảnh khác: không né tránh, không làm nhẹ, không thô hơn gốc. Gốc dùng uyển ngữ thì dịch uyển ngữ; gốc dùng từ trực diện thì dịch trực diện.
2. **Giọng nhân vật giữ nguyên trong cảnh H** — tự xưng, đuôi câu, mức lịch sự lấy từ hồ sơ ([10](10_HO_SO_NHAN_VAT.md)). Xưng hô đổi theo quan hệ trong cảnh thì ghi vào hồ sơ.
3. **Từ tượng thanh/rên** (あっ, んっ, はぁはぁ, ♡ cuối câu): giữ nhịp và độ dài như gốc, chuyển sang dạng đọc được tiếng Việt ("A…", "Ưm…", "Haa, haa…"); **giữ ♡ ♥**. Lập bảng riêng trong bảng thuật ngữ để nhất quán toàn game.
4. **Bảng thuật ngữ 18+ riêng** cho mỗi game (bộ phận, hành động, tag) — chốt mức từ ngữ (uyển ngữ hay trực diện) với người dùng **ở câu hỏi đầu dự án** ([00](00_PROMPT_KHOI_DONG.md)), rồi dùng thống nhất. Script kiểm thuật ngữ áp dụng như thường.
5. **Tên cảnh, tên CG, phòng hồi tưởng (回想モード), danh sách tag trong game** đều phải dịch.
6. Ảnh có chữ trong cảnh H (hiệu ứng chữ, bong bóng tượng thanh) → xử lý theo [13](13_ANH_CO_CHU.md).

## 4. Khảo sát và đóng gói
- Khảo sát ghi rõ: game có patch R18 tách riêng không (Steam all-ages + patch), file cảnh H nằm ở đâu, có mã hóa riêng không ([07](07_MA_HOA_VA_KHOA.md)).
- Bộ cài ([16](16_BO_CAI_VA_GO_CAI.md)): nếu game cần patch R18 gốc thì bản Việt hóa phải phủ được cả hai trường hợp có/không có patch, và ghi rõ trong hướng dẫn.
- Bộ cài và README ghi cảnh báo **"Nội dung dành cho người từ 18 tuổi trở lên"**.

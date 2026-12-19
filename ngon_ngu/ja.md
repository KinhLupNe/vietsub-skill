# Tiếng Nhật → Việt (ja)

Phần riêng tiếng Nhật, tách từ 09 cũ (2026-12-17). Phần chung xem [09](../09_QUY_TAC_DICH_TONG_QUAT.md). Độ tin cậy: ✅ đã dùng ở các dự án Unity IL2CPP / Unity Mono VN 18+.

## 1. Đặc điểm ngôn ngữ ảnh hưởng tới dịch ✅
- **Mặc định dịch thẳng từ tiếng Nhật**, không qua bản Anh, không dùng bản dịch cũ của người khác (trừ khi người dùng cho phép).
- Chủ ngữ hay bị lược: dựa vào cột Người nói, Câu trước/sau, hồ sơ nhân vật để xác định ai nói với ai.
- Tự xưng (俺, 僕, 私, あたし, わし…) và đuôi câu (〜だぜ, 〜ですわ, 〜のじゃ) là dấu hiệu tính cách: ghi vào hồ sơ nhân vật ([10](../10_HO_SO_NHAN_VAT.md) mục 3 có bảng "Kiểu nhân vật Nhật → hướng tiếng Việt").
- Chuỗi 1 chữ Hán (金, 平, 大) có thể trùng nghĩa: Thứ Sáu / họ "Kim"… → dịch theo khóa ngữ cảnh hoặc để nguyên có chủ ý, ghi lý do ([18](../18_BAI_HOC_XUONG_MAU.md) mục 22).
- Chữ ghép lúc chạy theo trật tự Nhật (`{0}の設定`, `{tháng}月{ngày}日`, số + đơn vị) → regex hoặc sửa trong plugin, kiểm trong game ([18](../18_BAI_HOC_XUONG_MAU.md) mục 18, 38).

## 2. Tên và đặc trưng Nhật (mặc định, hỏi lại mỗi game) ✅
- Tên người: **romaji, họ trước, không dấu trường âm** (Yamada Taro, Ryugu, koi). Áp dụng cả tên hiển thị trên UI, khung tên, tên chèn vào thoại.
- Tên ngoại viết katakana → chính tả gốc (ジョン → John).
- **Giữ hậu tố** khi gốc có: -san, -chan, -kun, senpai, sensei. Hậu tố gắn danh từ chung (店長くん) → "Cửa-hàng-trưởng-kun".
- Biệt danh: phiên âm (たっくん → Takkun). Thống nhất một cách viết, kiểm tra với các câu đã có.
- Từ văn hóa (yukata, onsen, dagashi…): giữ hoặc dịch theo bảng thuật ngữ.
- Font: font Nhật hay có sẵn dấu tiếng Việt ([11](../11_FONT.md)).

## 3. Dấu câu ✅
| Gốc | Dịch |
|---|---|
| 「」 trong thoại | Giữ nguyên, **đúng số lượng** như gốc |
| （） độc thoại/suy nghĩ | Giữ nguyên |
| 『』 giữa câu | "…" (ngoặc kép) |
| 『』 bao trọn câu (thư, lời nhắn) | Giữ nguyên |
| …… / … | Giữ như gốc. **Không dùng "..."** (trừ khi gốc là ...) |
| 、 。 ！ ？ ！？ | , . ! ? !? |
| ～ / ー kéo dài | ~ hoặc kéo chữ ("nhaa") |
| Dấu cách, chữ số, chữ Latin toàn khổ | Dạng thường |
| ♪ ♥ ♡ ★ | Giữ nguyên |
| 「X」 trong **giao diện** | "X" |
| （） trong giao diện | ( ) |
| Dấu nối trong giao diện | " – " (gạch dài, cách hai bên) |
| Nút lựa chọn | Gốc không có ngoặc thì dịch cũng không |

**Chốt bảng dấu câu TRƯỚC khi dịch hàng loạt**: đã từng phải sửa hàng loạt sau (459 dấu nối, 16 『』, 13 "...").

## 4. Xưng hô ✅
Gợi ý mặc định theo mức quan hệ (hồ sơ nhân vật ghi đè):

| Mức | Gợi ý |
|---|---|
| Người quen | lịch sự: tôi/mình – cậu/bạn |
| Bạn | tớ – cậu |
| Bạn thân | tớ – cậu, gọi tên/biệt danh |
| Người yêu | em – anh |

- Câu không rõ mức: có dấu hiệu là người yêu (恋人/付き合う) → mức người yêu; không có → mức bạn, hoặc **bỏ đại từ**.
- Đã gặp: một nhân vật dịch あんた lúc "cậu" lúc "ông" → phải sửa 13 dòng. Dùng `xung_ho.py` kiểm.

## 5. Từ cảm thán (gợi ý, hồ sơ nhân vật có thể ghi đè) ✅
| Gốc | Dịch |
|---|---|
| あっ | A… |
| えっ | Ơ / Hả? |
| うん / ううん | Ừ / Không |
| ふふ / うふふ / えへへ | Hì hì (nhân vật đặc biệt: Fufu) |
| はぁ | Haa… |
| ふぅ | Phù… |
| ひゃっ | Úi! |
| もう！ | Thật là! |
| あら | Ơ kìa / Ồ |
| オホン | E hèm |
| ドキドキ / ニコニコ | thình thịch / tủm tỉm |

## 6. Văn phong ✅
- Trò chơi chữ dài (nối chữ しりとり…) có thể **viết lại** thành trò tiếng Việt.
- Nút lựa chọn là lệnh hành động (気持ちに応える) → mô tả hành động: "Đáp lại tình cảm".
- Game 18+: xem [23](../23_GAME_NGUOI_LON.md).

## 7. Dịch qua bản trung gian
Mặc định không dùng. Người dùng cho phép tham khảo bản Anh thì làm theo [README](README.md) mục "Dịch qua bản trung gian": bản Nhật là gốc.

## 8. Kiểm tra tự động ✅
- Nhận diện chữ Nhật (trích xuất, độ phủ, chữ sót trên màn hình): `[぀-ヿ一-鿿]`.
- Dấu câu Nhật/toàn khổ còn sót trong bản dịch: `[、。！？：　０-９Ａ-Ｚａ-ｚ]`.
- Ngoặc 「」『』 cân như gốc, tính trên cả dòng đã ghép ([18](../18_BAI_HOC_XUONG_MAU.md) mục 42).
- Chữ ō/ū (dấu trường âm) trong tên: cảnh báo.
- Tên file/asset có chữ Nhật (`se_`, `bgm_`, `.png`) → `Bỏ qua?` từ lúc trích xuất ([18](../18_BAI_HOC_XUONG_MAU.md) mục 40).

## 9. Nguồn
Kinh nghiệm dự án thật của Kính Lúp (xem [18](../18_BAI_HOC_XUONG_MAU.md)).

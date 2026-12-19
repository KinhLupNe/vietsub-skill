# Quy tắc dịch theo ngôn ngữ nguồn

[09_QUY_TAC_DICH_TONG_QUAT.md](../09_QUY_TAC_DICH_TONG_QUAT.md) giữ phần **chung cho mọi ngôn ngữ**. Thư mục này chứa phần **riêng của từng ngôn ngữ nguồn** (đặc điểm tiếng, tên riêng, dấu câu, xưng hô, cảm thán, kiểm tra tự động).

Đầu dự án: xác định ngôn ngữ nguồn (khảo sát + câu hỏi A/B ở [00](../00_PROMPT_KHOI_DONG.md)), đọc 09 rồi đọc file ngôn ngữ tương ứng. `QUY_TAC_DICH.md` của game kế thừa cả hai.

| Mã | File | Trạng thái |
|---|---|---|
| ja | [ja.md](ja.md) — Nhật → Việt | ✅ đã dùng ở nhiều dự án |
| es | [es.md](es.md) — Tây Ban Nha → Việt, kèm [es_thuat_ngu_cong_giao.md](es_thuat_ngu_cong_giao.md) | ○ nghiên cứu, chưa dùng ở dự án thật |
| en | [en.md](en.md) — Anh → Việt, và dùng tiếng Anh làm bản trung gian | ○ khung ban đầu |

## Quy ước chung trong skill
- Ở các file khác của skill, "**câu Nhật / chữ Nhật / tiếng Nhật**" nghĩa là **câu/chữ/tiếng của ngôn ngữ nguồn**. Với game không phải tiếng Nhật, thay bằng ngôn ngữ nguồn và lấy regex nhận diện ở mục 8 của file ngôn ngữ.
- Cột Excel "Tiếng Nhật" đổi thành tên ngôn ngữ nguồn ("Tiếng Anh", "Tiếng TBN"…). Có bản đối chiếu thì thêm cột ngay sau, ví dụ "Đối chiếu (ES)".

## Dịch qua bản trung gian
Áp dụng khi dịch từ một bản không phải ngôn ngữ gốc của game (ví dụ dịch từ bản Anh của game Tây Ban Nha):
- Ghi rõ trong `GHI_CHU_DU_AN.md`: bản **nguồn dịch** (bản agent đọc để dịch) và bản **gốc** (bản để đối chiếu).
- Mỗi dòng Excel có cả hai bản. Agent đọc cả hai. Hai bản lệch nghĩa thì **theo bản gốc**, trừ khi bản gốc rõ ràng sai (lỗi gõ), rồi ghi vào cột Ghi chú.
- Chi tiết theo cặp ngôn ngữ nằm ở file của ngôn ngữ gốc (ví dụ es.md mục 7).

## Khung bắt buộc của một file ngôn ngữ
Thêm ngôn ngữ mới: chép khung này, điền đủ 9 mục, ghi độ tin cậy ✅/○ từng mục, thêm dòng vào bảng trên, ghi nhật ký ở [21](../21_CAP_NHAT_SKILL.md).

1. **Đặc điểm ngôn ngữ ảnh hưởng tới dịch** (chủ ngữ ẩn, giống, kính ngữ, văn cổ, phương ngữ, từ dễ nhầm)
2. **Tên và tên riêng** (giữ / phiên âm / dịch; hệ quả cho font)
3. **Dấu câu** (bảng Gốc → Dịch)
4. **Xưng hô** (ánh xạ đại từ, kính ngữ → tiếng Việt)
5. **Từ cảm thán, câu cửa miệng**
6. **Văn phong** đặc thù (cổ trang, tôn giáo, khoa học viễn tưởng…)
7. **Dịch qua bản trung gian** (nếu có)
8. **Kiểm tra tự động**: regex nhận diện chữ nguồn còn sót, dấu câu nguồn còn sót, lỗi đặc thù
9. **Nguồn** đã tra

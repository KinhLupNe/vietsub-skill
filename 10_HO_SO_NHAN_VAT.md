# 10 — Hồ sơ nhân vật và bảng tính cách / quy tắc dịch từng nhân vật

**Bắt buộc**: đọc **TOÀN BỘ** lời thoại của từng nhân vật rồi mới viết hồ sơ, rồi mới dịch nhân vật đó.

## 1. Cách làm
1. Xuất thoại từng nhân vật ra file dễ đọc: `extract/thoai_doc/<mã>.txt` — mỗi câu một lần, nhóm theo cảnh, kèm mức quan hệ, người nói.
2. Đọc theo từng khúc **tới dòng cuối**. Giao cho agent song song được (đã làm: 10 agent, 2–4 nhân vật mỗi agent), nhưng mỗi agent phải **báo lại số dòng cuối đã đọc** để chứng minh đọc hết.
3. Viết hồ sơ theo mẫu dưới, **có dẫn chứng** (trích câu gốc + tên cảnh).
4. Claude tự đọc kiểm ít nhất 1 hồ sơ (chọn nhân vật quan trọng).
5. Tổng hợp thành **bảng tính cách + xưng hô** chung `docs/nhan_vat.md` (tra nhanh khi dịch).
6. Lựa chọn văn phong lớn (giọng địa phương, giọng cổ, xưng hô bất thường) và chơi chữ → `docs/cho_duyet.md` cho người dùng duyệt.
7. Dịch nhân vật mẫu đầu tiên → người dùng xem → chỉnh hồ sơ → mới dịch hàng loạt.
8. Sau khi dịch xong: đếm đại từ thực tế (`xung_ho.py`) → **cập nhật bảng xưng hô theo bản dịch thực tế**, sửa câu lệch.

## 2. Mẫu hồ sơ `docs/nhan_vat/<mã>.md`

```markdown
# <mã> — <tên Nhật> (<tên Việt / romaji>)
> Viết sau khi đọc TOÀN BỘ thoại trong extract/thoai_doc/<mã>.txt (<N> dòng).

## 1. Tóm tắt tính cách
3–6 câu: tính cách cốt lõi, cách đối xử với nhân vật chính, thay đổi theo mức thân thiết, mâu thuẫn nội tâm, sở thích.

## 2. Giọng nói trong bản nguồn (dẫn chứng; mẫu dưới cho tiếng Nhật, ngôn ngữ khác ghi tương đương: tú/usted, thee/thou…)
- Tự xưng (私/あたし/ボク/うち/我…):
- Đuôi câu (〜わ, 〜じゃん, 〜っす, 〜ですわ, 〜のだ…):
- Mức lịch sự / kính ngữ:
- Câu cửa miệng, cảm thán quen dùng:
- Trích nguyên văn 3–6 câu (ghi cảnh):

## 3. Cách gọi nhau theo mức quan hệ (theo thoại thực tế)
| Mức | Nhân vật này gọi nhân vật chính | Nhân vật chính gọi nhân vật này | Ghi chú |

## 4. Đề xuất xưng hô tiếng Việt
| Mức | Tự xưng | Gọi nhân vật chính | Nhân vật chính tự xưng | Nhân vật chính gọi |
Lý do chọn (1–3 câu).

## 5. Văn phong tiếng Việt
- Chuyển đuôi câu / câu cửa miệng sang tiếng Việt thế nào:
- 4–8 câu dịch mẫu JP → VI:

## 6. Từ riêng hay xuất hiện (địa điểm, sở thích, biệt danh) → cách dịch thống nhất
## 7. Bẫy khi dịch: chơi chữ, câu khó, lỗi gõ của bản gốc, tình tiết gắn với cách gọi
```

## 3. Bảng tổng hợp `docs/nhan_vat.md` (hoặc mục Xưng hô trong QUY_TAC_DICH.md)

| Mã | Tính cách | Người quen | Bạn | Bạn thân | Người yêu | Ghi chú giọng |
|---|---|---|---|---|---|---|
| c01 | Hiền dịu | mình – cậu | mình – cậu | mình – cậu | em – anh | đuôi "nhé/đấy/nhỉ"; ふふ → "Fufu" |
| … | | | | | | |

Kèm một dòng riêng cho **nhân vật chính**: xưng hô theo mức, ngoại lệ (với người lớn tuổi hơn, cấp trên: xưng "em").

## 4. Gợi ý chuyển giọng (kinh nghiệm dự án trước)
| Kiểu nhân vật Nhật | Hướng tiếng Việt |
|---|---|
| Sôi nổi, sành điệu | "tui – ông", khẩu ngữ trẻ |
| Bặm trợn, nổi loạn (オレ/オマエ) | "tao – mày"; thân rồi "tui – ông" |
| Bokukko (ボク) | "tớ – cậu" mọi mức |
| Cổ điển (我/お主) | "ta – ngươi" |
| Ojou-sama (ですわ) | "tôi", "bổn tiểu thư" |
| Thục nữ | "vâng/xin phép", lịch sự |
| Kansai | khẩu ngữ sôi nổi hơi miền Nam nhẹ ("thiệt", "hông", "nè"), **không** viết sai chính tả |
| Tsundere | "tôi – ông", ngượng thì "đồ ngốc" |
| Ít nói | câu cụt, bỏ đại từ khi gốc bỏ chủ ngữ |
| Otaku / lập dị | giữ đuôi lập dị ("đa tạ", "chăng") |
| Người lớn tuổi hơn, cấp trên | "chị – em" / "anh – em"; tự gọi mình bằng chức danh → dịch theo chức danh đó |

## 5. Lưu ý
- Tình tiết gắn với cách gọi phải giữ (ví dụ: nhân vật được gọi bằng họ, đến mức thân mới gọi bằng tên).
- Ghi rõ lỗi gõ của bản gốc trong hồ sơ để người dịch không dịch theo chữ sai.
- Khi hồ sơ và bảng tổng hợp lệch nhau: bảng trong `QUY_TAC_DICH.md` là CHÍNH, sửa các file kia cho khớp.

# Tiếng Anh → Việt (en)

○ Khung ban đầu (2026-12-17), chưa dùng ở dự án thật. Bổ sung khi làm game tiếng Anh đầu tiên, hoặc khi dùng bản Anh làm bản trung gian.

## 1. Đặc điểm ngôn ngữ ảnh hưởng tới dịch ○
- **you** không phân biệt vai vế: xưng hô tiếng Việt phải suy từ quan hệ, bối cảnh, hồ sơ nhân vật. Ở bản trung gian, nếu bản gốc phân biệt (tú/usted, お前/あなた) thì **lấy vai vế từ bản gốc**.
- Bản Anh của game dịch từ ngôn ngữ khác thường **địa phương hóa** (đổi tên, thêm câu đùa, cắt ý): không coi là nghĩa gốc.
- Văn cổ (thee/thou/thy, -eth, "art thou") → giọng cổ trang tiếng Việt (ta/ngươi, Hán-Việt vừa phải).
- Từ dễ nhầm: "actually" ≠ thực tế (→ "thật ra"), "eventually" ≠ cuối cùng thì có lẽ, "sympathetic" ≠ dễ thương…
- Bị động, danh từ hóa dày đặc → chuyển sang câu chủ động tiếng Việt.

## 2. Tên và tên riêng ○
- Tên người, tên vùng: giữ nguyên chính tả. Danh hiệu có nghĩa (the Penitent One, Lord of Ash) → dịch nghĩa, theo bảng thuật ngữ.
- Tên vật phẩm/kỹ năng viết hoa từng chữ (Title Case) → tiếng Việt chỉ viết hoa chữ đầu, trừ tên riêng.

## 3. Dấu câu ○
| Gốc | Dịch |
|---|---|
| "…" / '…' | "…" |
| — (em dash) chen lời | – (cách hai bên) hoặc dấu phẩy |
| ... / … | Giữ như gốc |
| Title Case trong UI | Viết hoa chữ đầu |
| ! ? | Giữ |

## 4. Xưng hô ○
- Không có thông tin vai vế trong chữ: lấy từ hồ sơ nhân vật (tuổi, địa vị, quan hệ) và bản gốc nếu có.
- Sir/Madam/My lord/Your Grace/Your Holiness → ngài, thưa ngài, bệ hạ, Đức Thánh Cha… theo bối cảnh.

## 5. Từ cảm thán ○
| Gốc | Dịch |
|---|---|
| Oh / Ah | Ồ / À |
| Huh? | Hả? |
| Hmm | Hừm |
| Ugh | Ặc / Hừ |
| Damn / Dammit | Chết tiệt |
| Oh my God | Trời ơi / Lạy Chúa (bối cảnh Công giáo) |

## 6. Văn phong ○
Theo `QUY_TAC_DICH.md` của game.

## 7. Dịch qua bản trung gian
Khi bản Anh là trung gian cho game ngôn ngữ khác: xem [README](README.md) và mục 7 của file ngôn ngữ gốc.

## 8. Kiểm tra tự động ○
- Từ tiếng Anh còn sót trong bản dịch: danh sách từ chức năng `\b(the|and|of|to|is|you|your|with|for|this|that)\b` (không phân biệt hoa thường), bỏ qua thẻ, biến và tên riêng trong bảng thuật ngữ.
- Câu dịch giống hệt câu nguồn (chưa dịch) → cảnh báo, trừ tên riêng/số.

## 9. Nguồn
Chưa có, bổ sung khi dùng thật.

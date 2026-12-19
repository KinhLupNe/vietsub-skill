# vietsub-skill: Skill Việt hóa game cho Claude Code

Bộ quy tắc, quy trình và kinh nghiệm thực tế để **Việt hóa game** cùng [Claude Code](https://claude.com/claude-code). Người soạn là **Kính Lúp**, đúc kết từ các dự án đã làm thật.

- **Ngôn ngữ nguồn:** tiếng Nhật, Tây Ban Nha, Anh và có thể mở rộng sang ngôn ngữ khác.
- **Engine:** Unity (Mono, IL2CPP) đã kiểm chứng trên dự án thật. Unreal Engine 4/5 mới là kiến thức chung, chưa kiểm chứng.
- **Thể loại:** visual novel, RPG… gồm cả game người lớn 18+ của Nhật (chỉ nhân vật trưởng thành).
- **Mục tiêu:** bản dịch chất lượng cao, Claude tự làm được nhiều nhất có thể, người dùng ít phải can thiệp.

---

## Việt hóa game không chỉ là "dịch một file"

Nhiều người nghĩ Việt hóa là lấy file database ra dịch rồi nhét lại. Thực tế phần dịch chỉ là một khâu. Skill này ra đời từ các lỗi đã mắc thật, ví dụ:

- **Chữ nằm rải khắp nơi**: kịch bản, bảng dữ liệu, prefab/scene, chữ viết cứng trong code, chữ ghép lúc chạy (`…の設定`, "số + đơn vị"), chữ trong ảnh và nút bấm.
- **Dữ liệu bị mã hóa**: phải tìm khóa, thường bằng cách hook lúc game tự giải mã.
- **Dịch xong chưa chắc đã hiện**: dự án đầu tiên dịch xong **51.257 câu mà chưa câu nào lên được màn hình**, vì chưa thử đưa vào game trước.
- **Font không có dấu tiếng Việt**: thêm glyph sai cách thì chữ vỡ, mất viền.
- **Tràn khung**: tiếng Việt dài hơn tiếng Nhật nhiều, chữ bị cắt hoặc đè nhau.
- **Giọng nhân vật**: mỗi nhân vật cần hồ sơ tính cách và bảng xưng hô theo từng mức quan hệ, không thì lúc "cậu" lúc "ông".
- **Cài và gỡ**: bản Việt hóa phải cài qua bộ cài và gỡ sạch được, không được sửa game lung tung.

File [18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md) ghi đủ 46 bài học theo mẫu **lỗi → hậu quả → quy tắc**. Muốn biết vì sao Việt hóa phức tạp thì đọc file này trước.

---

## Nguyên tắc cốt lõi

Thứ tự ưu tiên: **chất lượng > người dùng ít can thiệp > ít bước**.

14 điều bắt buộc (chi tiết ở [SKILL.md](SKILL.md)), tóm tắt:

1. Lập kế hoạch chia giai đoạn chi tiết trước khi đụng vào game. Mỗi giai đoạn có checklist và điều kiện "Xong khi".
2. Cuối mỗi giai đoạn viết báo cáo, tổng hợp ngữ cảnh. Luôn có `TIEN_DO.md` tự sinh để xem tiến độ.
3. Không làm máy lag: tối đa 4 tiến trình, ưu tiên thấp, việc nặng thì báo trước.
4. Trích xuất **mọi** chữ của ngôn ngữ nguồn ra Excel, kể cả chữ cứng trong code và scene.
5. Ảnh có chữ, nút dạng ảnh, DLC mã hóa: liệt kê kèm đề xuất.
6. Gặp mã hóa thì đi tìm khóa.
7. **Thử end-to-end trước khi dịch hàng loạt**: 10 câu trong Excel vào game phải hiện đúng.
8. Dịch theo bối cảnh và tính cách: đọc toàn bộ thoại từng nhân vật, lập bảng xưng hô trước.
9. Quy tắc chung mới chỉ được thêm khi người dùng duyệt. Thấy quy tắc sai thì phải nói.
10. Tràn khung có kế hoạch riêng, không rút gọn câu.
11. Có một bộ log chung: bản dev ghi hết, bản phát hành tắt.
12. Credit theo chuẩn. **Bộ cài và bộ gỡ cài dựng ngay giai đoạn 1.** Mọi thứ vào game chỉ qua bộ cài.
13. Skill phải tốt lên sau mỗi dự án.
14. Tự kiểm tra, tự sửa trước khi báo. Đo và giảm dần số lần người dùng phải can thiệp.

---

## Quy trình mẫu (15 giai đoạn)

| GĐ | Nội dung |
|---|---|
| 0 | Hỏi và chốt quyết định (một bảng câu hỏi duy nhất, có đáp án đề xuất sẵn) |
| 1 | Chuẩn bị, sao lưu, **dựng bộ cài và gỡ cài** |
| 2 | Khảo sát và trích xuất toàn bộ chữ |
| 3 | Font tiếng Việt |
| 4 | Đường ống đưa bản dịch vào game + **test end-to-end** |
| 5 | Quy trình Excel (xuất, nhập, kiểm lỗi tự động) |
| 6 | Tài liệu dịch: hồ sơ nhân vật, bảng xưng hô, thuật ngữ, dấu câu |
| 7 | Dịch |
| 8 | Chữ trong ảnh |
| 9 | Tràn khung |
| 10 | Phụ đề cho voice (nếu cần) |
| 11 | Credit |
| 12 | Kiểm thử toàn bộ |
| 13 | Đóng gói phát hành (file cài `.exe` bằng Inno Setup, cảnh báo 18+ nếu có) |
| 14 | Hiệu chỉnh: người dùng chơi, chụp ảnh gửi, Claude sửa |

Kế hoạch mẫu đầy đủ ở [02_KE_HOACH_MAU.md](02_KE_HOACH_MAU.md).

---

## Cấu trúc thư mục

| File / thư mục | Nội dung |
|---|---|
| [SKILL.md](SKILL.md) | File chính: mục tiêu, 14 điều bắt buộc, thứ tự đọc |
| [00_PROMPT_KHOI_DONG.md](00_PROMPT_KHOI_DONG.md) | Prompt mẫu mở đầu dự án + bộ câu hỏi đầu dự án |
| [01_QUY_TAC_LAM_VIEC.md](01_QUY_TAC_LAM_VIEC.md) | Quy tắc làm việc chung |
| [02_KE_HOACH_MAU.md](02_KE_HOACH_MAU.md) | Kế hoạch mẫu chia giai đoạn |
| [03_BAO_CAO_VA_NGU_CANH.md](03_BAO_CAO_VA_NGU_CANH.md) | Báo cáo cuối giai đoạn, tổng hợp ngữ cảnh, `TIEN_DO.md` |
| [04_KHAO_SAT_TRICH_XUAT.md](04_KHAO_SAT_TRICH_XUAT.md) | Khảo sát và trích xuất chữ |
| [05_UNITY.md](05_UNITY.md) / [06_UNREAL_ENGINE.md](06_UNREAL_ENGINE.md) | Kỹ thuật riêng từng engine |
| [07_MA_HOA_VA_KHOA.md](07_MA_HOA_VA_KHOA.md) | Nhận diện mã hóa, tìm khóa |
| [08_EXCEL_VA_QUY_TRINH_DICH.md](08_EXCEL_VA_QUY_TRINH_DICH.md) | Dựng Excel, script xuất và kiểm lỗi |
| [09_QUY_TAC_DICH_TONG_QUAT.md](09_QUY_TAC_DICH_TONG_QUAT.md) | Quy tắc dịch chung |
| [10_HO_SO_NHAN_VAT.md](10_HO_SO_NHAN_VAT.md) | Hồ sơ tính cách, bảng xưng hô |
| [11_FONT.md](11_FONT.md) | Font tiếng Việt |
| [12_TRAN_KHUNG.md](12_TRAN_KHUNG.md) | Chống tràn khung, chữ bị cắt |
| [13_ANH_CO_CHU.md](13_ANH_CO_CHU.md) | Ảnh, nút, logo có chữ |
| [14_PHU_DE_VOICE.md](14_PHU_DE_VOICE.md) | Làm phụ đề cho voice |
| [15_LOG_VA_DEBUG.md](15_LOG_VA_DEBUG.md) | Bộ log và debug |
| [16_BO_CAI_VA_GO_CAI.md](16_BO_CAI_VA_GO_CAI.md) | Bộ cài, bộ gỡ cài, đóng gói |
| [17_KIEM_THU.md](17_KIEM_THU.md) | Kiểm thử trong game |
| [18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md) | 46 bài học từ lỗi đã mắc |
| [19_KY_TU_DAC_BIET_VA_ENCODING.md](19_KY_TU_DAC_BIET_VA_ENCODING.md) | Ký tự đặc biệt, escape, encoding |
| [20_CONG_CU.md](20_CONG_CU.md) | Công cụ: UnityPy, FModel, UE4SS, BepInEx, XUnity.AutoTranslator… |
| [21_CAP_NHAT_SKILL.md](21_CAP_NHAT_SKILL.md) | Cách áp dụng linh hoạt và cập nhật skill |
| [22_TU_DONG_HOA.md](22_TU_DONG_HOA.md) | Tự động hóa, "quyền làm sẵn", giảm can thiệp |
| [23_GAME_NGUOI_LON.md](23_GAME_NGUOI_LON.md) | Phạm vi và cách dịch game 18+ |
| [DE_XUAT_QUY_TAC.md](DE_XUAT_QUY_TAC.md) | Nơi gom đề xuất quy tắc mới chờ duyệt |
| [ngon_ngu/](ngon_ngu/README.md) | Quy tắc riêng từng ngôn ngữ nguồn: `ja`, `es`, `en` |
| `mau/` | File mẫu: bộ cài/gỡ cài (PowerShell, Inno Setup), credit (C#), script kiểm quy tắc và tiến độ |

---

## Cài đặt

Chép cả repo vào thư mục skill của Claude Code:

```powershell
git clone https://github.com/KinhLupNe/vietsub-skill.git "$env:USERPROFILE\.claude\skills\vietsub"
```

macOS / Linux:

```bash
git clone https://github.com/KinhLupNe/vietsub-skill.git ~/.claude/skills/vietsub
```

Khởi động lại Claude Code. Skill `vietsub` sẽ tự được dùng khi bạn làm một dự án Việt hóa game.

## Cách dùng

1. Mở Claude Code ở một thư mục dự án **nằm ngoài** thư mục game.
2. Dán prompt mẫu trong [00_PROMPT_KHOI_DONG.md](00_PROMPT_KHOI_DONG.md), sửa đường dẫn cho đúng máy bạn.
3. Claude khảo sát sơ bộ game rồi đưa **một bảng câu hỏi duy nhất**, có đáp án đề xuất sẵn. Bạn chỉ cần đồng ý hoặc sửa vài mục.
4. Claude viết `plan.md`, rồi tự chạy từng giai đoạn. Nó chỉ dừng lại ở các điểm bắt buộc phải hỏi bạn.

> Một số đường dẫn trong skill (ví dụ `D:\Viethoa\CongCu\`, nơi cất công cụ dùng chung) là thư mục trên máy tác giả. Hãy đổi lại theo máy bạn.

---

## Lưu ý

- Khi Việt hóa, hãy tôn trọng bản quyền game gốc và điều khoản của nhà phát hành.
- Phần game 18+ chỉ áp dụng cho **nhân vật trưởng thành**, theo các tag hợp pháp trên thị trường game người lớn Nhật Bản. Ranh giới ghi rõ ở [23_GAME_NGUOI_LON.md](23_GAME_NGUOI_LON.md).
- Mục ghi ✅ / "đã làm" / "đã gặp" là đã kiểm chứng trên dự án thật. Phần còn lại là kiến thức chung.

## Tác giả

**Kính Lúp**: [facebook.com/KinhLupNe](https://web.facebook.com/KinhLupNe)

Góp ý, báo lỗi hoặc bổ sung kinh nghiệm: mở Issue hoặc Pull Request trên repo này.

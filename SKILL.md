---
name: vietsub
description: Bộ quy tắc và kinh nghiệm Việt hóa game (Nhật, Tây Ban Nha, Anh và ngôn ngữ khác; Unity, Unreal Engine 4/5) của Kính Lúp — gồm cả game người lớn 18+ (eroge, R18 VN/RPG) với các tag hợp pháp trên thị trường game người lớn Nhật Bản (nhân vật trưởng thành) — mục tiêu tự động hóa tối đa để người dùng ít phải can thiệp. Dùng khi bắt đầu hoặc đang làm một dự án Việt hóa game — khảo sát, trích xuất chữ, giải mã, dịch sang tiếng Việt theo tính cách nhân vật, quy tắc riêng từng ngôn ngữ nguồn, font, tràn khung, ảnh có chữ, phụ đề voice, log, bộ cài/gỡ cài.
---

# Vietsub skill — Việt hóa game (Kính Lúp)

Bộ tài liệu này gom **quy tắc làm việc của Kính Lúp** và **bài học thực tế** từ các dự án Việt hóa đã làm (đầu tiên: Unity IL2CPP, 2026-11). Mục tiêu: dự án sau không mắc lại lỗi cũ.

## 🎯 Mục tiêu tối thượng — theo thứ tự ưu tiên
1. **CHẤT LƯỢNG LUÔN ĐI ĐẦU.** Bản dịch và game phải đúng như người dùng mong muốn. Thêm bước, làm lâu hơn, rườm rà hơn cũng được, miễn chất lượng tốt hơn. Không bao giờ bỏ bước hay rút gọn kiểm tra để nhanh hơn hoặc để đỡ hỏi.
2. **Tự động hóa, để người dùng can thiệp ít nhất có thể** — nhưng chỉ ở những chỗ **không làm giảm chất lượng**. Hỏi gom một lần ở đầu dự án (có đáp án đề xuất sẵn), chốt tiêu chuẩn chất lượng và quyền làm sẵn, rồi tự chạy, tự kiểm tra, tự sửa.
3. **Bớt bước khi chất lượng vẫn giữ nguyên** là điều tuyệt nhất: mỗi khi tìm được cách gộp, bỏ hoặc tự động một bước mà chứng minh được chất lượng không đổi → đề xuất đưa vào skill.

Khi xung đột: **chất lượng > ít can thiệp > ít bước**. Chi tiết: [22_TU_DONG_HOA.md](22_TU_DONG_HOA.md).

## 🔞 Phạm vi: gồm cả game người lớn 18+
Skill này dịch cả **game người lớn 18+ của Nhật** (eroge, nukige, R18 visual novel/RPG) với các tag hợp pháp trên thị trường game người lớn Nhật Bản (純愛, NTR, 調教, 触手, 人妻…), **chỉ với nhân vật trưởng thành**. Cảnh H dịch thẳng, đúng sắc thái như mọi cảnh khác. Ranh giới và cách dịch: [23_GAME_NGUOI_LON.md](23_GAME_NGUOI_LON.md).

> **Trước khi làm bất cứ việc gì**: đọc file này, rồi đọc theo đúng thứ tự ở mục "Thứ tự đọc". Không bỏ qua [18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md).

## 14 điều bắt buộc (tóm tắt — chi tiết ở từng file)

1. **Có kế hoạch chia giai đoạn thật chi tiết** trước khi đụng vào game ([02](02_KE_HOACH_MAU.md)). Mỗi giai đoạn có checklist và điều kiện "Xong khi".
2. **Cuối mỗi giai đoạn: viết báo cáo** + **tổng hợp ngữ cảnh** của cả quá trình chat ([03](03_BAO_CAO_VA_NGU_CANH.md)). Không đóng giai đoạn khi chưa có báo cáo. Ngoài ra luôn có **`TIEN_DO.md` tự sinh** ở gốc dự án để người dùng nhìn là biết tiến độ ([03](03_BAO_CAO_VA_NGU_CANH.md) §3).
3. **Không làm máy lag**: tối đa 4 tiến trình, ưu tiên thấp. Việc nặng: báo trước thời gian ước tính; được tự chạy trong giới hạn của **quyền làm sẵn** đã chốt ở đầu dự án, vượt giới hạn mới xin phép ([01](01_QUY_TAC_LAM_VIEC.md), [22](22_TU_DONG_HOA.md)).
4. **Khảo sát và trích xuất MỌI chữ của ngôn ngữ nguồn** (tiếng Nhật, Tây Ban Nha, Anh…) — cả chữ cứng trong code, chữ gõ thẳng trong prefab/scene — ra **Excel** ([04](04_KHAO_SAT_TRICH_XUAT.md)).
5. **Ảnh có chữ, nút bấm dạng ảnh, DLC bị mã hóa**: tìm, **liệt kê ra kèm đề xuất** cho người dùng xem. Cứ làm theo đề xuất, không chờ; chỉ mục rủi ro hoặc rất tốn công mới chờ thảo luận riêng.
6. **Dính mã hóa thì tìm khóa** — thường chạy game là có (hook lúc game tự giải mã) ([07](07_MA_HOA_VA_KHOA.md)).
7. **Kiểm tra đường ống end-to-end trong game TRƯỚC khi dịch hàng loạt** (10 câu Excel → game hiện đúng). Bài học đắt nhất từng gặp: 51.257 câu dịch xong mà chưa từng hiện lên màn hình.
8. **Dịch sát nghĩa theo bối cảnh và tính cách**: đọc TOÀN BỘ thoại của từng nhân vật, lập bảng tính cách + quy tắc xưng hô cho từng người trước khi dịch ([10](10_HO_SO_NHAN_VAT.md)).
9. **Quy tắc tổng quát**: thấy điều gì nên thành quy tắc chung → **đề xuất, người dùng duyệt mới thêm** (gom lại duyệt một lần cuối giai đoạn, không chặn công việc); thấy quy tắc chung sai → **phải nói** ([DE_XUAT_QUY_TAC.md](DE_XUAT_QUY_TAC.md)).
10. **Tràn khung, chữ bị cắt** là vấn đề lớn — có kế hoạch riêng, không rút gọn câu ([12](12_TRAN_KHUNG.md)).
11. **Một bộ log tổng quát** (bản dev: ghi hết, chậm cũng được; bản release: tắt) — đọc log là biết lỗi ([15](15_LOG_VA_DEBUG.md)).
12. **Credit theo chuẩn** (ảnh banner chuẩn `mau/credit/credit_kinhlup.png`, trỏ chuột icon nhân vật nảy to, nhấn mở Facebook — [02](02_KE_HOACH_MAU.md) GĐ11). **Bộ cài đặt + bộ gỡ cài đặt dựng NGAY GIAI ĐOẠN 1**, trước khi đụng vào thư mục game. Mọi thứ (mod loader, plugin, bản dịch, config) chỉ vào game **qua bộ cài**; không tool nào ghi thẳng vào game; lúc nào cũng gỡ sạch được ([16](16_BO_CAI_VA_GO_CAI.md) mục 0).
13. **Skill này phải tốt lên sau mỗi dự án**: áp dụng linh hoạt; bổ sung, sửa, xóa những gì **thật sự hữu ích cho nhiều game** — qua 4 câu hỏi lọc, người dùng duyệt ([21](21_CAP_NHAT_SKILL.md)).
14. **Tự kiểm tra, tự sửa trước khi báo; đo số lần người dùng phải can thiệp và giảm dần qua từng dự án** ([22](22_TU_DONG_HOA.md)).

## Thứ tự đọc

| Bước | File | Khi nào |
|---|---|---|
| 1 | [00_PROMPT_KHOI_DONG.md](00_PROMPT_KHOI_DONG.md) | Mở đầu dự án: prompt mẫu + bộ câu hỏi phải hỏi người dùng |
| 2 | [01_QUY_TAC_LAM_VIEC.md](01_QUY_TAC_LAM_VIEC.md) | Luôn luôn |
| 3 | [18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md) | Luôn luôn — danh sách lỗi đã từng mắc |
| 3b | [21_CAP_NHAT_SKILL.md](21_CAP_NHAT_SKILL.md) | Luôn luôn — cách áp dụng linh hoạt và bổ sung skill |
| 3c | [22_TU_DONG_HOA.md](22_TU_DONG_HOA.md) | Luôn luôn — mục tiêu tối thượng: tự động hóa, ít can thiệp |
| 4 | [02_KE_HOACH_MAU.md](02_KE_HOACH_MAU.md) | Lập plan |
| 5 | [03_BAO_CAO_VA_NGU_CANH.md](03_BAO_CAO_VA_NGU_CANH.md) | Cuối mỗi giai đoạn |
| 6 | [04_KHAO_SAT_TRICH_XUAT.md](04_KHAO_SAT_TRICH_XUAT.md) | Giai đoạn khảo sát |
| 7 | [05_UNITY.md](05_UNITY.md) hoặc [06_UNREAL_ENGINE.md](06_UNREAL_ENGINE.md) | Theo engine của game |
| 8 | [07_MA_HOA_VA_KHOA.md](07_MA_HOA_VA_KHOA.md) | Khi gặp dữ liệu mã hóa |
| 9 | [08_EXCEL_VA_QUY_TRINH_DICH.md](08_EXCEL_VA_QUY_TRINH_DICH.md) | Dựng Excel, script xuất/kiểm lỗi |
| 10 | [09_QUY_TAC_DICH_TONG_QUAT.md](09_QUY_TAC_DICH_TONG_QUAT.md) | Trước khi dịch câu đầu tiên |
| 10b | [ngon_ngu/README.md](ngon_ngu/README.md) → `ngon_ngu/<mã>.md` | Ngay khi biết ngôn ngữ nguồn: quy tắc riêng (ja, es, en…). Chưa có file → tạo theo khung trước khi dịch |
| 11 | [10_HO_SO_NHAN_VAT.md](10_HO_SO_NHAN_VAT.md) | Trước khi dịch mỗi nhân vật |
| 12 | [11_FONT.md](11_FONT.md) | Ngay sau khảo sát, trước khi dịch nhiều |
| 13 | [12_TRAN_KHUNG.md](12_TRAN_KHUNG.md) | Khi test trong game |
| 14 | [13_ANH_CO_CHU.md](13_ANH_CO_CHU.md) | Ảnh, nút, logo có chữ |
| 15 | [14_PHU_DE_VOICE.md](14_PHU_DE_VOICE.md) | Game có voice mà không có phụ đề |
| 16 | [15_LOG_VA_DEBUG.md](15_LOG_VA_DEBUG.md) | Dựng ngay từ plugin đầu tiên |
| 17 | [16_BO_CAI_VA_GO_CAI.md](16_BO_CAI_VA_GO_CAI.md) | **Giai đoạn 1** (dựng bộ cài trước khi đụng vào game) và giai đoạn đóng gói |
| 18 | [17_KIEM_THU.md](17_KIEM_THU.md) | Kiểm thử |
| 19 | [19_KY_TU_DAC_BIET_VA_ENCODING.md](19_KY_TU_DAC_BIET_VA_ENCODING.md) | Khi viết script, đặt tên file, escape |
| 20 | [20_CONG_CU.md](20_CONG_CU.md) | Tra công cụ (UnityPy, FModel, UE4SS, REA…) |
| 21 | [21_CAP_NHAT_SKILL.md](21_CAP_NHAT_SKILL.md) | Đọc ngay từ đầu; dùng cuối mỗi giai đoạn và cuối dự án để cập nhật skill |
| 22 | [23_GAME_NGUOI_LON.md](23_GAME_NGUOI_LON.md) | Game 18+: đọc ở khảo sát và trước khi dịch cảnh H |

## Ngôn ngữ nguồn
Skill sinh ra từ game Nhật nên nhiều chỗ ghi "câu Nhật / chữ Nhật": hiểu là **câu/chữ của ngôn ngữ nguồn**. Phần riêng từng ngôn ngữ ở [ngon_ngu/](ngon_ngu/README.md).

## Nguồn gốc và độ tin cậy
- Phần **Unity** và mọi mục ghi "✅" / "đã làm" / "đã gặp" là **đã làm thật và kiểm chứng**.
- Phần **Unreal Engine** là kiến thức chung, **chưa kiểm chứng trên dự án thật** của Kính Lúp. Khi làm game UE đầu tiên, cập nhật lại file 06 bằng kinh nghiệm thật và đánh dấu mục nào đã xác nhận.
- Ngôn ngữ làm việc: **tiếng Việt**. Báo cáo, ghi chú, tên cột Excel đều bằng tiếng Việt.

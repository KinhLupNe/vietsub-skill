# 22 — Tự động hóa tối đa, người dùng can thiệp ít nhất

**Thứ tự ưu tiên của skill: chất lượng > ít can thiệp > ít bước.**
- **Chất lượng luôn đi đầu**: bước có thể rườm rà, chậm hơn, nhưng chất lượng không được giảm. Khi phân vân giữa "nhanh/ít hỏi" và "chắc chắn đúng", chọn chắc chắn đúng.
- Tự động hóa để người dùng phải can thiệp **ít nhất có thể** — chỉ ở những chỗ chất lượng không bị ảnh hưởng.
- Giữ được chất lượng mà vẫn bớt được bước → **tuyệt nhất**, ghi lại và đề xuất vào skill ([21](21_CAP_NHAT_SKILL.md)). Muốn bỏ hoặc gộp một bước kiểm tra, phải có bằng chứng (ví dụ chạy song song cả hai cách trên một đợt, kết quả như nhau) chứ không bỏ vì thấy phiền.

Mỗi lần định hỏi người dùng hoặc nhờ họ làm gì, tự hỏi trước:
1. Mình có tự làm được không?
2. Có tự kiểm tra được không?
3. Có đáp án mặc định hợp lý không?
4. Có gom câu hỏi này với các câu khác được không?

## 0. Tự động nhưng KHÔNG hạ chất lượng
Tự động hóa chỉ có giá trị khi kết quả vẫn **đúng như người dùng mong muốn**. Không bao giờ đánh đổi chất lượng lấy tốc độ hoặc để đỡ hỏi.
- **Chốt tiêu chuẩn chất lượng ngay từ đầu** (bảng câu hỏi mục E ở [00](00_PROMPT_KHOI_DONG.md)), ghi vào `GHI_CHU_DU_AN.md` mục "Tiêu chuẩn chất lượng". Đó là thước đo duy nhất để tự kiểm tra, khỏi phải hỏi lại.
- **Biến tiêu chuẩn thành kiểm tra tự động** càng nhiều càng tốt: biến tên, ngoặc, dấu câu, chữ nguồn sót (regex ở `ngon_ngu/<mã>.md` mục 8), xưng hô theo bảng, thuật ngữ, độ dài so với khung, ảnh đúng kích thước, chữ nguồn còn trên màn hình (plugin)… Lỗi = chặn; cảnh báo = phải xử lý về 0 trước khi báo xong.
- **Duyệt mẫu một lần trước khi chạy hàng loạt** (1 nhân vật ~50 câu, 1 màn menu, 1 ảnh). Người dùng sửa gì → rút thành quy tắc trong `QUY_TAC_DICH.md` để agent áp dụng cho phần còn lại, không lặp lại lỗi đó.
- **Mọi bản dịch qua ít nhất 2 lượt**: dịch → tự soát (nghĩa, giọng nhân vật, xưng hô, mượt, đọc như người Việt nói) → sửa. Lượt soát dùng agent khác hoặc lượt đọc riêng, có checklist.
- **Lấy mẫu kiểm định**: sau mỗi đợt, Claude tự đọc ngẫu nhiên khoảng 5% số câu (ít nhất 30 câu) đối chiếu bản nguồn (và bản gốc nếu dịch qua trung gian). Gặp lỗi có hệ thống → sửa cả đợt, không chỉ câu đó.
- Không chắc nghĩa / ngữ cảnh → không đoán bừa: đọc thêm câu trước sau, hồ sơ nhân vật; vẫn không chắc thì dịch theo hướng an toàn, đánh "Cần xem lại", gom báo cuối giai đoạn.
- Báo cáo cuối giai đoạn có mục **"Chất lượng"**: số lỗi tự kiểm tìm ra và đã sửa, kết quả lấy mẫu, những chỗ "Cần xem lại".

## 1. Hỏi một lần, ở đầu dự án
- Gom **mọi** câu hỏi vào một bảng duy nhất ở Giai đoạn 0 ([00](00_PROMPT_KHOI_DONG.md)).
- Mỗi câu có sẵn **đáp án đề xuất**. Người dùng chỉ cần trả lời "đồng ý tất cả" hoặc sửa vài mục.
- Câu nào tự trả lời được bằng khảo sát thì không hỏi.
- Chốt luôn **quyền làm sẵn** (mục 2), để về sau khỏi phải xin phép từng lần.

## 2. Quyền làm sẵn (chốt ở Giai đoạn 0, ghi vào `GHI_CHU_DU_AN.md`)
| Quyền | Mặc định đề xuất |
|---|---|
| Chạy việc nặng (quét, giải nén, dịch hàng loạt) | **Được tự chạy**: tối đa 4 tiến trình, ưu tiên thấp, chạy nền. Chỉ xin phép khi ước tính trên 1 giờ hoặc vượt giới hạn |
| Backup | Tự backup sau mỗi đợt, không cần hỏi |
| Build và cài plugin/mod vào game | Tự làm khi game đang tắt |
| Tự mở và tắt game để kiểm tra | Được, nếu người dùng không đang chơi |
| Chạy agent dịch song song | Được, giới hạn số agent theo cấu hình máy |
| Sửa dữ liệu làm việc (Excel, tools, docs) | Được. Riêng cột Tiếng Việt người dùng đã sửa tay thì không ghi đè |
| Sửa file game gốc | **Không**, trừ khi không còn cách khác. Khi đó phải hỏi |
| Cài thêm thư viện, công cụ | Được với thư viện Python/công cụ miễn phí phổ biến. Phần mềm lớn thì hỏi |

## 3. Chỉ dừng lại ở các điểm bắt buộc
Ngoài các điểm dưới đây, **không dừng chờ người dùng**:

| Điểm dừng | Vì sao không tự động được | Cách làm cho nhanh |
|---|---|---|
| Trả lời bảng câu hỏi đầu dự án | Quyết định của người dùng | Có sẵn đáp án đề xuất |
| Duyệt văn phong mẫu (1 nhân vật, khoảng 50 câu) | Gu dịch là của người dùng | Gửi một file mẫu, người dùng chỉ đánh dấu chỗ không thích |
| Thao tác chỉ con người làm được | Ví dụ vào một chế độ chơi đặc biệt để bắt khóa, khi chưa tự động được | Viết hướng dẫn từng bước, gom hết vào **một lần chơi** |
| Phát hành công khai | Việc ra bên ngoài | Chuẩn bị sẵn mọi thứ, người dùng chỉ việc bấm |
| Rủi ro mất dữ liệu, hỏng game | An toàn | Hỏi kèm phương án an toàn đã chuẩn bị |

**Những việc KHÔNG chặn tiến độ:**
- Văn phong chưa duyệt, chơi chữ, ảnh nên dịch hay không, đề xuất quy tắc chung → làm theo **mặc định đề xuất**, ghi vào `docs/cho_duyet.md`, gom lại báo **một lần ở cuối giai đoạn**. Người dùng sửa thì script làm lại.
- Danh sách ảnh có chữ, gói mã hóa, voice không phụ đề → vẫn lập danh sách, nhưng **kèm đề xuất và cứ làm theo đề xuất**, trừ mục có rủi ro hoặc tốn rất nhiều công.

## 4. Một lệnh chạy hết đường ống
- `CAP_NHAT_GAME.bat` / `tools/chay_het.py` làm trọn vòng: đánh dấu → xuất vào gói → kiểm lỗi → build plugin → **cài qua bộ cài** (game đang mở: chỉ file dữ liệu) → kiểm tra tổng → ghi báo cáo.
- Script phải **chạy lại an toàn** (chạy nhiều lần cho ra cùng kết quả), **chạy tiếp được** từ chỗ dừng, và in tóm tắt cuối cùng có mục "**Cần bạn làm:**" (thường là "Không có").
- Không bắt người dùng nhớ thứ tự lệnh.

## 5. Tự kiểm tra, không nhờ người dùng chơi
Theo thứ tự ưu tiên:
1. **Kiểm tra tĩnh**: xuất bản dịch, kiểm lỗi, đối chiếu độ phủ, kích thước ảnh ([17](17_KIEM_THU.md)).
2. **Tự chạy game**: mở exe, đợi plugin báo sẵn sàng, đọc log, tắt game.
3. **Plugin tự kiểm**, chế độ chỉ bật khi dev:
   - ghi mọi chữ hiện trên màn hình mà chưa dịch, các ô chữ bị tràn, ảnh chưa thay;
   - **tự chụp màn hình** mỗi khi đổi màn (lưu vào `extract/anh_kiem_tra/`) để Claude xem ảnh mà không cần người dùng chụp;
   - nếu được, **tự đi qua các màn**: gọi hàm của game để mở menu, cài đặt, nạp lần lượt từng kịch bản ở chế độ thử, rồi ghi lại câu nào hiện đúng, câu nào chưa dịch.
4. Chỉ phần nào thật sự không tự kiểm được mới đưa vào danh sách **chơi thử ngắn** cho người dùng. Gom thành một lần chơi, có thứ tự rõ ràng.

## 6. Tự sửa lỗi trước khi báo
- Gặp lỗi (kiểm lỗi, build, log game) → đọc nguyên nhân → sửa → chạy lại. Lặp **tối đa khoảng 3 vòng** cho mỗi lỗi.
- Chỉ báo người dùng khi:
  - đã thử mà không sửa được;
  - cách sửa đổi quyết định đã chốt;
  - có rủi ro.

  Khi báo phải nói rõ: đã thử gì, kết quả ra sao, cần họ làm gì.
- Agent dịch tự chạy script kiểm tra đầu ra và tự sửa trước khi nộp.

## 7. Báo cáo gọn
- Cuối giai đoạn người dùng chỉ cần đọc **phần đầu báo cáo**: kết quả, những gì đã làm theo mặc định, và mục "**Cần bạn làm / duyệt:**" (gom hết vào một chỗ, sắp theo mức quan trọng).
- Chi tiết kỹ thuật để ở phần sau, cho Claude và các phiên chat sau.

## 8. Đo mức can thiệp và giảm dần qua từng dự án
- Ghi vào `docs/can_thiep.md` mỗi lần **phải** hỏi hoặc nhờ người dùng làm gì: ngày, lý do, mất bao lâu, lần sau có tự động được không.
- Báo cáo cuối dự án có tổng số lần can thiệp.
- Lần can thiệp nào lẽ ra tự động được → đề xuất bổ sung skill ([21](21_CAP_NHAT_SKILL.md)). Mục tiêu: **mỗi dự án sau, người dùng can thiệp ít hơn dự án trước.**

## 9. Giới hạn — tự động nhưng không liều
- Vẫn tuân thủ [01](01_QUY_TAC_LAM_VIEC.md): không làm máy lag, không sửa file game gốc khi còn cách khác, backup trước thay đổi lớn.
- Không tự phát hành, tự gửi hay tự đăng bất cứ thứ gì ra ngoài.
- Không tự mở hoặc tắt game khi người dùng có thể đang chơi. Nếu không chắc, kiểm tra tiến trình game; game đang chạy thì đợi hoặc báo.
- Tự động không có nghĩa là im lặng: mọi việc đã làm theo mặc định đều phải được ghi lại để người dùng xem và sửa được.

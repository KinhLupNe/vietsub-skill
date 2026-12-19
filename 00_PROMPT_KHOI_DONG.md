# 00 — Prompt khởi động và bộ câu hỏi đầu dự án

## 1. Prompt mẫu (dán vào phiên chat mới, ở thư mục game)

```
Tôi cần Việt hóa con game này. Đây là bộ quy tắc tôi dùng cho các dự án Việt hóa của mình:
D:\Viethoa\Vietsub skill\SKILL.md — hãy đọc SKILL.md và các file nó yêu cầu (đặc biệt 01, 18, 21, 02, 09).
Trong suốt dự án, điều gì thật sự hữu ích cho nhiều game thì đề xuất bổ sung vào skill theo 21_CAP_NHAT_SKILL.md.

Sau khi đọc:
1. Khảo sát sơ bộ thư mục game (KHÔNG chạy việc nặng, chỉ liệt kê, đọc header): engine, phiên bản,
   mono/IL2CPP hoặc UE4/UE5, pak/IoStore, có mã hóa không, có voice không, có DLC không.
2. Gom MỘT bảng câu hỏi duy nhất về kỹ thuật, dịch thuật và tiêu chuẩn chất lượng (dựa trên bộ câu hỏi
   ở 00_PROMPT_KHOI_DONG.md, bỏ câu đã tự trả lời được, thêm câu riêng cho game này). Mỗi câu kèm đáp án
   đề xuất để tôi chỉ cần "đồng ý tất cả" hoặc sửa vài mục. Hỏi luôn "quyền làm sẵn" (22_TU_DONG_HOA.md).
3. Sau khi tôi trả lời: viết plan.md chia giai đoạn chi tiết theo 02_KE_HOACH_MAU.md
   và GHI_CHU_DU_AN.md ghi mọi quyết định đã chốt, rồi TỰ CHẠY các giai đoạn. Chỉ dừng ở các điểm
   bắt buộc trong 22_TU_DONG_HOA.md; việc cần duyệt khác thì làm theo đề xuất, gom báo cuối giai đoạn.
Ưu tiên: CHẤT LƯỢNG luôn đi đầu (rườm rà cũng được) > tôi can thiệp ít nhất > ít bước.
Bớt được bước mà chất lượng vẫn giữ nguyên thì càng tốt — đề xuất vào skill.
Quy tắc tổng quát nào bạn thấy sai hoặc không hợp với game này thì nói ngay.
```

## 2. Khảo sát sơ bộ (chỉ việc nhẹ) trước khi hỏi

| Kiểm tra | Cách |
|---|---|
| Engine | Unity: có `<Game>_Data/`, `UnityPlayer.dll`. UE: có `<Game>/Content/Paks/`, `Engine/` |
| Unity Mono hay IL2CPP | Mono: `<Game>_Data/Managed/Assembly-CSharp.dll`. IL2CPP: `GameAssembly.dll` + `<Game>_Data/il2cpp_data/Metadata/global-metadata.dat` |
| Phiên bản Unity | Header `data.unity3d`/`globalgamemanagers`, hoặc thuộc tính file `UnityPlayer.dll`. Header bị xóa → hỏi phiên bản từ file khác (đã gặp: phải đặt `FALLBACK_UNITY_VERSION`) |
| Phiên bản UE | Thuộc tính file `.exe` / `<Game>-Win64-Shipping.exe`; có `.utoc/.ucas` là UE4.26+ / UE5 IoStore |
| Mod loader có sẵn | `BepInEx/`, `MelonLoader/`, `doorstop_config.ini`, `ue4ss/`, `~mods` |
| Bản dịch/mod cũ | Có thư mục `Translation/`, `AutoTranslator`, pak `_P` lạ → hỏi người dùng giữ hay bỏ |
| Dung lượng | Thư mục nào lớn (animation, voice) → tránh quét khi không cần |
| Voice | `StreamingAssets`, `.acb/.awb` (CRI), `.bank` (FMOD), `.wem/.bnk` (Wwise) |
| DLC | Thư mục/gói có số hiệu khác bản gốc, gói ngày khác |
| Ngôn ngữ nguồn | Hãng làm game ở nước nào, game có sẵn những ngôn ngữ nào (bảng I2/locres/thư mục ngôn ngữ). Xác định bản **gốc** và đề xuất bản **nguồn dịch**; có `ngon_ngu/<mã>.md` chưa |

## 3. Bộ câu hỏi bắt buộc (hỏi những câu chưa tự trả lời được)

> **Đáp án đề xuất phải lấy từ mặc định đã chốt trong skill** (ghi "Mặc định" ở từng câu, hoặc trong 09, 12, 16…), không tự nghĩ ra đáp án khác. Muốn đề xuất khác mặc định thì nói rõ là khác và vì sao. (Đã xảy ra: đề xuất "bỏ hậu tố" trái với quy tắc tiếng Nhật, nay ở `ngon_ngu/ja.md`, người dùng phải sửa lại.)

### A. Mục đích và phạm vi
1. Mục đích: tự chơi hay phát hành công khai? (ảnh hưởng: credit, bộ cài, gỡ cài, bản quyền font)
2. Phạm vi: thoại / giao diện / Maker / hướng dẫn / DLC — dịch hết hay chừa phần nào?
3. "Dịch hết" có tính cả chuỗi trông như nội bộ, ghi chú dev không? (Mặc định: **có, dịch hết** — không được tự đoán "chắc không hiện")
4. DLC có cùng bộ với bản gốc không? DLC bị mã hóa thì làm ngay hay để sau?
5. Game có cập nhật thường xuyên không? Khi cập nhật có dịch lại không?

### B. Dịch thuật
6. Dịch từ bản nào? (**Mặc định: thẳng từ ngôn ngữ gốc của game**, không dùng bản dịch cũ của người khác. Ngôn ngữ gốc ít tài liệu/khó kiểm → đề xuất dịch từ bản Anh, đối chiếu bản gốc, theo [ngon_ngu/README.md](ngon_ngu/README.md))
7. Tên nhân vật, tên riêng: giữ, phiên âm hay dịch nghĩa? (Mặc định theo `ngon_ngu/<mã>.md` mục 2. Tiếng Nhật: romaji, họ trước, không dấu trường âm)
8. *(Tiếng Nhật)* Giữ hậu tố (-san, -chan, -kun, senpai, sensei)? (**Mặc định: giữ**, theo [ngon_ngu/ja.md](ngon_ngu/ja.md)). Ngôn ngữ khác: hỏi câu đặc thù trong file ngôn ngữ (ví dụ tiếng TBN: giữ ký tự ñ/á trong tên không)
9. Tên địa danh, tên riêng, món ăn: giữ hay Việt hóa?
10. Xưng hô: theo mức quan hệ? Có mức quan hệ nào trong game (người quen / bạn / người yêu…)?
11. Có phần nào muốn để nguyên không dịch không? (đánh dấu "Bỏ qua" trong Excel, game giữ chữ gốc; mọi phần không dịch liệt kê trong `docs/PHAN_KHONG_DICH.md`, người dùng tự dịch thì bấm `CAP_NHAT_GAME.bat` là nhập vào game — [08](08_EXCEL_VA_QUY_TRINH_DICH.md) mục 7)
12. Chơi chữ: chuyển thể sang chơi chữ Việt hay dịch ý + ghi chú?
13. Có bảng thuật ngữ sẵn không?
13b. *(Chỉ hỏi khi game là 18+)* Cảnh H dịch mức từ ngữ nào: theo sát gốc (gốc uyển ngữ → uyển ngữ, gốc trực diện → trực diện) hay luôn nhẹ hơn một bậc? Có patch R18 tách riêng không? (**Mặc định: theo sát gốc** — [23](23_GAME_NGUOI_LON.md))

### C. Kỹ thuật
14. Có bản zip game gốc ở nơi khác không? (nếu có → không backup file game, chỉ backup dữ liệu làm việc)
15. Có dùng git không? (Mặc định: không, backup zip có ngày)
16. Chữ tràn khung: được thu nhỏ cỡ chữ không? Sàn bao nhiêu %? Được nới khung không? (**Mặc định: thu nhỏ chữ, sàn 55%, không rút câu**; nới khung chỉ từng ô bằng quy tắc tay — [12](12_TRAN_KHUNG.md))
17. Chữ trong ảnh: dịch cả nút, tiêu đề, logo? Logo giữ gốc + phụ đề?
18. Voice không có phụ đề: có muốn tạo phụ đề không? (cho xem số lượng câu + ví dụ, chốt nhóm nào làm trước khi đầu tư — [14](14_PHU_DE_VOICE.md))
19. Credit: **Mặc định theo chuẩn ở [02](02_KE_HOACH_MAU.md) Giai đoạn 11** (ảnh banner chuẩn `mau/credit/credit_kinhlup.png`: "Việt hóa bởi Kính Lúp" + "Ai có nhu cầu Việt hóa cá nhân, liên hệ" + icon nhân vật; trỏ chuột có hiệu ứng, nhấn mở Facebook). Chỉ hỏi chỗ đặt nếu màn tiêu đề không có góc trống.
20. Font: giữ font gốc nếu đủ dấu, hay muốn font khác?
21. Tên file bộ cài, credit trong bộ cài? (**Mặc định: luôn làm bộ cài + bộ gỡ cài, dựng ngay Giai đoạn 1** trước khi đụng vào game, kể cả khi chỉ tự chơi — [16](16_BO_CAI_VA_GO_CAI.md))
22. Máy cấu hình thế nào (số nhân CPU, RAM)? Giờ nào được chạy việc nặng?
23. Python / công cụ nào đã có sẵn trên máy? Có được cài thêm không?

### D. Câu riêng theo engine
- **Unity**: có Addressables không? Game có hệ thống ngôn ngữ riêng (I2 Localization, Unity Localization, LanguagePack) không — có thêm được ngôn ngữ mới hay phải đè?
- **UE**: game có sẵn ngôn ngữ nào (thư mục `Content/Localization/Game/<mã>`)? Đè lên tiếng Nhật hay tiếng Anh? Pak có mã hóa (cần AES key) không? Có kiểm tra chữ ký `.sig` không?

### E. Tiêu chuẩn chất lượng (để tự động mà vẫn đúng ý người dùng)
- Văn phong mong muốn: sát nghĩa / thoát ý; mức "đời thường" của thoại; có dùng từ lóng không?
- Điều gì người dùng **không chấp nhận**: dịch máy lộ, xưng hô lệch, sót chữ nguồn, chữ tràn bị cắt, dấu câu nguồn còn sót…
- Muốn duyệt mẫu nào trước khi chạy hàng loạt (đề xuất: 1 nhân vật ~50 câu + 1 màn menu + 1 ảnh)?
- Mức "xong" của dự án: 0 lỗi kiểm tra tự động, 0 chữ nguồn sót trên màn hình, ảnh nào bắt buộc dịch…

### F. Quyền làm sẵn
Hỏi theo bảng ở [22_TU_DONG_HOA.md](22_TU_DONG_HOA.md) mục 2 (đã có đáp án đề xuất).

## 4. Sau khi người dùng trả lời
- Ghi **mọi quyết định** vào `GHI_CHU_DU_AN.md` dạng bảng "Mục | Quyết định | Ngày".
- Quyết định đổi về sau → ghi ngày đổi và lý do, không xóa lịch sử (ví dụ: tràn khung đổi từ "không thu nhỏ" sang "thu nhỏ" sau khi thử).
- Viết `plan.md` theo [02_KE_HOACH_MAU.md](02_KE_HOACH_MAU.md), đưa người dùng duyệt.

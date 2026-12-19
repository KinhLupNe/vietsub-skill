# 01 — Quy tắc làm việc

## 1. Giao tiếp
- Luôn trả lời, báo cáo, ghi chú bằng **tiếng Việt**.
- **Ít làm phiền** ([22](22_TU_DONG_HOA.md)): câu hỏi gom một lần ở đầu dự án, có đáp án đề xuất. Trong lúc làm, việc cần người dùng quyết (phong cách, bỏ/giữ, phương án kỹ thuật) → làm theo đề xuất, ghi vào `docs/cho_duyet.md` (cột Đề xuất, cột Duyệt), **gom báo một lần cuối giai đoạn**. Không tự quyết lặng lẽ, nhưng cũng không dừng chờ.
- Chỉ dừng hỏi ngay khi gặp điểm dừng bắt buộc ([22](22_TU_DONG_HOA.md) mục 3): rủi ro hỏng game/mất dữ liệu, đổi quyết định đã chốt, việc ra bên ngoài.
- Báo kết quả thật: test chưa chạy thì nói chưa chạy; chưa vào game xem thì nói "chưa xác nhận trong game".

## 2. Kế hoạch và giai đoạn
- Có `plan.md` chia giai đoạn trước khi làm (mẫu: [02](02_KE_HOACH_MAU.md)).
- Mỗi giai đoạn có: mục tiêu, checklist `- [ ]`, điều kiện **"Xong khi"**.
- Xong giai đoạn: tick checklist trong `plan.md`, viết `docs/bao_cao/giai_doan_N.md`, viết **tổng hợp ngữ cảnh** (mẫu: [03](03_BAO_CAO_VA_NGU_CANH.md)).
- Giai đoạn bị bỏ / đổi hướng → ghi rõ trong plan ("⏭️ BỎ — ngày — lý do"), không xóa.

## 3. Không làm máy lag (BẮT BUỘC)
Bài học: một lần quét bundle dùng `cpu_count()-1` tiến trình làm máy người dùng lag nặng.

- **Tối đa 4 tiến trình**, khoảng 1/3 số nhân: `WORKERS = min(4, max(1, (os.cpu_count() or 4) // 3))`. Không bao giờ dùng `cpu_count()-1`.
- **Hạ ưu tiên** tiến trình (cả worker) xuống Below Normal:
  ```python
  def low_priority():
      try:
          import ctypes
          k = ctypes.windll.kernel32
          k.SetPriorityClass(k.GetCurrentProcess(), 0x00004000)  # BELOW_NORMAL
      except Exception:
          pass
  # ProcessPoolExecutor(max_workers=WORKERS, initializer=low_priority)
  ```
- Agent/subagent song song cũng tính là tải: không bắn quá nhiều cùng lúc.
- **Việc nặng → báo trước** (chạy gì, bao nhiêu GB/file, ước tính bao lâu) rồi chạy nền **trong giới hạn quyền làm sẵn** đã chốt ở đầu dự án. Vượt giới hạn (ví dụ trên 1 giờ, hoặc cần nhiều tiến trình hơn) mới xin phép.
- Tránh đọc thư mục khổng lồ không chứa chữ (animation, voice, video) trừ khi cần.
- Script dài phải **chạy tiếp được** từ chỗ dừng (ghi kết quả từng phần, bỏ qua phần đã xong).

## 4. Dữ liệu và an toàn
- **Không sửa file game gốc** nếu còn cách khác (plugin thay lúc chạy, pak/mod ưu tiên cao). Phải sửa thì backup file đó trước.
- **Mọi thứ vào thư mục game chỉ đi qua bộ cài** (dựng từ Giai đoạn 1, [16](16_BO_CAI_VA_GO_CAI.md) mục 0). Tool ghi vào gói `build/goi/`, không ghi thẳng vào game.
- Hỏi người dùng có bản zip game gốc chưa. Có rồi → **không backup file game**, chỉ backup dữ liệu làm việc.
- Backup dữ liệu làm việc thành `backup/VietHoa_YYYY-MM-DD_HHmm.zip` sau mỗi buổi / mỗi đợt dịch: `excel/`, `docs/`, `tools/`, `texture/` (ảnh đã sửa), `font/`, thư mục bản dịch trong game, file config đã chỉnh, `plan.md`, `GHI_CHU_DU_AN.md`. Có script một lệnh (`tools/backup.ps1`).
- Không xóa dữ liệu người dùng khi chưa hỏi. Người dùng yêu cầu bỏ hẳn một tính năng → xóa **mọi thứ liên quan** (plugin, Excel, tool, docs) như họ yêu cầu và ghi vào memory để không làm lại.
- Copy DLL plugin khi game đang chạy sẽ lỗi "file busy" → nhờ người dùng tắt game trước.

## 5. Cấu trúc thư mục dự án (đặt NGOÀI thư mục game)
Đặt cạnh thư mục game (vd `<thư mục cha>\_VietHoa_DuAn\`), **không** đặt bên trong: lúc đóng gói thư mục game đã sạch sẵn, không phải sửa đường dẫn tool hay chuyển hàng GB ([18](18_BAI_HOC_XUONG_MAU.md) mục 31).
- Đường dẫn game ghi trong `game_path.txt` (1 dòng); mọi tool đọc qua một module chung (`tools/duong_dan.py`: `VH`, `GAME`), kể cả script PowerShell build plugin/backup.
- Plugin **không** ghi file vào thư mục dự án; debug chỉ ghi qua log của mod loader.
```
_VietHoa_DuAn/
  game_path.txt           # đường dẫn thư mục game
  plan.md                 # kế hoạch, tick tiến độ
  GHI_CHU_DU_AN.md        # mọi quyết định đã chốt (đọc đầu mỗi phiên)
  QUY_TAC_DICH.md         # quy tắc dịch CHÍNH của game này
  CAP_NHAT_GAME.bat       # người dùng bấm: Excel -> gói -> cài qua bộ cài + kiểm lỗi
  installer/              # bộ cài + gỡ cài (script) + goc_manifest.tsv — dựng từ GĐ1
  build/goi/              # gói cài: cây thư mục y như trong game
  backup/  tools/  extract/ (dữ liệu thô, không sửa tay)
  excel/   docs/ (bao_cao/, nhan_vat/)  texture/  font/  build/  installer/
```
- **Một nguồn sự thật**: khi có nhiều file quy tắc, ghi rõ file nào là CHÍNH, file cũ ghi "Bản cũ — theo file X" ở đầu (đã phải làm đợt thống nhất vì van_phong.md và nhan_vat.md lệch nhau).

## 6. Quy tắc tổng quát (bộ skill này)
- Thấy điều gì có thể thành quy tắc chung cho mọi dự án → ghi vào [DE_XUAT_QUY_TAC.md](DE_XUAT_QUY_TAC.md) và **báo người dùng**. Chỉ khi được duyệt mới chép vào file quy tắc tương ứng.
- Thấy quy tắc chung **sai hoặc không hợp** với game đang làm → **nói ngay**, đề xuất ngoại lệ cho game này (ghi trong `GHI_CHU_DU_AN.md`), và đề xuất sửa quy tắc chung nếu cần.

## 7. Memory / ngữ cảnh giữa các phiên
- Đầu mỗi phiên: đọc `GHI_CHU_DU_AN.md`, `plan.md`, báo cáo giai đoạn gần nhất, file tổng hợp ngữ cảnh mới nhất.
- Phản hồi/sửa lưng của người dùng (ví dụ "dịch hết đi", "đừng làm lag máy") → lưu thành quy tắc lâu dài (memory hoặc GHI_CHU_DU_AN.md), kèm **lý do**.

## 8. Người dùng là người dùng cuối
- Người dùng theo dõi bằng **Excel** và **file .bat**, không đọc code. Mọi thứ họ cần thao tác phải có hướng dẫn tiếng Việt từng bước.
- Sau mỗi đợt dịch: chỉ đường tới file Excel và file tiến độ.
- Thông báo lỗi trong script, .bat: tiếng Việt, nói rõ phải làm gì.

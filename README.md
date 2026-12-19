# vietsub-skill

## Nó là gì
Skill cho [Claude Code](https://claude.com/claude-code) để **Việt hóa game**. Đây là bộ quy trình và kinh nghiệm Kính Lúp đúc kết từ các dự án làm thật. Claude đọc skill này rồi tự làm gần hết dự án, từ khảo sát game tới đóng gói bộ cài.

Skill hỗ trợ game tiếng Nhật, Tây Ban Nha và Anh, chạy trên Unity (đã kiểm chứng) hoặc Unreal Engine, gồm cả game 18+ (chỉ nhân vật trưởng thành).

## Nó làm được gì
- Khảo sát game, rồi trích xuất **mọi** chữ ra Excel, kể cả chữ viết cứng trong code và scene.
- Giải mã dữ liệu, tìm khóa mã hóa.
- Thêm font tiếng Việt và đưa bản dịch vào game qua plugin.
- Dịch theo tính cách từng nhân vật, có bảng xưng hô theo từng mức quan hệ.
- Vẽ lại ảnh có chữ, chống tràn khung, làm phụ đề cho voice, gắn credit.
- Tự kiểm thử trong game, rồi đóng gói thành bộ cài `.exe` kèm bộ gỡ cài.

## Giải quyết được những bài toán khó nào
- **Chữ nằm rải khắp nơi**: kịch bản, bảng dữ liệu, scene, code, chữ ghép lúc chạy, chữ trong ảnh. Skill có danh sách nơi cần quét và plugin bắt chữ còn sót lúc game chạy.
- **Dữ liệu bị mã hóa**: tìm khóa bằng cách hook lúc game tự giải mã.
- **Dịch xong mà game không hiện**: bắt buộc thử 10 câu vào game trước khi dịch hàng loạt. Bài học từ lần 51.257 câu dịch xong mà không câu nào lên màn hình.
- **Font không có dấu tiếng Việt**: thêm glyph vào atlas gốc nên chữ không vỡ, không mất viền.
- **Tràn khung, chữ bị cắt**: plugin tự thu nhỏ chữ, có ngưỡng tối thiểu, nới khung từng ô theo quy tắc. Không cắt câu.
- **Xưng hô lộn xộn** khi nhiều agent cùng dịch: dùng chung hồ sơ nhân vật, có script đếm đại từ và kiểm lỗi tự động.
- **Cài và gỡ**: mọi thứ vào game qua bộ cài, gỡ ra là sạch.

Lỗi thật đã gặp và cách tránh: [18_BAI_HOC_XUONG_MAU.md](18_BAI_HOC_XUONG_MAU.md).

## Cài đặt
Windows (PowerShell):
```powershell
git clone https://github.com/KinhLupNe/vietsub-skill.git "$env:USERPROFILE\.claude\skills\vietsub"
```
macOS / Linux:
```bash
git clone https://github.com/KinhLupNe/vietsub-skill.git ~/.claude/skills/vietsub
```
Sau đó khởi động lại Claude Code.

## Sử dụng
1. Mở Claude Code ở một thư mục dự án **nằm ngoài** thư mục game.
2. Dán prompt mẫu trong [00_PROMPT_KHOI_DONG.md](00_PROMPT_KHOI_DONG.md) (sửa đường dẫn cho đúng máy bạn).
3. Trả lời một bảng câu hỏi có sẵn đáp án đề xuất. Sau đó Claude tự lập kế hoạch và làm từng giai đoạn.

---
Tác giả: **Kính Lúp** ([Facebook](https://web.facebook.com/KinhLupNe))

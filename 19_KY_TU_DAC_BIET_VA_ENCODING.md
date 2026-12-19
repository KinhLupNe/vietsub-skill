# 19 — Ký tự đặc biệt, encoding, đặt tên file

Lỗi nhỏ nhưng làm hỏng biên dịch, xuất file, hoặc game đọc sai.

## 1. Đặt tên file / thư mục do mình tạo
- **Không dấu tiếng Việt, không khoảng trắng, không ký tự đặc biệt** (`& % # ! ' " ( ) [ ] { } ; , = + @ ~ \``): dùng `a-z A-Z 0-9 _ - .`. Ví dụ `giai_doan_7.md`, `VietHoa.Khung.dll`, `cham_san.tsv`.
- Ngoại lệ: tên file bắt buộc theo game (ví dụ ảnh thay thế trùng tên texture gốc có ký tự Nhật).
- Ký tự `@` dùng có chủ ý trong tên ảnh (`<tên>@1504x984.png`) — script phải xử lý đúng.
- Đường dẫn game có thể chứa `+`, dấu cách, chữ Nhật (ví dụ `Game+fullDLC`) → **luôn đặt đường dẫn trong ngoặc kép** trong .bat/PowerShell/bash; trong Python dùng `os.path`/`pathlib`, không ghép chuỗi tay.

## 2. Escape theo từng loại file
| Nơi | Phải escape |
|---|---|
| AutoTranslator `.txt` (`JP=VI`) | `\` → `\\`, xuống dòng → `\n`, `=` → `\=`; bỏ `\r` |
| TSV | Tab và xuống dòng trong ô → `\t`, `\n` (tự quy ước, đọc lại phải unescape) |
| CSV | Ô có `,` `"` xuống dòng → bọc `"…"`, `"` → `""` |
| JSON | Dùng thư viện (`json.dumps(ensure_ascii=False)`), không ghép chuỗi tay |
| C# string | `\` `"` `\n`; dùng verbatim `@"…"` cho đường dẫn |
| Regex | Escape ký tự đặc biệt trong câu gốc (`re.escape`) trước khi chèn nhóm `(.+)` |
| PowerShell | `$` và backtick trong chuỗi `"…"` bị hiểu là biến/escape → dùng `'…'` |
| Batch `.bat` | `%` → `%%`; `!` khi bật delayed expansion; `^ & | < >` |

- **`\n` trong câu gốc**: có câu chứa `\n` là ký tự xuống dòng thật, có câu là 2 ký tự `\` `n` theo chữ → kiểm tra từng nguồn, giữ đúng dạng khi ghi lại.
- So sánh khóa sau khi escape → phải unescape trước (đã gặp báo trùng giả do `\=`).

## 3. Encoding
- Mọi file văn bản do mình tạo: **UTF-8**. File AutoTranslator: UTF-8 (có BOM cũng được). Python: `open(..., encoding="utf-8")` luôn ghi rõ; đọc file của người dùng có thể dính BOM → `utf-8-sig`.
- Console Windows: `.bat` đầu file `chcp 65001 >nul`; Python in tiếng Việt: `PYTHONIOENCODING=utf-8` hoặc `sys.stdout.reconfigure(encoding="utf-8")`.
- PowerShell 5 đọc file không BOM là ANSI → dùng `-Encoding UTF8` hoặc PowerShell 7.
- Game Nhật cũ có thể dùng **Shift-JIS (cp932)** cho text/CSV → đọc đúng encoding, ghi lại cùng encoding nếu game yêu cầu (tiếng Việt không mã hóa được trong Shift-JIS → phải đổi cách đưa vào, ví dụ thay lúc chạy).
- Chuỗi trong binary: biết rõ dạng lưu (đã gặp: `int32 -(số byte+1)`, `int32 số ký tự UTF-16`, rồi byte UTF-8) — ghi lại phải tính lại độ dài theo **byte UTF-8 và số ký tự UTF-16** của chữ Việt.
- Unicode tổ hợp vs dựng sẵn: chữ Việt phải ở dạng **dựng sẵn (NFC)** — font/atlas thường chỉ có glyph dựng sẵn. Chuẩn hóa `unicodedata.normalize("NFC", s)` khi xuất.

## 4. Ký tự trong bản dịch
- Toàn khổ (！？：　０-９Ａ-Ｚ) → thường; giữ （） và 「」 theo quy tắc.
- "..." → "…" (một ký tự) theo quy tắc dự án.
- Dấu nối UI " – " (U+2013).
- Kiểm tra font có các ký tự đặc biệt mình dùng (“ ” – … ♪).

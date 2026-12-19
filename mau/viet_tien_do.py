# MẪU (từ dự án Unity Mono VN 18+, 2026-12-01). Chép vào <dự án>/tools/, chỉnh: tên nhóm/nhân vật (ten_viet), danh sách Excel ngoài kịch bản (khac).
# Yêu cầu: tools/duong_dan.py có VH, EXTRACT; Excel theo cột chuẩn 08 (Tiếng Việt, Trạng thái); plan.md tiêu đề "## Giai đoạn N — … ✅/⏳/⏭️".
# Sinh file tiến độ cho NGƯỜI DÙNG đọc: <dự án>\TIEN_DO.md (tự chạy sau mỗi lần nạp bản dịch / bấm CAP_NHAT_GAME.bat)
# Nguồn sự thật: Excel (đã dịch / bỏ qua) + thư mục việc extract\dich (đang dịch) + extract\dich\_dang_giao.txt (nhóm đã giao agent).
import re, datetime, collections
from openpyxl import load_workbook
from duong_dan import VH, EXTRACT

DICH = EXTRACT / "dich"
TT_XONG = ("Đã dịch", "Đã duyệt", "Cần xem lại")
TT_BO = ("Bỏ qua", "Bỏ qua?")

def dem(path, sheet=None):
    wb = load_workbook(path, read_only=True)
    ws = wb[sheet] if sheet else wb.worksheets[0]
    it = ws.iter_rows(values_only=True); head = list(next(it))
    ivi, itt = head.index("Tiếng Việt"), head.index("Trạng thái")
    c = collections.Counter()
    for r in it:
        if not any(x is not None for x in r): continue
        tt = r[itt]; co_vi = r[ivi] not in (None, "")
        if tt in TT_BO and not co_vi: c["bo"] += 1
        else:
            c["can"] += 1
            if co_vi: c["xong"] += 1
            if tt == "Cần xem lại": c["xem_lai"] += 1
    return c

def dang_giao():
    f = DICH / "_dang_giao.txt"
    if not f.exists(): return set()
    return {l.split("#")[0].strip() for l in f.read_text(encoding="utf-8").splitlines() if l.split("#")[0].strip()}

def thanh(p, n=20):
    k = round(p / 100 * n); return "█" * k + "░" * (n - k)

def ten_viet(stem):
    """00_Kase_Manaka → Kase Manaka; chung_00_op → nhóm chung"""
    m = re.match(r'^(\d\d)_(.+)$', stem)
    if m: return m.group(2).replace("_", " ")
    return {"chung_00_op": "Chung — mở đầu", "chung_01_ed": "Chung — kết thúc chung", "chung_03_ev": "Chung — sự kiện",
            "chung_sys": "Chung — câu hệ thống (bị bắt, dàn xếp)", "chung_anketo": "Chung — khảo sát người chơi",
            "chung_50_ap_dac_biet": "Chung — cảnh đặc biệt (Shigure, Hikari, Akina, Mei, Toki)"}.get(stem, stem)

def trang_thai(c, ten_nhom, giao):
    if c["can"] == 0: return "⛔ Không dịch"
    if c["xong"] >= c["can"]: return "✅ Xong"
    d = DICH / ten_nhom
    if ten_nhom in giao or (d.exists() and any(d.glob("p*.out.tsv"))): return "⏳ Đang dịch"
    return "⬜ Chưa bắt đầu"

rows = []; tong = collections.Counter(); giao = dang_giao()
for p in sorted((VH / "excel/kich_ban").glob("*.xlsx")):
    if p.name.startswith("~$"): continue
    c = dem(p); tong.update(c)
    rows.append((ten_viet(p.stem), p.stem, c, trang_thai(c, p.stem, giao)))
khac = []
for ten, path, sheet, nhom in (("Chữ hệ thống (SystemText: menu, tên ga, vật phẩm, kỹ năng…)", "he_thong.xlsx", "SystemText", "_systemtext"),
                               ("Bài đăng TheX", "he_thong.xlsx", "TheX", "_thex"),
                               ("Giao diện (nút, nhãn, chữ trong code)", "giao_dien.xlsx", None, "_giao_dien"),
                               ("Tên người nói", "ten.xlsx", None, "_ten")):
    c = dem(VH / "excel" / path, sheet); tong.update(c)
    khac.append((ten, nhom, c, trang_thai(c, nhom, giao)))

pt = 100 * tong["xong"] / tong["can"] if tong["can"] else 100
so = lambda n: f"{n:,}".replace(",", ".")
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
L = [f"# Tiến độ Việt hóa", "", f"_Tự cập nhật lúc {now} — đừng sửa tay (sinh bởi `tools/viet_tien_do.py`)._", "",
     f"## Tổng: {so(tong['xong'])} / {so(tong['can'])} dòng ({pt:.1f}%)", "", f"`{thanh(pt, 30)}`", "",
     f"- Không dịch (ranh giới nội dung + chuỗi nội bộ không hiện màn hình, xem `docs/PHAN_KHONG_DICH.md`): {so(tong['bo'])} dòng",
     f"- Câu đánh dấu **Cần xem lại** (sẽ soát ở lượt sau): {tong['xem_lai']}", ""]
dem_tt = collections.Counter(r[3] for r in rows)
L += [f"## Kịch bản theo nhân vật — {dem_tt['✅ Xong']} xong · {dem_tt['⏳ Đang dịch']} đang dịch · {dem_tt['⬜ Chưa bắt đầu']} chưa bắt đầu", "",
      "| Nhân vật / nhóm | Đã dịch | Tổng | % | Trạng thái |", "|---|---:|---:|---|---|"]
for ten, stem, c, tt in rows:
    p = 100 * c["xong"] / c["can"] if c["can"] else 0
    L.append(f"| {ten} | {c['xong']} | {c['can']} | `{thanh(p, 10)}` {p:.0f}% | {tt} |" if c["can"] else f"| {ten} | — | — | — | {tt} |")
L += ["", "## Ngoài kịch bản", "", "| Phần | Đã dịch | Tổng | % | Trạng thái |", "|---|---:|---:|---|---|"]
for ten, nhom, c, tt in khac:
    p = 100 * c["xong"] / c["can"] if c["can"] else 0
    L.append(f"| {ten} | {c['xong']} | {c['can']} | `{thanh(p, 10)}` {p:.0f}% | {tt} |")

# các giai đoạn trong plan.md (dòng tiêu đề "## Giai đoạn N — …")
plan = (VH / "plan.md").read_text(encoding="utf-8") if (VH / "plan.md").exists() else ""
gd = re.findall(r'^## (Giai đoạn \d+ — [^\n]*)', plan, re.M)
if gd:
    L += ["", "## Các giai đoạn (theo `plan.md`)", ""]
    for g in gd:
        dau = next((k for k in ("✅", "⏳", "⏭️") if k in g), "⬜")
        L.append(f"- {dau} " + re.sub(r"\s*(✅|⏳|⏭️)", "", g).strip())
L += ["", "## Bạn có thể xem ở đâu", "",
      "- Bản dịch từng câu: `excel/kich_ban/<nhân vật>.xlsx`, `excel/he_thong.xlsx`, `excel/giao_dien.xlsx`, `excel/ten.xlsx`",
      "- Đưa bản dịch vào game: bấm `CAP_NHAT_GAME.bat`",
      "- Quyết định đã chốt: `GHI_CHU_DU_AN.md` · Quy tắc dịch: `QUY_TAC_DICH.md` · Báo cáo: `docs/bao_cao/`"]
(VH / "TIEN_DO.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"TIEN_DO.md: {tong['xong']}/{tong['can']} ({pt:.1f}%)")

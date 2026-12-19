# Quét bản dịch theo bảng dấu câu / quy tắc chung của skill (09 §4, §7; 08 §3). Chỉ đọc Excel, không sửa.
# Dùng: python kiem_quy_tac.py [--chi-tiet N]
import re, sys, glob, collections
import openpyxl
from duong_dan import VH
sys.stdout.reconfigure(encoding="utf-8")
N = int(sys.argv[sys.argv.index("--chi-tiet") + 1]) if "--chi-tiet" in sys.argv else 3
JP = re.compile(r"[぀-ヿ一-鿿]")
TAG = re.compile(r"\[[^\]]*\]")
KT = {
    "ba chấm ASCII (...)":        lambda jp, vi, ui: "..." in vi and "..." not in jp,
    "trường âm ō/ū":              lambda jp, vi, ui: bool(re.search(r"[ōūŌŪ]", vi)),
    "dấu câu Nhật 、。：；":        lambda jp, vi, ui: bool(re.search(r"[、。：；]", TAG.sub("", vi))),
    "toàn khổ ！？":               lambda jp, vi, ui: bool(re.search(r"[！？]", TAG.sub("", vi))),
    "số/chữ/cách toàn khổ":       lambda jp, vi, ui: bool(re.search(r"[０-９Ａ-Ｚａ-ｚ　]", TAG.sub("", vi))),
    "『』 giữa câu (thoại)":        lambda jp, vi, ui: (not ui) and "『" in vi and not (vi.lstrip("「").startswith("『") and vi.rstrip("」").endswith("』")),
    "「」 trong giao diện":         lambda jp, vi, ui: ui and ("「" in vi or "」" in vi),
    "（） trong giao diện":         lambda jp, vi, ui: ui and ("（" in vi or "）" in vi),
    "còn chữ Nhật":               lambda jp, vi, ui: bool(JP.search(TAG.sub("", vi))),
    "dấu nối ' - ' (nên ' – ')":  lambda jp, vi, ui: " - " in vi,
    "khoảng trắng thừa 2 cách":   lambda jp, vi, ui: "  " in vi.strip(),
    "UI không viết hoa chữ đầu":  lambda jp, vi, ui: ui and bool(re.match(r"[a-zàáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", vi)),
}
dem = collections.Counter(); vd = collections.defaultdict(list)
files = sorted(glob.glob(str(VH / "excel/kich_ban/*.xlsx"))) + [str(VH / "excel" / f) for f in ("he_thong.xlsx", "giao_dien.xlsx", "ten.xlsx")]
for p in files:
    ten = p.replace("\\", "/").split("/")[-1]
    ui = ten in ("giao_dien.xlsx", "ten.xlsx")
    for ws in openpyxl.load_workbook(p, read_only=True).worksheets:
        it = ws.iter_rows(values_only=True); h = list(next(it))
        if "Tiếng Việt" not in h: continue
        ik, ijp, ivi = h.index("Khóa"), h.index("Tiếng Nhật"), h.index("Tiếng Việt")
        la_ui = ui or (ten == "he_thong.xlsx" and ws.title == "SystemText")
        for r in it:
            vi = r[ivi]
            if not isinstance(vi, str) or not vi.strip(): continue
            jp = str(r[ijp] or "")
            for k, f in KT.items():
                try:
                    if f(jp, vi, la_ui):
                        dem[k] += 1
                        if len(vd[k]) < N: vd[k].append(f"{ten}|{r[ik]}: {vi[:90]}")
                except Exception: pass
for k in KT:
    print(f"{dem[k]:6d}  {k}")
    for x in vd[k]: print("        ", x)

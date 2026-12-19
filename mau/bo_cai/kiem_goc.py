# So thư mục game với installer/goc_manifest.tsv (bỏ qua savedata).
# Dùng: python kiem_goc.py            → sau khi GỠ: phải khớp hoàn toàn (không thừa, không thiếu, không đổi)
#       python kiem_goc.py --da-cai   → khi ĐANG CÀI: file gốc không bị đổi/mất; liệt kê phần thêm (phải khớp manifest bộ cài)
import sys, os
from duong_dan import VH, GAME

goc = {}
for l in open(VH / "installer/goc_manifest.tsv", encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    p, s, t = l.rstrip("\n").split("\t"); goc[p] = (int(s), round(float(t), 3))
hien = {}
for r, ds, fs in os.walk(GAME):
    rel = os.path.relpath(r, GAME).replace("\\", "/")
    if rel == "savedata" or rel.startswith("savedata/"): continue
    for f in fs:
        p = f if rel == "." else f"{rel}/{f}"
        st = os.stat(os.path.join(r, f)); hien[p] = (st.st_size, round(st.st_mtime, 3))
doi = [p for p in goc if p in hien and (hien[p][0] != goc[p][0] or abs(hien[p][1] - goc[p][1]) > 0.01)]
mat = [p for p in goc if p not in hien]
them = sorted(p for p in hien if p not in goc)
print(f"File gốc: {len(goc)} · bị đổi: {len(doi)} · bị mất: {len(mat)} · thêm: {len(them)}")
for x in doi[:20]: print("  ĐỔI", x)
for x in mat[:20]: print("  MẤT", x)
if "--da-cai" in sys.argv:
    man = set()
    mp = GAME / "_VietHoa/manifest.tsv"
    if mp.exists():
        for l in open(mp, encoding="utf-8"):
            if l.startswith("#") or not l.strip(): continue
            loai, p = l.rstrip("\n").split("\t"); man.add(p.replace("\\", "/"))
    thu_muc = {p for p in man if not any(q.startswith(p + "/") for q in [])}
    ngoai = [p for p in them if p not in man and not any(p.startswith(d + "/") for d in man) and not p.startswith("_VietHoa/")]
    print(f"Thêm ngoài manifest bộ cài (sinh lúc chạy, nằm ngoài thư mục bộ cài tạo): {len(ngoai)}")
    for x in ngoai[:20]: print("  NGOÀI", x)
    sys.exit(1 if doi or mat or ngoai else 0)
for x in them[:20]: print("  THỪA", x)
sys.exit(1 if doi or mat or them else 0)

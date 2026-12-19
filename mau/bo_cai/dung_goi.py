# Dựng gói cài build/goi/ = cây thư mục y như sẽ nằm trong thư mục game.
# Dùng: python dung_goi.py [--che-do dev|release]
# Phần dữ liệu (BepInEx/VietHoa, BepInEx/Translation) do xuat.py ghi sẵn vào gói; script này thêm
# mod loader, AutoTranslator, plugin, config, bộ gỡ cài. KHÔNG ghi gì vào thư mục game — cài bằng installer\CaiDat.ps1.
import argparse, shutil, zipfile, sys
from pathlib import Path
from duong_dan import VH

KHO = Path(r"D:\Viethoa\CongCu")
BEPINEX_ZIP = KHO / "BepInEx/BepInEx_win_x64_5.4.23.6.zip"
AT_ZIP = KHO / "XUnity.AutoTranslator/XUnity.AutoTranslator-BepInEx-5.6.3.1.zip"
GOI = VH / "build/goi"

ap = argparse.ArgumentParser(); ap.add_argument("--che-do", default="dev", choices=["dev", "release"])
a = ap.parse_args()

def giai_nen(zp, loc):
    with zipfile.ZipFile(zp) as z:
        for i in z.infolist():
            ten = i.filename.replace("\\", "/")
            if i.is_dir() or not loc(ten): continue
            dich = GOI / ten; dich.parent.mkdir(parents=True, exist_ok=True)
            with z.open(i) as s, open(dich, "wb") as d: shutil.copyfileobj(s, d)

# phần tĩnh: dựng lại từ đầu mỗi lần (dữ liệu bản dịch của xuat.py giữ nguyên)
for p in ["winhttp.dll", "doorstop_config.ini", ".doorstop_version", "changelog.txt",
          "BepInEx/core", "BepInEx/plugins", "BepInEx/config", "GoCaiDat_VietHoa.bat", "_VietHoa"]:
    q = GOI / p
    if q.is_dir(): shutil.rmtree(q)
    elif q.exists(): q.unlink()

giai_nen(BEPINEX_ZIP, lambda t: True)
giai_nen(AT_ZIP, lambda t: t.startswith("BepInEx/") and "/Translators/" not in t)

plugin = VH / "build/plugins/VietHoa.Core.dll"
if not plugin.exists(): sys.exit("!! Chưa build plugin: chạy plugin_src\\build.ps1")
(GOI / "BepInEx/plugins/VietHoa").mkdir(parents=True, exist_ok=True)
shutil.copy2(plugin, GOI / "BepInEx/plugins/VietHoa")

cfg = VH / "installer/config" / a.che_do
if not cfg.is_dir(): sys.exit(f"!! Thiếu {cfg}")
shutil.copytree(cfg, GOI / "BepInEx/config")

# bộ gỡ cài đi kèm trong game
(GOI / "_VietHoa").mkdir()
shutil.copy2(VH / "installer/GoCaiDat.ps1", GOI / "_VietHoa/GoCaiDat.ps1")
shutil.copy2(VH / "installer/GoCaiDat_VietHoa.bat", GOI / "GoCaiDat_VietHoa.bat")
(GOI / "_VietHoa/che_do.txt").write_text(a.che_do, encoding="utf-8")

if not (GOI / "BepInEx/VietHoa/systemtext.tsv").exists():
    sys.exit("!! Gói chưa có dữ liệu bản dịch: chạy tools\\xuat.py trước")
n = sum(1 for f in GOI.rglob("*") if f.is_file())
print(f"Gói {a.che_do}: {GOI} — {n} file")

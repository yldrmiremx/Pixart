"""Kişisel portre veya ağ bağlantısı gerektirmeyen doğrulama."""
import json
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
defter = json.loads(Path("Pixart-3D.ipynb").read_text(encoding="utf8"))
for hucre in defter["cells"]:
    if hucre["cell_type"] == "code":
        kod = "".join(hucre["source"])
        exec(kod.split("display(w.VBox")[0])
assert "window.pixartProfile=null;" not in sayfa(ayar)
for bozuk in [dict(ayar, eyes=True), dict(ayar, eyes=130), {}, dict(ayar, size=0)]:
    try:
        sayfa(bozuk)
    except ValueError:
        continue
    raise AssertionError("Geçersiz ayar kabul edildi.")
for veri in [b"", b"gecersiz"]:
    try:
        olc(veri)
    except ValueError:
        continue
    raise AssertionError("Geçersiz görüntü kabul edildi.")
print("Örnek profil, dört hatalı profil ve iki hatalı görüntü kontrolü geçti.")

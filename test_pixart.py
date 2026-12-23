"""İki örnek fotoğrafın yollarını vererek çalıştırın. Kamera açılmaz."""
import sys, datetime
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import product
from unittest.mock import patch, Mock
import xml.etree.ElementTree as ET
import numpy as np
import cv2 as cv
import pixart_anime as art
from atolye import atolye

def test(a, b):
    rgb = art.oku(a)
    p, q = art.olc(rgb), art.olc(art.oku(b))
    for key in ("boy","jaw","eyes","kas","burun","dudak","mouth","smile"):
        print(key, round(p[key],3), round(q[key],3))
        assert p[key] != q[key]
    assert p["skin"] != q["skin"] and p["hair"] != q["hair"]
    for im in (np.zeros((320,320,3), np.uint8),np.hstack([rgb[35:195,145:300]]*2)):
        try:
            art.olc(im)
        except ValueError as err:
            assert "Tek bir" in str(err)
        else:
            raise AssertionError("Geçersiz yüz sayısı")
    stiller = product(art.TEMALAR,art.SACLAR,[True,False],[True,False],
                      ["Kadın","Erkek"],["Düz","Dalgalı","Kıvırcık"],[True,False],[True,False])
    farkli = set()
    for stil in stiller:
        svg = art.ciz(p,*stil)
        ET.fromstring(svg)
        farkli.add(svg)
    assert len(farkli)==1728, len(farkli)
    panel = atolye()
    cek, sec, don = panel.children[1].children
    sol, sag = panel.children[3].children
    foto, resim = sol.children[-1], sag.children[-1]
    for content in (a,b):
        sec.value = (dict(last_modified=datetime.datetime.now(),name='portre.jpg',size=len(content),type='image/jpeg',content=memoryview(content)),)
        assert bytes(foto.value).startswith(b'\x89PNG'), panel.children[2].value
    assert bytes(resim.value).decode()==art.ciz(q,uzun=q.get("sac_uzun",True))
    eski = bytes(resim.value)
    sec.value = (dict(last_modified=datetime.datetime.now(),name='x.png',size=1,type='image/png',content=memoryview(b'x')),)
    assert bytes(resim.value)==eski and "korundu" in panel.children[2].value
    cap=Mock()
    cap.read.return_value=(True,cv.cvtColor(rgb,cv.COLOR_RGB2BGR))
    with patch.object(cv,'VideoCapture',return_value=cap):
        cek.click()
        assert bytes(resim.value).decode()==art.ciz(p,uzun=p.get("sac_uzun",True))
        cap.release.assert_called_once()
        cap.isOpened.return_value=False
        cek.click()
        assert "korundu" in panel.children[2].value and cap.release.call_count==2
    gorunum, stil, boy, tema = panel.children[6].children[0].children
    for mod in ("Mini beden", "Portre"):
        gorunum.value = mod
        boy.value = "Saçsız"
        sonuc = bytes(resim.value).decode()
        ET.fromstring(sonuc)
        assert "M126 256" not in sonuc and "M108 182" not in sonuc
        assert ('cy="447"' in sonuc) == (mod=="Mini beden")
        boy.value = "Kısa"
        assert "M126 256" in bytes(resim.value).decode()
    gorunum.index = boy.index = 0
    stil.index=1
    assert bytes(resim.value).decode()==art.ciz(p,stil="Erkek")
    cwd=Path.cwd()
    with TemporaryDirectory(dir=cwd) as tmp:
        try:
            os.chdir(tmp)
            nokta = panel.children[5].children[0]
            once = bytes(foto.value)
            nokta.value=True
            assert bytes(foto.value)!=once and "Ten" in panel.children[5].children[1].value
            nokta.value=False
            assert bytes(foto.value)==once
            for grup in panel.children[7].children:
                for ayar in grup.children[:2]:
                    eski_svg=bytes(resim.value)
                    if hasattr(ayar,"index"):
                        ayar.index=1
                    else:
                        ayar.value="#e81122"
                    assert bytes(resim.value)!=eski_svg
            panel.children[8].children[1].click()
            assert cv.imread(str(next(Path('.').glob('*.png')))).shape==(960,960,3)
            panel.children[8].children[0].click()
            assert next(Path('.').glob('*.svg')).read_bytes()==bytes(resim.value)
        finally:
            os.chdir(cwd)
    don.click()
    assert not foto.value and bytes(resim.value).decode()==art.ciz(art.ORNEK)
    print("PASS 1728")

if __name__=="__main__":
    # Çift yüz testi, astronaut.png içindeki yüzün konumunu kullanır.
    paketler = Path.home() / "anaconda3" / "Lib" / "site-packages"
    yollar = sys.argv[1:] or [paketler / "skimage/data/astronaut.png",
                              paketler / "matplotlib/mpl-data/sample_data/grace_hopper.jpg"]
    test(Path(yollar[0]).read_bytes(), Path(yollar[1]).read_bytes())


"""Jupyter ve VS Code için Pixart denetimleri."""
from datetime import datetime
from pathlib import Path
from html import escape
import cv2 as cv
import ipywidgets as w
from IPython.display import display, FileLink, clear_output
import pixart_anime as art


def onizleme(rgb):
    # Gösterim için oranı koru, fotoğrafın kenarlarını kesme.
    h, en = rgb.shape[:2]
    k = min(1, 800/max(h,en))
    kucuk = cv.resize(rgb, (max(1,round(en*k)), max(1,round(h*k))), interpolation=cv.INTER_AREA)
    ok, veri = cv.imencode(".png", cv.cvtColor(kucuk, cv.COLOR_RGB2BGR))
    if not ok:
        raise ValueError("Önizleme oluşturulamadı.")
    return veri.tobytes()


def atolye():
    profil = art.ORNEK.copy()
    baslik = w.HTML("""<div style="background:#201c3c;color:white;padding:16px 22px;border-radius:15px">
      <span style="letter-spacing:4px;color:#76edda;font-weight:700">PIXART</span>
      <span style="font-size:19px;margin-left:16px">Anime atölyesi</span>
      <div style="color:#dfdaf7;margin-top:6px">Önden çekilmiş tek kişilik bir portre seç veya kameraya bak.</div></div>""")
    cek = w.Button(description="Kameradan çek", icon="camera", button_style="primary")
    sec = w.FileUpload(accept=".jpg,.jpeg,.png", multiple=False, description="Fotoğraf seç")
    sifirla = w.Button(description="Örneğe dön", icon="undo")
    kaydet = w.Button(description="SVG kaydet", button_style="success", icon="download")
    stil = w.ToggleButtons(options=["Kadın","Erkek"], description="Karakter")
    tema = w.Dropdown(options=list(art.TEMALAR), description="Tema")
    sac = w.Dropdown(options=list(art.SACLAR), description="Saç rengi")
    from cizim import MODELLER
    yuz_tipi = w.Dropdown(options=["Otomatik","Oval","Yuvarlak","Uzun","Köşeli"],description="Yüz şekli")
    model = w.Dropdown(options=MODELLER[stil.value], description="Saç modeli")
    uzun = w.Dropdown(options=["Uzun","Kısa","Saçsız"], description="Saç boyu")
    gorunum = w.ToggleButtons(options=["Mini beden","Portre"], description="Görünüm")
    doku = w.Dropdown(options=["Düz","Dalgalı","Kıvırcık"], description="Saç tipi")
    gozluk, sakal, biyik = [w.Checkbox(description=ad, indent=False,
                           layout=w.Layout(width="96px")) for ad in ("Gözlük","Sakal","Bıyık")]
    gozler = {"Otomatik":None, "Kahverengi":"#905331", "Mavi":"#3187dc", "Yeşil":"#30996b", "Ela":"#ac913d"}
    iris = w.Dropdown(options=list(gozler), description="Göz rengi")
    kiyafet = w.Dropdown(options=["Kapüşonlu","Tişört","Gömlek"], description="Kıyafet")
    kumas = w.ColorPicker(value="#433674", description="Kumaş", concise=True)
    tema_kumas = w.Checkbox(value=True, description="Otomatik kumaş rengi", indent=False)
    aksesuar = w.Dropdown(options=["Yok","Yıldız toka","Kulaklık"], description="Aksesuar")
    noktalar = w.Checkbox(description="Yüz noktalarını göster", indent=False)
    analiz = w.HTML()
    png = w.Button(description="PNG kaydet", icon="download", button_style="primary")
    import analiz as olcum, subprocess, sys, json
    vucut = {}
    tam = w.FileUpload(accept=".jpg,.jpeg,.png", description="Tam boy seç")
    temizle = w.Button(description="Bedeni sıfırla")
    poz = w.Image(format="png", layout=w.Layout(width="190px"))
    rapor = w.HTML()
    from dost import TURLER
    hayvan = w.Dropdown(options=TURLER,description="Dostum")
    kurk = w.ColorPicker(value="#eead6e",description="Renk",concise=True)
    dost = w.FileUpload(accept=".jpg,.jpeg,.png",description="Dost fotoğrafı")
    baslat = w.Button(description="Maskotu aç",button_style="success")
    bilgi2 = w.HTML()
    surec = None
    orijinal = b""
    durum, bilgi = w.HTML(), w.HTML()
    foto = w.Image(format="png", layout=w.Layout(width="100%",height="310px",object_fit="contain"))
    resim = w.Image(format="svg+xml", layout=w.Layout(width="100%",height="310px",object_fit="contain"))
    bos = w.HTML("""<div style="background:#f0eefb;color:#493f71;border-radius:14px;height:310px;
        display:grid;place-content:center;text-align:center"><b>Fotoğrafın burada görünecek</b>
        JPG veya PNG · En fazla 15 MB</div>""")
    link = w.Output()

    def yenile(*_):
        # Stil değişince yüzü tekrar analiz etmeye gerek yok.
        sacsiz = uzun.value == "Saçsız"
        if model.options != tuple(MODELLER[stil.value]):
            model.options = MODELLER[stil.value]
            model.index = 0
        sac.disabled = doku.disabled = model.disabled = sacsiz
        if model.value=="Kısa kesim" and uzun.value=="Uzun":
            uzun.value="Kısa"
        secimler = dict(profil, dost=hayvan.value, kurk=kurk.value, model=model.value or "Klasik", vucut=vucut, mini=gorunum.value=="Mini beden", sacsiz=sacsiz, iris=gozler[iris.value], kiyafet=kiyafet.value,
                        kumas=None if tema_kumas.value else kumas.value, aksesuar=aksesuar.value)
        if yuz_tipi.index:
            secimler["sekil"]=yuz_tipi.value
        svg = art.ciz(secimler, tema.value, sac.value, uzun.value=="Uzun", gozluk.value,
                      stil.value, doku.value, sakal.value, biyik.value)
        resim.value = svg.encode()
        link.clear_output()
        bilgi.value = (f"<b>Yüz</b> · {secimler['sekil']} &nbsp; | &nbsp; "
                       f"<b>Boy / en</b> · {profil.get('yuz_orani','—')} &nbsp; | &nbsp; "
                       f"<b>Göz açıklığı</b> · {profil['aciklik']:.2f} / 1")

    def incele(*_):
        # İşaretleri sadece önizlemeye ekle. Orijinal fotoğraf aynı kalır.
        foto.value = orijinal
        analiz.value = ""
        if not orijinal:
            return
        if noktalar.value:
            kare = art.oku(orijinal)
            h, en = kare.shape[:2]
            for x,y in profil["noktalar"]:
                merkez = (round(x*en), round(y*h))
                cv.circle(kare, merkez, 2, (20,25,54), -1)
                cv.circle(kare, merkez, 1, (80,255,209), -1)
            foto.value = onizleme(kare)
        for ad,key in [("Ten","skin"),("Saç tahmini","hair")]:
            if key=="hair" and not profil["tahmin"]:
                analiz.value += "Saç örneği bulunamadı."
                continue
            kod = "#%02X%02X%02X" % tuple(map(int,profil[key]))
            analiz.value += f'<span style="color:{kod};font-size:20px">■</span> {ad} {kod} &nbsp; '

    def tam_boy(kaynak):
        if kaynak is temizle:
            vucut.clear()
            poz.value=b""
            rapor.value=""
            yenile()
            return
        if not tam.value: return
        rapor.value="İskelet ölçülüyor…"
        try:
            oranlar,kare=olcum.beden(art.oku(tam.value[0]["content"]))
            poz.value=onizleme(kare)
            vucut.clear()
            vucut.update(oranlar)
            tema_kumas.value=True
            gorunum.index=0
            rapor.value=("Gövdeye göre omuz {omuz:.2f} · kol {kol:.2f} · bacak {bacak:.2f}"
                         "<br>Üst {ust} · Alt {alt}").format(**oranlar)
            yenile()
        except Exception as hata:
            rapor.value=escape(str(hata))
        finally:
            tam.value=()

    def dost_renk(*_):
        if not dost.value: return
        try:
            import numpy as np
            a=art.oku(dost.value[0]["content"])
            h,en=a.shape[:2]
            kurk.value=olcum.kod(np.median(a[h//3:2*h//3,en//3:2*en//3],axis=(0,1)))
            bilgi2.value="Ortadaki renk alındı. Hayvan türünü seç."
        except Exception as hata:
            bilgi2.value=escape(str(hata))
        finally:
            dost.value=()

    def ac(_):
        nonlocal surec
        if surec and surec.poll() is None:
            bilgi2.value="Önce açık maskota sağ tıklayıp Kapat seç."
            return
        gorunum.index=0
        from importlib.util import find_spec
        py=Path(sys.executable) if find_spec("PySide6") else Path.home()/"anaconda3/python.exe"
        try:
            surec=subprocess.Popen([str(py),str(Path(__file__).with_name("maskot.py"))],
                                    stdin=subprocess.PIPE,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
            surec.stdin.write(json.dumps([bytes(resim.value).decode(),hayvan.value,kurk.value]).encode())
            surec.stdin.close()
            bilgi2.value="Çift tıkla sevindir · Sağ tıkla hareket, boyut veya alarm seç."
        except OSError as hata:
            bilgi2.value=escape(str(hata))

    tam.observe(tam_boy,names="value")
    temizle.on_click(tam_boy)
    dost.observe(dost_renk,names="value")
    baslat.on_click(ac)

    def olustur(kaynak):
        nonlocal profil, orijinal
        if isinstance(kaynak, dict) and not sec.value:
            return
        cek.disabled = sec.disabled = True
        durum.value = "İşleniyor…"
        try:
            if kaynak is sifirla:
                profil = art.ORNEK.copy()
                tam_boy(temizle)
                hayvan.index=0
                kurk.value="#eead6e"
                bilgi2.value=""
                orijinal = b""
                noktalar.value = False
                kumas.value = "#433674"
                tema_kumas.value = True
                foto.layout.display, bos.layout.display = "none", "block"
                for ayar in (tema, sac, stil, uzun, doku, iris, kiyafet, aksesuar, gorunum, model, yuz_tipi):
                    ayar.index = 0
                gozluk.value = sakal.value = biyik.value = False
                durum.value = "Örnek karakter · Kamera kapalı"
            else:
                rgb = art.kamera() if kaynak is cek else art.oku(sec.value[0]["content"])
                yeni = art.olc(rgb)
                orijinal = onizleme(rgb)
                profil = yeni
                yuz_tipi.index=0
                if "sac_uzun" in profil and uzun.value!="Saçsız":
                    if profil["sac_uzun"] and model.value=="Kısa kesim":
                        model.index=0
                    uzun.index=0 if profil["sac_uzun"] else 1
                foto.layout.display, bos.layout.display = "block", "none"
                sac.index = 0
                durum.value = ("Portre hazır. Saç rengi tahminidir." if profil["tahmin"]
                               else "Saç örneği alınamadı. Saç rengini kendin seçebilirsin.")
                if "sac_uzun" not in profil:
                    durum.value += " Saç boyu belirsiz, elle seçebilirsin."
            incele()
            yenile()
        except Exception as hata:
            durum.value = "Önceki görüntü korundu. " + escape(str(hata))
        finally:
            if sec.value:
                sec.value = ()
            cek.disabled = sec.disabled = False

    def yaz(dugme):
        ad = "Pixart-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f") + (".png" if dugme is png else ".svg")
        with link:
            clear_output(wait=True)
            try:
                veri = bytes(resim.value)
                if dugme is png:
                    from png_kayit import donustur
                    veri = donustur(veri)
                with open(ad, "xb") as dosya:
                    dosya.write(veri)
                display(FileLink(ad))
            except (OSError, RuntimeError) as hata:
                print("Kayıt yapılamadı.", hata)

    cek.on_click(olustur)
    sec.observe(olustur, names="value")
    sifirla.on_click(olustur)
    kaydet.on_click(yaz)
    png.on_click(yaz)
    kumas.observe(lambda _: setattr(tema_kumas, "value", False), names="value")
    noktalar.observe(incele, names="value")
    for ayar in (stil, tema, sac, uzun, doku, gozluk, sakal, biyik, iris, kiyafet, kumas, aksesuar, tema_kumas, gorunum, model, hayvan, kurk, yuz_tipi):
        ayar.observe(yenile, names="value")
    olustur(sifirla)

    # Dar pencerelerde kartlar alt alta geçer.
    satir = w.Layout(display="flex",flex_flow="row wrap",align_items="center")
    kart = w.Layout(flex="1 1 285px",padding="6px")
    sol = w.VBox([w.HTML("<b>01 &nbsp; / &nbsp; Fotoğraf</b>"),bos,foto],layout=kart)
    sag = w.VBox([w.HTML("<b>02 &nbsp; / &nbsp; Karakter</b>"),resim],layout=kart)
    ayarlar = w.Box([w.VBox([gorunum,stil,uzun,tema]),w.VBox([model,sac,doku,yuz_tipi,w.HBox([gozluk,sakal,biyik])])],layout=satir)
    return w.VBox([baslik,w.Box([cek,sec,sifirla],layout=satir),durum,
                   w.Box([sol,sag],layout=satir),bilgi,w.Box([noktalar,analiz],layout=satir),ayarlar,
                   w.Box([w.VBox([iris,aksesuar]),w.VBox([kiyafet,kumas,tema_kumas])],layout=satir),
                   w.HBox([kaydet,png]),link,
                   w.HTML("<h3>03 · Beden analizi</h3>Önden çekilmiş, eller ve ayaklar görünür bir fotoğraf seç."),
                   w.Box([tam,temizle],layout=satir),w.Box([poz,rapor],layout=satir),
                   w.HTML("<h3>04 · Masaüstü maskotu</h3>Mini beden görünümünde dostunu seç. Çizime ve PNG kaydına da eklenir. Fotoğrafın ortasından renk alınır."),
                   w.Box([hayvan,kurk,dost,baslat],layout=satir),bilgi2],
                  layout=w.Layout(width="100%",max_width="920px"))


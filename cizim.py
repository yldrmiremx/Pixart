"""Pixart'ın çizim katmanı. 480 × 480 tuvalde merkez x=240."""
import numpy as np

ORNEK = dict(skin=(231,171,139), hair=(55,39,76), sekil="Oval", boy=.48,
             jaw=.42, eyes=.65, gap=.48, aciklik=.86, egim=.7, kas=.45,
             kavis=.55, burun=.43, burun_boy=.52, dudak=.52, en=.57,
             smile=.83, mouth=.10, tahmin=True)
TEMALAR = {"Gece": ("#242041","#7964ed","#66f5d6"),
           "Sakura": ("#542449","#e86190","#ffdf89"),
           "Okyanus": ("#10334c","#1584b6","#7af4d3")}
SACLAR = {"Otomatik": None, "Gece moru": (66,44,104), "Bakır": (155,67,44),
          "Bal": (213,158,78), "Koyu": (40,32,49), "Kumral": (124,88,63)}


def renk(rgb, katsayi=1, ek=0):
    # Gölge ve parlak bölgeler için aynı rengin farklı tonlarını üret.
    ton = np.clip(np.array(rgb)*katsayi + ek, 0, 255)
    return "#" + "".join(f"{int(v):02x}" for v in ton)


def goz(p, yon, kadin, koyu, vurgu, isik):
    # Bir gözü tasarlayıp yüzün diğer tarafına aynala.
    x = 41 + 15*p["gap"]
    en = .91 + .35*p["eyes"]
    yuk = .48 + .70*p["aciklik"]
    aci = 9 - 19*p["egim"]
    kas_y = -28 - 19*p["kas"]
    kavis = 6 + 22*p["kavis"]
    kalin = (8 if kadin else 14) * (p.get("kalin",.03)/.03)**.65
    uzunluk = p.get("kas_en",.22)/.22
    kirpik = "L43 -33L36 -20L43 -23L34 -12" if kadin else "L36 -27L32 -14"
    # İrisin iç halkası, ışık yansımaları ve kirpikler aynı katmanda.
    iris = f"""
    <path fill="#fffafa" d="M-32 5Q-19 -34 32 -17C33 36 -24 37 -32 5Z"/>
    <path fill="#c6b4de" d="M-30 4Q-20 -35 32 -19L31 -7Q-8 -21 -30 4Z"/>
    <ellipse rx="22" ry="25" fill="#1b122d"/>
    <ellipse rx="19" ry="23" fill="url(#irisTon)"/>
    <path d="M-17 6Q0 24 17 6Q2 36 -17 6" fill="{isik}" opacity=".7"/>
    <ellipse cy="-5" rx="10" ry="16" fill="#221731"/>
    <path d="M-16 9L-12 6M15 10L12 7M-5 18L-4 14M5 18L4 14" stroke="#fff2c6" stroke-width="2"/>
    <circle cx="-9" cy="-12" r="7" fill="white"/><circle cx="-15" cy="-3" r="2" fill="white"/>
    <path d="M10 0L12 6L18 8L12 10L10 16L8 10L2 8L8 6Z" fill="white"/>
    <path fill="#251633" d="M-34 7Q-20 -37 27 -25{kirpik}L30 -4Q25 -20 3 -20Q-21 -20 -34 7"/>
    <path d="M12 24Q22 21 27 13" fill="none" stroke="#56334b" stroke-width="2"/>"""
    if p["aciklik"] < .12:
        iris = '<path d="M-29 3Q0 22 30 3" fill="none" stroke="#301d35" stroke-width="6"/>'
    return f"""
    <g transform="translate(240 224) scale({yon} 1) translate({x} 0)">
      <path transform="translate(0 {kas_y}) scale({uzunluk} 1)" fill="{koyu}"
        d="M-27 1 Q0 {-kavis} 31 -2 Q0 {kalin-kavis} -27 {kalin*.62}Z"/>
      <g transform="rotate({aci}) scale({en} {yuk})">
        <g id="iris{yon}">{iris}</g>

      </g>
    </g>"""


MODELLER = {
    "Kadın": ["Klasik", "Çift topuz", "İkiz kuyruk", "Küt kakül", "Perde kakül"],
    "Erkek": ["Klasik", "Dikenli", "Yana taralı", "Ortadan ayrık", "Kısa kesim"]
}


def model_ciz(model, uzun, doku, ana, koyu, parlak, isik, arka, on):
    # Topuz ve kuyruklar kulakların arkasında kalır.
    if model == "Klasik":
        return arka, on
    if model in ("Çift topuz", "İkiz kuyruk"):
        arka = f'<ellipse cx="240" cy="173" rx="134" ry="132" fill="{koyu}"/>'
        for yon in (-1,1):
            arka += f'<g transform="translate(240 0) scale({yon} 1)" stroke="#211831" stroke-width="4">'
            if model == "Çift topuz":
                r = 61 if uzun else 44
                arka += f"""<g transform="translate(119 83) scale({r/60})">
                <circle r="60" fill="{ana}"/>
                <path d="M-40 -13Q-7 -73 42 -20Q10 -40 -40 -13" fill="{parlak}" stroke="none"/>
                <path d="M-43 16Q0 48 39 3" stroke="{koyu}" fill="none" stroke-width="9"/>
                </g>"""
            else:
                h = 401 if uzun else 271
                arka += f"""<path fill="{ana}" d="M99 116Q180 46 193 171C201 225 166 {h-50} 205 {h-20}Q142 {h} 138 {h-75}L120 {h-37}Z"/>
                <path fill="{parlak}" stroke="none" d="M127 112Q197 91 173 220Q168 124 127 112"/>"""
            arka += f'<ellipse cx="135" cy="116" rx="24" ry="14" fill="{isik}" transform="rotate(42 135 116)"/></g>'
        return arka,on
    # Her silüetin üst çizgisi, alın çizgisi ve ışık alan tutamı farklı.
    sekiller = {
        "Küt kakül": ("C83 103 134 35 240 35C346 35 398 103 364 272", "L330 296L321 167L268 167L261 134L255 167H171L162 143L156 168L150 302Z", "M143 117Q208 69 328 108L316 96Q234 48 143 117"),
        "Perde kakül": ("C67 112 127 20 240 56C343 11 410 103 362 277", "Q352 198 318 175Q248 137 240 84Q213 150 145 183L126 292Z", "M250 75Q309 34 345 121Q302 72 250 75"),
        "Dikenli": ("L89 118L137 134L112 60L186 89L184 16L239 62L302 15L290 66L369 38L343 97L402 90L355 253", "L321 151L298 172L278 123L228 174L236 134L161 174L160 138Z", "M154 96L205 115L207 57L233 96L267 71L219 127Z"),
        "Yana taralı": ("Q62 89 171 73Q332 -42 376 109L354 256", "L331 135Q256 198 143 159Q175 153 198 124L150 136Z", "M172 123Q260 27 339 81Q277 61 172 123"),
        "Ortadan ayrık": ("C71 76 150 8 240 69C332 7 407 86 354 259", "L322 157Q267 166 240 100Q213 166 158 157Z", "M117 152Q138 45 215 80Q159 77 117 152M260 79Q336 43 358 147Q316 73 260 79"),
        "Kısa kesim": ("L116 158Q120 47 240 47Q360 47 364 158L352 236", "L325 143L302 117L254 128L181 120L155 141Z", "M152 113Q209 43 311 91Q209 69 152 113")
    }
    ust,alt,iz = sekiller[model]
    if model=="Kısa kesim" or not uzun and model in ("Dikenli","Yana taralı","Ortadan ayrık"):
        arka = f'<ellipse cx="240" cy="160" rx="123" ry="114" fill="{koyu}"/>'
    on = f'<path d="M127 242{ust}{alt}" fill="{ana}" stroke="#211831" stroke-width="4"/><path d="{iz}" fill="{parlak}"/>'
    return arka,on


def ense(uzun, doku, koyu, ana, hacim):
    # Her iki yarı tepeye ve şakaklara aynı noktadan bağlanır.
    bitis = 407 if uzun else 267
    en = (136 + 11*hacim) if uzun else (126 + 5*hacim)
    sonuc = ""
    for yon in (-1,1):
        if doku=="Düz":
            kenar=f"C{en} 221 {en-6} {bitis-42} {en+14 if uzun else 122} {bitis}"
            tel=f"M117 110Q{en+4} 164 {en-2} {bitis-23}"
        else:
            sayi = (5 if uzun else 3) if doku=="Kıvırcık" else (2 if uzun else 1)
            adim = (bitis-158)/sayi
            kenar=tel=""
            for n in range(sayi):
                y=158+n*adim
                kenar+=f" C{en+24} {y+adim*.36} {en-12} {y+adim*.67} {en} {y+adim}"
                tel+=f"M{en-16} {y-9}q19 18 -2 {adim*.74}"
        sonuc+=f"""<g transform="translate(240 0) scale({yon} 1)">
        <path d="M-2 58C89 42 {en-3} 91 {en} 158{kenar}
        Q{en-9} {bitis-2} 112 {bitis-28}L117 {bitis-4}Q81 {bitis-16} 72 {bitis-54}L-2 {bitis-59}Z" fill="{koyu}"/>
        <path d="{tel}" fill="none" stroke="{ana}" stroke-width="6" stroke-linecap="round"/></g>"""
    return sonuc


def sac_ciz(uzun, doku, kadin, ana, koyu, parlak, isik, hacim):
    arka = ense(uzun,doku,koyu,ana,hacim)
    perde = ("L306 184Q270 162 262 125Q247 165 198 182L212 152Q180 181 151 181"
             if kadin else "L287 164L291 129L244 169L256 128L189 165L201 130L152 170")
    on = f"""<path d="M126 256Q75 136 132 85Q171 40 220 46Q277 12 333 71Q404 140 349 264L325 188L322 208L310 141{perde}L143 265L128 218Z"
      fill="{ana}" stroke="#211831" stroke-width="3"/>
      <path d="M117 154Q122 97 190 77L163 103L205 86L176 114L181 102ZM264 63Q322 58 360 139L330 110L336 129Z" fill="{parlak}"/>
      <path d="M220 49Q203 25 180 34Q224 9 244 44" fill="{ana}"/>"""
    if kadin:
        on += f'<path d="M314 145l29-18M322 154l27-17" stroke="{isik}" stroke-width="6" stroke-linecap="round"/>'
    return arka, on


def ifade(p, golge, koyu, biyik):
    # Burun uç noktası, dudak kalınlığı, gülümseme ve ağız açıklığı.
    b = 5 + 11*p["burun"]
    y = 252 + 16*p["burun_boy"]
    r = 15 + 17*p["en"]
    k = 8 - 22*p["smile"]
    ac = 23*p["mouth"]
    t = 2 + 7*p["dudak"]
    parca = f"""<path d="M241 {y-8}L{240-b*.55} {y}Q239 {y+5} {240+b*.55} {y-1}L241 {y-2}" fill="{golge}"/>
    <g transform="translate(240 292)">
      <path fill="{p.get('dudak_renk','#ac4357')}" d="M{-r} {k}Q-6 {-t} 0 {-t*.45}Q6 {-t} {r} {k}Q0 {ac+t*2} {-r} {k}"/>
      <path d="M{-r} {k}Q0 1 {r} {k}Q0 {ac+1} {-r} {k}" fill="#592338" stroke="#662637" stroke-width="2"/>
    </g>"""
    if biyik:
        parca += f'<path fill="{koyu}" d="M240 275Q224 266 202 287Q228 287 240 280Q252 287 278 287Q256 266 240 275"/>'
    return parca


def beden(tip, kumas, ten, vurgu, isik, v):
    """Küçük gövde, iki kol, pantolon ve spor ayakkabılar."""
    parca = '<ellipse cx="240" cy="447" rx="102" ry="13" fill="#130e30" opacity=".28"/>'
    en = np.clip(v.get("omuz",.76)/.76,.76,1.28)
    kol = np.clip(v.get("kol",1.15)/1.15,.78,1.24)
    bacak = np.clip(v.get("bacak",1.65)/1.65,.78,1.21)
    parca += f'<g transform="rotate({v.get("egim",0)} 240 365) translate(240 0) scale({en} 1) translate(-240 0)">'
    # Aynı kol ve bacağı iki yana aynalayıp simetrik çiziyoruz.
    for yon in (-1, 1):
        parca += f"""<g transform="translate(240 0) scale({yon} 1)" stroke="#211831" stroke-width="4" stroke-linejoin="round">
        <g id="bacak{yon}" transform="translate(0 357) scale(1 {bacak}) translate(0 -357)">
        <path d="M-4 357H56L48 422H10Z" fill="{v.get('alt','#343350')}"/>
        <path d="M12 398H50V417H12Z" fill="#fff4ee"/>
        <path d="M10 415Q29 406 47 414Q74 417 68 442Q49 450 8 444Z" fill="{v.get('ayakkabi',vurgu)}"/>
        <path d="M9 436Q39 440 69 434L69 444Q45 451 9 445Z" fill="#fff7e8"/>
        <path d="M29 419L46 423M25 426L42 430" stroke="white" stroke-width="3"/>
        </g><g id="kol{yon}" transform="translate(0 278) scale(1 {kol}) translate(0 -278)">
        <ellipse cx="83" cy="348" rx="17" ry="19" fill="{ten}"/>
        <path d="M40 278Q72 268 102 331Q97 347 69 347L40 322Z" fill="{kumas}"/>
        <path d="M66 334L94 324" stroke="{isik}" stroke-width="5"/>
        </g></g>"""
    parca += f"""<g stroke="#211831" stroke-width="4" stroke-linejoin="round">
    <path d="M184 280Q240 240 296 280L306 366Q240 388 174 366Z" fill="{kumas}"/>
    <path d="M178 357Q240 374 302 357" fill="none" stroke="{vurgu}" stroke-width="7"/>"""
    if tip == "Gömlek":
        parca += '<path d="M196 276L218 256H262L284 276L265 307L240 284L215 307Z" fill="white"/><path d="M240 284V368"/><circle cx="248" cy="321" r="3"/><circle cx="248" cy="342" r="3"/>'
    elif tip == "Tişört":
        parca += f'<path d="M240 304L248 319L266 322L253 335L256 352L240 344L224 352L227 335L214 322L232 319Z" fill="{isik}"/>'
    else:
        parca += f"""<path d="M240 301Q137 260 199 247H281Q343 260 240 301Z" fill="{vurgu}"/>
        <path d="M222 295V319M258 295V319" stroke="{isik}" stroke-linecap="round"/>
        <path d="M211 328H269L283 351Q240 359 197 351Z" fill="{vurgu}"/>"""
    return parca + "</g></g>"


def ciz(p, tema="Gece", sac="Otomatik", uzun=True, gozluk=False,
        stil="Kadın", doku="Düz", sakal=False, biyik=False):
    p = {**ORNEK, **p}
    kadin = stil == "Kadın"
    fon, vurgu, isik = TEMALAR[tema]
    ten = renk(p["skin"], .93, [22,14,14])
    golge = renk(p["skin"], .72, [33,4,10])
    ham = SACLAR[sac] or p["hair"]
    koyu = renk(ham, .50, [10,6,20])
    ana = renk(ham,.84,[10,6,15])
    arka, percem = sac_ciz(uzun, doku, kadin, renk(ham,.84,[10,6,15]),
                           koyu, renk(ham,.95,[40,31,50]), isik, p.get("hacim",.5))
    arka, percem = model_ciz(p.get("model","Klasik"), uzun, doku, renk(ham,.84,[10,6,15]),
                             koyu, renk(ham,.95,[40,31,50]), isik, arka, percem)
    # Perçemler ve yan tutamlar gözün dış sınırında sonlanır.
    if p.get("model","Klasik") in ("Klasik","Perde kakül","Küt kakül","Çift topuz","İkiz kuyruk"):
        for yon in (-1,1):
            bitis=295 if uzun else 247
            percem+=f"""<g transform="translate(240 0) scale({yon} 1)">
            <path fill="{ana}" d="M94 118Q144 157 107 {bitis}Q107 234 88 180Z"/>
            <path d="M108 151Q122 179 107 {bitis-14}" fill="none" stroke="{koyu}" stroke-width="2"/></g>"""
    if doku!="Düz":
        for yon in (-1,1):
            percem+=f'<g transform="translate(240 0) scale({yon} 1)">'
            if doku=="Dalgalı":
                iz="M29 69C60 62 53 105 95 99Q118 97 119 133Q109 110 91 111C51 116 57 79 29 69"
            else:
                iz="M18 84C25 52 75 56 67 89C59 111 29 94 45 81Q41 95 57 89C74 66 30 61 18 84 M69 107C81 74 118 96 103 119C91 133 74 112 90 110Q82 118 96 118C110 101 82 90 69 107"
            percem+=f'<path fill="{renk(ham,1.18,[38,28,48])}" opacity=".65" d="{iz}"/></g>'
    percem = percem.replace(ana, "url(#sacTon)")
    if p.get("model","Klasik") in ("Klasik","Çift topuz","İkiz kuyruk"):
        percem += f"""<path fill="{koyu}" opacity=".56" d="M244 62Q208 146 152 161Q215 147 244 62M287 59Q288 97 334 142Q300 97 287 59"/>
        <path fill="none" stroke="#fff4ed" opacity=".3" stroke-linecap="round" stroke-width="6" d="M132 130L144 117M152 110L158 106M321 96L329 103M337 111L341 117"/>
        <path fill="none" stroke="{koyu}" opacity=".5" stroke-width="3" d="M206 56Q116 83 116 181M269 47Q357 76 365 185M202 140Q231 123 251 76"/>"""
    if p.get("sacsiz"):
        arka = percem = ""
    # Çene köşeleri ve yüzün uzunluğu her portrede yeniden hesaplanır.
    alt = 329 + p["boy"]*37
    gen = 69 + 35*p["jaw"]
    kose = 22 if p["sekil"] == "Köşeli" else 0
    uc = 10 + 25*p["jaw"] + (10 if p["sekil"] == "Yuvarlak" else 0)
    # Alt yüz yüksekliğini ve iki çene genişliğini çizime ayrı ayrı aktar.
    alt += float(np.clip((p.get("alt_yuz",.71)-.71)*130,-12,12))
    gen += float(np.clip((p.get("alt_en",.70)-.70)*155,-10,10))
    kose += float(np.clip((.25-p.get("derinlik",.25))*170,-10,10))
    if p["sekil"]=="Yuvarlak":
        gen += 7
        alt -= 5
    elif p["sekil"]=="Uzun":
        alt += 10
        gen -= 5
    alt = max(315,min(382,alt))
    yuz = f"""M130 206Q127 68 240 72Q353 68 350 206
       Q350 260 {240+gen} {290+kose}
       Q{240+gen-12} {alt-20} {240+uc} {alt-5}
       Q240 {alt+5} {240-uc} {alt-5}
       Q{240-gen+12} {alt-20} {240-gen} {290+kose}
       Q130 260 130 206Z"""
    detay = ""
    if sakal:
        # Sakalın dış kenarı doğrudan çene eğrisini takip eder.
        detay += f"""<path fill="{koyu}" fill-opacity=".94" d="M{240-gen} {290+kose}
          Q{240-gen+12} {alt-20} {240-uc} {alt-5}
          Q240 {alt+5} {240+uc} {alt-5}
          Q{240+gen-12} {alt-20} {240+gen} {290+kose}
          L{240+gen} {274+kose} Q240 {alt+20} {240-gen} {274+kose}Z"/>"""
    if gozluk:
        detay += '<g fill="none" stroke="#32253b" stroke-width="4"><circle cx="191" cy="226" r="39"/><circle cx="289" cy="226" r="39"/><path d="M230 222Q240 215 250 222M152 221L131 210M328 221L349 210"/></g>'
    # Göz ve kıyafet seçimi yüz ölçülerini değiştirmez.
    iris = p.get("iris") or p.get("iris_auto") or vurgu
    v = p.get("vucut", {})
    kumas = p.get("kumas") or v.get("ust") or fon
    aksesuar = p.get("aksesuar")
    sus = ""
    if aksesuar == "Yıldız toka":
        sus = f'<path transform="translate(340 149) rotate(15)" fill="#ffda75" stroke="#472442" stroke-width="3" d="M0 -25L7 -8L25 -7L12 6L16 24L0 14L-16 24L-12 6L-25 -7L-7 -8Z"/>'
    elif aksesuar == "Kulaklık":
        sus = f'<path d="M99 235C74 0 406 0 381 235" fill="none" stroke="#24223e" stroke-width="17"/>' 
        for x in (103,377):
            sus += f'<rect x="{x-21}" y="201" width="42" height="84" rx="20" fill="{vurgu}" stroke="#24223e" stroke-width="7"/><circle cx="{x}" cy="243" r="12" fill="{isik}"/>'
    gozler = "".join(goz(p, yon, kadin, koyu, iris, isik) for yon in (-1,1))
    yaka = ("M138 397Q57 318 185 347L240 422L295 347Q427 318 342 397L240 459Z"
            if kadin else "M127 396L163 363L240 408L317 363L353 396L240 446Z")
    dikiş = f'<path d="M134 391L240 433L346 391M195 424L183 480M285 424L297 480" stroke="{isik}" fill="none" stroke-width="6"/>'
    if p.get("kiyafet") == "Tişört":
        yaka = "M154 383Q240 471 326 383Q240 496 154 383Z"
        dikiş = ""
    elif p.get("kiyafet") == "Gömlek":
        yaka = "M150 385L202 361L240 422L278 361L330 385L280 437L240 422L200 437Z"
        dikiş = '<path d="M240 422V480" stroke="#211831"/><circle cx="250" cy="445" r="4" fill="white"/><circle cx="250" cy="469" r="4" fill="white"/>'
    # Mini görünümde yüz genişler, başın altında gövde için yer kalır.
    mini = p.get("mini", True)
    # Çene yüksekliğine göre başı konumlandır. Boyun yakaya kadar kesintisiz uzanır.
    if mini:
        yukseklik = min(.74, 246/alt)
        olcek = f"translate(33.6 {246-alt*yukseklik}) scale(.86 {yukseklik})"
    else:
        olcek = f"scale(1 {min(1,348/alt)})"
    govde = beden(p.get("kiyafet", "Kapüşonlu"), kumas, ten, vurgu, isik, v) if mini else f"""
    <g stroke="#211831" stroke-width="3" stroke-linejoin="round">
      <path d="M209 313L204 369L139 404L241 457L340 404L276 369L271 313Z" fill="{ten}"/>
      <path d="M208 326L204 369L273 344L271 313Z" fill="{golge}" stroke="none"/>
      <path d="M38 487Q54 407 150 385L240 422L330 385Q429 409 443 487Z" fill="{kumas}"/>
      <path d="{yaka}" fill="{vurgu}"/>
      {dikiş}
    </g>"""
    if mini:
        # Gövde yana eğilse de boyun başın merkezinde kalır.
        r = 19 if kadin else 23
        govde += f"""<g id="boyun" transform="translate(240 0)">
          <path d="M{-r} 218V263Q0 286 {r} 263V218Z" fill="{ten}" stroke="#211831" stroke-width="3"/>
          <path d="M{1-r} 222V259L{r-1} 249V222Z" fill="{golge}"/>
        </g>"""
    from dost import dost
    arkadas = dost(p.get("dost","Yok"),p.get("kurk","#eead6e")) if mini else ""
    if arkadas:
        arkadas = '<!--dost-->'+arkadas+'<!--son-->'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">
    <defs>
    <linearGradient id="irisTon" x2="0%" y2="100%"><stop stop-color="#19102f"/><stop offset=".58" stop-color="{iris}"/><stop offset="1" stop-color="{isik}"/></linearGradient>
    <linearGradient id="sacTon" x2="0%" y2="100%"><stop stop-color="{koyu}"/><stop offset=".38" stop-color="{renk(ham,1.08,[26,18,34])}"/><stop offset=".72" stop-color="{ana}"/><stop offset="1" stop-color="{koyu}"/></linearGradient>
    <radialGradient id="tenTon" cx="50%" cy="61%" r="56%"><stop stop-color="{renk(p['skin'],.94,[36,27,25])}"/><stop offset=".76" stop-color="{ten}"/><stop offset="1" stop-color="{golge}"/></radialGradient>
    <radialGradient id="allik"><stop stop-color="#ff526f" stop-opacity=".7"/><stop offset="1" stop-color="#ff7195" stop-opacity="0"/></radialGradient>
    <linearGradient id="hale" x2="0%" y2="100%"><stop stop-color="{vurgu}"/><stop offset="1" stop-color="{fon}"/></linearGradient>
    </defs>
    <g id="fon"><rect width="480" height="480" fill="{fon}"/>
    <circle cx="240" cy="230" r="211" fill="url(#hale)"/>
    <circle cx="240" cy="230" r="194" fill="none" stroke="white" opacity=".45"/>
    <path fill="{isik}" d="M67 88l5 18 17 5-17 5-5 18-5-18-17-5 17-5zM414 249l6 21 17 5-17 5-6 21-6-21-17-5 17-5zM389 55l4 11 11 4-11 4-4 11-4-11-11-4 11-4Z"/>
    </g><g id="ense" transform="{olcek}">{arka}</g>
    <g id="beden">{govde}</g>
    <g id="bas" transform="{olcek}">
    <g stroke="#211831" stroke-width="3" stroke-linejoin="round">
      <g fill="{golge}"><ellipse cx="134" cy="244" rx="22" ry="30"/><ellipse cx="346" cy="244" rx="22" ry="30"/></g>
      <path d="{yuz}" fill="url(#tenTon)"/>
    </g>
    <g fill="url(#allik)"><ellipse cx="172" cy="260" rx="34" ry="17"/><ellipse cx="308" cy="260" rx="34" ry="17"/></g>
    <path d="M156 258l-3 6M164 258l-3 6M172 258l-3 6M312 258l-3 6M320 258l-3 6M328 258l-3 6" stroke="#ee6581" stroke-width="2" stroke-linecap="round"/>
    <path d="M162 255h6M313 255h6M237 251h4" stroke="#fff2e0" stroke-width="3" stroke-linecap="round"/>
    {gozler}{detay}{ifade(p, golge, koyu, biyik)}{percem}{sus}</g>
    {arkadas}
    </svg>"""

"""Pixart • tek kareden yerel yüz ölçümü ve özgün vektör portre."""
from pathlib import Path
import hashlib
import urllib.request
import cv2 as cv
import numpy as np

URL = "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"
DIGEST = "64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff"


def model():
    path = Path(__file__).with_name("face.task")
    if path.exists():
        data = path.read_bytes()
    else:
        with urllib.request.urlopen(URL, timeout=25) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("face.task doğrulanamadı. Modeli yeniden indirin.")
    if not path.exists():
        path.write_bytes(data)
    return data


def kamera():
    cap = cv.VideoCapture(0)
    try:
        if not cap.isOpened():
            raise ValueError("Kamera açılamadı. Kamera iznini kontrol edin veya fotoğraf seçin.")
        for _ in range(6):  # Otomatik pozlamanın dengelenmesi için
            ok, frame = cap.read()
        if not ok or frame is None:
            raise ValueError("Kare alınamadı. Kamerayı kullanan diğer uygulamaları kapatın.")
        return cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    finally:
        cap.release()


def oku(content):
    if not content or len(content) > 15_000_000:
        raise ValueError("En fazla 15 MB boyutunda bir JPG veya PNG seçin.")
    frame = cv.imdecode(np.frombuffer(content, np.uint8), cv.IMREAD_COLOR)
    if frame is None:
        raise ValueError("Görsel okunamadı. JPG veya PNG seçin.")
    return cv.cvtColor(frame, cv.COLOR_BGR2RGB)


def olc(rgb):
    import mediapipe as mp
    h, w = rgb.shape[:2]
    if max(h, w) > 1280:
        scale = 1280 / max(h, w)
        rgb = cv.resize(rgb, None, fx=scale, fy=scale, interpolation=cv.INTER_AREA)
        h, w = rgb.shape[:2]
    vision = mp.tasks.vision
    opts = vision.FaceLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_buffer=model()), num_faces=2)
    with vision.FaceLandmarker.create_from_options(opts) as detector:
        faces = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB,
                                         data=np.ascontiguousarray(rgb))).face_landmarks
    if len(faces) != 1:
        raise ValueError("Tek bir yüz gerekli. Kameraya karşıdan, iyi ışıkta bakın.")
    pts = np.array([(v.x*w, v.y*h) for v in faces[0]])
    def d(i, j):
        return float(np.linalg.norm(pts[i]-pts[j]))
    width = d(234, 454)
    if width < 45 or abs(d(1,234)-d(1,454)) > .30*width:
        raise ValueError("Biraz yaklaşın ve başınızı kameraya doğru çevirin.")
    def sample(point, radius):
        x, y = np.rint(point).astype(int)
        r = max(1, int(radius*width))
        patch = rgb[max(0,y-r):max(0,y+r+1), max(0,x-r):max(0,x+r+1)]
        return np.median(patch.reshape(-1,3), axis=0) if patch.size else None
    cheeks = [sample(pts[i], .045) for i in (50,280)]
    if any(v is None for v in cheeks):
        raise ValueError("Yüzün tamamı kadrajda olmalı.")
    skin = np.mean(cheeks, axis=0)
    hair = sample(pts[10]+.13*(pts[10]-pts[152]), .045)
    if hair is None or hair.mean() > 215 or np.linalg.norm(hair-skin) < 24:
        hair = np.array([60,45,65])
    def unit(x):
        return float(np.clip(x,0,1))
    return dict(skin=tuple(skin), hair=tuple(hair),
                jaw=unit((d(172,397)/width-.65)/.30),
                eyes=unit(((d(33,133)+d(362,263))/2/width-.155)/.105),
                gap=unit((d(133,362)/width-.16)/.15),
                smile=unit(.45+((pts[13,1]+pts[14,1]-pts[61,1]-pts[291,1])/width)*6),
                mouth=unit(d(13,14)/width*8))


ORNEK = dict(skin=(238,181,156), hair=(53,43,82), jaw=.45, eyes=.65,
             gap=.45, smile=.84, mouth=.12)
TEMALAR = {"Gece": ("#262248","#7662ec","#67f4e1"),
           "Sakura": ("#59284e","#ec6491","#ffe095"),
           "Okyanus": ("#113654","#1679b7","#84f7ce")}
SACLAR = {"Otomatik": None, "Gece moru": (66,44,104), "Bakır": (155,67,44),
          "Bal": (213,158,78), "Koyu": (40,32,49)}


def ciz(p, tema="Gece", sac="Otomatik", uzun=True, gozluk=False):
    ink, accent, light = TEMALAR[tema]
    def renk(source, gain, tint):
        return "#" + "".join(f"{int(v):02x}" for v in np.clip(np.array(source)*gain+tint,0,255))
    skin = renk(p["skin"],.89,[32,22,22])
    shadow = renk(p["skin"],.73,[46,8,16])
    raw = SACLAR[sac] or p["hair"]
    hair = renk(raw,.82,[11,7,18])
    shine = renk(raw,.96,[35,28,46])
    dark = renk(raw,.51,[10,6,20])
    jaw = 85 + 24*p["jaw"]
    end = 13*p["smile"]-5
    opening = 21*p["mouth"]
    def side(sign):
        x = 43+10*p["gap"]
        scale = .83+.27*p["eyes"]
        return f"""
        <g transform="translate(240 0) scale({sign} 1)">
          <ellipse cx="66" cy="263" rx="23" ry="8" fill="#f46978" opacity=".32"/>
          <path d="M54 259l-4 8m15-8-4 8m15-8-4 8" fill="none" stroke="#b64c59" opacity=".55"/>
          <g transform="translate({x} 230) scale({scale})">
            <path d="M-29 6 Q-8 -38 32 -12 Q34 23 -4 21 Q-22 19 -29 6" fill="#fffafa"/>
            <ellipse rx="17" ry="21" fill="#211831"/>
            <ellipse rx="14" ry="18" fill="{accent}"/>
            <path d="M-13 5Q0 16 13 5Q9 25 -8 15Z" fill="{light}"/>
            <ellipse cy="-3" rx="8" ry="14" fill="#20172f"/>
            <circle cx="-6" cy="-10" r="5.6" fill="white"/><circle cx="8" cy="7" r="3" fill="white"/>
            <path d="M-30 8Q-14 -33 25 -21L39 -26L32 -18L42 -18L30 -8Q-5 -32 -30 8" fill="#20162b"/>
            <path d="M-24 -33Q5 -55 30 -35Q4 -46 -24 -29" fill="{dark}"/>
          </g>
        </g>"""
    back = "M105 198Q92 297 70 390L117 375L97 412H388L360 373L411 393Q380 320 373 198" if uzun else "M110 177L95 266L116 254L109 296L147 271H330L370 290L361 253L386 266L368 174"
    glasses = """<g fill="none" stroke="#38233f" stroke-width="4"><circle cx="191" cy="233" r="39"/><circle cx="289" cy="233" r="39"/><path d="M230 229Q240 222 250 229M152 228L131 217M328 228L349 217"/></g>""" if gozluk else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">
    <rect width="480" height="480" fill="{ink}"/>
    <circle cx="240" cy="230" r="211" fill="{accent}"/>
    <circle cx="240" cy="230" r="194" fill="none" stroke="white" opacity=".45"/>
    <path fill="{light}" d="M67 88l5 18 17 5-17 5-5 18-5-18-17-5 17-5zM414 249l6 21 17 5-17 5-6 21-6-21-17-5 17-5zM389 55l4 11 11 4-11 4-4 11-4-11-11-4 11-4Z"/>
    <g stroke="#211831" stroke-width="3" stroke-linejoin="round">
      <path d="{back}Z" fill="{dark}"/>
      <path d="M209 313L204 369L139 404L241 457L340 404L276 369L271 313Z" fill="{skin}"/>
      <path d="M208 326L204 369L273 344L271 313Z" fill="{shadow}" stroke="none"/>
      <path d="M38 487Q54 407 150 385L240 422L330 385Q429 409 443 487Z" fill="{ink}"/>
      <path d="M138 397Q57 318 185 347L240 422L295 347Q427 318 342 397L240 459Z" fill="{accent}"/>
      <path d="M134 391L240 442L346 391M195 424L183 480M285 424L297 480" stroke="{light}" fill="none" stroke-width="6"/>
      <g fill="{shadow}"><ellipse cx="134" cy="244" rx="22" ry="30"/><ellipse cx="346" cy="244" rx="22" ry="30"/></g>
      <path d="M130 202Q126 78 240 72Q354 78 350 202L{240+jaw} 267Q{230+jaw} 307 251 343Q240 349 229 343Q{250-jaw} 307 {240-jaw} 267Z" fill="{skin}"/>
    </g>
    <path fill="{shadow}" d="M135 220L155 257L164 181Q197 187 221 158L214 196L268 148L319 193L340 235L350 161L235 90L128 155Z"/>
    {side(1)}{side(-1)}
    <path d="M239 253L234 263L243 265" fill="{shadow}"/>
    <path d="M219 {291-end} Q240 297 261 {291-end} Q240 {297+opening} 219 {291-end}" stroke="#823947" stroke-width="2.4" fill="#dd687d"/>
    {glasses}
    <path d="M126 258Q70 147 130 87Q169 42 222 46Q276 12 331 71Q404 138 349 281L325 205L322 221L305 154L305 191Q270 162 262 127Q249 165 198 189L211 154Q182 187 152 189L145 269L129 224Z" fill="{hair}" stroke="#20152c" stroke-width="3"/>
    <path d="M117 154Q122 97 190 77L163 103L205 86L176 114L181 102ZM264 63Q322 58 360 139L330 110L336 129Z" fill="{shine}"/>
    <path d="M220 49Q203 25 180 34Q224 9 244 44" fill="{hair}"/>
    <path d="M314 145l29-18M322 154l27-17" stroke="{light}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="122" cy="270" r="6" fill="{light}"/><circle cx="358" cy="270" r="6" fill="{light}"/>
    </svg>"""

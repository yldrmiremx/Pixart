"""Pixart • tek kareden yerel yüz ölçümü ve özgün vektör portre."""
from pathlib import Path
import hashlib
import urllib.request
import mediapipe as mp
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
    h, w = rgb.shape[:2]
    if max(h, w) > 1280:
        scale = 1280 / max(h, w)
        rgb = cv.resize(rgb, None, fx=scale, fy=scale, interpolation=cv.INTER_AREA)
        h, w = rgb.shape[:2]
    vision = mp.tasks.vision
    opts = vision.FaceLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_buffer=model(),
                                         delegate=mp.tasks.BaseOptions.Delegate.CPU), num_faces=2)
    with vision.FaceLandmarker.create_from_options(opts) as detector:
        faces = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB,
                                         data=np.ascontiguousarray(rgb))).face_landmarks
    if len(faces) != 1:
        raise ValueError("Tek bir yüz gerekli. Kameraya karşıdan, iyi ışıkta bakın.")
    pts = np.array([(v.x*w, v.y*h) for v in faces[0]])
    # Mesafeleri yüz genişliğine bölmek, yakın ve uzak çekimleri karşılaştırmayı sağlar.
    def d(i, j):
        return float(np.linalg.norm(pts[i] - pts[j]))

    width = d(234, 454)
    if width < 45 or abs(d(1, 234) - d(1, 454)) > .30 * width:
        raise ValueError("Biraz yaklaşın ve yüzünüzü kameraya çevirin.")

    def ornek(nokta):
        # Tek piksel yerine küçük bir karenin ortanca RGB değerini al.
        x, y = np.rint(nokta).astype(int)
        r = max(1, round(.035 * width))
        if not (r <= x < w-r and r <= y < h-r):
            return None
        alan = rgb[y-r:y+r+1, x-r:x+r+1]
        return np.median(alan, axis=(0, 1))

    yanaklar = [ornek(pts[i]) for i in (50, 280)]
    if any(v is None for v in yanaklar):
        raise ValueError("İki yanak da kadrajda olmalı.")
    ten = np.mean(yanaklar, axis=0)
    # Saç çizgisinin hemen üstü alınla karışabilir. Birkaç yükseklikten örnek al.
    saclar = []
    for k in (.16,.21,.26):
        for i in (109,10,338):
            renk = ornek(pts[i]+k*(pts[10]-pts[152]))
            if renk is not None and renk.mean()<224 and np.linalg.norm(renk-ten)>48:
                saclar.append(renk)
    sac = np.median(saclar, axis=0) if saclar else (56,43,58)

    # Baş hafif eğik olsa da göz ve ağız açılarını yüz eksenine göre hesapla.
    asagi = (pts[152] - pts[10]) / max(1, d(152, 10))
    def fark(i, j):
        return float((pts[i]-pts[j]) @ asagi) / width

    def oran(deger, alt, ust):
        # Aşırı değerlerin çizimi bozmasını önleyen 0–1 aralığı.
        return float(np.clip((deger-alt)/(ust-alt), 0, 1))

    boy = d(10, 152) / width
    cene = d(172, 397) / width
    # Yanaklardan çeneye ve çene köşelerinden uca inen mesafeler.
    # İki tarafı ortalamak, hafif baş eğimlerinin etkisini azaltır.
    alt_yuz = (fark(152,234)+fark(152,454))/2
    derinlik = (fark(152,172)+fark(152,397))/2
    alt_en = d(136,365)/width
    if boy > 1.32 or alt_yuz > .79:
        sekil = "Uzun"
    elif cene > .86 and alt_en > .75:
        sekil = "Köşeli"
    elif boy < 1.24 and alt_yuz < .69 and derinlik < .25:
        sekil = "Yuvarlak"
    else:
        sekil = "Oval"

    goz = (d(33, 133) + d(362, 263)) / 2
    dudak = (d(0, 13) + d(14, 17)) / width
    from analiz import yuz
    return yuz(rgb, dict(
        noktalar=pts / [w, h], skin=tuple(ten), hair=tuple(sac), tahmin=bool(saclar),
        sekil=sekil, alt_yuz=alt_yuz, derinlik=derinlik, alt_en=alt_en, yuz_orani=round(boy, 2), boy=oran(boy, 1.08, 1.38), jaw=oran(cene, .71, .92),
        eyes=oran(goz/width, .17, .235), gap=oran(d(133, 362)/width, .175, .29),
        aciklik=oran((d(159,145)+d(386,374))/(2*max(1,goz)), .07, .39),
        egim=oran((fark(133,33)+fark(362,263))/2, -.02, .035),
        kas=oran((d(105,159)+d(334,386))/(2*width), .08, .18),
        kavis=oran((fark(107,105)+fark(336,334))/2, -.015, .05),
        burun=oran(d(98,327)/width, .18, .31),
        burun_boy=oran(d(168,2)/width, .24, .39),
        dudak=oran(dudak, .045, .15), en=oran(d(61,291)/width, .28, .47),
        smile=oran((fark(13,61)+fark(14,291))/2, -.03, .055),
        mouth=oran(d(13,14)/width, 0, .13)))


# Eski defterdeki art.ciz ve art.ORNEK adları çalışmaya devam eder.
from cizim import ORNEK, SACLAR, TEMALAR, ciz


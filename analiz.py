"""Fotoğraftan ölçüm. Bütün hesaplar yerel bilgisayarda yapılır."""
import sys, subprocess, json
from pathlib import Path
import cv2 as cv
import numpy as np


def kod(rgb):
    return "#%02x%02x%02x" % tuple(np.clip(rgb,0,255).astype(int))


def yuz(rgb, p):
    h,w = rgb.shape[:2]
    t = p["noktalar"] * (w,h)
    def mes(i,j):
        return np.linalg.norm(t[i]-t[j])
    en = mes(234,454)
    # Yanaklar, alın ve çene. Gölgelerin etkisini ortanca renk ile azalt.
    def bolge(xy,r):
        x,y = np.rint(xy).astype(int)
        return rgb[max(0,y-r):y+r+1,max(0,x-r):x+r+1].reshape(-1,3)
    ten = np.median(np.vstack([bolge(t[i],max(1,int(.025*en))) for i in (50,280,205,425,151,18)]),0)
    p["skin"] = tuple(ten)
    p["kas_en"] = float(np.clip(mes(70,107)/en,.14,.32))
    p["kalin"] = float(np.clip(mes(105,52)/en,.01,.055))
    p["dudak_renk"] = kod(np.median(bolge((t[14]+t[17])/2,max(1,int(.009*en))),0)*[1.05,.74,.8])
    # Göz bebeğini ve parlak yansımaları dışarıda bırak.
    iris = []
    for i in (468,473):
        r = mes(i+1,i+3)/2
        if r<3 or p["aciklik"]<.25:
            continue
        for yon in (-1,1):
            patch=bolge(t[i]+[yon*.65*r,0],1)
            iris.extend(patch[(patch.mean(1)>24)&(patch.mean(1)<182)])
    if len(iris)>=6:
        p["iris_auto"]=kod(np.median(iris,0)*1.28)
    # Çeneyi referans alarak iki yanda, kulaktan omza kadar saç ara.
    # Tek bir dik çizgi yerine birkaç şeridi birlikte tara.
    if p["tahmin"]:
        yon=(t[152]-t[10])/max(1,mes(152,10))
        yan=np.array([yon[1],-yon[0]])
        satirlar=[]
        for k in (-1,1):
            iz=[]
            for y in (-.42,-.26,-.10,.04,.16,.28,.40):
                benzer=0
                for x in (.34,.44,.54,.64,.74,.84):
                    xy=t[152]+en*(k*x*yan+y*yon)
                    if not (0<=xy[0]<w and 0<=xy[1]<h):
                        continue
                    a=bolge(xy,max(1,int(.04*en)))
                    renk=np.median(a,axis=0)
                    uzaklik=np.linalg.norm(renk-p["hair"])
                    if uzaklik<58 and uzaklik<np.linalg.norm(renk-ten):
                        benzer+=1
                iz.append(benzer)
            satirlar.append(iz)
        p["hacim"]=min(1,sum(sum(s[:3]) for s in satirlar)/18)
        # Dar kadrajda boy belirlenemez. Çenenin epey altında da saç devam etmeli.
        if (h-t[152,1])>.32*en:
            p["sac_uzun"]=any(sum(n>=2 for n in s[:3])>=2 and
                                  sum(n>=2 for n in s[3:])>=3 for s in satirlar)
    return p


def iskelet(rgb):
    import mediapipe as mp
    if hasattr(mp,"solutions"):
        with mp.solutions.pose.Pose(static_image_mode=True,model_complexity=1) as model:
            sonuc=model.process(np.ascontiguousarray(rgb)).pose_landmarks
            return [[n.x,n.y,n.visibility] for n in sonuc.landmark] if sonuc else []
    # Anaconda ana ortamında eski Pose arayüzü yoksa kurulu pixart ortamına geç.
    py=Path.home()/"anaconda3/envs/pixart/python.exe"
    if not py.exists() or py.resolve()==Path(sys.executable).resolve():
        raise ValueError("Tam boy için pixart Python 3.12 ve mediapipe 0.10.21 seç.")
    veri=cv.imencode(".png",rgb)[1].tobytes()
    yanit=subprocess.run([str(py),__file__],input=veri,capture_output=True,timeout=45)
    if not yanit.stdout:
        raise ValueError("Pose açılamadı. pixart çekirdeğini seç.")
    return json.loads(yanit.stdout)


def beden(rgb, noktalar=None):
    h,w=rgb.shape[:2]
    if max(h,w)>1280:
        oran=1280/max(h,w)
        rgb=cv.resize(rgb,None,fx=oran,fy=oran,interpolation=cv.INTER_AREA)
        h,w=rgb.shape[:2]
    a=np.array(iskelet(rgb) if noktalar is None else noktalar)
    gerekli=[11,12,13,14,15,16,23,24,25,26,27,28]
    if len(a)!=33 or min(a[gerekli,2])<.5 or np.any((a[gerekli,:2]<0)|(a[gerekli,:2]>1)):
        raise ValueError("Tek kişi, önden ve ayakta. İki el ve ayak bilekleri kadrajda olsun.")
    t=a[:,:2]*(w,h)
    omuz=(t[11]+t[12])/2
    bel=(t[23]+t[24])/2
    boy=np.linalg.norm(bel-omuz)
    if boy<35 or bel[1]-omuz[1]<boy*.7 or min(t[27,1],t[28,1])<bel[1]+boy*.6:
        raise ValueError("Ayakta ve kameraya dönük bir fotoğraf seç.")
    def d(i,j):
        return np.linalg.norm(t[i]-t[j])/boy
    def renk(merkez,r):
        x,y=np.rint(merkez).astype(int)
        r=max(1,int(boy*r))
        return kod(np.median(rgb[max(0,y-r):y+r+1,max(0,x-r):x+r+1],axis=(0,1)))
    bacak=(d(23,25)+d(25,27)+d(24,26)+d(26,28))/2
    kol=(d(11,13)+d(13,15)+d(12,14)+d(14,16))/2
    sonuc=dict(omuz=d(11,12),kol=kol,bacak=bacak,egim=np.clip((t[11,1]-t[12,1])/boy*42,-10,10),
               ust=renk((omuz+bel)/2,.13),alt=renk((t[23]+t[25])/2,.055))
    if a[31,2]>.55 and np.all((a[31,:2]>0)&(a[31,:2]<1)):
        sonuc["ayakkabi"]=renk((t[27]+t[31])/2,.035)
    on=rgb.copy()
    for i,j in [(11,12),(11,23),(12,24),(23,24),(11,13),(13,15),(12,14),(14,16),(23,25),(25,27),(24,26),(26,28)]:
        cv.line(on,tuple(t[i].astype(int)),tuple(t[j].astype(int)),(53,255,190),3)
    for i in gerekli:
        cv.circle(on,tuple(t[i].astype(int)),5,(134,75,238),-1)
    return sonuc,on


if __name__=="__main__":
    print(json.dumps(iskelet(cv.imdecode(np.frombuffer(sys.stdin.buffer.read(),np.uint8),1))))

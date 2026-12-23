"""Şeffaf masaüstü maskotu. Sağ tıkla etkinlik seç, sürükleyerek taşı."""
import math, sys, time
from PySide6.QtCore import Qt, QTimer, QByteArray, QRectF
from PySide6.QtWidgets import QApplication, QWidget, QMenu, QInputDialog, QMessageBox
from PySide6.QtGui import QPainter
from PySide6.QtSvg import QSvgRenderer


def kare(svg, mod, adim, kirp, hayvan, renk):
    # Arka planı kaldır, karakterin eklemlerini kendi merkezlerinde döndür.
    svg=svg.split('<g id="fon">')[0]+svg.split('<g id="fon">')[1].split('</g>',1)[1]
    from dost import dost
    if "<!--dost-->" in svg:
        svg=svg.split("<!--dost-->")[0]+"</svg>"
    dans=mod=="Dans et"
    sakin=mod in ("Uyu","Kitap oku","Dur")
    # Baş hafifçe yana yatar, hareket kollar ve bacaklara ayrı uygulanır.
    aci=9 if mod=="Uyu" else adim*(9 if dans else 2)
    for grup in ("bas","ense"):
        bas=f'id="{grup}" transform="'
        svg=svg.replace(bas,bas+f'rotate({aci} 240 255) ')
    for yon in (-1,1):
        kol=yon*adim*19 if mod=="Gez" else 0
        if mod=="El salla" and yon==1:
            kol=-123+adim*23
        if dans or mod=="Sevin":
            kol=-103+yon*adim*32
        if mod=="Kitap oku":
            kol=44
        bacak=-yon*adim*14 if mod=="Gez" else (-14*abs(adim) if dans else 0)
        for ad,x,y,derece in [("kol",54,285,kol),("bacak",26,365,bacak)]:
            bas=f'id="{ad}{yon}" transform="'
            svg=svg.replace(bas,bas+f'rotate({derece} {x} {y}) ')
        if kirp or mod in ("Uyu","Sevin"):
            i=svg.index(f'<g id="iris{yon}">')
            yay=-26 if mod=="Sevin" else 24
            svg=svg[:i]+f'<path d="M-29 0Q0 {yay} 30 0" fill="none" stroke="#201632" stroke-width="6"/>'+svg[svg.index('</g>',i)+4:]
    ek=""
    if mod=="Kitap oku":
        ek=f"""<g stroke="#221638" stroke-width="4" stroke-linejoin="round">
        <path d="M155 295L240 313L325 295V366L240 383L155 366Z" fill="#239da0"/>
        <path d="M162 285Q206 280 240 307Q274 280 318 285V299L240 319L162 299Z" fill="#fff2cf"/>
        <path d="M240 310Q{240+adim*66} 263 {240+adim*72} 279L240 319" fill="white" stroke="#efcda2"/>
        <path d="M240 319V382M168 315L228 328M252 328L312 315" stroke="#f7dda1"/>
        <path d="M194 330L201 341L213 343L202 350L200 362L191 352L178 352L185 341L181 328Z" fill="#ffdb72" stroke="none"/>
        <circle cx="156" cy="342" r="12" fill="#ffcea8"/><circle cx="324" cy="342" r="12" fill="#ffcea8"/></g>"""
    if mod=="Uyu":
        ek=f'<path transform="translate(0 {adim*8})" d="M344 108h26l-26 27h26M376 62h34l-34 34h34" stroke="#ac8bff" stroke-width="9" stroke-linecap="round" fill="none"/>'
    if dans or mod=="Sevin":
        for x,y in [(64,112),(409,75),(425,198)]:
            ek+=f'<path transform="translate({x} {y+adim*16})" fill="#ff709e" stroke="white" stroke-width="3" d="M0 20C-44 -9 -15 -35 0 -15C15 -35 44 -9 0 20Z"/>'
    ek+=dost(hayvan,renk,adim*.25 if sakin else adim,mod=="Uyu")
    return svg.replace("</svg>",ek+"</svg>")


class Maskot(QWidget):
    def __init__(self, svg, hayvan, renk):
        super().__init__()
        self.veri=(svg,hayvan,renk)
        self.setWindowTitle("PIXART • Sağ tık menüsü")
        self.setWindowFlags(Qt.FramelessWindowHint|Qt.WindowStaysOnTopHint|Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setToolTip("Sağ tık • Hareketler, alarm ve kapatma")
        self.resize(268,268)
        self.alan=QApplication.primaryScreen().availableGeometry()
        self.move(self.alan.right()-280,self.alan.bottom()-270)
        self.mod="Otomatik"
        self.sevinc=0
        self.onbellek={}
        self.yon=-1
        self.adim=0
        self.alarm=None
        self.surukle=None
        self.saat=QTimer(self)
        self.saat.timeout.connect(self.ilerle)
        self.saat.start(50)

    def etkinlik(self):
        if self.sevinc>self.adim:
            return "Sevin"
        if self.mod=="Otomatik":
            sira=["Gez","El salla","Gez","Kitap oku","Dans et","Uyu"]
            return sira[(self.adim//150)%len(sira)]
        return self.mod

    def ilerle(self):
        self.adim+=1
        if self.etkinlik()=="Gez" and self.surukle is None:
            if self.x()<=self.alan.left(): self.yon=1
            if self.x()+self.width()>=self.alan.right(): self.yon=-1
            self.move(self.x()+self.yon*3,self.y())
        if self.alarm and time.time()>=self.alarm:
            self.alarm=None
            QApplication.beep()
            QMessageBox.information(self,"Pixart","Süre doldu! Mola zamanı.")
        self.update()

    def paintEvent(self,event):
        svg,tur,renk=self.veri
        mod=self.etkinlik()
        # Tekrarlanan kareleri yeniden çizmek yerine bellekte tut.
        hiz=4 if mod in ("Dur","Uyu","Kitap oku") else 1
        faz=(self.adim//hiz)%24
        kirp=self.adim%88<3
        anahtar=(mod,faz,kirp)
        if anahtar not in self.onbellek:
            from PySide6.QtGui import QPixmap
            dalga=math.sin(faz*math.pi/12)
            veri=kare(svg,mod,dalga,kirp,tur,renk)
            motor=QSvgRenderer(QByteArray(veri.encode()))
            resim=QPixmap(self.size())
            resim.fill(Qt.transparent)
            kalem=QPainter(resim)
            boy=self.width()-12
            z=abs(dalga)*(10 if mod in ("Dans et","Sevin") else 3)
            motor.render(kalem,QRectF(6,11-z,boy,boy))
            kalem.end()
            if len(self.onbellek)>=72:
                self.onbellek.clear()
            self.onbellek[anahtar]=resim
        kalem=QPainter(self)
        kalem.drawPixmap(0,0,self.onbellek[anahtar])
        kalem.end()

    def mouseDoubleClickEvent(self,e):
        self.sevinc=self.adim+56

    def mousePressEvent(self,e):
        if e.button()==Qt.LeftButton:
            self.surukle=e.globalPosition().toPoint()-self.pos()

    def mouseMoveEvent(self,e):
        if self.surukle is not None:
            self.move(e.globalPosition().toPoint()-self.surukle)

    def mouseReleaseEvent(self,e):
        self.surukle=None

    def contextMenuEvent(self,e):
        menu=QMenu(self)
        for ad in ["Otomatik","Gez","Dur","El salla","Dans et","Kitap oku","Uyu","Küçük","Orta","Büyük","Alarm kur","Alarmı iptal et","Kapat"]:
            menu.addAction(ad)
        self.surukle=self.pos()
        sec=menu.exec(e.globalPos())
        self.surukle=None
        menu.deleteLater()
        if not sec: return
        ad=sec.text()
        if ad=="Kapat":
            QApplication.quit()
        elif ad in ("Küçük","Orta","Büyük"):
            boy={"Küçük":190,"Orta":268,"Büyük":375}[ad]
            self.resize(boy,boy)
            self.move(min(self.x(),self.alan.right()-boy),self.alan.bottom()-boy)
            self.onbellek.clear()
        elif ad=="Alarm kur":
            dk,ok=QInputDialog.getInt(self,"Pixart","Kaç dakika sonra?",25,1,1440)
            if ok: self.alarm=time.time()+60*dk
        elif ad=="Alarmı iptal et":
            self.alarm=None
        else:
            self.mod=ad


if __name__=="__main__":
    import json
    app=QApplication([])
    app.setQuitOnLastWindowClosed(False)
    pencere=Maskot(*json.loads(sys.stdin.buffer.read()))
    pencere.show()
    app.exec()

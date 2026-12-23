"""SVG çizimini 960 x 960 PNG olarak kaydetmek için Qt kullanılır."""
import subprocess
import sys
from pathlib import Path


def donustur(svg):
    # Pixart ortamında Qt yoksa bilgisayardaki Anaconda kurulumunu kullan.
    from importlib.util import find_spec
    python = Path(sys.executable) if find_spec("PySide6") else Path.home() / "anaconda3/python.exe"
    sonuc = subprocess.run([str(python), str(Path(__file__).resolve())], input=svg,
                            capture_output=True, timeout=30)
    if not sonuc.stdout.startswith(b"\x89PNG\r\n\x1a\n"):
        raise RuntimeError("PNG için PySide6 kurulmalı. SVG kaydını da kullanabilirsin.")
    return sonuc.stdout


if __name__ == "__main__":
    from PySide6.QtCore import QBuffer, QIODevice, QByteArray
    from PySide6.QtGui import QImage, QPainter
    from PySide6.QtSvg import QSvgRenderer

    cizim = QSvgRenderer(QByteArray(sys.stdin.buffer.read()))
    if not cizim.isValid():
        raise ValueError("Geçersiz SVG")
    resim = QImage(960, 960, QImage.Format.Format_ARGB32)
    resim.fill(0)
    kalem = QPainter(resim)
    cizim.render(kalem)
    kalem.end()
    tampon = QBuffer()
    tampon.open(QIODevice.OpenModeFlag.WriteOnly)
    resim.save(tampon, "PNG")
    sys.stdout.buffer.write(bytes(tampon.data()))

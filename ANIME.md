# Pixart | Anime atölyesi

Pixart-3D.ipynb mevcut 3D çalışma için kullanılabilir. Yeni Pixart-Anime.ipynb, fotoğraf veya kameradan aldığı ölçülerle iki boyutlu bir anime portresi çizer.

## Çalıştırma

1. Depoyu ZIP olarak indirip çıkarın. Pixart-Anime.ipynb ve pixart_anime.py aynı klasörde olmalı.
2. Projenin environment.yml ortamında JupyterLab açın. Alternatif olarak Python ortamında jupyterlab, ipykernel, ipywidgets 8, mediapipe, numpy ve opencv-contrib-python kurulu olmalı.
3. Pixart-Anime.ipynb içinde Run → Run All Cells seçin. Örnek portre kamera açılmadan görünür.
4. Tek başınıza, önden ve aydınlıkta **Kameradan çek** düğmesine basın veya 15 MB'a kadar JPG/PNG seçin. Kamera, Jupyter çekirdeğinin çalıştığı bilgisayardaki varsayılan cihazdır. Yerel Jupyter kullanın.
5. Gözlüğü, saç uzunluğunu, saç rengini ve temayı değiştirin. **SVG kaydet** ile defterin yanında yeni bir vektör dosyası oluşturun. Tarayıcıda açabilirsiniz.

## Görüntü işleme

OpenCV, kameradan ilk kareleri alıp pozlamayı dengeler ve son kareyi RGB'ye dönüştürür. MediaPipe Face Landmarker ile çıkarılan nokta uzaklıkları yüz genişliğine bölünür. Göz ve çene oranları ile ağız açıklığı SVG çizimindeki boyutları belirler. İfade, ağız köşelerinin dudak merkezine göre konumundan yaklaşık hesaplanır. Yanakların ve alın üstünün medyan renkleri stilize edilir. Saç örneği arka plana denk gelebilir. Saç uzunluğu ve gözlük kullanıcı tercihidir. Çizim birebir yüz kopyası değildir.

Fotoğraf yerel bellekte işlenir. İlk analizde face.task eksikse Google'dan indirilir ve SHA-256 değeri doğrulanır. Bu indirme portreyi göndermez. Kamera ölçümden önce kapatılır. Kişisel çıktıları herkese açık depoya eklemeyin. Paylaşmadan önce hücre çıktılarını temizleyin.

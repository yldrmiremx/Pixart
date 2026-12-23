# Pixart • Anime atölyesi

**Pixart, tek bir fotoğraftan yüz oranlarını ve renkleri ölçerek düzenlenebilir bir 2D karakter çizer.** JupyterLab’de aynı yüzü portre ya da mini beden olarak görebilir, saç ve kıyafeti değiştirebilir, karakteri masaüstü maskotuna dönüştürebilirsin.

<p align="center">
  <img width="30%" src="docs/ornek-1.svg" alt="Gece temalı portre">
  <img width="30%" src="docs/ornek-2.svg" alt="Çift topuzlu, gözlüklü karakter ve kuş">
  <img width="30%" src="docs/ornek-3.svg" alt="Okyanus temalı gömlekli karakter ve kedi">
</p>

*Bu üç çizimi Pixart’ın kendi örnek profiliyle oluşturdum. Her birinde aynı yüz ölçülerini farklı görünüm ve tema ayarlarıyla kullandım.*

[Kurulum](#kurulum) · [İlk karakter](#ilk-karakter) · [Kodun işleyişi](#kodun-işleyişi) · [Teknik sorular ve demo](ANIME.md) · [Önceki portre sürümü](https://github.com/yldrmiremx/Pixart/tree/fc9f2a5c187ffa1b13d29c78571a792e584cb489)

## Kurulum

Windows’ta [Anaconda](https://www.anaconda.com/download) veya Miniconda ve Python 3.12 ile çalışabilirsin. Kamera ve masaüstü maskotu için JupyterLab’i kendi bilgisayarında başlat.

1. GitHub’da **Code → Download ZIP** seç. ZIP’e sağ tıklayıp **Tümünü ayıkla**. İçinde `Pixart-Anime.ipynb`, `atolye.py` ve `environment.yml` bulunan klasörü aç. Yalnızca defteri indirirsen yardımcı modüller eksik kalır.
2. Dosya Gezgini’nde klasörün yolunu kopyala. **Anaconda Prompt** açıp aşağıdaki ilk satırdaki örnek yolu kendi klasörünün yoluyla değiştir.

```bat
cd /d "C:\Projeler\Pixart-main"
conda env create -f environment.yml
conda activate pixart
python -m ipykernel install --user --name pixart --display-name "Python 3.12 (Pixart)"
python -m jupyterlab
```

3. Tarayıcıda açılan JupyterLab’de [Pixart-Anime.ipynb](Pixart-Anime.ipynb) dosyasına çift tıkla. Sağ üstten **Python 3.12 (Pixart)** çekirdeğini seç. **Run → Run All Cells** ile hücreleri çalıştır. Örnek karakter ve düzenleme paneli görünür.

<details>
<summary>Bilgisayarımda pixart ortamı zaten var veya VS Code kullanıyorum</summary>

Python 3.12 kullanan mevcut Pixart ortamını açtıysan yeniden oluşturma. Proje klasöründeki Anaconda Prompt’ta şu komutlarla paketleri kurabilirsin.

```bat
conda activate pixart
python --version
python -m pip install -r requirements.txt
python -m ipykernel install --user --name pixart --display-name "Python 3.12 (Pixart)"
python -m jupyterlab
```

VS Code’da **Python** ve **Jupyter** eklentilerini kur. **File → Open Folder** ile proje klasörünü aç. Defterde **Select Kernel → Python 3.12 (Pixart) → Run All** yolunu izle.

</details>

## İlk karakter

| Adım | Ne yapabilirsin? |
|---|---|
| 1. Görüntü al | **Fotoğraf seç** ile en fazla 15 MB boyutunda JPG veya PNG yükle. **Kameradan çek** tek kare işler ve kamerayı kapatır. |
| 2. Ölçümleri incele | **Yüz noktalarını göster** ile noktaları önizlemede aç. Boy/en oranını ve göz açıklığını incele. |
| 3. Görünümü düzenle | **Portre** veya **Mini beden** seç. Saçsız görünümü, saç modellerini, göz rengini, kıyafeti ve aksesuarları dene. Karakter stilini kullanıcı seçer. |
| 4. Beden ekle | İsteğe bağlı **Tam boy seç** ile ellerin ve ayak bileklerin göründüğü ikinci bir fotoğraf yükle. Omuz, kol ve bacak oranlarını ve giysi renklerini incele. |
| 5. Kaydet | **SVG kaydet** ölçeklenebilir çizimi, **PNG kaydet** 960 × 960 piksel görseli defterin çalıştığı klasöre yazar. Dosya bağlantısı panelde görünür. |

**Maskot** için mini beden görünümünde bir dost seçip **Maskotu aç** düğmesine bas. Sürükleyerek taşı, çift tıklayarak sevindir. Sağ tık menüsünden **Kitap oku**, **Gez**, **Alarm kur** veya **Kapat** seçeneklerini kullan. Dost fotoğrafından orta bölgenin rengi alınır. Türü kullanıcı seçer.

## Kodun işleyişi

1. [pixart_anime.py](pixart_anime.py) görüntüyü OpenCV ile okuyup BGR kanallarını RGB sırasına getirir. Uzun kenarı 1.280 pikseli aşan kareleri küçültür. MediaPipe Face Landmarker ile tek yüzü kontrol eder.
2. [analiz.py](analiz.py) ve yüz ölçüm kodu, NumPy ile noktalar arasındaki mesafeleri hesaplar. Örneğin 40 piksel genişliğindeki bir göz, 200 piksellik bir yüzde **0,20** oranını verir. Çekim uzaklığı değiştiğinde bu oran daha az değişir. Renkler küçük bölgelerdeki piksel değerlerinin medyanından tahmin edilir.
3. [cizim.py](cizim.py) ölçümleri SVG çizgisinin koordinatlarına, boyutlarına ve renklerine aktarır. [atolye.py](atolye.py) ipywidgets ile seçimleri izler. Tema değişince mevcut ölçüleri kullanarak çizimi yeniler.
4. [png_kayit.py](png_kayit.py) SVG’yi PySide6 ile PNG’ye dönüştürür. [maskot.py](maskot.py) masaüstü penceresini ve hareketleri, [dost.py](dost.py) hayvan çizimlerini yönetir.

**Sınırlar ve gizlilik.** Pixart kimlik tespiti yapmaz. Işık, arka plan ve kadraj özellikle saç, ten ve göz rengi tahminini etkileyebilir. Beden değerleri göreli oranlardır. Yerel kurulumda görüntüler bilgisayarda işlenir. İlk yüz analizinde eksikse [MediaPipe modeli](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task) indirilir, dosya özeti doğrulanır ve `face.task` olarak saklanır. Defter paylaşmadan önce fotoğraflı çıktıları temizle.

## Sorun giderme

| Belirti | Çözüm |
|---|---|
| `No module named atolye` | ZIP’i tamamen çıkardığını ve .py dosyalarının defterle aynı klasörde olduğunu kontrol et. |
| `cv2`, `mediapipe` veya widget hatası | Pixart çekirdeğini seç. Gerekirse paketleri bu ortamda yükleyip çekirdeği yeniden başlat ve tüm hücreleri çalıştır. |
| Model indirilemiyor | İnternet ve klasöre yazma erişimini kontrol et. İndirdiğin modelin dosya adı `face.task` olmalı. |
| Tek yüz uyarısı | Aydınlık ortamda karşıdan çekilmiş, tek kişilik daha yakın bir portre kullan. |
| Tam boy, PNG veya maskot açılmıyor | Tam boy için MediaPipe 0.10.21, PNG ve masaüstü penceresi için PySide6 gerekiyor. Kurulumdan sonra çekirdeği yeniden başlat. |

## Test

[test_pixart.py](test_pixart.py) iki farklı tek kişilik görselle ölçümlerin değişmesini, geçersiz girdileri, kamera taklidini, 1.728 stil kombinasyonunun SVG çıktısını ve PNG/SVG kaydını kontrol eder. İlk görseldeki yüz kırpımı için scikit-image paketinin `astronaut.png` örneğini, ikinci görsel için Matplotlib’in `grace_hopper.jpg` dosyasını kullan. Dosyaları bilgisayarındaki konumlarıyla belirt.

```bat
python test_pixart.py "C:\Ornekler\astronaut.png" "C:\Ornekler\grace_hopper.jpg"
```

Başarılı çalışmada son satırda `PASS 1728` görünür. Bu sayı farklı çizim ayarlarını ifade eder. Yüz benzerliği için bir doğruluk ölçüsü değildir.

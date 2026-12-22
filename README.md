# 🎨 PixartAnime | Kişiselleştirilmiş Anime Portresi

**Görüntü işleme teknikleriyle bir fotoğraftan stilize, kişiselleştirilebilir 2D anime portresi oluşturma uygulaması.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-Image%20Processing-5C3EE8?logo=opencv&logoColor=white) ![MediaPipe](https://img.shields.io/badge/MediaPipe-Face%20Landmarker-0097A7) ![Jupyter](https://img.shields.io/badge/JupyterLab-Notebook-F37626?logo=jupyter&logoColor=white)

> **Proje türü:** Üniversite Görüntü İşleme dersi / eğitim projesi  
> **Geliştirici:** [İrem Yıldırım](https://github.com/yldrmiremx)  
> **Durum:** JupyterLab üzerinde tek kare fotoğraf analizi ve SVG portre üretimi. Henüz mobil uygulama veya sürekli canlı yüz takibi değil.

## 🌟 Proje hakkında

PixartAnime, kameradan çekilen tek bir kareyi veya yüklenen JPG/PNG fotoğrafını işleyerek anime tarzında bir portre oluşturur. Bir görüntüyü doğrudan anime filtresinden geçirmek yerine, **yüzdeki referans noktalarını ve renkleri analiz eder; elde edilen ölçümleri önceden tasarlanan 2D SVG karakterin parametrelerine uygular.** Çıktı daha sonra tema, saç rengi, saç uzunluğu ve gözlük seçeneğiyle özelleştirilebilir.

Bu proje, yüz tanıma/kimlik doğrulama veya üretken yapay zekâ ile fotogerçekçi görüntü üretme uygulaması değildir. Fotoğrafın birebir kopyasını değil, yüz özelliklerinden ilham alan **stilize bir avatar** üretir.

## ✨ Neler yapabiliyor?

- **Fotoğraf girişi:** Bilgisayardan JPG/JPEG/PNG yükleme (en fazla 15 MB).
- **Kamera:** Bilgisayarın varsayılan kamerasından **tek kare** çekme.
- **Yüz analizi:** MediaPipe Face Landmarker ile yüz referans noktalarının bulunması.
- **Kişiselleştirme:** Göz büyüklüğü ve aralığı, çene oranı, ağız açıklığı ve gülümseme gibi ölçümlerin SVG çizimine aktarılması.
- **Renk çıkarımı:** Yanaklardan yaklaşık ten rengi, alın üzerindeki örnekten yaklaşık saç rengi belirleme.
- **Stil:** Gece, Sakura ve Okyanus temaları; saç rengi ve uzunluğu; gözlük seçeneği.
- **Çıktı:** 480 × 480 koordinat alanında, ölçeklenebilir **SVG** dosyası kaydetme.
- **Kontrollü hata yönetimi:** Tek yüz tespit edilemediğinde veya görüntü uygun olmadığında anlaşılır uyarı gösterme.

**Sınırlar:** Tam vücut analizi, kişiye özel tüm saç modellerinin otomatik tanınması, cinsiyet seçimi, evcil hayvan avatarı, Kotlin/Android arayüzü ve sürekli canlı video takibi bu depodaki mevcut sürümde yer almıyor. Bunlar sonraki geliştirmeler için değerlendirilebilir.

## 🧠 Nasıl çalışıyor?

```mermaid
flowchart LR
    A["Kamera veya fotoğraf"] --> B["OpenCV ile görüntü hazırlama"]
    B --> C["MediaPipe yüz noktaları"]
    C --> D{"Uygun tek yüz?"}
    D -->|Hayır| E["Uyarı"]
    D -->|Evet| F["Geometri ve renk analizi"]
    F --> G["Parametrik SVG portre"]
    G --> H["Stil seçenekleri"]
    H --> I["SVG kaydet"]
```

1. OpenCV, kameradan görüntü alır veya yüklenen fotoğrafı çözümler ve BGR → RGB dönüşümünü gerçekleştirir.
2. Büyük görüntüler gerektiğinde küçültülür; MediaPipe Face Landmarker yüz noktalarını çıkarır.
3. NumPy ile noktalar arasındaki uzaklıklar, yüz genişliğine göre normalize edilerek göz ve çene gibi oranlar hesaplanır.
4. Yanak ve saç bölgesi çevresinden alınan piksel örneklerinin medyanı üzerinden yaklaşık renk tahmini yapılır.
5. Yüz oranları ve renkler, Python ile oluşturulmuş SVG vektör şekillerine uygulanır.
6. Jupyter arayüzündeki stil seçimleri çizimi yeniden oluşturur; **SVG kaydet** çıktıyı diske yazar.

## 🛠️ Kullanılan teknolojiler

| Teknoloji | Projedeki rolü |
|---|---|
| **Python 3.12** | Temel uygulama ve çizim mantığı |
| **OpenCV** | Kameradan kare alma, görüntü okuma, yeniden boyutlandırma ve renk dönüşümü |
| **MediaPipe Face Landmarker** | Yüz işaret noktalarını tespit etme |
| **NumPy** | Nokta uzaklığı, oran ve piksel tabanlı renk hesaplamaları |
| **JupyterLab + ipywidgets** | Etkileşimli arayüz, yükleme, butonlar ve stil seçenekleri |
| **IPython** | SVG önizlemesi ve indirilebilir dosya bağlantısı |
| **SVG** | Çözünürlükten bağımsız 2D karakter çizimi |
| **Conda** | Tekrarlanabilir Python ortamı tanımı |

`environment.yml` ayrıca Matplotlib bağımlılığını içerir; mevcut portre çizimi Matplotlib yerine SVG kullanır.

## 🚀 Kurulum ve çalıştırma (Windows)

**Önerilen ortam:** Anaconda veya Miniconda, Windows ve Python 3.12. Bu depoda çalıştırılan kullanıcı arayüzü **Jupyter Notebook** içindedir; `pixart_anime.py` dosyasını tek başına çalıştırmak uygulama panelini başlatmaz.

### 1 — Projeyi bilgisayara alın

Git kuruluysa PowerShell veya Anaconda Prompt'ta:

```powershell
git clone https://github.com/yldrmiremx/Pixart.git
cd Pixart
```

Git olmadan da GitHub'da **Code → Download ZIP** seçeneğiyle indirebilir, ZIP'ten çıkarıp proje klasörünü açabilirsiniz.

### 2 — Ortamı kurun

**Anaconda Prompt** açın ve proje klasöründe:

```powershell
conda env create -f environment.yml
conda activate pixart
```

> **Not:** Ortam dosyasındaki paket sürümleri kurulmadan önce bu işletim sistemindeki paket erişilebilirliği doğrulanmalıdır. Kurulum hata verirse hata mesajını inceleyin; sürümleri rastgele değiştirmeyin.

### 3 — JupyterLab'i başlatın

```powershell
jupyter lab
```

Açılan JupyterLab ekranında **`Pixart-Anime.ipynb`** dosyasını seçin. Gerekirse doğru Python çekirdeğini seçip **Run → Run All Cells** komutunu çalıştırın. Başlangıçta örnek karakter ve kontrol paneli görünür.

### 4 — Kendi karakterinizi oluşturun

1. **Kameradan çek** ile tek kare alın veya **Fotoğraf seç** ile JPG/PNG yükleyin.
2. En iyi sonuç için tek kişi, önden yüz ve yeterli aydınlatma kullanın.
3. Oluşturulan portrede **Tema**, **Saç rengi**, **Uzun saç** ve **Gözlük** seçeneklerini değiştirin.
4. **SVG kaydet** düğmesine basın. Çizim, Jupyter çekirdeğinin çalışma dizinine zaman damgalı `Pixart-*.svg` adıyla kaydedilir.

**İlk analizde internet gerekebilir:** `face.task` modeli bilgisayarda yoksa MediaPipe model deposundan indirilir ve SHA-256 özeti doğrulanır. Yüklenen yüz fotoğrafı bu indirme işleminde sunucuya gönderilmez.

## 📁 Proje dosyaları

```text
Pixart/
├── Pixart-Anime.ipynb    # Jupyter kullanıcı arayüzü
├── pixart_anime.py       # Kamera, yüz analizi, SVG çizimi
├── environment.yml      # Conda / pip bağımlılıkları
├── ANIME.md             # Teknik kullanım notları
├── README.md            # Bu tanıtım ve kurulum rehberi
├── .gitignore           # Yerel ve kişisel dosyaları hariç tutma
└── .gitattributes
```

## 🔎 Görüntü işleme dersinde anlatılabilecek noktalar

**Yüz noktaları (landmarks):** Göz, ağız ve çene çevresinde belirlenen referans koordinatlar.  
**Normalizasyon:** Mesafelerin yüz genişliğine bölünmesiyle farklı görüntü boyutları arasında daha tutarlı özellikler.  
**Renk analizi:** Küçük görüntü bölgelerindeki RGB piksel değerlerinin medyanı; parlaklık ve arka plan nedeniyle yaklaşık sonuç verir.  
**Parametrik görselleştirme:** Ölçüm değerlerinin SVG çiziminin geometrisini değiştirmesi.

Detaylı formüller, fonksiyonlar ve kullanım notları için [ANIME.md](ANIME.md) ve [pixart_anime.py](pixart_anime.py) dosyalarına bakabilirsiniz.

## 🔒 Gizlilik ve sınırlamalar

- Fotoğraf yerel bellekte analiz edilir; uygulama kaynak fotoğrafı ayrı bir görüntü dosyası olarak kaydetmez.
- Kamera yalnızca tek karelik çekimde açılır ve sonrasında bırakılır.
- Kamuya açık GitHub depolarına kişisel fotoğrafları ve kişisel bilgi içeren notebook çıktılarını yüklemeyin.
- Saç renk tahmini, örneklemenin arka plana denk gelmesi nedeniyle yanıltıcı olabilir.
- Çıktı sanatsal bir portredir; biyometrik kimlik doğrulaması veya tam fiziksel benzerlik iddiası taşımaz.

## 🧩 Sorun giderme

| Problem | Kontrol |
|---|---|
| `conda` tanınmıyor | Komutları Anaconda Prompt'ta çalıştırın veya Conda kurulumunu kontrol edin. |
| `ModuleNotFoundError` | `pixart` ortamını etkinleştirin ve aynı çekirdeği Jupyter'da seçin. |
| Kamera açılmıyor | Windows kamera izinlerini ve kamerayı kullanan diğer uygulamaları kontrol edin. |
| Tek yüz uyarısı | Kadraja tek kişi alın, yüzü önden ve aydınlık gösterin. |
| Model indirilemiyor | İnternet bağlantısını ve `face.task` model erişimini kontrol edin. |
| Karakter yeterince benzemiyor | Işık, bakış açısı ve mevcut manuel stil seçeneklerini değiştirin. |

## 🗺️ Yol haritası

- [ ] Daha çeşitli saç ve yüz şekli şablonları
- [ ] İsteğe bağlı karakter/cinsiyet görünüm seçenekleri
- [ ] Genişletilmiş kıyafet, aksesuar ve evcil hayvan karakterleri
- [ ] PNG dışa aktarma
- [ ] Otomatik testler ve kurulum doğrulaması
- [ ] Gerçek zamanlı kamera analizi ve Android/Kotlin entegrasyonu (ayrı geliştirme aşaması)

---

## 🌍 English summary

**PixartAnime** is a Python-based academic image-processing project that creates a customizable **2D anime-inspired SVG portrait** from a photograph or a single webcam frame. It uses **OpenCV** for image input and preprocessing, **MediaPipe Face Landmarker** to identify facial landmarks, and **NumPy** to calculate facial proportions and sample colors. A JupyterLab interface built with **ipywidgets** allows users to customize the generated portrait and export it as SVG.

**Run:** Clone the repository, create the environment using `conda env create -f environment.yml`, activate it with `conda activate pixart`, start `jupyter lab`, open `Pixart-Anime.ipynb`, and select **Run All Cells**.

**Scope:** Single-frame image processing and template-based 2D vector drawing—not identity recognition, continuous face tracking, a generative image model, or an Android app.

**Developer:** [İrem Yıldırım](https://github.com/yldrmiremx) · **Purpose:** Image Processing coursework and portfolio demonstration.

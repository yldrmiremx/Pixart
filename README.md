# Pixart | Anime Atölyesi

**Fotoğrafınızdan ilham alan, kişiselleştirilebilir anime portreleri oluşturun.**

Pixart, Görüntü İşleme dersi kapsamında geliştirilen bir Python projesidir. Kameradan alınan bir görüntüyü veya bilgisayardan seçilen bir fotoğrafı analiz ederek yüzün belirli özelliklerini iki boyutlu, anime tarzında bir dijital karaktere aktarır. Kullanıcı, oluşturulan karakterin görünümünü düzenleyebilir ve çizimi SVG formatında kaydedebilir.

## İçindekiler

- [Projenin amacı](#projenin-amacı)
- [Özellikler](#özellikler)
- [Nasıl çalışır?](#nasıl-çalışır)
- [Kullanılan teknolojiler](#kullanılan-teknolojiler)
- [Kurulum ve çalıştırma](#kurulum-ve-çalıştırma)
- [Kullanım kılavuzu](#kullanım-kılavuzu)
- [Dosya yapısı](#dosya-yapısı)
- [Teknik çalışma mantığı](#teknik-çalışma-mantığı)
- [Gizlilik](#gizlilik)
- [Sorun giderme](#sorun-giderme)
- [Projenin durumu](#projenin-durumu)

## Projenin amacı

Projenin amacı, görüntü işleme tekniklerini dijital karakter tasarımıyla birleştirmektir. Kullanıcının yüzündeki geometrik oranlar ve renk bilgileri, önceden tasarlanmış bir anime çiziminin özelliklerini belirlemek için kullanılır. Böylece görüntü alma, ön işleme, yüz noktalarının tespiti, özellik çıkarımı ve görselleştirme aşamaları tek bir uygulamada deneyimlenebilir.

Pixart bir yüz tanıma veya kimlik doğrulama sistemi değildir. Fotoğrafın birebir kopyasını üretmek yerine yüz ölçülerinden esinlenen stilize bir portre oluşturur.

## Özellikler

- Varsayılan bilgisayar kamerasından tek kare alma.
- JPG, JPEG veya PNG fotoğraf yükleme (en fazla 15 MB).
- MediaPipe ile yüz noktalarının otomatik tespiti.
- Göz boyutu, göz aralığı, çene genişliği ve ağız ifadesinin portreye yansıtılması.
- Yanaklardan ten rengi, alın üstünden yaklaşık saç rengi çıkarımı.
- Gece, Sakura ve Okyanus olmak üzere üç farklı renk teması.
- Otomatik saç rengi veya Gece moru, Bakır, Bal ve Koyu renk seçenekleri.
- Uzun/kısa saç ve gözlük seçenekleri.
- Kamera kullanmadan örnek karakteri inceleme ve düzenleme.
- 480 × 480 koordinat alanına sahip SVG portre oluşturma ve kaydetme.
- Hatalı görüntülerde kullanıcıya açıklayıcı mesaj gösterme ve önceki portreyi koruma.

## Nasıl çalışır?

```mermaid
flowchart TD
    A[Fotoğraf seç veya kameradan çek] --> B[OpenCV ile görüntüyü hazırla]
    B --> C[MediaPipe ile yüz noktalarını tespit et]
    C --> D{Tek ve uygun bir yüz var mı?}
    D -->|Hayır| E[Uyarı göster]
    D -->|Evet| F[Yüz oranlarını ve renkleri hesapla]
    F --> G[Anime portresini SVG olarak çiz]
    G --> H[Temayı ve görünümü kişiselleştir]
    H --> I[SVG dosyasını kaydet]
```

Örneğin, kullanıcı kameraya karşıdan baktığında sistem yüzündeki göz ve çene noktalarını bulur. Bu noktalar arasındaki mesafeleri hesaplayarak anime karakterinin gözlerini ve yüz biçimini değiştirir. Kullanıcı daha sonra saç rengini, temasını veya gözlüğünü seçebilir.

## Kullanılan teknolojiler

| Teknoloji | Projedeki görevi |
|---|---|
| Python 3.12 | Uygulamanın temel programlama dili |
| OpenCV | Kameradan görüntü alma, fotoğraf okuma, boyutlandırma ve renk dönüşümü |
| MediaPipe Face Landmarker | Yüz üzerindeki referans noktalarını tespit etme |
| NumPy | Mesafe, oran, renk ve dizi hesaplamaları |
| JupyterLab | Uygulamanın çalıştırıldığı etkileşimli ortam |
| ipywidgets | Düğmeler, fotoğraf yükleme ve kişiselleştirme kontrolleri |
| IPython | Portreyi ve dosya bağlantısını defter içinde gösterme |
| SVG | Ölçeklenebilir vektör portre formatı |
| Conda | Python ortamını ve bağımlılıkları yönetme |

`environment.yml` dosyasında Matplotlib de tanımlıdır; incelenen anime kodunda doğrudan kullanılmamaktadır.

## Kurulum ve çalıştırma

### Gereksinimler

- Anaconda veya Miniconda
- Yerel bilgisayarda çalışan JupyterLab
- Kamera özelliği kullanılacaksa erişilebilir bir kamera
- İlk yüz analizinde model dosyasını indirmek için internet bağlantısı (model önceden mevcut değilse)

### 1. Projeyi indirin

GitHub deposunda **Code → Download ZIP** seçeneğini kullanın ve ZIP dosyasını bir klasöre çıkarın. Alternatif olarak, depo erişiminiz ve Git kurulumunuz varsa:

```bash
git clone https://github.com/yldrmiremx/Pixart.git
cd Pixart
```

### 2. Python ortamını oluşturun

Windows'ta Anaconda Prompt'u açın ve `environment.yml` dosyasının bulunduğu klasöre geçin. Örneğin, kendi klasör yolunuzu kullanarak:

```bash
cd "C:\Users\Kullanici\Downloads\Pixart-main"
conda env create -f environment.yml
conda activate pixart
```

Ortam dosyası Python 3.12 ve gerekli paketleri tanımlar. Paket sürümlerinin kurulabilirliği kullanılan platforma ve paket depolarına bağlıdır. Kurulum hatası alırsanız hata mesajını kontrol edin; ortam dosyasındaki sürümleri rastgele değiştirmeyin.

### 3. JupyterLab'i başlatın

```bash
jupyter lab
```

JupyterLab açıldığında:

1. `Pixart-Anime.ipynb` dosyasını açın.
2. Gerekirse `pixart` ortamına ait Python çekirdeğini seçin.
3. Üst menüden **Run → Run All Cells** seçeneğine basın.
4. Örnek anime karakteri ve kontrol paneli görüntülenecektir.

`Pixart-Anime.ipynb` ile `pixart_anime.py` aynı klasörde kalmalıdır. Python dosyasını tek başına çalıştırmak kullanıcı arayüzünü başlatmaz.

## Kullanım kılavuzu

| Kontrol | Kullanımı |
|---|---|
| Kameradan çek | Kameradan tek kare alır ve yüzü analiz eder. |
| Fotoğraf seç | Bilgisayardan bir JPG, JPEG veya PNG yükler. |
| Tema | Gece, Sakura veya Okyanus renk paletini seçer. |
| Saç rengi | Otomatik tahmini kullanır veya seçilen rengi uygular. |
| Uzun saç | İşaret kaldırıldığında kısa saç çizimine geçer. |
| Gözlük | Karaktere gözlük ekler veya kaldırır. |
| SVG kaydet | Portreyi tarih ve saat içeren benzersiz bir dosya adıyla kaydeder. |
| Örneğe dön | Örnek karakteri ve varsayılan stil ayarlarını geri yükler. |

İyi bir sonuç için yüzünüzü ortalayın, kameraya karşıdan bakın ve ışığın yüzünüze gelmesini sağlayın. Görüntüde yalnızca bir kişi bulunmalıdır. Portre hazır olduğunda stil seçeneklerini değiştirebilir ve SVG kaydet düğmesine basabilirsiniz. Oluşan bağlantıya tıklayarak çizimi açabilir veya JupyterLab dosya panelinden dosyaya ulaşabilirsiniz.

SVG, vektör tabanlı bir görüntü formatıdır. Çizim tarayıcıda açılabilir ve büyütüldüğünde piksel tabanlı görüntüler gibi kalite kaybına uğramaz.

## Dosya yapısı

```text
Pixart-main/
├── Pixart-Anime.ipynb   # Kullanıcı arayüzü ve etkileşimler
├── pixart_anime.py      # Görüntü işleme, yüz ölçümü ve SVG çizimi
├── environment.yml     # Python ortamı ve bağımlılıklar
├── ANIME.md            # Anime modülünün kullanım ve teknik notları
├── README.md           # Proje tanıtımı ve kullanım kılavuzu
├── .gitignore          # Git tarafından izlenmeyecek dosyalar
└── .gitattributes      # Git dosya davranışı ayarları
```

İlk yüz analizinde `face.task` model dosyası gerekirse oluşturulur. Kaydedilen portreler Jupyter çekirdeğinin çalışma klasöründe `Pixart-... .svg` biçiminde oluşturulur; dosya adında tarih, saat ve mikrosaniye bilgisi bulunur.

## Teknik çalışma mantığı

### 1. Görüntünün alınması ve ön işlenmesi

`kamera()` fonksiyonu OpenCV ile varsayılan kamerayı açar, otomatik pozlamanın dengelenmesi için altı kare okur ve son kareyi kullanır. Kamera her durumda kapatılır. `oku()` fonksiyonu yüklenen fotoğrafı bellekten çözümler. Her iki yöntem de görüntüyü BGR renk düzeninden RGB düzenine dönüştürür.

### 2. Yüz noktalarının tespiti

`olc()` fonksiyonu, en uzun kenarı 1280 pikseli aşan görüntüleri orantılı biçimde küçültür. MediaPipe Face Landmarker ile yüz noktalarını bulur. Yüz yoksa veya birden fazla yüz varsa analiz durdurulur. Ayrıca yüz genişliği ve burun-yüz kenarı mesafelerindeki asimetri kontrol edilerek çok uzak veya belirgin biçimde yana dönük yüzler elenir.

### 3. Özellik çıkarımı

Yüz noktaları piksel koordinatlarına dönüştürülür. Noktalar arasındaki Öklid mesafeleri yüz genişliğine bölünerek görüntü boyutundan daha az etkilenen oranlar elde edilir. Çizimde kullanılan geometrik parametreler 0–1 aralığına sınırlandırılır.

| Parametre | Çizime etkisi |
|---|---|
| `jaw` | Çene ve yüz genişliği |
| `eyes` | Göz çiziminin ölçeği |
| `gap` | Gözlerin yatay aralığı |
| `smile` | Ağız köşelerinin konumu |
| `mouth` | Ağız açıklığı |
| `skin` | Yanak bölgelerinden elde edilen ten rengi |
| `hair` | Alın üstünden tahmin edilen saç rengi |

Renk örnekleri küçük bölgelerdeki piksel değerlerinin medyanı kullanılarak hesaplanır. Saç rengi örneği arka plana denk gelebileceği için sonuç kesin değildir; kod bazı uygunsuz örneklerde varsayılan bir renk kullanır.

### 4. Parametrik portre üretimi

`ciz()` fonksiyonu ölçülen özellikleri SVG şekillerinin koordinatlarına, boyutlarına ve renklerine aktarır. Yüz, gözler, ağız, saç, kıyafet ve aksesuarlar vektör şekilleriyle çizilir. Bu yöntem üretken yapay zekâ ile yeni bir fotoğraf üretmekten farklıdır: yüz ölçüleri, tasarlanmış çizim şablonunun parametrelerini değiştirir.

### 5. Arayüz ve çıktı

Jupyter defterindeki `atolye()` fonksiyonu kullanıcı kontrollerini oluşturur. Stil değişikliklerinde mevcut profil yeniden çizilir; yeni fotoğraf analizi gerekmez. Kaydetme işlemi yalnızca SVG çizimini dosyaya yazar.

## Gizlilik

- Kaynak fotoğraf uygulama kodu tarafından ayrı bir görüntü dosyası olarak diske yazılmaz; analiz yerel bellekte yapılır.
- Kamera tek karelik işlem için kullanılır ve ardından kapatılır.
- İlk analizde `face.task` eksikse model Google sunucusundan indirilir. Bu işlem kaynak fotoğrafı sunucuya göndermez.
- Model dosyasının SHA-256 özeti kontrol edilir.
- Kişisel portreleri veya kişisel veri içeren defter çıktılarını herkese açık depolara yüklemeyin. Paylaşmadan önce hücre çıktılarını temizleyin.

## Sorun giderme

| Sorun | Çözüm |
|---|---|
| Kamera açılmıyor | Kamera izinlerini kontrol edin, kamerayı kullanan diğer uygulamaları kapatın veya fotoğraf yükleyin. |
| Tek bir yüz gerekli uyarısı | Görüntüde yalnızca bir yüz olduğundan emin olun. |
| Yaklaşma veya karşıdan bakma uyarısı | Yüzünüzü kadraja ortalayın ve kameraya karşıdan bakın. |
| Fotoğraf okunamıyor | Geçerli bir JPG/PNG ve 15 MB altında bir dosya seçin. |
| `ModuleNotFoundError` | Conda ortamının etkin ve doğru Jupyter çekirdeğinin seçili olduğunu kontrol edin. |
| `face.task` doğrulanamadı | Hatalı model dosyasını kaldırıp güvenilir kaynaktan yeniden indirilmesini sağlayın. |
| Portre beklediğiniz kadar benzemiyor | Işığı ve açıyı düzeltin; saç ve gözlük gibi stil seçeneklerini elle düzenleyin. |

## Projenin durumu

Pixart'ın ilk aşaması, fotoğraftaki yüz oranlarını parametrik bir 3D karaktere aktarma hedefiyle başlamıştır. Mevcut ana dalın anime modülü ise iki boyutlu SVG portre üretimine odaklanmaktadır. İlk aşamaya ait README notlarına göre prototip ve raporlar `ilk-asama/yerel-calismalar` dalında bulunmaktadır. İlk yerel çalışmalar 14–15 Aralık 2026, Git kayıtları ise 18 Aralık 2026 tarihlidir.

Bu ana dalda sürekli canlı yüz takibi, Android/Kotlin uygulaması veya 3D karakter modülü bulunmamaktadır. Kamera özelliği tek kare analizidir.

### Gelecekte geliştirilebilecek özellikler

- Sürekli kamera akışı üzerinden gerçek zamanlı yüz takibi.
- Daha fazla saç, aksesuar ve karakter şablonu.
- PNG dışa aktarma seçeneği.
- Mobil uygulama entegrasyonu.
- Farklı ışık koşullarında daha güvenilir renk tahmini.
- Otomatik testler ve farklı cihazlarda performans değerlendirmesi.

## Akademik kapsam

Pixart, Görüntü İşleme dersi için geliştirilen bireysel bir eğitim projesidir. Görüntü ön işleme, yüz noktası tespiti, geometrik özellik çıkarımı, renk analizi ve parametrik görselleştirme konularının uygulamalı bir örneğini sunar.

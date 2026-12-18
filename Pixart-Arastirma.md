# Pixart | Görüntü işleme ve masaüstü karakteri
**15 Aralık 2026 · YBS · Bireysel proje · Ocak 2027 teslimi**

## Kalite kontrol sonucu

**Ana tarama için önden görüntü kullanın.** İki fotoğrafla yapılan denemede, tam profilde sonuç alamayan model aynı görüntünün elle seçilen yakın kadrajlarında yüz buldu. Profil fotoğrafını bere ve kulaklık gibi ayrıntıları kontrol etmek için kullanmak uygun. Bir sonraki denemede yüz oranlarını önden ve göz hizasında ikinci bir çekimle karşılaştırın.

| Alan | Durum | Dayanak |
|---|---|---|
| Temiz Conda kurulumu | Geçti | Windows'ta environment.yml ile yeni bir ortam oluşturuldu. pip check bağımlılık hatası bulmadı. |
| JupyterLab | Geçti | Yerel sunucu açıldı. Defter Python çekirdeğinde iki modda baştan sona çalıştı. JupyterLab arayüzünde kayıt modunda 9 kod hücresi hatasız çalıştı. |
| Anaconda Navigator | Doğrulanmadı | Bu makinede Navigator arayüzü tespit edilemedi. Taşınabilir Conda ile yapılan test Navigator'daki içe aktarma adımını kapsamıyor. |
| Geçersiz veri | Geçti | İlk yerel sürümde 18 olumsuz test beklenen hatayı üretti. Ayrıca sınırları tam kaplayan geçerli bir kutu kabul edildi. |
| Kamera, 3D ve masaüstü | Henüz sınanmadı | Bu paket iki fotoğraf üzerinde görüntü işleme deneyidir. |
| Kavram görselleri | Dosyalar sağlam | 18 farklı 1254 × 1254 RGB PNG arşivleriyle eşleşti. 12 görsellik galeri 390 ve 1160 piksel genişliklerinde eksiksiz açıldı. |

Önceki defterdeki otomatik geçici klasör araması kaldırıldı. Artık eksik veya yanlış boyutlu fotoğrafla sessizce devam edilmez. Kısmen taşan kutular reddedilir. Her denemede çekirdeği yeniden başlatın.

## 1. Deney ve ölçümler

**Kayıtlı koşu** · Windows, yaklaşık 16 GB RAM, RTX 3050 Laptop 4 GB. Model günlüklerinde CPU yürütmesi görüldü. Python 3.12.16, JupyterLab 4.7.0, MediaPipe 1.4.0, OpenCV paketi 5.1.0.95 ve NumPy 2.5.5 kullanıldı. Fotoğraflar ve modeller ZIP'e eklenmedi. Paylaşılan sürümde fotoğraf özetleri çıkarıldı. Model ve ölçüm kaydının özetleri korundu. [Ölçüm kaydı](Pixart-Olcum.json) dosyasında 6 koşulun 60 süresi ve sayımlar bulunur.

| Görüntü | Yüz noktası | Mimik katsayısı | Ortanca süre |
|---|---:|---:|---:|
| Ön, 1200 × 1600 | 478 | 52 | 11,89 ms |
| Profil, 1152 × 2048 | 0 | 0 | 10,40 ms |
| Profil, 950 × 950 | 478 | 52 | 11,98 ms |
| Profil, 700 × 700 | 478 | 52 | 11,01 ms |

Her koşulda bir ısınma çağrısının ardından on tekrar yapıldı. Tam profildeki 10,40 ms sonuç alınamayan bir aramanın maliyetidir. İlk sanal ortamda önden kare için 8,62 ms, eski defterin temiz Conda ortamındaki tekrarında 19,41 ms ölçüldü. Yeni defterin modelleri önbellekten aldığı ayrı denemede bu değer 22,00 ms oldu. Çalışmalar arasında bilgisayar yükü kontrol edilmedi. Süre farkını belirli bir sürüme bağlayamayız. Tek model çağrısından uygulama FPS değeri hesaplanamaz.

**Kadraj duyarlılığı** · İlk 950 × 950 kutunun sol üst köşesi (0, 510), 700 × 700 kutununki (150, 695). 950 piksel genişlik ve yükseklik sabitken x = 0, 70, 140 ve y = 450, 510, 570 kombinasyonlarında 9/9 kez yüz bulundu. Bu dokuz pencere ilk 950 × 950 kutuyu da içerir. Hepsi aynı profile aittir. Düz siyah 640 × 640 kontrol karesinde yüz bulunmadı.

**Eşik deneyi** · Tam profilde yüz algılama ve yüz varlığı eşikleri birlikte 0,50 ve 0,30 iken yüz bulunmadı. 0,15'te çıktı alındı. Bu sonuç eşikleri genel olarak düşürmek için yeterli kanıt sağlamaz. 478 nokta ve 52 katsayı modelin çıktı boyutlarını gösterir. Gizli kalan yüz noktaları tahmindir. [MediaPipe Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker)

### Saç ve bere bölgeleri

| Seçim | Toplam piksel | İncelenen sınıf | Sınıfa atanan piksel | Pay |
|---|---:|---|---:|---:|
| Ön saç, ilk kutu | 10.500 | Saç | 10.500 | %100,00 |
| Ön saç, geniş kutu | 49.700 | Saç | 35.133 | %70,69 |
| Bere, ilk kutu | 34.500 | Diğer | 34.500 | %100,00 |
| Bere, geniş kutu | 82.500 | Diğer | 81.914 | %99,29 |

Her kutu dört yönde 50 piksel genişletildi. Pay, sınıfa atanan piksel sayısının o kutudaki tüm piksellere oranıdır. Çevre de kutuya girdiği için ölçü değişir. İncelenen iki küçük kutuda görülen %100 değerleri bir doğruluk puanı vermez. Diğer sınıfı aksesuarları da içerir. Bere türü ve deseni algılanmadı. [MediaPipe Image Segmenter](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)

Tam çözünürlükte bölütleme ortancaları önden görüntüde **207,23 ms**, profilde **222,50 ms** oldu. Canlı takipte yüz analizini ayrı çalıştırın. Saç ve kıyafet maskelerini tarama veya kombin değişimi sırasında güncelleyin.

## 2. Yeniden çalıştırma

1. ZIP dosyasındaki dört dosyayı aynı klasöre çıkarın. [environment.yml](environment.yml) tanımını Anaconda Navigator'ın Environments bölümünden içe aktarın. Ortam adı pixart. Aynı isimde ortam varsa onu silmeden farklı bir ad seçin.
2. Navigator'dan bu ortamı seçip JupyterLab'ı başlatın. Uygulama kutucuğu görünmüyorsa seçili ortamın terminalinde `python -m jupyterlab` çalıştırın. İçe aktarma seçeneği yoksa Anaconda Prompt'ta paket klasöründen `conda env create -f environment.yml` çalıştırıp Navigator'ı yenileyin.
3. [Pixart-Deney.ipynb](Pixart-Deney.ipynb) dosyasını açın. Kernel menüsünden çekirdeği yeniden başlatıp tüm hücreleri çalıştırın. Katlanmış kodları incelemek için üç noktalı satıra tıklayın.
4. **Kayıt modu** için fotoğraf eklemeyin. Defter JSON bütünlüğünü doğrular ve tabloları ham sayımlardan yeniden hesaplar. Bu modda model çalışmaz. **Ölçüm modu** için önden çekimi takim.jpeg, profili bere.jpeg olarak aynı klasöre koyun. Orijinal dosyaları yeniden kodlamayın. Eksik eş ve hatalı görüntü boyutu açık hatayla durur. Aynı boyuttaki başka fotoğraflar otomatik ayırt edilemez. Yeni bir veri kümesi kullanmak için önce kutular ve giriş doğrulaması o veri kümesine göre tasarlanmalıdır.
5. İlk gerçek ölçümde iki model Google'dan indirilir. Sunumdan önce aynı klasörde face.task ve seg.tflite dosyalarıyla tekrar deneyin. Önbellek testi, indirme çağrısı engellenerek yapıldı. Fotoğraflar ve önbellek dosyaları teslim arşivine eklenmemelidir.

**Denetlenen hatalar** · Geçersiz mod, zorunlu çiftin eksikliği, tek dosya, ters kayıt, hatalı boyut, bozuk JPEG, üç geçersiz seçim sınırı, bağlantı yokluğu, bozuk model, eksik zaman örneği, sayısal olmayan süre (NaN), sıfır süre, tutarsız piksel toplamı, boş karede sahte pozitif, geçersiz kadraj serisi ve yanlış katsayı sayısı. Son kontrollerde hatalı sayısal kayıtlar özellikle oluşturuldu.

[Conda ortam yönetimi](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html) · [Anaconda Navigator](https://www.anaconda.com/products/navigator/quick-start-environments)

## 3. İlk sürüm için önerilen tasarım
- **Giriş.** Fotoğraf yükleme ve isteğe bağlı kamera. OpenCV ile kareyi al, BGR'den RGB'ye dönüştür, işlem sonunda kamerayı her durumda serbest bırak. [OpenCV](https://docs.opencv.org/4.x/d1/d33/tutorial_orbbec_uvc.html)
- **Kalite.** Tek yüz, nötr ifade, göz seviyesinde kamera ve yaygın ışık iste. Yüz yoksa kareyi kullanıcıya kırptır. Çok yüz durumunu yakalamak için ilk taramada en az iki yüz arayacak şekilde ayarla. Başarısız tarama kayıtlı profili silmesin.
- **Geometri.** Göz merkezlerini yatay hizala. Piksel uzayında yüz genişliği 234–454, yükseklik 10–152, göz dış köşeleri 33–263 ve ağız 61–291 mesafelerini çizerek kontrol et. Genişlik ile normalize et. Beş nötr karenin medyanını al. Oranları Blender'da sanatçı tarafından belirlenmiş sınırlar içinde çene, yanak ve göz aralığına dönüştür. Tek fotoğraftan kesin kafa derinliği çıkarma.
- **Renk ve bere.** Saç maskesini içe daralt, parlama ve gölgeleri dışla, Lab uzayında baskın tonu bul. Saç güvenilir değilse eski tonu koru. Bere için ayrı bir ağ, koyu lacivert örgü ve açık mavi kıvrım dokusu tasarla. Görünmeyen arka desen elle tamamlanır. Önce kulak üstü motifinin profil hizasını kontrol et. Kulaklık ayrı nesne olsun.
- **Mimik.** İlk etapta göz kırpma, çene açılması ve gülümseme. Nötr değeri çıkar, hareketi yumuşat. Katsayıları isimle eşleştir. Kamera kapatıldığında otomatik bekleme hareketlerine dön. Ruh halini kullanıcı seçsin.
- **3D model.** Blender'da tek kafa, değişebilen saç ve kıyafet, yüz için shape key, gövde için iskelet. GLB dışa aktardıktan sonra ayrı bir görüntüleyicide mimik kanallarının açıldığını sınamak ilk teknik denemedir. [Blender glTF](https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html) · [Three.js GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html)
- **Masaüstü.** JupyterLab hücresinden ayrı Python sürecini başlatıp durdur. PySide6 ile şeffaf, çerçevesiz pencere, sürükleme, yalnız kafa, gizle ve çıkış. Önce tek PNG ile test et. Sonra Qt Quick 3D ile GLB yükleme ve mimik kontrolünü doğrula. Birlikte çalışmazsa Three.js önizleme ve aynı modelden önceden alınmış şeffaf kareleri masaüstünde dene. PySide6 deney ortamına henüz eklenmedi. [Qt pencere](https://doc.qt.io/qtforpython-6/PySide6/QtWidgets/QWidget.html) · [Qt 3D](https://doc.qt.io/qt-6/quick3d-asset-intro.html)
- **Performans.** Kare kuyruğunu büyütme, yalnızca en yeni kareyi işle. Yüzü canlı, bölütlemeyi tarama veya kombin değişiminde çalıştır. 30 FPS için yaklaşık 33 ms toplam bütçe var. Defterde ölçülen süreler gerçek uygulama FPS değeri değildir.

### Konseptlerden modele geçiş

Aynı stil adıyla üretilen farklı kıyafetlerde baş/gövde oranı ve yüz ayrıntıları değişebiliyor. Görsellerde arka plan vardır. Tek karakter için aynı kafa ve iskeleti koruyup kıyafetleri değiştirin. Ön, yan ve arka görünüşü onaylamadan modellemeye geçmeyin. Fotoğraf yalnızca berenin görünen tarafındaki deseni destekliyor. 128 ve 256 piksel önizlemede göz, kaş ve bere konturunun okunmasını ayrıca kontrol edin. Stil seçimi henüz açık.

## 4. Ek özelliklerin bağımlılıkları
| Özellik | İlk deneme | Sonraki adım |
|---|---|---|
| Kombin | Kıyafet maskesinden baskın renk ve elle parça seçimi | Üst, alt, ayakkabı için ayrı etiketlerle veri ve model deneyi |
| Evcil hayvan | Kedi veya köpek seçimi ve elle renk düzeltme | [Nesne algılama](https://developers.google.com/edge/mediapipe/solutions/vision/object_detector) sonrası tüy için ayrı maske. Kutu tek başına yeterli olmaz |
| Takvim | Yerel örnek .ics dosyası, salt okunur | iPhone'da takvimin bağlı olduğu hesabı belirle. iCloud herkese açık bağlantıyı özel takvim için varsayılan yapma. Yerel Apple uygulamasında izinli EventKit seçeneğini incele |
| Rutin ve mod | SQLite, erteleme, sessiz saatler, günlük mod seçimi | Aynı bildirimi yeniden başlatınca yineleme. Saat değişimini ve uyuşmayan zaman dilimlerini test et |
| Haber, müzik, piyasalar | Kullanıcının seçtiği konular, kaynak ve zaman damgası | Sağlayıcı erişimi, kullanım koşulları ve gecikmeyi doğrula. Eski veriyi güncel gösterme |
| Ses ve Playground | Yazılı kişilik şablonları ve üç görünüm sürgüsü | Bas konuş, açık mikrofon göstergesi, isteğe bağlı seslendirme ve profil aktarımı |

[Apple takvim paylaşımı](https://support.apple.com/guide/iphone/share-icloud-calendars-iph7613c4fb/ios) · [EventKit izinleri](https://developer.apple.com/documentation/eventkit/accessing-the-event-store) · [Windows saat dilimleri](https://docs.python.org/3.12/library/zoneinfo.html)

## 5. Önerilen teslim takvimi ve doğrulama
Ocak ayındaki kesin teslim günü belirsiz olduğundan 31 Aralık ilk çalışan sürüm için iç hedeftir.

- **15–18 Aralık** — Navigator üzerinde temiz ortam tekrarı, fotoğraf ve kamera, yüz yoksa yeniden kadrajlama.
- **19–23 Aralık** — Bir temel karakter, üç yüz parametresi, GLB denemesi, şeffaf pencere.
- **24–27 Aralık** — Tarama ile karakteri birleştirme, tek rutin, küçültme, kapatma. Sorun çıkarsa sabit açılı karelere geç.
- **28–31 Aralık** — Çevrimdışı prova, rapor, kısa demo kaydı. Ocak payını önce hatalara ayır.

**Doğrulama planı.** İzinli beş kişiyle önden, hafif açılı ve profilden, iki ışık koşulunda toplam 30 kare hedefle. Tam kare ve kırpmayı aynı örneklerde karşılaştır. Başarılı algılama sayısını toplam denemeye böl. Elle işaretlenen görünür noktalardaki hatayı yüz genişliğine oranla. Bere için ayrı bir sınıflandırıcı geliştirilirse elle çizilen maskeyle kesişim/birleşim oranını ölç. Mevcut diğer sınıfını bere etiketi gibi puanlama. 60 saniye boyunca gecikme medyanı ve yüzde 95 değerini raporla. Üç başlat/durdur döngüsünden sonra kameranın ve pencerenin serbest kaldığını doğrula.

**Sunum sırası.** Fotoğraf → noktalar ve maskeler → ölçüm tablosu → avatar öncesi/sonrası → masaüstünde küçültme. Konsept görsellerini, çalışan görüntü analizini ve henüz yapılmamış 3D üretimi açıkça ayır. Varsayılan olarak ham görüntü saklama. Kişisel verileri ve API anahtarlarını teslim arşivine ekleme.

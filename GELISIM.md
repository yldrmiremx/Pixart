# İlk aşama günlüğü

**Kayıt tarihi 18 Aralık 2026.** Aşağıdaki tarih sırası yerel dosyalar, deney çıktıları ve çalışma notlarından derlendi. 14–15 Aralık için eşzamanlı Git geçmişi yoktur. Bu daldaki commit'ler mevcut hâli konu bazında ayırır. Her ara sürüm saklanmadığı için geçmişteki tüm değişiklikleri tek tek doğrulamak mümkün değildir.

## 14 Aralık · İhtiyaç ve görünüm

- Ana fikir, yüz ölçülerinden üretilen ve ekran köşesinde küçültülebilen kişisel bir karakter. İlk teknik hedef, fotoğraftan ölçüm ve 3D önizleme olarak daraltıldı.
- Ders için Anaconda Navigator ve JupyterLab seçildi. Hazır modeller kullanılabiliyor. Teslim Ocak 2027, kesin gün belirtilmedi.
- Üç referans fotoğrafa altışar stil uygulandı. Soft Chibi, Designer Toy, Stylized Realism, Clay Animation, Anime Chibi ve Kocakafa karşılaştırıldı. Toplam 18 konsept üretildi. Kişisel görseller yerelde tutuldu.
- İlk iki stil önerisinden sonra yüz oranları için Stylized Realism, yüzey görünümü için Clay Animation seçildi. Bu kararın ilk uygulaması karakter prototipinde görülebilir.

## 15 Aralık · Görüntü işleme

| Adım | Gözlem ve karar | Kayıt |
|---|---|---|
| Ortam | Temiz Conda ortamı ve JupyterLab denendi. Navigator arayüzünden kurulum doğrulanmadı. | [Ortam](environment.yml) |
| Yüz | Önden karede 478 nokta ve 52 katsayı alındı. Tam profilde varsayılan eşikle yüz bulunamadı. | [Deney](Pixart-Deney.ipynb) |
| Kırpma | Aynı profilin iki yakın kadrajı sonuç verdi. 950 × 950 pencerenin dokuz konumunda yüz bulundu. Bunlar bağımsız örnekler değildir. | [Sayısal kayıt](Pixart-Olcum.json) |
| Bölütleme | Küçük saç kutusunda saç payı %100, genişletilince %70,69 oldu. Bere bölgesi diğer sınıfına girdi. Bu oranlar doğruluk puanı değildir. | [Deney raporu](Pixart-Arastirma.md) |
| Kalite kontrolü | Geçici klasörden sessiz fotoğraf seçimi kaldırıldı. Kutulara sınır denetimi ve modellere bütünlük kontrolü eklendi. Kayıt ve ölçüm modları ayrıldı. | [Deney raporu](Pixart-Arastirma.md) |

## 15 Aralık · Parametrik karakter v0.1

1. Blender'da temel kafa, gözler, kaşlar, saç, sakal, takım elbise ve bere modellendi. Çene, burun ve yanak için şekil anahtarları tanımlandı.
2. İlk önizlemede saçın yüzü örttüğü görüldü. Saç yüzeyinin açı hesabı düzeltildi. Sakalın kulak arkasına taşması azaltıldı.
3. Three.js önizlemesine döndürme, yakınlaştırma, yedi ayar, sakal ve bere seçimi, baş hareketi, göz kırpma ve JSON profil kaydı eklendi.
4. Jupyter defterinde ön fotoğraftan çene ve göz açıklığı oranları çıkarılıp iki ayara aktarıldı. Katsayılar deneyseldir. Yüz benzerliği için bağımsız değerlendirme yapılmadı.

## 18 Aralık · Depolama ve izlenebilirlik

GitHub'da özel depo açıldı. Kod, deney ve model dosyaları konu bazlı commit'lere ayrıldı. İlk aşama incelemeye sunuldu. Ham fotoğraflar, kişisel ölçü profilleri, yerel ortamlar ve model önbellekleri eklenmedi. Paylaşılan sürümde kişisel fotoğraf özetleri kaldırıldı. Kutular yalnızca ilk deneyin boyutlarına uygundur. Aynı boyutlu başka bir fotoğrafın içeriği doğrulanamaz.

Kod, konseptler, testler ve dokümantasyonun hazırlanmasında OpenAI Codex ve görsel üretim araçlarından yararlanıldı. Öğrencinin proje fikri, ders gereksinimleri, stil tercihleri ve sağladığı referanslar esas alındı.

## Sonraki çalışma

Kamera ve çoklu kişi kontrolleri, ölçümlerin farklı kişilerde sınanması, vücut iskeleti ve masaüstü penceresi açık işlerdir. Sonraki her çalışma için tarih, amaç, değişen dosya, test sonucu, sınırlama ve commit bağlantısı aynı gün eklenebilir.

## 18 Aralık · Mobil deneme tasarımı
Claude'un kişisel iOS widget özelliği incelendi. [Devam promptu](CLAUDE-DEVAM.md) widget oluşturma ve masaüstü kaynak kodunu geliştirme işlerini ayırıyor. Telefonda kurulum ve gerçek takvim bağlantısı henüz doğrulanmadı. Paylaşılan deney defterinde dosya özetleriyle kişisel fotoğraf eşleştirmesi kaldırıldı. Arşivden çıkarılan iki defter kayıt ve varsayılan profil modlarında yeniden çalıştırıldı.

## 18 Aralık 2026 · JupyterLab sunum denemesi

Pixart-3D.ipynb içine portre seçimi, ölçüm çizgileri, profil sınır denetimi ve tarihli kayıt eklendi. environment.yml içine ipywidgets ve matplotlib eklendi. Önden çekilmiş bir test portresinde hesaplanan iki ayar JupyterLab içindeki 3D panelle eşleşti. Örneğe dönüş ve bere değişimi denendi. Boş, bozuk ve yüzsüz girdiler ayrı ayrı reddedildi. Deney defteri kayıt modunda çalıştırıldı. Bu testler farklı insanlarda benzerlik oranı ölçmez. Kamera takibi kapsam dışındadır.

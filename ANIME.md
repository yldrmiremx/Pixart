# Pixart nasıl çalışıyor?

Pixart’ı Python ve JupyterLab ile geliştirdim. Amacım, bir fotoğraftaki yüz özelliklerini ölçüp kişiye benzeyen, düzenlenebilir bir 2D karakter oluşturmaktı.

Önce OpenCV ile görüntüyü okuyup renk sırasını RGB’ye çevirdim. MediaPipe ile göz, burun, ağız ve çene gibi bölgelerin noktalarını buldum. NumPy ile bu noktalar arasındaki mesafeleri hesapladım. Yakın ve uzak çekimleri karşılaştırabilmek için göz genişliği gibi ölçüleri yüz genişliğine böldüm.

Bu oranları ve fotoğraftan örneklediğim renkleri SVG çizimine aktardım. Kullanıcı saç modelini ve kıyafeti değiştirebiliyor. İsterse ayrı bir tam boy fotoğrafla beden oranlarını da ekleyebiliyor. Sonucu PNG veya SVG olarak kaydedebiliyor ya da masaüstünde hareket eden bir maskot olarak açabiliyor.

## Canlı gösterim

1. **Run All → Fotoğraf seç**  
   Önden çekilmiş, iyi ışık alan tek kişilik bir fotoğraf kullan. Modeli sunumdan önce bir kez çalıştır.
2. **Yüz noktalarını göster → Portre**  
   Göz ve çenedeki noktaları göster. Saçı değiştirince aynı ölçümlerle çizimin yenilendiğini anlat.
3. **Mini beden → PNG kaydet**  
   İstersen Tam boy seç ile ayrı bir fotoğraf yükle. Maskotu aç ve sağ tıkla Kitap oku seçeneğini göster.

## Teknik sorular

### Görüntü işleme projenin neresinde?

Görüntüyü okuyup renk kanallarını düzenliyorum. Yüz noktalarını bulduktan sonra aralarındaki uzaklıkları ve belirli bölgelerin renklerini hesaplıyorum. Bunlar çizimin şeklini ve rengini belirliyor.

### OpenCV, MediaPipe ve NumPy ne yapıyor?

OpenCV fotoğrafı ve kamera karesini okuyor. MediaPipe yüz ve beden noktalarını çıkarıyor. NumPy mesafe, oran ve medyan gibi sayısal işlemleri yapıyor.

### BGR’yi neden RGB’ye çevirdin?

OpenCV burada renkleri mavi, yeşil, kırmızı sırasıyla okuyor. MediaPipe’a RGB görüntü veriyorum. Dönüşüm yapmazsam kırmızı ve mavi kanallar yer değiştirmiş olur.

### Normalizasyon nedir?

Ölçüyü ortak bir referansa bölüyorum. Göz 40, yüz 200 piksel ise oran 0,20 olur. Daha uzaktan göz 20, yüz 100 piksel olsa da oran yine 0,20 kalır.

### Renk için neden tek piksel kullanmadın?

Bir piksel gölgede veya ışık yansımasında kalabilir. Birden fazla küçük bölgeden örnek alıp her renk kanalının medyanını kullanıyorum. Bu, uç değerlerin etkisini azaltıyor.

### Yüz şeklini nasıl buluyorsun?

Yüz uzunluğu, çene genişliği ve alt yüz ölçülerini oranlıyorum. Kodda belirlediğim eşiklere göre oval, uzun, yuvarlak veya köşeli seçiyorum. Kullanıcı tahmini değiştirebiliyor.

### Yapay zekâyı sen mi eğittin?

Hazır MediaPipe modellerini kullandım. Benim uygulama tarafındaki işim, noktaları ölçülere dönüştürmek ve bunları çizime bağlamak. Kişinin kimliğini belirlemiyorum.

### Tam boy özelliği gerçek boyu ölçüyor mu?

Hayır. Pose modelinin 33 noktasından gerekli olanları kontrol ediyorum. Omuz ve kalça orta noktaları arasındaki mesafeyi referans alıyorum. Sonuç santimetre değil, orandır.

### SVG ile PNG arasındaki fark nedir?

SVG, çizgileri ve şekilleri matematiksel olarak tarif ediyor. Büyütünce keskinliğini koruyor. PNG, piksellerden oluşuyor. PySide6 ile 960 × 960 piksel çıktı üretiyorum.

### Projeyi hangi durumlarda geliştirmek gerekir?

Düşük ışık, eğik yüz veya saçla aynı renkteki arka plan tahminleri bozabiliyor. Saç bölgesini daha iyi ayırmak ve farklı ışıklarda aynı kişiyle test yapmak isterim.

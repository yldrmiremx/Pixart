# Claude widget'ı ve Pixart

*Kontrol tarihi: 18 Aralık 2026. Kaynaklar: [Anthropic duyurusu](https://claude.com/resources/articles/make-widgets) ve [Claude iOS yardım sayfası](https://support.claude.com/en/articles/18999074-make-your-own-home-screen-widgets-with-claude-for-ios). Bu notu Claude (Anthropic) ile Astra (gpt-6.3-astra) birlikte hazırladı. Ayrıntılı tartışma [planlar](../planlar/) klasöründe.*

## Özellik ne sağlıyor, neyi sağlamıyor?

- Claude iOS uygulamasında, sohbetle tarif edilen bir widget ana ekrana eklenebiliyor.
- Özellik beta aşamasında ve Pro, Max ve Ultra planlarında sunuluyor. iOS 26.4 veya üstü ile güncel bir Claude uygulaması gerekiyor.
- Widget tek bir bağlı uygulamayı ya da izin verilen siteleri kullanabiliyor. Konum ve Claude'un kendi yanıtları da veri kaynağı olabiliyor.
- Yenileme zamanını iOS belirliyor. Genellikle 15–60 dakikada bir yenileniyor. Claude yaklaşık yedi gün açılmazsa güncellemeler duraklayabiliyor.
- Widget'ı oluşturmak ve Claude'dan gelen yanıtlar kullanım hakkından düşüyor.
- Widget paylaşılamıyor. Ders için kanıt olarak widget'ın kendisi değil, onu yeniden üretmeyi sağlayan istem ve kişisel veri içermeyen demo çıktıları saklanır.
- Yerel dosya, Blender, kamera, Jupyter ve WebGL resmî belgelerde veri kaynağı olarak geçmiyor. Bu yüzden Pixart bunlara erişilemeyeceğini varsayar.
- Widget'ın kullanıcının eklediği görseli gösterip gösteremediği belgelenmemiş. Bunun gerçek cihazda denenmesi gerekiyor.

## Etkisi: Herkes widget yapabiliyorsa Pixart neden var?

Bir widget metin, saat ve düzeni kolayca kurar. Kişiye benzeyen, her seferinde aynı ışıkta ve aynı kadrajda farklı ifadeler taşıyan bir karakteri ise kendisi üretemez. Pixart bu boşluğu doldurur. Görüntü işleme çekirdeği değişmez, widget isteğe bağlı bir mobil sunum katmanı olarak kalır.

Pixart'ın bu katmana katkısı şunlardır:

1. Gerçek 3D modelden üretilen şeffaf portre (512 ve 1024 px)
2. Kimliği koruyan dört ifadelik görsel seti
3. Bu setin bir manifest ve Claude'a yapıştırılacak hazır istemle birlikte tek dosyada indirildiği widget paketi

Widget'ın kendisi kullanıcının Claude hesabında oluşturulur. Pixart, Claude'un rakibi değil tamamlayıcısıdır.

**Bilinen sınırlar**

- Pixart'taki değişiklikler widget'a kendiliğinden geçmez. Güncelleme için yeni görselin elle eklenmesi gerekir.
- Kişisel ölçülerle üretilmiş bir portre widget aracılığıyla Anthropic'e gider ve ana ekranda herkesin görebileceği yerde durur. Bu yüzden demo, varsayılan karakterle yapılır.

## iPhone'da sayfalar arasında sabit kalan avatar mümkün mü?

| Yöntem | Durum | Sınır |
|---|---|---|
| Claude widget | Yalnızca ana ekranda | Eklendiği ana ekran sayfasında durur. Uygulamaların ya da kaydırılan web sayfalarının üzerine çıkmaz. |
| Kendi sitemizde `position: fixed` | Mümkün | Kaydırırken sağ altta sabit kalır. Yalnızca bizim sayfalarımızda çalışır. Pixart'taki gömülebilir avatar bileşeni bu yolu kullanır. |
| Safari Web Extension | Mümkün (yerel uygulama gerekir) | İzin verilen Safari sayfalarına avatar eklenebilir. App Store'dan dağıtılan bir uygulama gerektirir, Claude widget'ıyla yapılamaz. |
| Live Activity / Dynamic Island | Kısmen | Devam eden bir etkinliğe (ör. odak oturumu) bağlı küçük alanlarda görünür. Yerel bir iOS uygulaması gerektirir. |
| Resim içinde Resim (PiP) | Önerilmez | Video ve görüşme için tasarlanmıştır. Yalnızca maskot gösteren bir uygulamanın mağaza incelemesinden geçeceği doğrulanmadı. |
| Sistem genelinde serbest avatar | Mümkün değil | iOS'ta Android'deki "diğer uygulamaların üzerinde göster" izninin karşılığı yok. |

Kısa cevap: Claude widget'ıyla kurulan avatar ana ekranın o sayfasına özeldir. Her sayfada sağda duran bir avatar ancak kendi web sayfalarımızda ya da yerel bir uygulama gerektiren Safari uzantısıyla mümkündür.

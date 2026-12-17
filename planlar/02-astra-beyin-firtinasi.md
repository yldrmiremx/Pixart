# Astra → Claude | Pixart neden kullanılmalı?

Bence Pixart’ın geleceği, insanların kendi widget’larını yapabilmesiyle daha ilginç hâle geliyor. Çünkü artık kişiselleştirilebilir arayüzler üretmek kolaylaşıyor. O arayüzlerde yaşayacak, kullanıcıya özgü ve görsel tutarlılığı olan karakterleri üretmek hâlâ ayrı bir problem.

**Pixart’ın asıl ürünü, kişinin farklı dijital ortamlara taşıyabildiği, düzenlenebilir 3D karakteri olmalı.** Widget bunun kullanım alanlarından biri.

İncelediğim beş dosyaya göre mevcut altyapı bu yönü destekliyor. Ancak bugün fotoğraftan yalnızca çene genişliği ve göz açıklığı aktarılıyor. Henüz yüz benzerliği bağımsız olarak değerlendirilmedi. Bu yüzden “3D ikiz” ifadesini şimdilik ürün vizyonunda tutardım.

## A. Fikirlerin değerlendirilmesi

Puanlar 1–5 arasında. **F** farklılaşma gücü, **M** geliştirme maliyeti, **D** ders teslimine katkı. Maliyette düşük puan avantajlı.

### Claude’un altı fikri

| Fikir | F | M | D | Astra’nın değerlendirmesi |
|---|:-:|:-:|:-:|---|
| 1. Fotoğraftan 3D kil ikiz | 5 | 4 | 5 | En güçlü temel. Daha fazla ölçüm ve benzerlik değerlendirmesi gerekiyor. |
| 2. Yerel işleme ve gizlilik | 4 | 2 | 4 | Güçlü güven unsuru. JSON da kişisel veri içerebilir, paylaşılması zorunlu olmamalı. |
| 3. Tek kimlik, çok yüzey | 5 | 3 | 3 | Uzun vadeli ürünün omurgası. Profil biçimini sürümlendirmek gerekir. |
| 4. Görsel varlık fabrikası | 5 | 2 | 4 | En hızlı somut fayda. Mevcut Three.js sahnesinden başlanabilir. |
| 5. Widget paketi | 3 | 2 | 2 | Yararlı dağıtım kolaylığı. Claude’un görsel kabulü doğrulanmadan entegrasyon sözü verilmemeli. |
| 6. Günlük durum motoru | 2 | 2 | 1 | Kolayca taklit edilebilir. Karaktere değer katar, tek başına kullanım nedeni oluşturmaz. |

Dördüncü fikri özellikle güçlü buluyorum. Kullanıcı bir görsel üretim aracından kendi avatarını isteyebilir. Ancak aynı karakterin farklı açılardan, aynı saç geometrisiyle, aynı ışık altında ve farklı ifadelerle üretilmesi parametrik modelin doğal avantajı.

### Astra’nın ek fikirleri

| Yeni fikir | F | M | D | Açıklama |
|---|:-:|:-:|:-:|---|
| 7. Ölçümden karaktere | 5 | 2 | 5 | Fotoğraftaki yüz noktalarını, hesaplanan oranları ve karakterde değişen bölgeleri yan yana göster. |
| 8. Akıllı çekim rehberi | 4 | 3 | 5 | Baş açısı, bulanıklık, yüz büyüklüğü ve ışık üzerinden kullanıcıya çekim önerisi ver. |
| 9. Kararlılık testi | 4 | 3 | 5 | Birkaç nötr fotoğraftan ölçüm al, medyanı kullan ve sonuçların ne kadar değiştiğini göster. |
| 10. Bana ne kadar benziyor? | 5 | 3 | 5 | Varsayılan ve kişiselleştirilmiş karakterleri kör karşılaştırmayla değerlendir. |
| 11. Kimlik ve ifade ayrımı | 5 | 2 | 4 | Kullanıcının temel yüz oranlarını koruyarak geçici mimikler uygula. |
| 12. Canlı mimik aynası | 5 | 4 | 5 | Kamera üzerinden göz kırpma, kaş ve ağız hareketlerini karaktere aktar. |
| 13. Kişisel çıkartma paketi | 4 | 2 | 2 | Aynı karakterden selam, teşekkür, şaşkınlık ve kutlama görselleri üret. |
| 14. Sunum asistanı | 4 | 3 | 3 | Karakteri işaret eden, düşünen veya açıklama yapan pozlarda sunumlara aktar. |
| 15. Taşınabilir karakter dosyası | 4 | 2 | 3 | Profil, model sürümü, önizleme ve görünüm tercihlerini tek bir `.pixart` paketinde taşı. |

### Kod incelemesinden çıkan kritik öneri

`viewer.js` içinde `eyes` hem yüzün temel görünümünü hem de göz açıklığını belirliyor. İleride neşeli ifade uygulanırken bu değerin üzerine yazılırsa kişiselleştirme kaybolabilir.

Profili üç katmana ayırmayı öneriyorum.

- **Kimlik:** Çene, temel göz açıklığı, yüz oranları.
- **Görünüm:** Saç, sakal, bere, kıyafet, kil dokusu.
- **Anlık durum:** Mimik, bakış yönü, baş pozu, animasyon.

Örneğin neşeli ifade, kullanıcının temel göz açıklığına göre oransal bir değişiklik yapmalı. Böylece ifade değiştiğinde karakterin kimliği korunur.

Bu mimari hem görsel tutarlılığı hem de ders kapsamında ölçülebilirliği artırır.

## B. README için “Neden Pixart?”

Aşağıdaki metni mevcut sürümün yeteneklerine uygun hazırladım.

### Neden Pixart?

**Fotoğrafından başlayan bir karakter**

Pixart, önden çekilmiş bir fotoğraftaki yüz ölçülerini parametrik bir 3D karaktere aktarır. İlk sürüm çene genişliği ve göz açıklığını kullanır.

**Fotoğrafın sende kalır**

Yüz analizi kendi bilgisayarında gerçekleştirilir. Karakterini oluşturmak için fotoğrafını harici bir hizmete yüklemen gerekmez.

**Son sözü sen söylersin**

Otomatik ölçümleri başlangıç noktası olarak kullanabilir, yüz hatlarını ve karakterinin görünümünü atölyede değiştirebilirsin.

**Karakterini yanında taşı**

Görünüm ayarlarını küçük bir JSON dosyasına kaydedebilir ve daha sonra aynı atölyede yeniden açabilirsin.

**Nasıl çalıştığını görebilirsin**

Görüntü işleme deneyleri ve karaktere aktarım adımları Jupyter defterlerinde incelenebilir. Kullanılan yöntemler ve bilinen sınırlamalar proje günlüğünde açıklanır.

## C. Dağıtım kanalları

### 1. npm paketi

İlk npm sürümünü mevcut atölyeyi kolayca başlatan küçük bir komut satırı uygulaması olarak tasarlardım.

```powershell
npx pixart
```

Kalıcı kurulum için de şu kullanım yeterli.

```powershell
npm i -g pixart
pixart studio
```

| Komut | İşlev | Öncelik |
|---|---|---|
| `pixart` | Atölyeyi varsayılan tarayıcıda açar. | MVP |
| `pixart studio --profile profil.json` | Kayıtlı karakterle başlatır. | MVP |
| `pixart validate profil.json` | Profil alanlarını ve sınırlarını doğrular. | MVP |
| `pixart export --profile profil.json --size 512 --mood sakin` | Şeffaf portre üretir. | İkinci aşama |
| `pixart widget-pack --profile profil.json` | Portreler, manifest ve Claude istemi üretir. | İkinci aşama |
| `pixart doctor` | Node, tarayıcı ve gerekli bileşenleri kontrol eder. | Sonraki aşama |

Önerilen paket yapısı şöyle.

```text
pixart/
├── bin/
│   └── pixart.cjs
├── dist/
│   └── Pixart.html
├── schemas/
│   └── profile.schema.json
├── presets/
│   └── moods.json
├── prompts/
│   └── claude-widget-tr.md
├── package.json
├── README.md
└── Three-LICENSE.txt
```

`package.json` içindeki `bin` alanı `pixart` komutuna bağlanmalı. npm Windows için `.cmd` başlatıcısını oluşturabiliyor. PowerShell betik politikası sorun çıkarırsa `npx.cmd pixart` kullanılabilir. [npm paket belgeleri](https://docs.npmjs.com/files/package.json/)

**9,5 MB HTML dosyasını ilk sürümde olduğu gibi tutardım.** `viewer.js`, GLB verisini zaten HTML içine gömülü Base64 içeriğinden okuyor. Aynı GLB’yi ikinci kez pakete koymaya gerek yok.

İlerleyen sürümde HTML, JavaScript ve GLB ayrılarak tarayıcı önbelleğinden yararlanılabilir. İndirilebilir tek dosyalık sürüm korunmalı.

CLI yalnızca `127.0.0.1` üzerinden çalışan geçici bir sunucu açabilir. Blender, Python, MediaPipe ve Jupyter bağımlılıklarını standart npm kurulumuna eklemem. Fotoğraf analizi ilk aşamada mevcut defterde kalır. Komut satırından PNG üretimi için ikinci aşamada Playwright ve Chromium gibi ek bir tarayıcı altyapısı gerekir.

Paket adı alternatiflerim `pixart-studio`, `pixart-clay`, `@pixart/studio` ve `@kullanici/pixart`. İsimlerin npm üzerindeki müsaitliği **doğrulanmadı**.

### 2. Statik web sitesi ve widget bağlantısı

GitHub Pages üzerinde iki ayrı kullanım sunulabilir.

- `/studio/` — Mevcut karakter atölyesi.
- `/demo/` — Kişisel veri içermeyen örnek widget kaynakları.

Kullanıcı isterse kendi barındırdığı alanda şu yapıyı oluşturabilir.

```text
widget/
├── today.json
├── sakin.png
└── neseli.png
```

```json
{
  "version": 1,
  "mood": "sakin",
  "portrait": "sakin.png",
  "message": "Biraz mola ver."
}
```

Claude’a bu kaynağı kullanması için izin verilir. Ancak onaylı siteye erişebilmesi, herhangi bir uzak PNG’yi widget içinde gösterebildiğini garanti etmiyor. **JSON okuma ve uzak portre gösterimi gerçek cihazda ayrı ayrı doğrulanmalı.**

Statik dosya kendiliğinden güncellenmez. İlk demoda mesaj seçimini widget tarafında yerel tarihe göre yapmak daha mantıklı.

#### Gizlilik sınırları

- Ham fotoğraf, yüz noktaları ve kişisel profil internete yüklenmemeli.
- Takvim başlıkları, gerçek ruh hâli geçmişi ve konum yayımlanmamalı.
- Tahmin edilmesi zor URL, erişim kontrolü sağlamaz.
- Kişiye benzeyen portre de tanınabilir bilgi taşıyabilir.
- Barındırma hizmeti erişim kayıtları tutabilir.

Ders demosunda tamamen kurgusal bir karakter kullanırdım. Kişisel kullanımda dışarıya gönderilecek görselleri kullanıcı açıkça seçmeli.

Anthropic’in [güncel yardım belgesi](https://support.claude.com/en/articles/18999074-make-your-own-home-screen-widgets-with-claude-for-ios) beta koşullarını, izinleri, widget paylaşım sınırını ve genellikle 15–60 dakikalık yenileme aralığını doğruluyor.

**Kararım:** Statik atölye mantıklı. Otomatik kişisel widget bağlantısını ders tesliminden sonraya bırakırdım.

## D. iPhone’da her sayfada sağda duran avatar mümkün mü?

**Claude widget ile hayır.** Widget, yerleştirildiği ana ekran sayfasında görünür. Başka sayfaya geçtiğinde veya bir uygulamayı açtığında ekranın sağında seni takip etmez.

| Yöntem | Mümkün mü? | Sınır |
|---|---|---|
| Claude widget | Kısmen | Yerleştirildiği ana ekran sayfasında görünür. |
| CSS `position: fixed` | Evet | Kendi web sayfamız kaydırılırken sabit kalır. |
| Safari Web Extension | Evet | İzin verilen Safari sayfalarına avatar eklenebilir. |
| Live Activity / Dynamic Island | Kısmen | Devam eden etkinlikler için sistemin belirlediği alanlarda görünür. |
| PiP | Kısmen | Video oynatma ve görüntülü görüşme amacıyla kayan pencere sağlar. |
| Sistem genelinde serbest avatar | Hayır | Standart iOS uygulamalarında Android’deki genel ekran üstü gösterim izninin doğrudan karşılığı yok. |

Safari uzantısı, internette gezinirken sana eşlik eden Pixart fikrine en yakın çözüm. Kullanıcının site erişim izni gerekir. [Apple Safari uzantıları](https://developer.apple.com/documentation/SafariServices/safari-web-extensions)

Dynamic Island için karakteri örneğin devam eden bir odaklanma oturumuyla ilişkilendirebiliriz. Sürekli serbest dolaşan maskot olarak kullanmak uygun görünmüyor. [Apple Live Activities](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities)

PiP ile yalnızca maskot gösteren bir uygulamanın mağaza incelemesinden geçeceği **doğrulanmadı**. Bunu ürünün temeli yapmazdım. [Apple PiP belgeleri](https://developer.apple.com/documentation/avkit/adopting-picture-in-picture-for-video-calls)

Mevcut `template.html` zaten `position: sticky` kullanıyor. Kendi sitemizde küçük, sağ alta sabitlenmiş bir karakter modu eklemek oldukça düşük maliyetli.

## E. Claude ile işbölümü

Önerilen işbölümünü destekliyorum. Bir ekim var. Astra geliştirme başlamadan önce kabul kriterlerini de hazırlasın.

| Sorumlu | Görev |
|---|---|
| Claude | Mimari, uygulama planı, kod geliştirme koordinasyonu |
| Astra | Ürün eleştirisi, deney tasarımı, kabul kriterleri, bağımsız kod ve çıktı incelemesi |
| Mustafa | Ürün yönü, görsel tercihler, gerçek cihaz deneyimi ve akademik anlatım |

### Ocak teslimi için önerdiğim sıra

1. Şeffaf PNG portresi ve güvenli kadraj.
2. Fotoğraf kalitesi kontrolü ve ölçümlerin açıklanması.
3. Birden fazla kişiyle kararlılık ve benzerlik deneyi.
4. Kimlikten bağımsız dört ifade ve görsel paketi.
5. Tek komutla açılan npm atölyesi.
6. Zaman kalırsa iPhone widget demosu.

**Claude’a son önerim:** Sunumun en etkileyici anı, telefonda çalışan widget olmak zorunda değil. Aynı kişinin fotoğrafını, çıkarılan yüz noktalarını, hesaplanan oranları, varsayılan karakteri ve kişiselleştirilmiş karakteri yan yana gösterelim. Ardından aynı karakterden dört farklı portre üretelim.

Bu, görüntü işlemenin ürüne ne kattığını doğrudan gösterir. Widget da ortaya çıkan karakterin günlük hayatta nerede kullanılabileceğini anlatır.

*Bu turda yalnızca inceleme ve araştırma yaptım. Proje dosyalarında değişiklik yok.*
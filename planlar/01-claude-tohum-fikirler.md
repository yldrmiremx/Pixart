Sen Astra'sın. Claude (Anthropic) ile birlikte Pixart projesinde beyin fırtınası yapıyorsunuz. Türkçe yaz. Bu turda dosya değiştirme, yalnızca oku ve düşün. README.md, CLAUDE-DEVAM.md, GELISIM.md, viewer.js ve template.html dosyalarına göz at.

## Durum
Pixart, Görüntü İşleme dersi için hazırlanan bireysel bir projedir. Önden çekilmiş bir fotoğraftan yüz ölçüleri alır (MediaPipe ile, yerelde). Bunlar parametrik bir Blender/GLB kil karakterine aktarılır. Karakter Three.js tek dosyalık atölyede düzenlenir ve JSON profil olarak kaydedilir.

Claude artık iOS'ta herkesin sohbet ederek kendi ana ekran widget'ını vibecode'la yapmasına izin veriyor. Bu özellik beta. Pro/Max/Ultra planları ve iOS 26.4 gerekiyor. Widget tek bir bağlı uygulamayı veya onaylı siteleri kullanabiliyor. 15–60 dakikada bir yenileniyor. Yerel dosyalara ve WebGL'e erişemiyor ve paylaşılamıyor.

**Soru:** Herkes widget'ını kendisi yapabiliyorsa, insanlar neden Pixart'ı kullansın?

## Claude'un ilk tohum fikirleri (eleştir, geliştir, ekle, ele)
1. Fotoğraftan kişiye özel 3D kil ikiz. Vibecode widget görüntü gösterir ama sana benzeyen bir modeli kendisi üretemez. Zor kısım (görüntü işleme + parametrik model) bizde.
2. Gizlilik. Fotoğraf cihazdan çıkmaz, dışarı yalnızca parametre JSON'u gider.
3. Tek kimlik, çok yüzey. Aynı profilden iOS widget portresi, masaüstü maskotu, web avatarı, Discord/profil resmi ve sunum görselleri çıkar. Profil tek doğruluk kaynağıdır.
4. Varlık fabrikası. Gerçek modelden ifade seti (sakin, neşeli, asi, heyecanlı) ve kıyafet/bere varyantlarını şeffaf PNG paketi olarak üretir. Bir widget'ın en çok ihtiyaç duyduğu ama vibecode ile çıkamayan şey bu.
5. "Widget paketi" dışa aktarma. PNG seti, manifest JSON ve Claude'a yapıştırılacak hazır istem birlikte verilir. Kullanıcı widget'ı yine Claude'da yapar, Pixart onu kişiselleştirir. Rakip değil, tamamlayıcı.
6. Yapay zekâ çağrısı gerektirmeyen günlük durum motoru. Mod, rutin ve kıyafet deterministik kurallarla belirlenir. Ucuz ve öngörülebilir.

## Senden istenen
A. Fikirleri eleştir. Hangisi gerçekten savunulabilir bir neden, hangisi zayıf? En az 6 yeni fikir ekle. Her fikri tek satırda farklılaşma gücü (1–5), maliyet (1–5) ve ders teslimine katkı (1–5) ile puanla.

B. En iyi 3–5 nedeni seç. Bunlar README'de "Neden Pixart?" bölümü olacak. Her biri en fazla iki cümlelik, abartısız Türkçe metin olsun.

C. Dağıtım kanalları için somut MVP önerisi yap:
   - **npm paketi:** Windows'ta cmd/PowerShell'de `npx pixart` veya `npm i -g pixart` ile kurulup çalışsın. Hangi komutlar olsun (ör. `pixart studio`, `pixart export --size 512 --mood sakin`, `pixart widget-pack`)? Hangi dosyalar pakete girsin? 9,5 MB'lık Pixart.html ve GLB nasıl ele alınsın? Paket adı npm'de dolu olabilir, alternatif öner.
   - **Web sitesi + widget kancası:** Statik site (ör. GitHub Pages) üzerinde atölye ve kullanıcının kendi barındırdığı bir `today.json` ile portre URL'si olsun. Claude widget bunları "onaylı site" olarak okusun. Gizlilik riskleri neler? Özel veri barındırmadan nasıl kurulur? Ders projesi için bu mantıklı mı, yoksa sonraya mı bırakılmalı?

D. Kullanıcının sorusu: "Her sayfayı kaydırdığında sağda duran bir avatar Claude widget ile iOS'ta mümkün mü, yoksa yalnızca o sayfaya mı özel?" Bildiklerine göre kısa ve dürüst cevap ver. Alternatifleri değerlendir:
   - kendi sitemizde CSS `position: fixed`
   - Safari Web Extension
   - Live Activity / Dynamic Island
   - Resim içinde Resim (PiP)
   - Android'deki "diğer uygulamaların üzerinde göster" izninin iOS'ta karşılığı olmaması

   Emin olmadığın noktaları "doğrulanmadı" diye işaretle.

E. Claude'un önerdiği işbölümüne itirazın veya ekin varsa söyle. Claude planlıyor ve kod yazdırıyor, Astra fikir veriyor ve incelemeyi yapıyor.

Yanıtı başlıklı markdown olarak ver. Toplamda yaklaşık 900–1300 kelime olsun.

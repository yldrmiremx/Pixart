# Pixart

Yönetim Bilişim Sistemleri · Görüntü İşleme · Bireysel proje

**Araştırma sorusu** — Önden çekilen bir fotoğraftaki yüz ölçümleri, düzenlenebilir bir 3D karaktere nasıl aktarılabilir?

İlk kapsam, yüz noktalarının çıkarılması, bölütleme ve parametrik karakter önizlemesi. Ders ortamı Anaconda Navigator ve JupyterLab. Teslim ayı Ocak 2027.

## Sunumda kullanım

ZIP dosyasını tamamen çıkarın. JupyterLab içinde Pixart-3D.ipynb dosyasını açın ve **Run → Run All Cells** seçin. Pixart.html yan klasöre taşınırsa defter modeli bulamaz. İlk kez portre ölçerken internet bağlantısı gerekir. Model indirildikten sonra aynı klasörde çevrimdışı kullanılabilir.

1. Örnek karakteri sürükleyin ve bere düğmesini deneyin.
2. **Portre seç** ile önden çekilmiş tek kişilik JPG veya PNG seçin. Sarı çizgiler ölçülen uzaklıkları gösterir. Çene ve göz değerlerini sağdaki ayarlarla karşılaştırın.
3. **Profil oluştur** ile ölçümü tarihli HTML ve JSON olarak saklayın. Elle yaptığınız ek değişiklikler için karakterin kendi **Kaydet** düğmesini kullanın.
4. **Örneğe dön** ile portreyi ekrandan kaldırın. Paylaşmadan önce bütün çıktıları temizleyin. Kişisel profilleri paylaşmayın.

**Sunum metni** — Fotoğraftaki yüz noktalarını MediaPipe ile buldum. Görüntü boyutunun etkisini azaltmak için çene genişliğini yüz genişliğine, göz açıklığını da göz genişliğine böldüm. Bu iki oranı üç boyutlu modelin ayarlarına aktardım. Açı ve yüz ifadesi sonucu etkileyebilir. Diğer özellikleri kullanıcı düzenliyor.

**Kontrol** — Proje klasöründe `python kontrol.py` komutu kişisel görsel gerektirmeyen temel kontrolleri çalıştırır. İkinci defterdeki tarihsel ölçümler portre seçildiğinde yenilenmez.

## Kayıt başlangıcı

Çalışmaya 14 Aralık 2026'da yerelde başlandı. Git deposu 18 Aralık 2026'da oluşturuldu. İlk geliştirme dalındaki commit'ler mevcut dosyaları konu başlıklarına göre, geriye dönük olarak kayda geçirir. Commit zamanları kayıt anını gösterir. İlk yerel çalışmanın kapsamı ve bilinen eksikleri geliştirme günlüğünde açıklanır.


## İnceleme sırası

1. [Gelişim günlüğü](GELISIM.md) ve [deney raporu](Pixart-Arastirma.md) ile başlayın.
2. Anaconda Navigator üzerinden [ortam tanımını](environment.yml) içe aktarın. JupyterLab içinde [deney defterini](Pixart-Deney.ipynb) çalıştırın. Fotoğraf yoksa sayısal kayıtları okur. Özgün fotoğraflar olmadan ilk deneyin çıkarımını tekrar etmek mümkün değildir.
3. [3D defterini](Pixart-3D.ipynb) çalıştırın. FOTO değişkeni boşken temel model açılır. Kendi önden portreniz için dosya yolunu yerelde girin. İlk analiz iki yüz ölçüsü üretir. Özel verileri commit öncesi temizleyin.
4. Depoyu indirip Pixart.html dosyasını Chrome veya Edge ile açın. Görünümü değiştirin, Kaydet ile bir JSON profili alın ve Yükle ile geri çağırın.

![v0.1 karakter atölyesi](Onizleme.png)

## Yeniden üretim

Düzenlenebilir .blend dosyası yerelde tutulur. Git kopyasından üretmek için Blender 5.3 kullanın. model.py yalnızca arka planda çalışır. Ayrı bir kopyada aşağıdaki komutlar model ve görüntüleyici dosyalarının üzerine yazar.

~~~shell
blender -b --factory-startup --python-exit-code 1 -P model.py
npm ci
node build.cjs
~~~

GLB dosyası temel geometriyi ve yüz şekil anahtarlarını taşır. Kil efekti ve hareketler tarayıcıda uygulanır. Three.js lisansı [burada](Three-LICENSE.txt). Henüz kamera takibi ve masaüstü maskotu yoktur.

[Claude için iPhone widget ve geliştirme promptu](CLAUDE-DEVAM.md)

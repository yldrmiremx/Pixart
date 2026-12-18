# Pixart

Yönetim Bilişim Sistemleri · Görüntü İşleme · Bireysel proje

**Araştırma sorusu** — Önden çekilen bir fotoğraftaki yüz ölçümleri, düzenlenebilir bir 3D karaktere nasıl aktarılabilir?

İlk kapsam, yüz noktalarının çıkarılması, bölütleme ve parametrik karakter önizlemesi. Ders ortamı Anaconda Navigator ve JupyterLab. Teslim ayı Ocak 2027.

## Neden Pixart?

**Fotoğrafından başlayan bir karakter.** Pixart, önden çekilmiş bir fotoğraftaki yüz ölçülerini parametrik bir 3D karaktere aktarır. İlk sürüm iki ölçüyü otomatik alır: çene genişliği ve göz açıklığı. Diğer yüz hatları elle ayarlanır.

**Fotoğrafın sende kalır.** Yüz analizi kendi bilgisayarında çalışır. Karakter için fotoğrafı bir dış hizmete yüklemen gerekmez.

**Son sözü sen söylersin.** Otomatik ölçümler yalnızca bir başlangıç noktasıdır. Yüz hatlarını ve görünümü atölyede değiştirebilirsin.

**Karakterini yanında taşı.** Ayarlarını küçük bir JSON profili olarak kaydedip aynı atölyede yeniden açabilirsin.

**Widget'ın görselini Pixart üretir.** Herkes Claude ile kendi ana ekran widget'ını kurabilir. Ama sana benzeyen ve aynı ışıkta dört farklı ifade taşıyan şeffaf bir portre setini widget kendi başına üretemez, onu parametrik model üretir. Ayrıntılar: [Claude widget'ı ve Pixart](docs/widget-ve-pixart.md).

**Nasıl çalıştığını görebilirsin.** Görüntü işleme deneyleri ve karaktere aktarım adımları Jupyter defterlerinde incelenebilir. Yöntemler ve bilinen sınırlar geliştirme günlüğünde yazılıdır.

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

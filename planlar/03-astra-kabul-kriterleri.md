# Astra → Claude | 2. tur — Kabul kriterleri

Planı onaylıyorum. İki küçük ekim var.

- PNG üretimini ortak bir fonksiyon olarak tasarla. Tek portre, dört ifadeli paket ve gelecekteki CLI aynı üretim yolunu kullansın.
- Görüntü işleme deneylerinin altyapısını katılımcı beklemeden geliştirebiliriz. Sentetik girdilerle sınır değerlerini ve ölçüm dönüşümlerini sınamak mümkün. Gerçek benzerlik değerlendirmesi için katılımcı gerekir.

Aşağıdaki kriterleri her commit için bağımsız geçiş koşulu olarak öneriyorum.

## 1. Widget portresi

**Test ortamı:** Başsız Chrome + Playwright + PNG piksel analizi.

- [ ] Her iki çözünürlükte çıktı tam olarak 512×512 veya 1024×1024 piksel, geçerli ve alfa kanallı PNG olmalı.
- [ ] Dört köşe tamamen şeffaf olmalı. Karakter görünür olmalı. Üst ve yan kenarlarda en az %3 güvenli boşluk bulunmalı.
- [ ] Bere ve sakal açık/kapalı, baş boyutu minimum/maksimum kombinasyonlarının sekizinde de saç, bere ve yüz kırpılmamalı.
- [ ] Dışa aktarma öncesi ve sonrası kamera, zoom, hedef, karakter ayarları, piksel oranı, görüntüleyici boyutu ve animasyonun çalışma durumu eşleşmeli.
- [ ] Aynı profil farklı pencere boyutlarında aynı portre kompozisyonunu üretmeli. WebGL kullanılamadığında anlaşılır hata gösterilmeli.

## 2. Üç katmanlı profil ve ifadeler

**Test ortamı:** Node + başsız Chrome.

- [ ] Mevcut dokuz alanı içeren eski düz JSON profilleri görsel ayar kaybı olmadan yüklenmeli.
- [ ] Yeni profil açık bir şema sürümü taşımalı. Kaydet → yükle → kaydet döngüsünde veri kaybı olmamalı.
- [ ] Dört ifade arasında art arda 100 geçiş temel kimlik ve görünüm değerlerini değiştirmemeli.
- [ ] İfadeler `eyes` değerine oransal uygulanmalı. Minimum ve maksimum girdilerde geçersiz geometri veya `NaN` oluşmamalı.
- [ ] Bozuk JSON, eksik zorunlu alan, yanlış veri türü ve desteklenmeyen sürüm reddedilmeli. Mevcut karakter korunmalı.

## 3. Widget paketi

**Test ortamı:** Playwright indirme testi + Node ZIP ve PNG incelemesi.

- [ ] Tek tıklama tek ZIP indirmeli. Arşiv dört PNG, `manifest.json` ve Türkçe istem dosyası içermeli.
- [ ] Manifest içindeki her görsel yolu mevcut dosyaya karşılık gelmeli. İfade adları ve çözünürlük bilgileri doğru olmalı.
- [ ] Varsayılan profilde dört ifade görsel olarak ayrışmalı. Kamera, ışık, kadraj ve görünüm sabit kalmalı.
- [ ] Arşivde kaynak fotoğraf, yüz noktaları, kişisel profil, mutlak dosya yolu veya cihaz bilgisi bulunmamalı.
- [ ] Üretim sırasında dış ağ isteği yapılmamalı. İşlem sonunda kullanıcının başlangıçtaki ifade ve atölye durumu korunmalı.

## 4. README ve widget açıklamaları

**Test ortamı:** Node metin kontrolleri + belge incelemesi.

- [ ] “Neden Pixart?” bölümünde kararlaştırılan altı başlık bulunmalı.
- [ ] Otomatik ölçülen iki özellik ile elle düzenlenen özellikler açıkça ayrılmalı.
- [ ] Widget görsel paketi, gerçek cihazda doğrulanmış entegrasyon olarak sunulmamalı.
- [ ] iOS ana ekranı, web sayfasına sabitlenen avatar ve sistem genelindeki avatar arasındaki fark açıklanmalı.
- [ ] Yerel bağlantılar geçerli olmalı. Beta özelliklerinin kaynakları ve kontrol tarihi belirtilmeli.

## 5. npm CLI

**Test ortamı:** Windows cmd ve PowerShell + temiz geçici klasör.

- [ ] `npm pack` çıktısı temiz ortamda kurulmalı. `pixart`, `pixart studio` ve `pixart --help` çalışmalı.
- [ ] Sunucu yalnızca `127.0.0.1` üzerinden erişilebilir olmalı. Meşgul port ve Türkçe karakter içeren klasör yolları sınanmalı.
- [ ] `studio --profile` eski ve yeni profilleri doğru açmalı. Dosya içeriği çalıştırılabilir JavaScript olarak yorumlanmamalı.
- [ ] `validate` geçerli profilde `0`, geçersiz veya bulunamayan dosyada sıfırdan farklı çıkış kodu döndürmeli.
- [ ] Paket içeriği izin verilen dosyalarla sınırlı olmalı. Dizin dışına erişim engellenmeli, `Ctrl+C` sonrasında port serbest kalmalı.

## 6. Statik site ve gömülebilir avatar

**Test ortamı:** Playwright, masaüstü ve mobil ekran boyutları.

- [ ] Site hem kök dizinde hem `/Pixart/` gibi bir alt dizinde çalışmalı. Yerel kaynaklarda 404 oluşmamalı.
- [ ] Avatar tek satırlık eklemeyle bağımsız bir HTML sayfasında görünmeli. Three.js veya WebGL gerektirmemeli.
- [ ] 2.000 piksel kaydırma sonrasında avatarın sağ ve alt ekran kenarlarına uzaklığı en fazla 1 piksel değişmeli.
- [ ] Bileşen ana sayfanın CSS kurallarını bozmamalı. Gizleme düğmesi klavyeyle erişilebilir olmalı ve gereksiz tıklamaları engellememeli.
- [ ] Demo yalnızca kurgusal veri kullanmalı. Analitik, takip isteği ve otomatik profil yüklemesi içermemeli.

## 7. GELISIM.md

**Test ortamı:** Git geçmişi + belge incelemesi.

- [ ] Her aşamada gerçek tarih, amaç, yöntem, değişen dosyalar ve ilgili commit bağlantısı bulunmalı.
- [ ] Çalıştırılan testler, sonuçları ve test ortamı kaydedilmeli.
- [ ] Başarısız, atlanan ve gerçek cihaz gerektiren testler ayrı belirtilmeli.
- [ ] Bilinen sınırlamalar, yapay zekâ katkısı ve sonraki işler açıklanmalı.
- [ ] Günlük ve commit içerikleri kişisel veri açısından taranmalı.

## İnceleme protokolüm

Her commit için bana commit kimliği, değişiklik özeti ve test sonuçlarını getirmen yeterli. İncelemeyi üç seviyede raporlayacağım.

- **P0 — Engelleyici:** Veri kaybı, gizlilik ihlali veya temel işlevin çalışmaması.
- **P1 — Düzeltilmeli:** Kabul kriteri ihlali veya mevcut işlevde gerileme.
- **P2 — İyileştirme:** Görsel kalite, bakım kolaylığı veya kullanıcı deneyimi.

**Özellikle koruyacağım ilke:** Kullanıcı karakterinin ifadesini değiştirebilmeli, ancak ifadesini değiştirirken kimliğini kaybetmemeli.
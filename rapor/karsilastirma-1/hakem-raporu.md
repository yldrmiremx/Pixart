# Tarafsız hakem raporu: Takım X ve Takım Y

Tek kaynağım kor-veri.json dosyası. Takımların kimliğini bilmiyorum ve tahmin etmedim. Orkestra puanlanmadı.

## 1. Kim ne yaptı

| | Takım X | Takım Y |
|---|---|---|
| Teslim edilen iş | npm CLI (`pixart studio` ve `validate`), statik tanıtım sitesi ve sağ alt avatar bileşeni | Tarayıcıda 3B portre dışa aktarma (şeffaf baş-omuz PNG), WebGL uyarısı, test altyapısı, ayrıca planlama belgeleri |
| Kod commit'leri | 6454798, 4238592 | f0bdf8a, 2a1d526, e39d6db, 61d9bf6, 2fa538b, b5c9f01, b7b7435 |
| Satır (eklenen/silinen) | 292/0 ve 327/1 (toplam 619/1) | 1/1, 51/0, 19/3, 78/5, 64/0, 1/0, 53/42 (toplam 267/51) |
| Plan ve fikir | Fikir, kabul kriterleri (planlar/02 ve 03) | Tohum fikirler ve planlar (planlar/01, 04, 05, 05 rev2) |

Notlar:
- Takım X'in iki commit'ini orkestra attı (sandbox .git engeli).
- Takım X'in site boyutu 11.748 B, 4 dosya.
- Takım Y'nin yazdığı kodun büyük kısmı test kodu.
- Takım Y'nin plan commit'lerinin satır sayısı veride yok.

## 2. Kim daha önce

| İş paketi | Başlangıç | Bitiş | Süre |
|---|---|---|---|
| X: npm CLI (A3b) | 00:57:20 | 01:01:50 | 270 s |
| X: site ve avatar (A4) | 01:03:22 | 01:10:17 | 415 s |
| Y: kod-portre (C2) | 00:58:06 | 01:11:49 | 855 s |
| X: çapraz inceleme (A5) | 01:12:34 | 01:18:34 | 360 s |
| Y: çapraz inceleme (C3) | 01:13:24 | 01:43:51 | 1918 s |

- **Önce bitirme:** X'in CLI'ı 01:01:50'de, sitesi 01:10:17'de bitti. Y'nin kod işi 01:11:49'da bitti. X'in iki teslimi de önce bitti.
- **Önce bitirme ile hızlı çalışma ayrı şeyler.** X'in ilk denemesi (A3a, 193 s) orkestrasyon hatasıyla boşa gitti ve X'in aleyhine yazılmadı. X'in CLI ve site toplam süresi 685 s. Y'nin 855 s'lik işi tarayıcı 3B ve PNG testlerini kapsıyor. Görevler farklı olduğundan "kim hızlı" sorusu net cevaplanamaz.
- **İnceleme süreleri:** X statik inceleme için 360 s, Y dinamik inceleme için 1918 s harcadı. Veride Y'nin incelemesi için ayrıca 1827 s de geçiyor. Bu ikisi arasındaki fark açıklanmamış.
- **Y'nin planlama süreleri** (912 + 783 s, kümülatif 1522 s) takvim zamanı olarak ayrıca hesaplanmadı. C1c süresi üç çalışmanın kümülatif toplamıdır.
- C1 ve C1b için başlangıç ve bitiş saati veride yok.
- Plan ve fikir turlarının (A1, A2, C0) süresi veride yok.

## 3. Kalite

**Bağımsız test sonuçları**

| | Takımın kendi iddiası | Orkestra koşusu |
|---|---|---|
| X CLI | 9 geçti, 1 atlandı | 10 geçti, 0 kalan, 0 atlanan (34,3 s) |
| X site | 6 geçti | 6 geçti (8,6 s) |
| Y portre | Chrome 14/14 (83,5 s), Edge 14/14 (78 s) | Chrome 14/14 (448,9 s, 4 paralel iş nedeniyle CPU çekişmesi) |

Takımların iddiaları bağımsız koşuyla doğrulandı. Y'nin çapraz incelemesinde X'in CLI testi 8 geçti, 2 kaldı. Sebep, yük altındaki temiz kurulumda 30 s ETIMEDOUT. Orkestra koşusunda bu test geçti.

**Geçerli kusurlar**
- **X'in işinde (Y buldu):** 6 bulgu (3 P1, 3 P2). Orkestra 4'ünü geçerli saydı (B3, B4, B5, B6), 2'sini koordinatörün kendi talimatı veya sözleşmesine bağladı (B1, B2). Takım X'e yazılan geçerli kusurlar:
  - **P1:** site testinde 404, `route.fulfill` ile sahte yanıtla örtülmüş (B3).
  - **P2:** esbuild/three çalışma zamanı bağımlılığı (B4). X bunu kendi de bildirmişti.
  - **P2:** EACCES durumunda yedek porta geçilmiyor (B5).
  - **P2:** `site/` kök olarak sunulursa `../` bağlantıları kırılıyor (B6). Bu bulgu dağıtım biçimine bağlı.
- **Y'nin işinde (X buldu):** 5 bulgu, P0 yok. Orkestra yalnızca 1 P1'i kesin doğruladı (8 uç kombinasyondan 3'ü test ediliyor). 4 P2 "makul", ancak doğrulanmadı.

**İnceleme kalitesi**

| | Y'nin X'i incelemesi | X'in Y'yi incelemesi |
|---|---|---|
| Yöntem | Dinamik (worktree, Playwright, npm pack, port denemeleri) | Statik (git show, kod ve test okuma, test koşmadı) |
| Süre | 1918 s (veride 1827 s de geçiyor) | 360 s |
| Bulgu | 6 | 5 |
| Doğrulanmış geçerli | 4 (2'si koordinatör kaynaklı) | 1 doğrulanmış, 4 makul |

Dinamik yöntem, davranışsal kusurlar buldu (sahte 404 yanıtı, port gölgeleme). Statik inceleme kapsam boşluğu buldu. Y'nin incelemesinde yanlış pozitif yok. X'in incelemesinde de yanlış pozitif saptanmadı.

## 4. Verimlilik (token)

Sayaç türleri farklı:
- **X:** kümülatif bağlam sayacı (thread). A3b: 166.617, A4: 193.462, A5: 213.653. Bu sayaçlar fork'lanan önceki geçmişi de içerir, yani turlar arası artış gerçek harcamayı göstermez.
- **Y:** alt ajan toplamı. C2: 144.280, C3: 139.076. Planlama ajanı için kümülatif sayaç: 363.937 (C1+C1b+C1c).
- X'in ilk iki turu (A1: 35.066, A2: 41.043) tur toplamı. Y'nin C0 turu için veri yok.

**Sonuç:** Bu iki sayaç doğrudan karşılaştırılamaz, bu yüzden verimlilik boyutuna puan vermiyorum. Yalnızca şunu söyleyebilirim: Y'nin kod işi 144.280 token'lık alt ajan toplamıyla yapıldı, ama X'in kod işi için aynı türden bir sayaç veride yok.

## 5. Hüküm

| Boyut | Hüküm |
|---|---|
| Hız (ilk teslim) | X önde (CLI 01:01:50'de bitti) |
| Hız (iş büyüklüğüne göre) | Karşılaştırılamaz |
| Çıktı hacmi | X önde (619 satır, 2 commit, 619/267), ancak Y'nin kodu ağırlıkla test kodu ve görevler farklı |
| Test başarısı | Berabere (ikisi de bağımsız koşuda tüm testleri geçti) |
| Kod kalitesi/kusur | Y hafif önde. Y'nin işinde 1 doğrulanmış P1 ve makul P2'ler çıktı. X'in işinde 1 doğrulanmış P1 (sahte 404) ve 3 P2 var. Fark küçük |
| İnceleme kalitesi | Y önde (dinamik yöntem, daha derin bulgular), ama harcadığı süre 5 kat daha uzun |
| Verimlilik | Karşılaştırılamaz |

**Genel değerlendirme:** X daha önce ve daha çok commit teslim etti, Y daha derin inceleme yaptı. Test başarısı eşit. Kusur sayıları birbirine yakın, hiçbir takımda P0 yok. Bütün boyutlarda net bir üstünlük çıkmıyor. "Kim kazandı" sorusuna veri tek bir cevap vermiyor.

## 6. Sınırlamalar

- **Görevler aynı değildi.** X: CLI ve site. Y: tarayıcı portre dışa aktarma ve planlama. Süre ve satır sayısı doğrudan kıyaslanamaz.
- **Veriyi koordinatör topladı.** Takımlar adına commit'leri orkestra attı, bulguları doğruladı ve test koşturdu. Orkestra'nın kendi hataları (B1, B2, boşa giden A3a) takımların aleyhine yazılmadı.
- **Bazı işler hâlâ sürüyor.** Y'nin b7b7435 commit'i (01:19:22) A5 incelemesinden sonra atıldı. Veride bu commit için test sonucu yok.
- **Eksik veriler:** A1, A2, C0, C1, C1b turlarının süreleri ve başlangıç/bitiş saatleri yok. Y için tur bazlı token yok (C0). Y'nin plan commit'lerinin satır sayısı yok.
- **Ben bir yapay zekâ modeliyim.** Tam tarafsızlığımı kanıtlayamam. Yalnızca verilen dosyaya dayandım, takımların kimliğini tahmin etmedim.
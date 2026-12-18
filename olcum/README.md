# Pixart · Bağımsız doğrulama günlüğü

18 Aralık 2026 · İlk ölçüm

Aynı 98 sentetik JSON örneği iki farklı giriş noktasına verildi. Proje koduna müdahale edilmedi. Fotoğraf veya katılımcı verisi kullanılmadı.

| Deney | Codex Astra CLI | Claude atölye |
|---|---:|---:|
| v1 geçerli profili kabul | 16/16 | 16/16 |
| v1 hatalı profili reddet | 31/31 | 30/31 |
| v2 geçerli profili kabul | 19/19 | 0/19 |
| v2 hatalı profili reddet | 32/32 | 32/32 |

**Bulgu 1.** Düz v1 alanları bulunan bir dosyaya desteklenmeyen sürüm numarası eklendiğinde atölye dosyayı kabul etti. CLI reddetti. Düz biçim yalnızca sürüm alanı yoksa kullanılmalı. Hatalı dosya mevcut görünümü değiştirmemeli.

**Bulgu 2.** Bu anlık görüntüde atölyenin v2 geliştirmesi henüz tamamlanmadı. 32 hatalı v2 örneğini reddetmiş olması v2 doğrulamasını kanıtlamaz. Geçerli 19 örnek de reddedildi.

## Kaynak kullanımı

Aşağıdaki süreler Claude koordinasyon günlüğünden alınmıştır. Her görev farklı kapsamda olduğundan süreler birbirine bölünerek bir modelin daha hızlı olduğu sonucuna varılamaz.

| Görev | Durum | Süre | Ölçüm sınırı |
|---|---|---:|---|
| Claude portre planı | Tamamlandı | 912 sn | 184.209 token kaydı yalnızca bu alt görev için |
| Astra CLI ilk girişim | Kalıcı kod üretilemedi | 193 sn | Salt okunur oturum, yeniden çalışma maliyetine dahil |
| Astra CLI ikinci girişim | 9 geçti, 1 atlandı | 270 sn | 166.617 token önceki bağlamı da içeriyor |
| Claude tarafından CLI tekrar testi | 10 geçti | 34,3 sn | Geliştirme süresinden ayrı |

İki CLI girişimi toplam 463 saniye sürdü. İlk girişim bunun %41,7’sini aldı. Sonraki uygulama turlarında yazma yetkisi ve test ortamı işe başlamadan kontrol edilmeli. Ana Claude oturumunun tur bazlı tüketimi bilinmiyor. Karşılaştırılabilir maliyet veya kazanan açıklanamaz.

## Tekrarlama

Projenin Node bağımlılıkları ve Chrome kurulu olmalı. Proje kökünden ölçüm klasöründeki betiği çalıştırın. İlk argüman CLI, ikincisi atölye commitidir.

~~~sh
node profil.cjs 6454798 61d9bf6
~~~

İki argüman verilmezse yerel geliştirme dalları kullanılır. Yeni sürümlerde aynı vaka listesi korunur. Her commit çifti için ayrı klasör üretilir. [İlk testin ayrıntıları](64547984-61d9bf64/RAPOR.md) ve [ham sonuçlar](64547984-61d9bf64/sonuc.json) birlikte saklanır.

## Adil karşılaştırma

Bu çalışma iki farklı bileşenin uyumunu ölçer. İki modelin becerisini karşılaştırmak için aynı başlangıç sürümü, aynı görev metni, aynı süre ve araç izniyle ayrı çözümler gerekir. İlk deneme ve düzeltme sonrası sonuçlar ayrı tutulur. Kabul edilen geçerli dosyalar, reddedilen hatalı dosyalar, test dışı kalan örnekler, veri kaybı, tekrar çalışma süresi ve doğrulanmış kaynak kullanımı ayrı ayrı raporlanır. Eksik ölçümler sıfır sayılmaz.

## Tur günlüğü

PowerShell 7 ile `./kaydet.ps1 -Source ./olcum.jsonl -Minutes 120` komutu koordinasyon günlüğünü dakikada bir okur. Yeni veya değişmiş sayısal gözlemler turlar.jsonl dosyasına eklenir. Her tur için son kayıt geçerlidir. Eksik değerler bilinmiyor anlamına gelir. Ham token alanları aynı kapsamda olmayabilir. Günlük yerel tutulur. Bu betik model çağrısı yapmaz.

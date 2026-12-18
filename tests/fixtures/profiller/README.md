# Profil örnek seti

Dosya adı kuralı: `^(v1|v2|x)-(kabul|ret)-[a-z0-9-]+\.json$`. İlk parça sürüm (x: sürümsüz ya da bozuk), ikinci parça beklenen karar.
Sözleşme: kendi `pixart` anahtarı olan nesnede yalnızca `2` geçerlidir ve değerler `kimlik`, `gorunum`, `durum.ifade` içinden okunur; yoksa düz 9 alanlı v1 okunur. Sayılar kapalı aralıkta tam sayı, `hat`/`beard` boolean olmalı; bilinmeyen anahtarlar yok sayılır.
Dosyalar ham bayttır (BOM'lu, boş ve bozuk dosyalar dahil). Elle düzenleme; `node tests/fixtures/uret-profiller.mjs` ile yeniden üret. Atölye (`profilOku`, `#load`) ve CLI (`profile`, `validate`) aynı kararı vermek zorunda.

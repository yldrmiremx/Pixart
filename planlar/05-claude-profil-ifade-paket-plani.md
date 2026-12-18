> **Orkestra notu (18 Aralık 2026):** rev2, Plan ajanının (xhigh) Codex bulgusunu işleyen sürümüdür ve önceki 05 metninin yerine geçer. Kodlama medium effort ile, `gelistirme/v0.2-claude` dalında yapılır. Codex düzeltmesini içeren commit A3.

# Ek plan rev2: profil v2, dört ifade, widget paketi ve CLI paritesi

Bu sürüm `planlar/05`'in yerine geçer. Kodlayıcı `gelistirme/v0.2-claude` dalında, `b5c9f01` üzerinde devam eder; portre planının 1–6. adımları orada tamamlanmış durumda.

## 0. rev2'de neler değişti

- **Sürüm kuralı (zorunlu):** Nesnenin kendi `pixart` anahtarı varsa yalnızca `2` kabul edilir. Dosyada düz v1 alanları olsa bile başka her değer reddedilir.
- **Başarısız yükleme etkin profili korur:** `pixartDurum()` çıktısının JSON metni, tuval piksel dökümü ve Kaydet çıktısı bayt bayt aynı kalmalı.
- **Örnek seti `tests/fixtures/profiller/` altına taşındı:** `tests/ornekler/profiller.json` iptal. Yeni sette 136 dosya var (66 v1, 64 v2, 6 sürümsüz). Etiket dosya adında. Codex'in 98 vakası birebir içinde.
- **Zorunlu regresyon testi REG-1:** Ayarlar önceden değiştirilmişken (size 114, bere açık, ifade asi) düz v1 + `pixart:3` yüklenir. Dosya reddedilmeli, durum, ekran ve Kaydet çıktısı bayt bayt aynı kalmalı.
- **Parite kararı:** Ortak modül yerine parite testi seçildi (gerekçe 2. bölümde).
- **Adımlar inceltildi:** A1 bölündü. Adım dizisi artık A0–A5, B1–B3. Düzeltmeyi içeren commit **A3**.

## 1. Codex bulgusunun kök nedeni

- **İki bulgu aslında tek vaka.** Codex'in `rapor/profil-olcumu` dalındaki `olcum/64547984-61d9bf64/RAPOR.md` dosyasının sapma listesinde v1 için tek satır var: "v1 · sürüm 3 · Atölye". "47 v1 örneğinden 46'sı doğru" bulgusu ayrı bir örnekten değil, bu `pixart:3` vakasından geliyor.
- **Neden:** `61d9bf6`'daki `#load` işleyicisi `pixart` alanına hiç bakmıyor; dokuz düz alan geçerliyse dosyayı kabul ediyor. `pixart` değeri 1, 2, null ya da `"2"` olan düz dosyalar da aynı açığı tetikler. Bunlar Codex setinde yoktu; yeni sete eklendi.
- **Diğer adaylar fark yaratmıyor.** Koordinatörün önerdiği 94.0 / 94.5, `__proto__`, `constructor`, string sayı, eksik + ek alan ve boolean yerine 0/1 vakalarında, kodu okuyarak iki tarafın da aynı kararı verdiğini gördüm. Hepsi yine de kalıcı vaka olarak sete giriyor.
- **v2 sonuçları:** Atölye 19 geçerli v2 örneğinin 0'ını kabul ediyor, çünkü v2 desteği henüz yok. 32 hatalı v2 örneğinin hepsini reddetmesi v2 doğrulaması yaptığını göstermez.
- **A3 sonrası beklenen:** `node olcum/profil.cjs 6454798 <A3 commit>` her iki taraf için 16/16, 31/31, 19/19, 32/32 vermeli. A3, Codex betiğiyle uyumlu kalır: `#load` işleyicisi `onchange` özelliği olarak atanmış ve `async` olmalı, ret durumunda `alert` çağırmalı, sayfada `body.ready` bulunmalı.

## 2. Parite kararı: parite testi (ortak modül şimdilik yok)

**Seçilen yol:** Her taraf kendi doğrulayıcısını korur. Ortak örnek seti iki tarafa da verilir; dosya adındaki etiket, CLI `profile()`, CLI `validate` çıkış kodu, atölyenin `profilOku` fonksiyonu ve gerçek `#load` işleyicisi aynı kararı vermek zorunda.

**Çakışmayı neden azaltıyor:** Yalnızca `tests/` altına yeni dosyalar ekleniyor; bu klasör bizim. `bin/` ve `schemas/` klasörlerine dokunulmuyor.

**Ortak modül neden reddedildi:**
- **Astra'nın dosyalarını değiştirmeyi gerektirir.** `bin/pixart.cjs`, `node:fs`, `node:http` ve `node:child_process` modüllerini içe aktarıyor. esbuild CJS paketleyebilse de bu dosyayı tarayıcıya almak için `check/profile` fonksiyonlarının G/Ç içermeyen ayrı bir dosyaya taşınması ve `package.json` `files` listesinin değişmesi gerekir. İkisi de Astra'nın alanı ve aynı satırlarda birleştirme çakışması yaratır.
- **Uçtan uca yolları sınamaz.** Ortak modül yalnızca fonksiyonları doğrular. Parite testi ise `validate` çıkış kodunu ve Chrome'daki gerçek yükleme işleyicisini de ölçer.
- **Bedeli:** İki uygulama zamanla birbirinden uzaklaşabilir. Bunu, `npm test` her çalıştığında CLI'a erişilebiliyorsa koşan parite testi yakalar.

**CLI'a erişim sırası (Astra birleşmeden önce de çalışır):**
1. Çalışma ağacında `bin/pixart.cjs` ve `schemas/profile.schema.json` varsa onlar kullanılır (entegrasyondan sonraki durum).
2. Yoksa `git show <ref>:bin/pixart.cjs` ve `<ref>:schemas/profile.schema.json` geçici bir klasöre yazılır. `ref` varsayılan olarak `origin/gelistirme/v0.2-astra`; `PIXART_CLI_REF` ile değiştirilebilir.
3. İkisi de yoksa test, açıklamasıyla birlikte atlanır.

## 3. Astra'ya iletilecek değişiklikler

1. **Bilgi:** Codex'in bulduğu hata atölyedeydi; CLI'ın kararları doğru. CLI kodunda değişiklik gerekmiyor.
2. **Sözleşme:** `module.exports.profile` senkron ve G/Ç'siz kalmalı. `require` sırasında `main()` çalışmamalı; mevcut `require.main===module` koruması bunu sağlıyor. Parite testi bu iki özelliğe dayanıyor. İmza değişirse Claude tarafına haber verilmeli.
3. **Önerilen:** `tests/cli.test.cjs` içinde `tests/fixtures/profiller/*.json` üzerinde döngü kurulsun. `validate` çıkış kodu dosya adındaki etiketle eşleşmeli. Şema değişirse aynı commit'te örnek seti de güncellenmeli; örnek seti sözleşmenin tek doğruluk kaynağı.
4. **Entegrasyon sonrasına öneri:** Uzun vadede tek doğrulayıcı. `check` ve `profile` G/Ç'siz bir dosyaya taşınabilir (ör. `schemas/profil-dogrula.cjs`). Atölye bunu esbuild ile paketler, `profilOku` ona devredilir. Şimdilik yapılmıyor.
5. **Küçük:** `package.json` `scripts` alanı entegrasyonda birleşecek: bizden `build` ve `test`, Astra'dan `test:cli`.

---

## 4. Genel kurallar

- Portre planının (04) kuralları aynen geçerli: commit öncesi gizlilik taraması, LF satır sonu, mevcut sıkışık stil, geriye tarihli commit yok, PR yok.
- **Git kimliği:** Yeni commit'lerde yazar ve committer `Pixart Project <pixart@example.invalid>` olmalı. Bu, mevcut yerel ayar. Her commit öncesi `git var GIT_AUTHOR_IDENT` ve `git var GIT_COMMITTER_IDENT` ile kontrol edilir. Kodlayıcı ayarı değiştirmez; farklıysa durur ve orkestraya bildirir. Atıf satırı, oturumun sistem hatırlatmasında nasıl isteniyorsa öyle eklenir.
- **Push:** Her commit'ten sonra açık hedefle: `git push -u origin gelistirme/v0.2-claude`. Diğer dallar birleştirilmez. `rapor/profil-olcumu` dalına ve `olcum/` klasörüne dokunulmaz.
- **Pixart.html:** Paketlenen kodu değiştiren her commit, yeniden derlenmiş Pixart.html'i de içerir. A0, A2 ve B1'de paketlenen kod değişmez; `git status` Pixart.html'de fark göstermemeli.
- **Test betiği** (A0'da değişir):

  ```json
  "test": "node build.cjs && node --test --test-concurrency=1 tests/*.test.mjs"
  ```

---

## 5. Adımlar

### A0 · Test yardımcılarını ortak modüle taşı

**(a) Dosyalar:** `tests/yardimci.mjs` (yeni), `tests/widget-portresi.test.mjs`, `package.json`

**(b) Yapılacaklar**

`widget-portresi.test.mjs` içindeki şu öğeler `tests/yardimci.mjs`'e taşınıp export edilir: `kok`, `ADRES`, `S`, `ac`, `kaydir`, `basili`, `portre`, `parcalar`, `analiz`, `benzer`, `durum`, `ekran`, `referans`.

Değişen ve yeni olanlar:
- `denetle` ikiye ayrılır:
  - `denetlePng(buf,px)`: piksel ve PNG blok kontrolleri.
  - `denetle(p,px)`: dosya adı + `denetlePng`.
- `farkOrani(b1,b2,esik=8)` yeni.
- `ac()` içindeki tarayıcı değişkeni modül düzeyine taşınır ve `export function tarayiciKur(){before(…);after(…)}` eklenir. Tarayıcı açan test dosyaları bunu çağırır; Node birim testleri çağırmaz.

Davranış değişmez. Test betiği yukarıdaki gibi güncellenir.

**(c) Doğrulama:** `npm test`. Geçen test sayısı A0 öncesiyle aynı olmalı; Pixart.html'de fark olmamalı.

**(d) Commit:** `Test yardımcılarını ortak modüle taşı`

---

### A1 · Profil sözleşmesi ve ifade pozları için saf modül

**(a) Dosyalar:** `profil.mjs` (yeni), `viewer.js`, `Pixart.html`, `tests/profil.test.mjs` (yeni, yalnızca Node)

**(b) Yapılacaklar**

`profil.mjs` ne DOM'a ne three'ye bağlı. `.mjs` uzantısı Node'un `"type"` alanı olmadan ESM okumasını sağlar; esbuild bunu sorunsuz paketler.

```js
// Pixart profil sözleşmesi (v1 düz, v2 katmanlı) ve ifade pozları. DOM ve three kullanmaz.
export const parameters=[
['size','Baş boyutu',85,114,94],['JawWidth','Çene genişliği',-75,75,0],['NoseDepth','Burun derinliği',-65,65,0],['Cheeks','Yanak dolgunluğu',-75,75,0],['eyes','Göz açıklığı',0,120,81],['brows','Kaş yüksekliği',-50,60,0],['clay','Kil dokusu',0,100,52]]
export const KIMLIK=['size','JawWidth','NoseDepth','Cheeks','eyes','brows'],IFADELER=['sakin','neseli','asi','heyecanli']
// k: göz çarpanı · kas: kaş ofseti (baş-yerel birim) · egim: kaş eğimi (rad, sağ/sol simetrik) · bas: baş rotasyonu [x,y,z] rad
export const IFADE={sakin:{k:1,kas:0,egim:0,bas:[0,0,0]},neseli:{k:.8,kas:.03,egim:0,bas:[-.03,0,.07]},asi:{k:.72,kas:-.03,egim:.1,bas:[.06,0,-.05]},heyecanli:{k:1.22,kas:.055,egim:0,bas:[-.07,0,0]}}
const nesne=x=>x!==null&&typeof x==='object'&&!Array.isArray(x),hata=y=>{throw Error('Geçersiz alan: '+y)}
// Sürüm kuralı: kendi "pixart" anahtarı varsa YALNIZCA 2 kabul edilir; düz v1 alanları olsa bile.
export function profilOku(x){
 if(!nesne(x))throw Error('Profil nesne olmalı.')
 let kim=x,gor=x,ifade='sakin'
 if(Object.hasOwn(x,'pixart')){
  if(x.pixart!==2)throw Error('Desteklenmeyen profil sürümü.')
  kim=x.kimlik;gor=x.gorunum;if(!nesne(kim))hata('kimlik');if(!nesne(gor))hata('gorunum');if(!nesne(x.durum))hata('durum')
  if(!IFADELER.includes(x.durum.ifade))hata('durum.ifade');ifade=x.durum.ifade}
 const cfg={}
 for(const k of ['hat','beard']){if(typeof gor[k]!=='boolean')hata(k);cfg[k]=gor[k]}
 for(const [k,,a,b] of parameters){const v=(k==='clay'?gor:kim)[k];if(!Number.isInteger(v)||v<a||v>b)hata(k);cfg[k]=v}
 return {cfg,ifade}
}
export const profilYaz=(cfg,ifade)=>({pixart:2,kimlik:Object.fromEntries(KIMLIK.map(k=>[k,cfg[k]])),gorunum:{clay:cfg.clay,hat:cfg.hat,beard:cfg.beard},durum:{ifade}})
const sinir=(x,a,b)=>Math.min(b,Math.max(a,x))
export function ifadePoz(cfg,ifade){const e=Object.hasOwn(IFADE,ifade)?IFADE[ifade]:IFADE.sakin
 return {goz:sinir(cfg.eyes*e.k,0,120),kas:sinir(cfg.brows*.0015+e.kas,-.09,.15),egim:e.egim,bas:e.bas}}
```

Uygulama kuralları:
- **Alanlar yalnızca doğrudan okunur.** `Object.assign`, spread ya da kopyalama kullanılmaz. Örneğin `Object.assign({},x)`, JSON'daki `"__proto__"` anahtarını gerçek prototipe çevirip eksik alanı kalıtımla "dolu" gösterebilir.
- **Fonksiyonlar saftır,** girdi nesnesine yazmaz.
- **`sakin` eski formülle birebir aynı.** Böylece portre referans testleri değişmez.

viewer.js'te 17–18. satırlardaki yerel `parameters` silinir ve en üste `import {parameters} from './profil.mjs'` eklenir. Davranış aynı kalır.

**`tests/profil.test.mjs`** (Node):
- **Ret vakaları:** düz v1 + `pixart` 3, 1, null, `"2"`; düz v1 + `pixart:2` (kimlik yok). Hepsi reddedilmeli.
- **Kabul vakaları:** düz v1 geçerli; tam v2 geçerli.
- **Gidiş-dönüş:** `profilYaz` → `profilOku` → `profilYaz` aynı metni vermeli.
- **Uç değer taraması:** 4 ifade × eyes {0, 1, 81, 120} × brows {−50, 0, 60}. Çıktılar sonlu; `goz∈[0,120]`, `kas∈[−.09,.15]`. `sakin` eski formülle birebir aynı.
- **100 çağrı:** `cfg` `Object.freeze` ile dondurulur, `ifadePoz` 100 kez çağrılır. Hata atılmamalı, `cfg` deepEqual kalmalı.
- **Girdi değişmez:** `profilOku` çağrısından sonra girdi kendi `structuredClone` kopyasıyla aynı.

**(c) Doğrulama:** `node --test tests/profil.test.mjs` ve `npm test`.

**(d) Commit:** `Profil sözleşmesi ve ifade pozları için saf modül ekle`

---

### A2 · Profil örnek seti ve CLI ile parite testi

**(a) Dosyalar:** `tests/fixtures/uret-profiller.mjs` (yeni), `tests/fixtures/profiller/*.json` (136 dosya, üretilmiş), `tests/fixtures/profiller/README.md` (yeni), `tests/profil-parite.test.mjs` (yeni, yalnızca Node)

**(b) Ad kuralı:** `^(v1|v2|x)-(kabul|ret)-[a-z0-9-]+\.json$`
- İlk parça sürüm: v1, v2 ya da sürümsüz/bozuk için x.
- İkinci parça beklenen karar.
- Dosya içeriği ham bayttır: BOM'lu, boş ve bozuk dosyalar da dahil.
- README'de bu kural ve sözleşmenin özeti 3–5 satırla yazılır.

**Üretici `uret-profiller.mjs`.** Codex'in `olcum/profil.cjs` içindeki 98 vakayı aynı mantıkla üretir. Undefined değerler `JSON.stringify` tarafından düşürülür; "eksik alan" vakaları bu yüzden kendiliğinden oluşur.

```js
// Profil örnek setini üretir: node tests/fixtures/uret-profiller.mjs
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url'
const K={size:94,JawWidth:0,NoseDepth:0,Cheeks:0,eyes:81,brows:0},G={clay:52,hat:false,beard:true}
const ARALIK=[['size',85,114],['JawWidth',-75,75],['NoseDepth',-65,65],['Cheeks',-75,75],['eyes',0,120],['brows',-50,60],['clay',0,100]]
const j=JSON.stringify
const v1=(p={},ek={})=>({...K,...G,...p,...ek})
const v2=(p={},ek={},ifade='sakin')=>{const x={pixart:2,kimlik:{...K},gorunum:{...G},durum:{ifade}};for(const [k,v] of Object.entries(p))(k in K?x.kimlik:x.gorunum)[k]=v;return {...x,...ek}}
export function vakalar(){const o=[],e=(ad,ham)=>o.push({ad,ham}),D=j(v1())
 for(const [s,f] of [['v1',v1],['v2',v2]]){                       // Codex'in 47+47 vakası
  e(s+'-kabul-normal',j(f()));e(s+'-kabul-ek-alan',j(f({},{ek:12})))
  for(const [k,a,b] of ARALIK){const n=s+'-%-'+k.toLowerCase()+'-',r=(t,v)=>e(n.replace('%',t)+v[0],j(f({[k]:v[1]})))
   r('kabul',['min',a]);r('kabul',['max',b]);r('ret',['min-alti',a-1]);r('ret',['max-ustu',b+1]);r('ret',['ondalik',a+.5]);r('ret',['eksik',undefined])}
  e(s+'-ret-hat-sayi',j(f({hat:1})));e(s+'-ret-beard-sayi',j(f({beard:1})));e(s+'-ret-surum-3',j(f({},{pixart:3})))}
 for(const i of ['neseli','asi','heyecanli'])e('v2-kabul-ifade-'+i,j(v2({},{},i)));e('v2-ret-ifade-yanlis',j(v2({},{},'yanlis')))
 // v1 ekleri (19)
 for(const [t,v] of [['1',1],['2-duz',2],['null',null],['metin','2']])e('v1-ret-surum-'+t,j(v1({},{pixart:v})))
 e('v1-kabul-ondalik-sifir',D.replace('"size":94','"size":94.0'));e('v1-kabul-us-gosterim',D.replace('"size":94','"size":1e2'))
 e('v1-ret-sonsuz',D.replace('"size":94','"size":1e999'));e('v1-kabul-eksi-sifir',D.replace('"JawWidth":0','"JawWidth":-0'))
 e('v1-ret-sayi-metin',j(v1({size:'94'})));e('v1-ret-hat-metin',j(v1({hat:'false'})));e('v1-ret-hat-sifir',j(v1({hat:0})));e('v1-ret-beard-null',j(v1({beard:null})))
 e('v1-kabul-proto-anahtar','{"__proto__":{"pixart":3,"size":200},'+D.slice(1))      // ham metin: JS nesnesiyle yazılamaz
 e('v1-ret-proto-eksik','{"__proto__":{"size":94},'+j(v1({size:undefined})).slice(1))
 e('v1-kabul-constructor-anahtar',j(v1({},{constructor:1})));e('v1-ret-eksik-ve-ek',j(v1({eyes:undefined},{eye:81})))
 e('v1-kabul-yinelenen-anahtar','{"size":200,'+D.slice(1));e('v1-kabul-bom','\uFEFF'+D)
 e('v1-ret-ic-ice-surumsuz',j({kimlik:K,gorunum:G,durum:{ifade:'sakin'}}))
 // v2 ekleri (13)
 for(const [t,v] of [['1',1],['metin','2'],['null',null]])e('v2-ret-surum-'+t,j(v2({},{pixart:v})))
 e('v2-ret-kimlik-dizi',j(v2({},{kimlik:[]})));e('v2-ret-gorunum-null',j(v2({},{gorunum:null})))
 e('v2-ret-durum-eksik',j(v2({},{durum:undefined})));e('v2-ret-durum-dizi',j(v2({},{durum:[]})))
 e('v2-ret-ifade-constructor',j(v2({},{},'constructor')));e('v2-ret-ifade-buyuk-harf',j(v2({},{},'Sakin')));e('v2-ret-ifade-eksik',j(v2({},{durum:{}})))
 {const x=v2();x.kimlik.ek=1;x.gorunum.ek=1;x.durum.ek=1;e('v2-kabul-ic-ek-alan',j(x))}
 e('v2-kabul-duz-alanlar-da-var',j({...v1({size:114,hat:true}),...v2()}));e('v2-kabul-bom','\uFEFF'+j(v2()))
 // sürümsüz / bozuk (6)
 for(const [t,h] of [['bozuk','{"size":'],['bos',''],['dizi','[]'],['null','null'],['sayi','94'],['metin','"pixart"']])e('x-ret-'+t,h)
 return o}
if(process.argv[1]===fileURLToPath(import.meta.url)){const d=path.join(path.dirname(fileURLToPath(import.meta.url)),'profiller')
 fs.mkdirSync(d,{recursive:true});for(const f of fs.readdirSync(d))if(f.endsWith('.json'))fs.rmSync(path.join(d,f))
 for(const {ad,ham} of vakalar())fs.writeFileSync(path.join(d,ad+'.json'),ham,'utf8');console.log(vakalar().length+' örnek yazıldı')}
```

Notlar:
- `v2-kabul-duz-alanlar-da-var` ayırt edici bir vaka. Üst düzeyde size 114 ve bere açık var, ama v2 yolu iç içe değerleri (94, bere kapalı) kullanmalı.
- `v1-kabul-proto-anahtar` ve `v1-ret-proto-eksik`, alanları kopyalayan hatalı uygulamaları yakalar.
- `.gitattributes` `eol=lf` ayarı tek satırlık JSON'a ve BOM'a dokunmaz.

**`tests/profil-parite.test.mjs`** (Node, tarayıcı açmaz):
1. **Set denetimi:** Klasördeki `.json` adları ile `vakalar()` adları aynı küme olmalı ve içerikler bayt bayt eşleşmeli. Her ad kurala uymalı. Sayılar en az: v1 ≥ 47, v2 ≥ 51. Hedef: 66 / 64 / 6.
2. **Saf doğrulayıcı:** Her dosya için `profilOku(JSON.parse(ham.replace(/^\uFEFF/,'')))` başarısı etiketle aynı olmalı. JSON ayrıştırma hatası "ret" sayılır.
3. **REG-1 (saf):** `v1-ret-surum-3` ve `v1-ret-surum-2-duz` reddedilmeli.
4. **CLI fonksiyon paritesi** (CLI yoksa test atlanır):
   - `createRequire(import.meta.url)(cli).profile` yüklenir.
   - Karar etiketle ve `profilOku` ile aynı olmalı.
   - Kabul edilenlerde değerler de aynı olmalı. CLI çıktısı şöyle eşlenir: `Object.hasOwn(o,'pixart') ? {cfg:{...o.kimlik,...o.gorunum}, ifade:o.durum.ifade} : {cfg:{...o}, ifade:'sakin'}`. Sonra `assert.deepStrictEqual`.
5. **CLI komut paritesi:** Her dosya için `spawnSync(process.execPath,[cli,'validate',dosya])` çalıştırılır. Kabulde `status===0`, retlerde `status!==0` olmalı.
6. **Özet:** `t.diagnostic` ile sürüm × beklenen tablosu yazdırılır: örnek sayısı, saf doğrulayıcı doğru, CLI doğru. Orkestranın ölçüm kaydı için.

CLI bulucu:

```js
function cliBul(){const y=path.join(kok,'bin','pixart.cjs')
 if(fs.existsSync(y)&&fs.existsSync(path.join(kok,'schemas','profile.schema.json')))return {yol:y,kaynak:'çalışma ağacı'}
 const ref=process.env.PIXART_CLI_REF||'origin/gelistirme/v0.2-astra'
 try{const t=fs.mkdtempSync(path.join(os.tmpdir(),'pixart-cli-'))
  for(const f of ['bin/pixart.cjs','schemas/profile.schema.json']){const d=path.join(t,f);fs.mkdirSync(path.dirname(d),{recursive:true});fs.writeFileSync(d,execFileSync('git',['show',ref+':'+f],{cwd:kok}))}
  return {yol:path.join(t,'bin','pixart.cjs'),kaynak:ref,tmp:t}}catch{return null}}
```

Geçici klasör `after()` içinde silinir. Bulunan kaynak (`kaynak`) diagnostic çıktısına yazılır.

**(c) Doğrulama:**

```bash
node tests/fixtures/uret-profiller.mjs   # 136 örnek yazıldı
git fetch origin                         # okuma; CLI dalını yerelde günceller
node --test tests/profil-parite.test.mjs # CLI bulunursa tüm testler geçmeli, atlanan olmamalı
npm test
```

Pixart.html'de fark olmamalı. Gizlilik taraması: örnekler yalnızca sentetik değer içeriyor.

**(d) Commit:** `Profil örnek setini ve CLI ile parite testini ekle`

---

### A3 · Profil v2: kaydet, sürüm kuralıyla yükle, gömülü profil (Codex bulgusunun düzeltmesi)

**(a) Dosyalar:** `viewer.js`, `Pixart.html`, `tests/profil-yukle.test.mjs` (yeni, tarayıcılı), `tests/widget-portresi.test.mjs` (T2)

**(b) viewer.js**

1. İçe aktarma: `import {parameters,IFADELER,profilOku,profilYaz,ifadePoz} from './profil.mjs'`. `let cfg=…` satırının yanına `let ifade='sakin'` eklenir; ifade `cfg`'de tutulmaz.
2. Kaydet:

   ```js
   $('#save').onclick=()=>indir(new Blob([JSON.stringify(profilYaz(cfg,ifade),null,2)]),'pixart.json')
   ```

3. Yükle. İşleyici `onchange` özelliği olarak kalır; Codex'in betiği de bunu kullanıyor. Önce tam doğrulama yapılır, sonra değer atanır:

   ```js
   $('#load').onchange=async e=>{try{const p=profilOku(JSON.parse((await e.target.files[0].text()).replace(/^\uFEFF/,'')));Object.assign(cfg,p.cfg);ifade=p.ifade;update()}catch{alert('Geçerli bir Pixart profili seçin.')}e.target.value=''}
   ```

   Hata durumunda `cfg`, `ifade`, sahne ve kamera hiç değişmez.
4. GLTF geri çağrısı:

   ```js
   if(window.pixartProfile)try{const p=profilOku(window.pixartProfile);Object.assign(cfg,p.cfg);ifade=p.ifade}catch(e){console.warn('Pixart: gömülü profil geçersiz, varsayılan karakter açıldı.',e.message)}
   ```

   - `<script>window.pixartProfile=null;</script>` işaretine dokunulmaz. Notebook ve Astra'nın `inject()` fonksiyonu bunu kullanıyor.
5. `$('#reset')` içine `ifade='sakin';` eklenir. `window.pixartDurum` çıktısına `ifade` alanı eklenir.
6. **Karar:** v1 yüklenince ifade `sakin` olur.

**(b) Test değişiklikleri**

- **T2 güncellenir:** Kaydedilen JSON artık şu olmalı:

  ```json
  {"pixart":2,"kimlik":{"size":114,"JawWidth":0,"NoseDepth":0,"Cheeks":0,"eyes":40,"brows":0},"gorunum":{"clay":52,"hat":true,"beard":false},"durum":{"ifade":"sakin"}}
  ```

- **`tests/profil-yukle.test.mjs`** (`tarayiciKur()` çağırır):
  - **REG-1 (zorunlu): düz v1 + `pixart:3` reddedilir, değiştirilmiş ayarlar korunur.**
    1. `v2-kabul-ifade-asi.json` `setInputFiles` ile yüklenir; ifade `asi` olur.
    2. `kaydir size 114` ve `#hat` tıklanır.
    3. Önceki durum alınır: `d0=JSON.stringify(await durum(page))`, `e0=await ekran(page)`. Kaydet ile indirilen dosya `k0` olarak okunur.
    4. `v1-ret-surum-3.json` yüklenir. `page.once('dialog')` mesajı "Geçerli bir Pixart profili seçin." olmalı.
    5. Beklenen: `d1===d0`, `e1===e0`, `k1.equals(k0)` (bayt eşitliği). `#size` değeri `'114'`, `#hat[aria-pressed]` `'true'`. Konsol hatası yok.
  - **Y-PAR (bütün set, gerçek `#load` üzerinden).** Aynı değiştirilmiş başlangıç durumunda, sayfa içinde Codex'in yöntemiyle çalışır. Önce **tüm ret vakaları**, sonra kabul vakaları; böylece her ret, değiştirilmiş ayarlar üzerinde sınanır.

    ```js
    const sonuc=await page.evaluate(async vs=>{const input=document.querySelector('#load'),out=[]
     for(const v of vs){let uyari=null;window.alert=m=>{uyari=String(m)}
      const once=JSON.stringify(window.pixartDurum()),eOnce=v.ret?document.querySelector('main canvas').toDataURL():null
      const dt=new DataTransfer();dt.items.add(new File([new Uint8Array(v.bayt)],'p.json',{type:'application/json'}));input.files=dt.files
      await input.onchange({target:input})
      const sonra=window.pixartDurum()
      out.push({ad:v.ad,uyari,ayni:JSON.stringify(sonra)===once,ekranAyni:v.ret?document.querySelector('main canvas').toDataURL()===eOnce:null,v2:JSON.stringify({cfg:sonra.cfg,ifade:sonra.ifade})})}
     return out},vakalar.map(v=>({ad:v.ad,ret:!v.kabul,bayt:[...fs.readFileSync(v.yol)]})))
    ```

    Beklenen:
    - Retlerde `uyari` dolu, `ayni` ve `ekranAyni` true.
    - Kabullerde `uyari===null` ve `JSON.stringify(profilYaz(sonra.cfg,sonra.ifade))===JSON.stringify(profilYaz(...profilOku(ham)))`. JSON metniyle karşılaştırılıyor çünkü `-0` değerleri Playwright serileştirmesinde farklı görünebilir.
    - `t.diagnostic` özet tablosu yazdırılır. Hedef: v1 66/66, v2 64/64, x 6/6.
  - **Y1, kaydet→yükle→kaydet:** Varsayılan dışı değerlerle `metin1===metin2` olmalı.
  - **Y2, v1 dosyası:** `v1-kabul-size-min` yüklenince oluşan `ekran()`, aynı değerler sürgüyle kurulunca oluşan `ekran()` ile aynı olmalı (görsel kayıp yok).
  - **Y3, gömülü profil:** Pixart.html okunur; `window.pixartProfile=null;` yerine `window.pixartProfile=<JSON, '<' → \u003c>;` yazılır. Sonuç `os.tmpdir()` altında `mkdtemp` ile açılan bir klasöre kaydedilip file:// ile açılır.
    - v2 asi ve v1 doğru açılmalı.
    - `v1-ret-surum-3` içeriği gömülünce varsayılan karakter açılmalı; konsolda `error` olmamalı, `warning` olabilir.
    - Geçici klasör silinir.

**(c) Doğrulama:**

```bash
npm test
PIXART_TARAYICI=msedge npm test
```

İsteğe bağlı bağımsız teyit: `rapor/profil-olcumu` dalındaki Codex betiği (o dala dokunmadan, ayrı bir worktree ya da dosyanın geçici kopyasıyla) `node profil.cjs 6454798 <A3 commit>`. Beklenen 16/16, 31/31, 19/19, 32/32.

Commit'ten sonra **commit kimliği orkestraya bildirilir**; koordinasyon dosyasına orkestra yazar. Gizlilik taraması yapılır.

**(d) Commit:** `Profili v2 biçiminde kaydet, sürüm kuralıyla v1 ve v2 profilleri yükle`

---

### A4 · Ortak üretim yolu (tek portre, paket ve ileride CLI aynı yolu kullanır)

**(a) Dosyalar:** `viewer.js`, `Pixart.html`

**(b) Yapılacaklar**

Mevcut `portrait(px)` gövdesi aşağıdakiyle değiştirilir. `bust()`, `CUT`, `MARGIN`, `pcam`, `indir` ve `[data-px]` işleyicileri aynen kalır.

```js
function pozla(P,bl=blink){find('Head').rotation.set(...P.bas);for(let i of [1,-1]){find('Eye'+i).scale.y=Math.max(.055,P.goz/100*bl);const b=find('Brow'+i);b.position.y=P.kas;b.rotation.z=i*P.egim}}
const PARCA=['Eye1','Eye-1','Brow1','Brow-1']
function sahneAl(){return {rot:find('Head').rotation.clone(),blink,parca:PARCA.map(n=>{const o=find(n);return [o.scale.y,o.position.y,o.rotation.z]}),pr:r.getPixelRatio(),size:r.getSize(new T.Vector2()),color:r.getClearColor(new T.Color()),alpha:r.getClearAlpha(),clip:r.clippingPlanes,bg:scene.background}}
function sahneVer(s){r.clippingPlanes=s.clip;r.setClearColor(s.color,s.alpha);scene.background=s.bg;r.setPixelRatio(s.pr);r.setSize(s.size.x,s.size.y,false)
 find('Head').rotation.copy(s.rot);blink=s.blink;PARCA.forEach((n,i)=>{const o=find(n);[o.scale.y,o.position.y,o.rotation.z]=s.parca[i]})}
function cek(px,liste){ // senkron: rAF araya giremez; her durumda sahne aynen geri gelir
 if(![512,1024].includes(px)||!liste.length||!liste.every(f=>IFADELER.includes(f)))throw Error('Geçersiz portre isteği')
 const s=sahneAl()
 try{
  pozla(ifadePoz(cfg,'sakin'),1) // kadraj ifadeden bağımsız: nötr pozdan hesaplanır
  const box=bust(),c=box.getCenter(new T.Vector3()),z=box.getSize(new T.Vector3()),h=Math.max(z.x,z.y)/2/(1-2*MARGIN)
  pcam.left=-h;pcam.right=h;pcam.top=h;pcam.bottom=-h;pcam.zoom=1;pcam.position.set(c.x,c.y,10);pcam.rotation.set(0,0,0);pcam.updateProjectionMatrix()
  scene.background=null;r.setClearColor(0x000000,0);r.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),-CUT)];r.setPixelRatio(1);r.setSize(px,px,false)
  return liste.map(f=>{pozla(ifadePoz(cfg,f),1);r.render(scene,pcam);const o=document.createElement('canvas');o.width=o.height=px;o.getContext('2d').drawImage(r.domElement,0,0);return o})
 }finally{sahneVer(s);render()}
}
const png=o=>new Promise((ok,no)=>o.toBlob(b=>b?ok(b):no(Error('PNG üretilemedi')),'image/png'))
function portrait(px,f='sakin'){return png(cek(px,[f])[0])}
```

Neden böyle:
- Kadraj yalnızca kimlik ve görünüme bağlı. Dört ifade aynı kamerayla çekiliyor.
- Baş rotasyonları en fazla 0,07 rad. Hesabıma göre saç ve bere tepesi yükselmiyor; kulaklarda yatay kayma yaklaşık 1 piksel. %8 boşluk ve %4 bant kontrolü bunu karşılıyor.
- `sakin` eski nötr pozla aynı.

**(c) Doğrulama:** `npm test`. Portre testleri ve `referans` görüntüsü değişmeden geçmeli. Pixart.html yeniden derlenir.

**(d) Commit:** `Portre üretimini ifade destekli ortak çekim yoluna taşı`

---

### A5 · Kimliği koruyan dört ifade ve ifade seçimi

**(a) Dosyalar:** `viewer.js`, `template.html`, `Pixart.html`, `tests/ifade.test.mjs` (yeni, tarayıcılı), `tests/widget-portresi.test.mjs` (T3)

**(b) viewer.js**

1. `let poz=null` eklenir.
2. `update()`:
   - İlk satır, `if(!root)return` kontrolünden önce:

     ```js
     for(const b of document.querySelectorAll('[data-ifade]'))b.setAttribute('aria-pressed',b.dataset.ifade===ifade)
     ```

   - Eski göz/kaş döngüsü silinir; yerine `poz=ifadePoz(cfg,ifade);pozla(poz)` gelir.
3. `animate(t)`:

   ```js
   blink=Math.min(1,Math.abs(v-.54)*40);pozla(poz)
   find('Head').rotation.set(poz.bas[0]+.019*Math.sin(t*.002),poz.bas[1]+.105*Math.sin(t*.0011),poz.bas[2]+.044*Math.sin(t*.0017))
   ```

4. `#play` işleyicisinden `find('Head').rotation.set(0,0,0)` silinir. Hemen ardından gelen `update()` temel pozu kurar. Model yüklenmeden Canlandır'a basınca oluşan hata da böylece giderilir.
5. İfade düğmeleri:

   ```js
   for(const b of document.querySelectorAll('[data-ifade]'))b.onclick=()=>{ifade=b.dataset.ifade;update()}
   ```

6. `portrait(px,f=ifade)`: tek portre seçili ifadeyle çekilir.
7. `window.pixartDurum` çıktısına eklenir:

   ```js
   kas:root?[1,-1].map(i=>{const b=find('Brow'+i);return [b.position.y,b.rotation.z]}):null,
   sonlu:root?(()=>{let ok=true;root.updateMatrixWorld(true);root.traverse(o=>{if(!o.matrixWorld.elements.every(Number.isFinite)||(o.morphTargetInfluences&&!o.morphTargetInfluences.every(Number.isFinite)))ok=false});return ok})():null
   ```

**(b) template.html**

`#play` düğmesi ile `#sliders` arasına:

```html
<div class=ifade role=group aria-label="İfade"><span>İfade</span><button data-ifade=sakin aria-pressed=true>Sakin</button><button data-ifade=neseli aria-pressed=false>Neşeli</button><button data-ifade=asi aria-pressed=false>Asi</button><button data-ifade=heyecanli aria-pressed=false>Heyecanlı</button></div>
```

CSS'te `.portre` kuralları birleştirilir:
- `.ifade,.portre{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:16px}`
- `.ifade span,.portre span{flex-basis:100%;font-size:13px;color:#6b5340}`

"MODEL" ve "JSFILE" kelimeleri kullanılmaz.

**(b) Testler**

- **T3:** `[data-ifade]` düğmeleri disabled olmalı.
- **`ifade.test.mjs`:**
  - **I1:** Tek basılı düğme; her tıklamada `cfg` sabit, `durum.ifade` güncel.
  - **I2, 100 geçiş:** Sayfa içinde 25 tur boyunca dört ifade tıklanır, en sonda `sakin`.
    - `cfg`, `goz`, `kas`, `bas` ve `ekran` başlangıçtakiyle birebir aynı olmalı.
    - Kaydedilen JSON'un `kimlik` ve `gorunum` kısmı başlangıçtakiyle aynı olmalı.
  - **I3, uç değerler:** (85, eyes 0, brows −50) ve (114, eyes 120, brows 60) × 4 ifade.
    - `sonlu===true`; değerler sonlu.
    - 8 portre `denetlePng` kontrolünden geçmeli.
  - **I4, neşeli + Canlandır:** 300 ms boyunca 10 örnek alınır.
    - Göz ölçeği ≤ ifadenin göz açıklığı.
    - `|bas[2]−0.07| ≤ .044`.
    - Durdurunca `bas` tam olarak `[-.03,0,.07]`.
  - **I5, seçili ifadeyle portre:** `denetlePng` geçmeli; sakin referansıyla `farkOrani≥.005`; portreden önce ve sonra `durum` aynı.
  - **I6, sıfırla:** `ifade` sakin; `oynuyor` ve `odak` false.
- **Görsel kontrol:** `PIXART_KANIT=1` ile dört portreye Read aracıyla bakılır.
  - Asi'de kaş deriye gömülüyorsa `egim` 0,06'ya düşürülür.
  - Neşeli uykulu görünürse `k` 0,85 yapılır.
  - Değişiklik olursa A1'deki birim testi de güncellenir.

**(c) Doğrulama:** `npm test` ve `PIXART_TARAYICI=msedge npm test`. Pixart.html yeniden derlenir.

**(d) Commit:** `Kimliği koruyan dört ifade ve ifade seçimini ekle`

---

### B1 · Bağımlılıksız ZIP yazıcısı, manifest ve istem

**(a) Dosyalar:** `paket.mjs` (yeni), `tests/paket-zip.test.mjs` (yeni, Node), `tests/yardimci.mjs` (`zipOku` eklenir)

**(b) `paket.mjs`**

```js
import {IFADELER} from './profil.mjs'
const CRC=new Uint32Array(256).map((_,n)=>{let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;return c>>>0})
export const crc32=b=>{let c=~0;for(let i=0;i<b.length;i++)c=CRC[(c^b[i])&255]^(c>>>8);return ~c>>>0}
// STORE (sıkıştırmasız) ZIP. Tarih sabit 1980-01-01 00:00: zaman damgası yok, çıktı deterministik.
export function zip(dosyalar){const enc=new TextEncoder(),yerel=[],dizin=[];let ofs=0
 for(const {ad,veri} of dosyalar){const n=enc.encode(ad),d=typeof veri==='string'?enc.encode(veri):veri,c=crc32(d)
  const h=new DataView(new ArrayBuffer(30));h.setUint32(0,0x04034b50,true);h.setUint16(4,20,true);h.setUint16(12,0x21,true);h.setUint32(14,c,true);h.setUint32(18,d.length,true);h.setUint32(22,d.length,true);h.setUint16(26,n.length,true)
  const e=new DataView(new ArrayBuffer(46));e.setUint32(0,0x02014b50,true);e.setUint16(4,20,true);e.setUint16(6,20,true);e.setUint16(14,0x21,true);e.setUint32(16,c,true);e.setUint32(20,d.length,true);e.setUint32(24,d.length,true);e.setUint16(28,n.length,true);e.setUint32(42,ofs,true)
  yerel.push(h,n,d);dizin.push(e,n);ofs+=30+n.length+d.length}
 const boy=dizin.reduce((s,x)=>s+x.byteLength,0),son=new DataView(new ArrayBuffer(22))
 son.setUint32(0,0x06054b50,true);son.setUint16(8,dosyalar.length,true);son.setUint16(10,dosyalar.length,true);son.setUint32(12,boy,true);son.setUint32(16,ofs,true)
 return new Blob([...yerel,...dizin,son],{type:'application/zip'})}
export const URETICI='Pixart karakter atölyesi 0.2'
export const manifest=px=>({pixart_paket:1,uretici:URETICI,cozunurluk:[px,px],bicim:'image/png',arka_plan:'seffaf',ifadeler:Object.fromEntries(IFADELER.map(f=>[f,f+'.png'])),istem:'istem.md',notlar:['Kişisel profil değerleri pakete eklenmez.',"Claude widget'ının görsel kabul ettiği doğrulanmadı."]})
export const ISTEM=`…aşağıdaki metin…`
```

**Manifestte profil değerleri yok; bu adımda seçenek de yok.** Gerekçeler:
- Kimlik alanları fotoğraftan türetilmiş biyometrik ölçüler olabilir.
- ZIP üçüncü taraf bir hizmete ve telefona aktarılmak için hazırlanıyor.
- Astra'nın 3.4 numaralı kriteri arşivde kişisel profil bulunmasını yasaklıyor.
- Yeniden üretilebilirlik için yerelde saklanan `pixart.json` yeterli.

**`ISTEM` metni**

CLAUDE-DEVAM §1'in kısaltılmış hâli. Template literal içinde ters tırnak ve `${` kullanılmayacak.

```
# Pixart widget paketi

Nasıl kullanılır: ZIP'i aç. Dört PNG'yi (sakin, neseli, asi, heyecanli) Claude iOS uygulamasında normal bir sohbete ekle ve aşağıdaki metni yapıştır. Gizli sohbet kullanma. Özel widget özelliği 18 Aralık 2026 itibarıyla beta: Pro, Max veya Ultra plan ve iOS 26.4 ya da üstü gerekir. Claude widget'ının eklenen görselleri gösterebildiği doğrulanmadı.

---

Pixart karakterimin dört şeffaf portresini bu sohbete ekledim: sakin, neşeli, asi ve heyecanlı. Claude'un özel ana ekran widget özelliğiyle "Pixart · Bugün" adlı bir iPhone widget'ı oluştur. Türkçe konuş. Hesabımda bu özellik yoksa bunu açıkça söyle ve desteklenen en yakın seçeneği öner.

- Önce orta boyu düzgün çalıştır, sonra küçük ve büyük boya uyarla. Uzun Türkçe kelimeleri, büyük metni ve koyu görünümü kontrol et.
- Sağ üçte birde eklediğim portrelerden birini göster. İfadeyi ben seçerim; seçmediysem sakin ile başla. Yüzümden ya da fotoğraftan duygu çıkarma.
- Kırık beyaz zemin, kömür rengi yazı ve kiremit vurgu kullan. Saat büyük olsun; plan adı en fazla iki satır, tek kısa hatırlatma.
- İlk sürüm bağlantısız olsun. Bugünün yerel saatine göre "Görüntü İşleme" ve "Proje provası" adlı iki örnek etkinlik oluştur ve küçük bir "Demo" etiketi göster. Geçmiş bir etkinliği sıradaki diye sunma. Takvimde değişiklik yapma.
- Günde bir küçük öneri göster. Her yenilemede değiştirme ve her yenilemede yeni bir yapay zekâ çağrısı yapma.
- Konum, kişi, e-posta, mikrofon veya fotoğraf izni isteme.

Görsel kullanılamazsa: Widget eklediğim görselleri gösteremiyorsa bunu açıkça söyle; görsel kullanılmış gibi yapma. Bunun yerine basit şekillerden aynı ayırt edici özelliklere sahip bir yüz çiz: büyük baş, koyu saç, kalın kaşlar, sıcak mat kil tonu, isteğe bağlı lacivert bere. İfadeyi kısa bir metin ya da simgeyle ver: Sakin, Neşeli, Asi, Heyecanlı.

Sonunda widget'ı iPhone'a nasıl ekleyeceğimi Türkçe anlat. Gerçekten çalışan, örnek veri kullanan ve cihazda denenmesi gereken özellikleri ayır. Yapmadığın testi geçmiş gibi yazma.
```

**`zipOku(buf)`** (`yardimci.mjs`)

1. EOCD imzası (`0x06054b50`) sondan geriye doğru aranır; `cdOfs+cdBoy===eocd` kontrol edilir.
2. Her merkezi dizin kaydı için:
   - Yöntem 0 ve boyut = sıkıştırılmış boyut.
   - Yerel başlıktaki ad ve CRC merkezi dizindekiyle aynı.
   - `zlib.crc32(veri)===crc`.
   - Ad `/`, `\` ya da `..` içermiyor.
   - Saat 0, tarih 0x21.
3. `Map(ad→Buffer)` döner.

**`paket-zip.test.mjs`:**
- `crc32("123456789")===0xCBF43926`, boş girdide 0. Tohumlu rastgele 100 KB'lık veride `zlib.crc32` ile aynı sonuç.
- `zip` → `zipOku`: içerik ve sıra aynı. Aynı girdiyle iki kez üretilen ZIP bayt olarak aynı.
- Windows'ta `path.join(process.env.SystemRoot,'System32','tar.exe')` varsa ZIP geçici dosyaya yazılır ve `tar -tf` listesi doğru olmalı. Araç yoksa test atlanır.
- Manifest anahtarları tam olarak şu liste olmalı: `['pixart_paket','uretici','cozunurluk','bicim','arka_plan','ifadeler','istem','notlar']`. Manifestte `kimlik`, `JawWidth`, `eyes` ya da tarih deseni geçmemeli.
- `ISTEM` "ekledim" ve "Görsel kullanılamazsa" ifadelerini içermeli, 4000 karakterden kısa olmalı. Mutlak yol ya da e-posta deseni bulunmamalı.

**(c) Doğrulama:** `node --test tests/paket-zip.test.mjs` ve `npm test`. Pixart.html'de fark olmamalı.

**(d) Commit:** `Bağımlılıksız ZIP yazıcısı, paket manifesti ve Claude istemi ekle`

---

### B2 · Tek tıkla dört ifadeli widget paketi

**(a) Dosyalar:** `viewer.js`, `template.html`, `Pixart.html`, `tests/widget-paketi.test.mjs` (yeni, tarayıcılı)

**(b) viewer.js**

```js
import {zip,manifest,ISTEM} from './paket.mjs'
async function paket(px){const t=cek(px,IFADELER),d=[] // tek senkron çekim; sahne ve ifade bu satırda geri gelir
 for(let i=0;i<IFADELER.length;i++)d.push({ad:IFADELER[i]+'.png',veri:new Uint8Array(await (await png(t[i])).arrayBuffer())})
 d.push({ad:'manifest.json',veri:JSON.stringify(manifest(px),null,2)+'\n'},{ad:'istem.md',veri:ISTEM})
 return zip(d)}
for(const b of document.querySelectorAll('[data-paket]'))b.onclick=async()=>{if(!root)return;b.disabled=true
 try{indir(await paket(+b.dataset.paket),'pixart-widget-paketi-'+b.dataset.paket+'.zip')}catch(e){console.warn(e);alert('Paket oluşturulamadı.')}finally{b.disabled=false}}
window.pixartUret={portre:(px,f=ifade)=>portrait(px,f),paket:px=>paket(px)} // CLI ve testler için; ağ kullanmaz, Blob döndürür
```

GLTF geri çağrısında düğmeleri açan seçici `'[data-px],[data-paket]'` olur.

**(b) template.html**

`.portre` kutusunun sonuna:

```html
<span>Widget paketi · 4 ifade + istem (ZIP)</span><button data-paket=512 disabled aria-label="Dört ifadeli widget paketini 512 piksel ZIP olarak indir">Paket 512</button><button data-paket=1024 disabled aria-label="Dört ifadeli widget paketini 1024 piksel ZIP olarak indir">Paket 1024</button>
```

1024 paketi ayrı bir ZIP olarak inilir; her arşivde tam dört PNG bulunur.

**(b) Testler** (`widget-paketi.test.mjs`)

- **P1, varsayılan profil, ifade asi seçili, 1280×800:**
  1. Tek bir indirme olmalı: `pixart-widget-paketi-512.zip`.
  2. Girdiler sırayla: `sakin.png`, `neseli.png`, `asi.png`, `heyecanli.png`, `manifest.json`, `istem.md`.
  3. Manifestteki her yol arşivde bir girdiye karşılık gelmeli.
  4. Her PNG `denetlePng` kontrolünden geçmeli.
  5. Altı ifade çiftinin her birinde `farkOrani≥.005`.
  6. **Kadraj sabit:** Sakin'e göre `|Δust|`, `|Δsol|`, `|Δsag|` ≤ %3·px; `Δalt≤1` px. Kesimin hemen üstündeki 40 satır dört PNG'de kanal farkı ≤ 2.
  7. `sakin.png` tek portre referansıyla benzer olmalı.
  8. Paketten sonra `durum` ve `ekran` aynı; ifade hâlâ `asi`.
  9. Dış ağ isteği ve konsol hatası olmamalı.
- **P2:** 1024 paketi.
- **P3:** Art arda iki paket bayt olarak aynı olmalı. `PIXART_GPU=1` ise piksel benzerliğine gevşetilir.
- **P4:** Farklı profilde manifest metni aynı, PNG'ler farklı.
- **P5:** `window.pixartUret.paket(512)` sonucu düğmeyle inen ZIP ile bayt olarak aynı.
- **P6:** Animasyon açıkken paket üretilir; PNG'ler P1 ile benzer, `oynuyor` true kalır.
- **P7:** Gizlilik taraması yalnızca manifest, istem ve ZIP başlık/adları üzerinde yapılır. PNG gövdeleri taranmaz; rastgele bayt dizileri yanlış alarm üretir.
- **P8:** 390×844 ve DPR 2'de üretilen paket P1 ile benzer olmalı.
- **P9:** WebGL yokken `[data-paket]` düğmeleri disabled olmalı.

**(c) Doğrulama:** `npm test` ve `PIXART_TARAYICI=msedge npm test`. P1 ZIP'i bir kez elle açılır: `Expand-Archive` ile geçici klasöre çıkarılır, gözle bakılır, klasör silinir.

**(d) Commit:** `Dört ifadeli widget paketini tek tıkla ZIP olarak indir`

---

### B3 · (İsteğe bağlı) Dört ifadenin temas sayfası

**(a) Dosyalar:** `.gitignore` (`!kanit/ifadeler-512.png` istisnası), `kanit/ifadeler-512.png`, `tests/widget-paketi.test.mjs`

**(b) Yapılacaklar:** `PIXART_KANIT=1` ise P1'in dört PNG'si pngjs `PNG.bitblt` ile 2×2 düzende 1024×1024'lük tek bir PNG'ye yerleştirilir. Görseller varsayılan profilden üretildiği için kişisel veri içermez. ZIP depoya konmaz.

**(c) Doğrulama:** `PIXART_KANIT=1 npm test`, ardından `git check-ignore -v kanit/ifadeler-512.png` çıktı vermemeli. Dosya ≤ 1 MB olmalı.

**(d) Commit:** `Dört ifadenin örnek temas sayfasını kanıt olarak ekle`

---

## 6. Test matrisi

| # | Senaryo | Ortam | Beklenen | Adım |
|---|---|---|---|---|
| U1 | Sürüm kuralı: düz alan + pixart 3, 1, null, "2", 2 | Node | Hepsi ret | A1 |
| U2 | Gidiş-dönüş, 100 `ifadePoz` çağrısı, uç değerler, sakin özdeşliği | Node | Kayıp yok, NaN yok, `cfg` değişmiyor | A1 |
| F1 | Örnek seti üreticiyle aynı, ad kuralı, sayılar | Node | 136 dosya (66 / 64 / 6); içerik birebir | A2 |
| F2 | `profilOku` × 136 örnek | Node | Etiketle %100 uyum | A2 |
| F3 | CLI `profile()` × 136 örnek | Node, CLI | Karar ve değerler `profilOku` ile aynı | A2 |
| F4 | CLI `validate` çıkış kodu × 136 örnek | Node, CLI | Kabulde 0, retlerde 0 dışı | A2 |
| REG-1 | Değiştirilmiş ayarlar + düz v1 `pixart:3` | Chrome | Ret; `durum` metni, `ekran` ve Kaydet baytları birebir | A3 |
| Y-PAR | 136 örnek gerçek `#load` üzerinden, önce retler | Chrome | v1 66/66, v2 64/64, x 6/6; retlerde durum ve ekran aynı | A3 |
| Y1–Y3 | Kaydet döngüsü, v1 görsel eşdeğerliği, gömülü profil | Chrome | Birebir; geçersizde varsayılan + uyarı | A3 |
| CDX | Codex `profil.cjs 6454798 <A3>` | Chrome, isteğe bağlı | İki taraf 16/16, 31/31, 19/19, 32/32 | A3 |
| R1 | Portre testleri ortak yol sonrası | Chrome | Değişmeden yeşil | A4 |
| I1–I6 | İfade arayüzü, 100 geçiş, uç değerler, animasyon, portre, sıfırla | Chrome | 5. bölüm A5'teki gibi | A5 |
| Z1–Z3 | CRC, ZIP gidiş-dönüş ve bsdtar, manifest ve istem | Node | 5. bölüm B1'deki gibi | B1 |
| P1–P9 | Paket içeriği, ayrışma, sabit kadraj, determinizm, API, gizlilik | Chrome | 5. bölüm B2'deki gibi | B2 |

**Komutlar (Git Bash, depo kökü):**

```bash
node tests/fixtures/uret-profiller.mjs
node --test tests/profil.test.mjs tests/profil-parite.test.mjs tests/paket-zip.test.mjs
npm test
PIXART_TARAYICI=msedge npm test
PIXART_CLI_REF=origin/gelistirme/v0.2-astra node --test tests/profil-parite.test.mjs
git push -u origin gelistirme/v0.2-claude
```

## 7. Riskler / açık sorular

- **CLI erişimi bir uzak referansa bağlı.** Entegrasyondan önce parite testi `git show origin/gelistirme/v0.2-astra:…` kullanıyor. Yerelde `git fetch` yapılmamışsa test atlanır. Atlanma diagnostic çıktısında görünür, ama sessiz geçmemesi için GELISIM'de "atlanan" olarak raporlanmalı.
- **Örnek seti sözleşmenin tek kaynağı.** Astra şemayı değiştirirse örnek seti aynı commit'te güncellenmeli (3. bölümdeki 3. madde).
- **Codex'in örnek kümesi.** Yeni set Codex'in 98 vakasını birebir içeriyor, ama Codex betiği kendi listesini kendi içinde üretiyor. İleride iki liste ayrışabilir; ortak dosyaya geçmek Codex'in kararı.
- **İfade gücü sınırlı.** Ağız şekil anahtarı yok; neşeli ifade gülümseyemez. Göz ölçeği irisi de sıkıştırıyor. Poz değerlerini görüntüyü görmeden, tahminle belirledim; A5'teki gözle kontrol zorunlu.
- **Açık kararlar:**
  - v1 yüklenince ifade `sakin` oluyor.
  - Geçersiz gömülü profil yalnızca konsola uyarı yazıyor.
  - `window.pixartUret` yeni bir API yüzeyi: yerel Blob döndürüyor, 512/1024 ile sınırlı, ifade adları beyaz listeden geçiyor.
- **Entegrasyon çakışması.** `package.json` `scripts` alanı Astra'nın dalıyla çakışacak.
- **Bağımsız teyit erişimi.** Codex betiği `rapor/profil-olcumu` dalında. Kodlayıcı bu dala commit yapmaz, yalnızca okuyarak çalıştırabilir.

### Uygulama için kritik dosyalar
- viewer.js
- profil.mjs (yeni)
- tests\fixtures\uret-profiller.mjs (yeni)
- tests\profil-parite.test.mjs (yeni)
- tests\profil-yukle.test.mjs (yeni)
- paket.mjs (yeni)
- bin\pixart.cjs (Astra'nın, yalnızca sözleşme referansı)
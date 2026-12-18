> **Orkestra notları (18 Aralık 2026):**
> - Bu ek plan, Plan ajanı tarafından xhigh effort ile hazırlandı. Kodlama medium effort ile yapılacak.
> - **Zorunlu ek: Codex'in bağımsız test bulgusu.** Düz v1 alanları ile `"pixart":3` içeren dosyayı atölye kabul etti, CLI reddetti.
>   - `tests/ornekler/profiller.json` dosyasına `v1-alanlar-pixart-3` vakası (düz 9 v1 alanı + `"pixart":3` → geçersiz) eklenir.
>   - A-yük-3 bu vakayı, ayarlar önceden değiştirilmişken (size 114, bere açık) çalıştırır. `durum`, `ekran` ve kaydedilen JSON değişmemelidir.
>   - U5 parite testi Astra'nın CLI'ı birleştiğinde koşulsuz çalışır.
>   - Codex'e göre 47 v1 örneğinin 1'inde atölye CLI'dan farklı karar veriyor. Örnek seti bu farkı yakalayacak adaylarla genişletilir: ondalık, string sayı, `__proto__`/`constructor` anahtarı, 0/1 boolean, eksik + ek alan.
> - Git kimliği `Pixart Project <pixart@example.invalid>` (yerel ayar). Push her zaman açık hedefle yapılır.

# Ek plan: üç katmanlı profil, dört ifade, widget paketi

Plan, portre planının (planlar/04) 4. ve 5. adımları `gelistirme/v0.2-claude` dalında bittikten sonra uygulanacak. Kodlayıcı aynı dalda devam ediyor.

**Bu turda incelediklerim:** v0.2 dallarının durumu, `planlar/02` ve `planlar/03` (Astra'nın kabul kriterleri) ve Astra'nın ana çalışma ağacında henüz commit edilmemiş `bin/pixart.cjs` ve `schemas/profile.schema.json` dosyaları. GLB'deki düğüm ve morph adlarını önceki turda dosyanın JSON bölümünden çıkarmıştım. Hiçbir dosyayı değiştirmedim.

## Planı belirleyen bulgular

- **Ağız için şekil anahtarı yok.** GLB'deki morph hedefleri şunlar:
  - `Face`: `JawWidth`, `NoseDepth`, `Cheeks`
  - `BeardParts`: `JawWidth`
  - `HeadParts`: `NoseDepth`

  `Mouth` ve içindeki `MouthParts` (Lip ve Crease parçaları) morph'suz, katı bir gruptur. Bu yüzden ifadeler göz açıklığı, kaş yüksekliği ve eğimi, bir de baş rotasyonuyla sınırlı kalacak. Ağıza dönüşüm ya da yeni geometri uygulanmayacak.
  - Gülümseme için ileride `model.py`'ye bir `Smile` şekil anahtarı eklemek gerekir; bu GLB'yi yeniden üretmeyi gerektiren ayrı bir iş.
- **Pivot noktaları farklı.**
  - `Eye1` ve `Eye-1` göz merkezinde duruyor (`translation ±0.351, 0.006, 0.767`). `scale.y` gözü kendi merkezinde sıkıştırıyor; kapaklar ve kirpikler de dahil.
  - `Brow1` ve `Brow-1` ise baş merkezinde. Mevcut kod yalnızca `position.y=cfg.brows*.0015` uyguluyor. `rotation.z` verilirse kaş biraz da içe doğru kayar.
- **Astra'nın doğrulayıcısı katı.** `bin/pixart.cjs` içindeki `profile()` şöyle karar veriyor:
  - Nesnede kendi `pixart` anahtarı varsa v2 yolu kullanılıyor. `pixart === 2`, `kimlik`, `gorunum` ve `durum.ifade` zorunlu.
  - Yoksa v1 yolu: düz 9 alan.
  - Sayılar `Number.isInteger` ve kapalı aralıkla, mantıksal alanlar `typeof boolean` ile denetleniyor. Bilinmeyen anahtarlar yok sayılıyor.
  - `"pixart": null` da v2 yoluna girip reddediliyor.
  - CLI dosyayı okurken BOM'u siliyor.
  - `inject()`, `<script>window.pixartProfile=null;</script>` işaretinin yerine `profile(x)` çıktısını koyuyor. v2 için bu çıktı iç içe bir nesne.

  Mevcut `Object.assign(cfg,window.pixartProfile)` satırı v2 profilde karakteri bozar. Bu adımda değiştirilmesi şart.
- **Ortam:** Node 24'te `zlib.crc32` var; ZIP testinde bağımsız CRC kontrolü olarak kullanılabilir. Git Bash'teki `tar` GNU tar ve ZIP okumaz. Windows'un kendi `System32\tar.exe` aracı (bsdtar) ZIP listeler.
- **Push riski.** `push.default` ayarlı değil, yani varsayılan `simple`. v0.2-claude çalışma ağacında daha önce `origin/gelistirme/v0.2` izleniyor görünüyordu. Bu yüzden her push açık hedefle yapılacak: `git push -u origin gelistirme/v0.2-claude`. Kodlayıcı `origin/gelistirme/v0.2`'yi kendi dalına birleştirmeyecek (o dal şu an 1 commit önde; o commit yalnızca bir belge değişikliği). Birleştirme entegrasyon aşamasının işi.

## Genel kurallar

Portre planındaki (04) kurallar aynen geçerli:
- Her commit öncesi gizlilik taraması.
- Mevcut sıkışık kod stilini koru, LF satır sonu kullan.
- Geriye tarihli commit yok, Git kimliğine dokunulmaz, PR açılmaz.
- Atıf satırı, kodlama oturumunun sistem hatırlatmasında nasıl isteniyorsa öyle eklenir.

Ek kurallar:
- **Pixart.html:** Her adımda `npm test` önce `node build.cjs` çalıştırır. Paketlenen kod değişen adımlarda yeniden derlenmiş Pixart.html aynı commit'e girer. A0 ve B1'de paketlenen kod değişmez. Orada `git status` Pixart.html'de fark göstermemeli; fark çıkarsa dur ve incele.
- **Ön koşul:**
  - Portre planının 4. ve 5. adımları commit edilmiş olmalı (`portrait(px)`, `bust()`, `CUT`, `MARGIN`, `pcam`, `indir`, `window.pixartDurum` ve `tests/widget-portresi.test.mjs` hazır).
  - Bu çalışma ağacında `npm ci` yapılmış ve `npm test` yeşil olmalı.
  - Kodlayıcının gerçek isimleri plandakilerden farklıysa aşağıdaki kod parçaları o isimlere uyarlanır.

---

## Adım A: Üç katmanlı profil ve dört ifade

### A0 · Test yardımcılarını ortak modüle taşı

**(a) Dosyalar:** `tests/yardimci.mjs` (yeni), `tests/widget-portresi.test.mjs`, `package.json`

**(b) Yapılacaklar**

`widget-portresi.test.mjs` içindeki yardımcılar `tests/yardimci.mjs` dosyasına taşınır ve oradan export edilir:
- `ac`, `portre`, `parcalar`, `analiz`, `benzer`, `durum`, `ekran`, `kaydir`
- tarayıcı başlatma ve kapatma
- `denetle`, iki parçaya ayrılır:
  - `denetlePng(buf,px)`: piksel ve PNG blok kontrolleri.
  - `denetle(p,px)`: dosya adı kontrolü + `denetlePng`.
- Yeni: `farkOrani(b1,b2,esik=8)`. Herhangi bir kanalı `esik` değerinden fazla farklı olan piksellerin oranını döndürür.
- Tarayıcı kancaları modül yüklenince otomatik kurulmayacak. `export function tarayiciKur()` çağrıldığında `before/after` kaydedilir. Tarayıcı kullanmayan birim testleri bu fonksiyonu çağırmaz, böylece Chrome açılmaz.

`package.json` test betiği:

```json
"test": "node build.cjs && node --test --test-concurrency=1 tests/*.test.mjs"
```

- Node 24 glob'u kendisi açar.
- `--test-concurrency=1` birden çok SwiftShader Chrome'un aynı anda koşmasını önler.
- Astra'nın `tests/cli.test.cjs` dosyası bu desene uymaz; onun `test:cli` betiği ayrı kalır.

Davranış değişmez.

**(c) Doğrulama:** `npm test`. Geçen test sayısı A0'dan önceki sayıyla aynı olmalı. Pixart.html'de fark olmamalı.

**(d) Commit:** `Test yardımcılarını ortak modüle taşı`

---

### A1 · Profil sözleşmesi ve ifade pozları için saf modül

**(a) Dosyalar:** `profil.mjs` (yeni), `viewer.js`, `tests/ornekler/profiller.json` (yeni), `tests/profil.test.mjs` (yeni), `Pixart.html`

**(b) Yapılacaklar**

`profil.mjs` ne DOM'a ne three'ye bağlı. Viewer, birim testleri ve ileride CLI aynı dosyayı kullanabilir. Uzantının `.mjs` seçilmesinin nedeni: Node'un package.json'a `"type"` eklemeden ESM olarak okuması. esbuild `.mjs` içe aktarımını sorunsuz paketler.

```js
// Pixart profil sözleşmesi (v1 düz, v2 katmanlı) ve ifade pozları. DOM ve three kullanmaz.
export const parameters=[
['size','Baş boyutu',85,114,94],['JawWidth','Çene genişliği',-75,75,0],['NoseDepth','Burun derinliği',-65,65,0],['Cheeks','Yanak dolgunluğu',-75,75,0],['eyes','Göz açıklığı',0,120,81],['brows','Kaş yüksekliği',-50,60,0],['clay','Kil dokusu',0,100,52]]
export const KIMLIK=['size','JawWidth','NoseDepth','Cheeks','eyes','brows'],IFADELER=['sakin','neseli','asi','heyecanli']
// k: göz çarpanı · kas: kaş ofseti (baş-yerel birim) · egim: kaş eğimi (rad, sağ/sol simetrik) · bas: baş rotasyonu [x,y,z] rad
export const IFADE={sakin:{k:1,kas:0,egim:0,bas:[0,0,0]},neseli:{k:.8,kas:.03,egim:0,bas:[-.03,0,.07]},asi:{k:.72,kas:-.03,egim:.1,bas:[.06,0,-.05]},heyecanli:{k:1.22,kas:.055,egim:0,bas:[-.07,0,0]}}
const nesne=x=>x!==null&&typeof x==='object'&&!Array.isArray(x),hata=y=>{throw Error('Geçersiz alan: '+y)}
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

Tasarım notları:
- **Fonksiyonlar saftır.** Hiçbiri girdi nesnesine yazmaz. Bu, "ifade kimliği değiştirmez" kuralını yapısal olarak garanti eder.
- **`sakin` eski görünümle aynıdır.** `sakin` için `goz===cfg.eyes` ve `kas===cfg.brows*.0015` (−0,075…0,09 aralığı, sınırın içinde) ve baş rotasyonu 0. Yani eski nötr pozun aynısı, dolayısıyla portre referans testleri değişmez.
- **Prototip anahtarları güvenli.** `Object.hasOwn` sayesinde `"constructor"` gibi bir ifade adı NaN üretemez.
- **Alan sırası sabit.** `cfg` sırası viewer'daki gibi: hat, beard, size, …, clay. `profilYaz` anahtarları sabit sırayla yazar; kaydet→yükle→kaydet döngüsünde dosya metni birebir aynı çıkar.
- **Kaş sınırı.** −0,09…0,15 aralığı, aşırı değerlerde kaşın gözün ve saçın içine girmesini sınırlar.

viewer.js'te yalnızca şu değişir: 17–18. satırlardaki yerel `const parameters=[…]` silinir ve en üste eklenir:

```js
import {parameters} from './profil.mjs'
```

Davranış aynı kalır. Paketlenen kod değiştiği için Pixart.html yeniden derlenir.

**`tests/ornekler/profiller.json`**

Biçim: `[{"ad","gecerli","ham", "beklenen"?}]`. `ham` ham JSON metnidir; böylece bozuk JSON ve BOM'lu dosya da aynı listede temsil edilir. Yalnızca varsayılan ve sentetik değerler kullanılır.

Geçerli örnekler:

| Ad | İçerik |
|---|---|
| v1-varsayilan | Varsayılan 9 alan |
| v1-uclar | size 85, JawWidth −75, NoseDepth 65, Cheeks −75, eyes 0, brows 60, clay 100, hat true, beard false |
| v1-ek-anahtar | v1 + bilinmeyen anahtar |
| v1-bom | `"\ufeff{…}"` |
| v2-tam | ifade asi; üst düzeyde ve `kimlik` içinde bilinmeyen anahtar |
| v2-uclar | size 114, eyes 120, brows −50, ifade heyecanli |

Geçersiz örnekler:

| Ad | Neden geçersiz |
|---|---|
| bozuk | `{"size":` |
| dizi | `[]` |
| null | `null` |
| v1-eksik | clay yok |
| v1-tip | size `"94"` |
| v1-ondalik | eyes 80.5 |
| v1-aralik | eyes 121 |
| v1-hat-tip | hat `"false"` |
| v1-pixart-null | v1 + `"pixart":null` |
| v2-surum-1 | pixart 1 |
| v2-surum-3 | pixart 3 |
| v2-surum-metin | pixart `"2"` |
| v2-durum-eksik | durum yok |
| v2-ifade-gecersiz | ifade `"kizgin"` |
| v2-ifade-prototip | ifade `"constructor"` |
| v2-kimlik-dizi | kimlik `[]` |
| v2-gorunum-eksik-clay | gorunum'da clay yok |

**`tests/profil.test.mjs`** (yalnızca Node, tarayıcı açmaz)

1. Her örnek için `profilOku(JSON.parse(ham.replace(/^\uFEFF/,'')))` sonucu `gecerli` ile uyuşmalı. JSON ayrıştırma hatası da "geçersiz" sayılır. Geçerli örneklerde sonuç `beklenen` ile deepEqual olmalı.
2. Geçerli her örnekte `JSON.stringify(profilYaz(...))` iki tur sonunda aynı metni vermeli.
3. v1'den v2'ye dönüşümde `durum.ifade==='sakin'` olmalı ve 9 değer korunmalı.
4. Uç değer taraması: `IFADELER` × eyes {0, 1, 81, 120} × brows {−50, 0, 60}. Tüm çıktılar `Number.isFinite`, `goz∈[0,120]`, `kas∈[−.09,.15]`. `sakin` için goz, kas ve bas tam olarak eski formüle eşit.
5. 100 geçiş: `cfg` `Object.freeze` ile dondurulur. 100 kez `ifadePoz` çağrılır. Hata atılmamalı ve `cfg` deepEqual kalmalı.
6. `profilOku` girdiyi değiştirmemeli: girdinin `structuredClone`'u ile karşılaştırılır.
7. **Koşullu çapraz test:** `bin/pixart.cjs` varsa (Astra'nın dalı birleştikten sonra) `createRequire(import.meta.url)` ile `profile` yüklenir. Bütün örneklerde iki doğrulayıcının kabul/ret kararı aynı olmalı. Dosya yoksa test `{skip:'CLI bu dalda yok'}` olur.

**(c) Doğrulama:**

```bash
node --test tests/profil.test.mjs   # birkaç saniye, tarayıcısız
npm test
```

**(d) Commit:** `Profil sözleşmesi ve ifade pozları için saf modül ekle`

---

### A2 · Profil v2: kaydet, yükle, gömülü profil

**(a) Dosyalar:** `viewer.js`, `Pixart.html`, `tests/ifade.test.mjs` (yeni, tarayıcılı), `tests/widget-portresi.test.mjs`

**(b) Yapılacaklar**

İçe aktarma genişler:

```js
import {parameters,IFADELER,profilOku,profilYaz,ifadePoz} from './profil.mjs'
```

1. `let cfg=…` satırının yanına `let ifade='sakin'` eklenir. İfade `cfg`'de **tutulmaz**.
2. Kaydet:

   ```js
   $('#save').onclick=()=>indir(new Blob([JSON.stringify(profilYaz(cfg,ifade),null,2)]),'pixart.json')
   ```

3. Yükle. Doğrulama hiçbir değişiklik yapılmadan önce tamamlanır, böylece hata durumunda karakter aynen korunur:

   ```js
   $('#load').onchange=async e=>{try{const p=profilOku(JSON.parse((await e.target.files[0].text()).replace(/^\uFEFF/,'')));Object.assign(cfg,p.cfg);ifade=p.ifade;update()}catch{alert('Geçerli bir Pixart profili seçin.')}e.target.value=''}
   ```

4. GLTF geri çağrısında `if(window.pixartProfile)Object.assign(cfg,window.pixartProfile)` satırı şununla değişir:

   ```js
   if(window.pixartProfile)try{const p=profilOku(window.pixartProfile);Object.assign(cfg,p.cfg);ifade=p.ifade}catch(e){console.warn('Pixart: gömülü profil geçersiz, varsayılan karakter açıldı.',e.message)}
   ```

   - Notebook'un ürettiği Profil.html v1 yazdığı için çalışmaya devam eder. Notebook zaten 9 tam sayı ve mantıksal alan üretiyor.
   - CLI'nin v2 enjeksiyonu da çalışır.
   - template'teki `window.pixartProfile=null;` işaretine dokunulmaz.
5. `$('#reset')` içine `ifade='sakin';` eklenir.
6. `window.pixartDurum` çıktısına `ifade` alanı eklenir.
7. Bu adımda ifadenin henüz görsel etkisi yok; yalnızca profil katmanında taşınıyor.
8. **Karar:** v1 yüklenince ifade `sakin` olur. Gerekçe: aynı dosya her yüklendiğinde aynı görüntü çıksın.

Test değişiklikleri:
- **T2 güncellenir** (portre planındaki test). Kaydedilen JSON artık şu olmalı:

  ```json
  {"pixart":2,"kimlik":{"size":114,"JawWidth":0,"NoseDepth":0,"Cheeks":0,"eyes":40,"brows":0},"gorunum":{"clay":52,"hat":true,"beard":false},"durum":{"ifade":"sakin"}}
  ```

- **`ifade.test.mjs`** (`tarayiciKur()` çağırır):
  - **A-yük-1, kaydet→yükle→kaydet:** Sürgülerle varsayılan dışı değerler kur → kaydet (metin1) → `#reset` → `setInputFiles` ile metin1'i yükle → kaydet (metin2). Beklenen: `metin1===metin2`.
  - **A-yük-2, v1 dosyası:** `v1-uclar` yüklenince `durum.cfg` 9 değeri birebir taşımalı ve `ifade==='sakin'` olmalı. Aynı değerler sürgülerle kurulunca alınan `ekran()` ile yüklemeden sonra alınan `ekran()` eşit olmalı (görsel kayıp yok).
  - **A-yük-3, ret:** Her geçersiz örnek yüklenir.
    - Uyarı metni "Geçerli bir Pixart profili seçin." olmalı (`page.once('dialog')`).
    - `durum` ve `ekran` önceki değerle aynı kalmalı.
    - Konsolda hata olmamalı.
  - **A-yük-4, gömülü profil:**
    1. Pixart.html okunur. `window.pixartProfile=null;` metni `window.pixartProfile=<JSON, '<' → \u003c>;` ile değiştirilir.
    2. Sonuç `fs.mkdtempSync(path.join(os.tmpdir(),'pixart-'))` altına yazılıp file:// ile açılır.
    3. v2-tam açılınca `cfg` doğru ve `ifade==='asi'` olmalı. v1 de doğru açılmalı.
    4. Geçersiz profilde varsayılan karakter açılmalı; konsolda `error` olmamalı, `warning` olabilir.
    5. Geçici klasör `fs.rmSync(...,{recursive:true,force:true})` ile silinir.

**(c) Doğrulama:** `npm test`, ardından gizlilik taraması.

**(d) Commit:** `Profili üç katmanlı v2 biçiminde kaydet, v1 ve v2 profilleri yükle`

---

### A3 · Ortak üretim yolu (Astra: "tek portre, paket ve CLI aynı yolu kullansın")

**(a) Dosyalar:** `viewer.js`, `Pixart.html`, `tests/widget-portresi.test.mjs` (yalnızca gerekirse)

**(b) Yapılacaklar**

4. adımda yazılan `portrait()` gövdesi şu yapıya taşınır. `bust()`, `CUT`, `MARGIN`, `pcam`, `indir` ve düğme işleyicileri aynen kalır.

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
- **Kadraj her ifadede aynı.** Kadraj yalnızca kimlik ve görünüme bağlı. Dört ifade aynı kamerayla çekiliyor, böylece paket görselleri üst üste oturuyor.
- **Eğik baş kırpılmaz.** Baş rotasyonları en fazla 0,07 rad. Hesabıma göre saç ve bere tepesinin y değeri değişmiyor; kulaklarda yatay kayma yaklaşık 1 piksel. %8 boşluk ve %4 bant kontrolü bu payı karşılıyor.
- **Kaşlar da kaydedilip geri yükleniyor.** Paket, seçili olandan farklı ifadeleri çizdiği için bu gerekli.
- **`sakin` eski nötr pozla aynı.** Mevcut portre testleri ve `referans` görüntüsü değişmeden geçmeli.

**(c) Doğrulama:** `npm test`; portre testlerinin hepsi değişmeden yeşil olmalı. Pixart.html yeniden derlenir.

**(d) Commit:** `Portre üretimini ifade destekli ortak çekim yoluna taşı`

---

### A4 · Kimliği koruyan dört ifade ve ifade seçimi

**(a) Dosyalar:** `viewer.js`, `template.html`, `Pixart.html`, `tests/ifade.test.mjs`, `tests/widget-portresi.test.mjs` (T3)

**(b) viewer.js değişiklikleri**

1. `let poz=null` eklenir.
2. `update()`:
   - İlk satır, `if(!root)return` kontrolünden önce:

     ```js
     for(const b of document.querySelectorAll('[data-ifade]'))b.setAttribute('aria-pressed',b.dataset.ifade===ifade)
     ```

   - Eski göz/kaş döngüsü (`Eye…scale.y=…cfg.eyes…`, `Brow…position.y=cfg.brows*.0015`) silinir. Yerine:

     ```js
     poz=ifadePoz(cfg,ifade);pozla(poz)
     ```

     Baş rotasyonu her `update()` çağrısında temel poza ayarlanır. Animasyon açıksa bir sonraki karede (en fazla 42 ms) üzerine yazar.
3. `animate(t)` içinde göz satırı ve `rotation.set` satırı şöyle değişir:

   ```js
   blink=Math.min(1,Math.abs(v-.54)*40);pozla(poz)
   find('Head').rotation.set(poz.bas[0]+.019*Math.sin(t*.002),poz.bas[1]+.105*Math.sin(t*.0011),poz.bas[2]+.044*Math.sin(t*.0017))
   ```

   Göz kırpma ifadenin göz açıklığına oranlı çalışır; baş salınımı ifadenin temel eğiminin üzerine eklenir.
4. `#play` işleyicisinden `find('Head').rotation.set(0,0,0)` silinir. Hemen ardından gelen `update()` temel pozu kurar. Yan etki olarak, model yüklenmeden Canlandır'a basınca oluşan eski hata da giderilir.
5. İfade düğmeleri:

   ```js
   for(const b of document.querySelectorAll('[data-ifade]'))b.onclick=()=>{ifade=b.dataset.ifade;update()}
   ```

6. `portrait(px,f=ifade)`: tek portre artık seçili ifadeyle çekilir.
7. `window.pixartDurum` çıktısına eklenir:

   ```js
   kas:root?[1,-1].map(i=>{const b=find('Brow'+i);return [b.position.y,b.rotation.z]}):null,
   sonlu:root?(()=>{let ok=true;root.updateMatrixWorld(true);root.traverse(o=>{if(!o.matrixWorld.elements.every(Number.isFinite)||(o.morphTargetInfluences&&!o.morphTargetInfluences.every(Number.isFinite)))ok=false});return ok})():null
   ```

**(b) template.html**

`<button id=play …>Canlandır</button>` ile `<div id=sliders>` arasına:

```html
<div class=ifade role=group aria-label="İfade"><span>İfade</span><button data-ifade=sakin aria-pressed=true>Sakin</button><button data-ifade=neseli aria-pressed=false>Neşeli</button><button data-ifade=asi aria-pressed=false>Asi</button><button data-ifade=heyecanli aria-pressed=false>Heyecanlı</button></div>
```

CSS'te mevcut `.portre` kuralları birleştirilir:
- `.ifade,.portre{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:16px}`
- `.ifade span,.portre span{flex-basis:100%;font-size:13px;color:#6b5340}`

Seçili düğme mevcut `button[aria-pressed=true]` stiliyle koyu görünür. WebGL yoksa çalışan `noWebGL()` `aside button` seçicisiyle bu düğmeleri de devre dışı bırakır. "MODEL" ve "JSFILE" kelimeleri kullanılmaz.

**(b) Testler**

- **T3 güncellenir:** `[data-ifade]` düğmeleri disabled olmalı.
- **`ifade.test.mjs` eklemeleri:**
  - **A-ifd-1, UI:** 4 düğme var, varsayılan `sakin` basılı. Her tıklamada yalnızca o düğme `aria-pressed=true` olmalı. `durum.ifade` güncellenmeli, `durum.cfg` değişmemeli.
  - **A-ifd-2, 100 geçiş:**
    1. Başlangıçta `d0=durum`, `e0=ekran` ve kaydedilen JSON alınır.
    2. Sayfa içinde dört ifade 25 tur sırayla tıklanır, en sonda `sakin` tıklanır.
    3. Beklenen:
       - `durum.cfg` deepEqual d0.cfg
       - `goz`, `kas`, `bas` birebir d0 ile aynı
       - `ekran()===e0`
       - kaydedilen JSON'un `kimlik` ve `gorunum` kısmı başlangıçtakiyle aynı
  - **A-ifd-3, uç değerler:** İki kombinasyon (size 85, eyes 0, brows −50) ve (size 114, eyes 120, brows 60) × 4 ifade.
    - Beklenen: `durum.sonlu===true`; `goz`, `kas`, `bas` sonlu sayılar.
    - Her kombinasyonun 512 portresi `denetlePng` kontrolünden geçmeli (8 portre).
  - **A-ifd-4, animasyon:** Neşeli seçilir, `#play` basılır. 300 ms boyunca 10 örnek alınır.
    - Her örnekte göz ölçeği ≤ `max(.055, ifadePoz.goz/100)` olmalı (1e−9 toleransla).
    - Her örnekte `|bas[2]−0.07| ≤ .044+1e−9`.
    - `#play` tekrar basılınca `bas` tam olarak `[-.03,0,.07]` olmalı.
  - **A-ifd-5, seçili ifadeyle portre:** Neşeli seçili. 512 portre `denetlePng` kontrolünden geçmeli ve sakin referansıyla `farkOrani≥.005` olmalı. Portreden önce ve sonra `durum` deepEqual olmalı; ifade hâlâ `neseli`.
  - **A-ifd-6, sıfırla:** asi + play + "Yüzü incele" açıkken `#reset` basılır. Beklenen: `ifade==='sakin'`, `oynuyor===false`, `odak===false`.
- **Görsel kontrol:** `PIXART_KANIT=1` ile dört portre geçici klasöre yazılır ve Read aracıyla bir kez gözle bakılır.
  - Asi'de kaş baş merkezi etrafında döndüğü için içe kayıyor. Kaş deriye gömülüyor görünürse `egim` 0,06'ya düşürülür.
  - Neşeli göz kısma etkisi uykulu görünürse `k` 0,85 yapılır.
  - Değişiklik olursa A1'deki birim testleri de güncellenir.

**(c) Doğrulama:** `npm test` ve `PIXART_TARAYICI=msedge npm test`. Pixart.html yeniden derlenir.

**(d) Commit:** `Kimliği koruyan dört ifade ve ifade seçimini ekle`

---

## Adım B: Widget paketi

### B1 · Bağımlılıksız ZIP yazıcısı, manifest ve istem

**(a) Dosyalar:** `paket.mjs` (yeni), `tests/paket-zip.test.mjs` (yeni, yalnızca Node), `tests/yardimci.mjs` (`zipOku` eklenir)

**(b) Yapılacaklar**

`paket.mjs`'te DOM yok. `Blob` ve `TextEncoder` Node'da da tanımlı.

```js
import {IFADELER} from './profil.mjs'
const CRC=new Uint32Array(256).map((_,n)=>{let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;return c>>>0})
export const crc32=b=>{let c=~0;for(let i=0;i<b.length;i++)c=CRC[(c^b[i])&255]^(c>>>8);return ~c>>>0}
// STORE (sıkıştırmasız) ZIP. Tarih sabit 1980-01-01 00:00: zaman damgası ve cihaz bilgisi yazılmaz, çıktı deterministik.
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

Notlar:
- Dosya adları ASCII olduğu için genel amaçlı bayrak (offset 6) 0 bırakılabilir.
- Sürümler 20, sıkıştırma yöntemi 0, saat 0, tarih 0x21.
- `DataView` bir `ArrayBufferView` olduğu için `Blob` içine doğrudan konabilir.

**Manifestte profil değerleri: varsayılan olarak yok, bu adımda seçenek de yok.** Gerekçeler:
- `kimlik` alanları fotoğraftan türetilmiş biyometrik ölçüler olabilir.
- ZIP, üçüncü taraf bir hizmete (Claude) ve telefona aktarılmak üzere hazırlanıyor.
- Astra'nın 3.4 numaralı kriteri arşivde kişisel profil bulunmasını yasaklıyor.
- Yeniden üretilebilirlik için yerelde saklanan `pixart.json` zaten var.
- İleride açıkça seçilerek yalnızca `gorunum` ve `durum` eklenebilir; bu plana dahil değil.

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

**`zipOku(buf)`** (`yardimci.mjs`'e eklenir)

1. Dosyanın sonundan geriye doğru EOCD imzası `0x06054b50` aranır.
2. `cdOfs+cdBoy===eocd` kontrol edilir.
3. Her merkezi dizin kaydı için:
   - İmza `0x02014b50`, yöntem 0, `boyut===sıkıştırılmış boyut`.
   - Yerel başlık imzası, adı ve CRC'si merkezi dizindeki kayıtla aynı.
   - Veri `zlib.crc32(veri)===crc` testinden geçiyor.
   - Ad `/`, `\` ya da `..` içermiyor.
   - Saat 0 ve tarih 0x21.
4. Sonuç olarak `Map(ad→Buffer)` döner.

**`tests/paket-zip.test.mjs`**

- `crc32`, bilinen vektör `"123456789"` için `0xCBF43926`, boş girdi için 0 vermeli. Tohumlu rastgele 100 KB'lık veride `zlib.crc32` ile aynı sonucu vermeli.
- `zip([{ad:'a.txt',veri:'merhaba'},{ad:'b.bin',veri:rastgele}])` → `zipOku`: içerik birebir aynı ve sıra korunmuş olmalı. Aynı girdiyle iki kez üretilen ZIP bayt olarak aynı olmalı.
- Windows'ta `path.join(process.env.SystemRoot,'System32','tar.exe')` varsa ZIP geçici dosyaya yazılır ve `tar -tf` listesi beklenen adlarla eşleşmeli. Araç yoksa test atlanır.
- `Object.keys(manifest(512))` şu liste olmalı: `['pixart_paket','uretici','cozunurluk','bicim','arka_plan','ifadeler','istem','notlar']`. Manifest metninde `kimlik`, `JawWidth`, `eyes` ya da tarih deseni (`\d{4}-\d{2}-\d{2}`) geçmemeli.
- `ISTEM` "ekledim" ve "Görsel kullanılamazsa" ifadelerini içermeli, 4000 karakterden kısa olmalı. İçinde `[a-z]:\\`, `users[\\/]` ya da e-posta deseni bulunmamalı.

Viewer henüz `paket.mjs`'i içe aktarmadığı için paketlenen kod değişmez.

**(c) Doğrulama:**

```bash
node --test tests/paket-zip.test.mjs
npm test
git status   # Pixart.html'de fark olmamalı
```

**(d) Commit:** `Bağımlılıksız ZIP yazıcısı, paket manifesti ve Claude istemi ekle`

---

### B2 · Tek tıkla dört ifadeli widget paketi

**(a) Dosyalar:** `viewer.js`, `template.html`, `Pixart.html`, `tests/widget-paketi.test.mjs` (yeni, tarayıcılı)

**(b) viewer.js**

```js
import {zip,manifest,ISTEM} from './paket.mjs'
async function paket(px){const enc=new TextEncoder(),t=cek(px,IFADELER),d=[] // tek senkron çekim; sahne ve ifade bu satırda geri gelir
 for(let i=0;i<IFADELER.length;i++)d.push({ad:IFADELER[i]+'.png',veri:new Uint8Array(await (await png(t[i])).arrayBuffer())})
 d.push({ad:'manifest.json',veri:JSON.stringify(manifest(px),null,2)+'\n'},{ad:'istem.md',veri:ISTEM})
 return zip(d)}
for(const b of document.querySelectorAll('[data-paket]'))b.onclick=async()=>{if(!root)return;b.disabled=true
 try{indir(await paket(+b.dataset.paket),'pixart-widget-paketi-'+b.dataset.paket+'.zip')}catch(e){console.warn(e);alert('Paket oluşturulamadı.')}finally{b.disabled=false}}
window.pixartUret={portre:(px,f=ifade)=>portrait(px,f),paket:px=>paket(px)} // CLI ve testler için; ağ kullanmaz, Blob döndürür
```

- GLTF geri çağrısında düğmeleri açan seçici `'[data-px],[data-paket]'` olur.
- `ifade` değişkenine hiç dokunulmaz. `cek` pozu doğrudan sahneye uygular ve `finally` içinde geri yükler. Bu yüzden kullanıcının ifadesi ve atölye durumu aynen korunur.

**(b) template.html**

`.portre` kutusunun sonuna eklenir:

```html
<span>Widget paketi · 4 ifade + istem (ZIP)</span><button data-paket=512 disabled aria-label="Dört ifadeli widget paketini 512 piksel ZIP olarak indir">Paket 512</button><button data-paket=1024 disabled aria-label="Dört ifadeli widget paketini 1024 piksel ZIP olarak indir">Paket 1024</button>
```

**1024 kararı:** Kriter arşivde tam dört PNG istiyor. Bu yüzden 1024 seçeneği aynı yapıda ayrı bir ZIP olarak üretilir. 512 paketi ana teslimdir: yaklaşık 0,6–1 MB. 1024 paketi yaklaşık 3–4 MB.

**(b) Testler** (`widget-paketi.test.mjs`)

- **P1, varsayılan profil, 1280×800:**
  1. Önce `asi` tıklanır, ardından `d0` ve `e0` alınır.
  2. "Paket 512" ile tek bir indirme olmalı; adı `pixart-widget-paketi-512.zip`.
  3. `zipOku` girdileri tam olarak şu sırada olmalı: `sakin.png`, `neseli.png`, `asi.png`, `heyecanli.png`, `manifest.json`, `istem.md`.
  4. Manifestteki her `ifadeler` yolu arşivde bir girdiye karşılık gelmeli ve `cozunurluk` `[512,512]` olmalı.
  5. Her PNG `denetlePng(buf,512)` kontrolünden geçmeli.
  6. **İfadeler ayrışmalı:** Altı çiftin her birinde `farkOrani≥.005`.
  7. **Kadraj sabit kalmalı:**
     - Sakin'e göre `|Δust|`, `|Δsol|`, `|Δsag|` ≤ %3·px.
     - `Δalt ≤ 1` px (kesim çizgisi kameranın sabit olduğunu gösterir).
     - Kesim çizgisinin hemen üstündeki 40 satır yalnızca gövdedir; dört PNG'de kanal farkı ≤ 2 olmalı. Bu, kamera, ışık ve görünümün sabit kaldığını kanıtlar.
  8. `sakin.png`, tek portre referansıyla `benzer` olmalı (aynı üretim yolu).
  9. Paketten sonra `durum` deepEqual d0 (ifade hâlâ `asi`) ve `ekran()===e0`.
  10. `disari` ve `hatalar` boş olmalı.
- **P2, 1024 paketi:** Girdiler aynı, her PNG 1024 boyutunda ve `denetlePng` kontrolünden geçiyor.
- **P3, determinizm:** İkinci 512 paketi bayt olarak aynı olmalı. `PIXART_GPU=1` ise bu kontrol PNG piksel benzerliğine gevşetilir.
- **P4, manifest profilden bağımsız:** size 114 ve bere açıkken üretilen paketin `manifest.json` metni P1 ile birebir aynı olmalı. PNG'ler ise P1'den farklı olmalı.
- **P5, API yolu:** `page.evaluate` içinde `window.pixartUret.paket(512)` çağrılır, sonuç FileReader ile base64'e çevrilir. Düğmeyle inen ZIP ile bayt olarak aynı olmalı.
- **P6, animasyon açıkken:** `#play` → paket. PNG'ler P1 ile benzer olmalı; paketten sonra `oynuyor===true`.
- **P7, gizlilik:**
  - Yalnızca `manifest.json` ve `istem.md` içerikleri ile ZIP başlık ve adları taranır: `users[\\/]|appdata|[a-z]:\\|kimlik|JawWidth|NoseDepth|Cheeks|HeadlessChrome|Mozilla|Windows NT` eşleşmemeli.
  - PNG gövdeleri bu desenle taranmaz; rastgele bayt dizileri yanlış alarm üretir. PNG'ler için meta veri bloğu kontrolü `denetlePng` içinde yapılıyor.
- **P8, dikey pencere (390×844, DPR 2):** P1 ile benzer olmalı. `pr` değeri 1,7 olarak geri gelmeli.
- **P9, WebGL yok:** `[data-paket]` düğmeleri disabled olmalı.

**(c) Doğrulama:**

```bash
npm test
PIXART_TARAYICI=msedge npm test
```

Elle bir kez kontrol: P1'in ZIP'i geçici klasöre kaydedilir ve `powershell -NoProfile -Command "Expand-Archive -Path <zip> -DestinationPath <geçici klasör>"` ile açılır. Dört PNG ve istem gözle incelenir, ardından geçici klasör silinir. Gizlilik taraması yapılır.

**(d) Commit:** `Dört ifadeli widget paketini tek tıkla ZIP olarak indir`

---

### B3 · (İsteğe bağlı) Dört ifadenin örnek temas sayfası

**(a) Dosyalar:** `.gitignore`, `kanit/ifadeler-512.png`, `tests/widget-paketi.test.mjs`

**(b) Yapılacaklar**

- `PIXART_KANIT=1` ise P1'in dört PNG'si pngjs `PNG.bitblt` ile 2×2 düzende 1024×1024'lük tek bir PNG'ye yerleştirilir ve `kanit/ifadeler-512.png` olarak yazılır.
- `.gitignore`'a `!kanit/ifadeler-512.png` istisnası eklenir.
- Neden güvenli: Varsayılan profilden üretiliyor; Onizleme.png ile aynı karakter.
- Neden faydalı: Astra'nın sunum önerisindeki "aynı karakterden dört portre" kanıtı. Widget paylaşılamadığı için tekrar üretilebilir bir demo sağlıyor.
- ZIP depoya **konmaz** (`*.zip` zaten ignore ediliyor ve testle yeniden üretilebiliyor).

**(c) Doğrulama:**

```bash
PIXART_KANIT=1 npm test
git check-ignore -v kanit/ifadeler-512.png   # çıktı vermemeli
```

PNG'ye Read aracıyla bakılır. Boyutu ≤ 1 MB olmalı.

**(d) Commit:** `Dört ifadenin örnek temas sayfasını kanıt olarak ekle`

---

## Test matrisi

| # | Senaryo | Ortam | Beklenen | Adım |
|---|---|---|---|---|
| U1 | 23 profil örneği (v1, v2, BOM, bozuk, tip, aralık, sürüm, ifade, prototip) | Node | Kabul/ret doğru; geçerli olanlarda normalleştirilmiş çıktı doğru | A1 |
| U2 | Kaydet→oku→kaydet metni | Node | Birebir aynı | A1 |
| U3 | 4 ifade × eyes {0,1,81,120} × brows {−50,0,60} | Node | Sonlu; goz∈[0,120]; kas∈[−.09,.15]; sakin eski formülle aynı | A1 |
| U4 | 100 `ifadePoz` çağrısı, dondurulmuş `cfg` | Node | Hata yok; `cfg` aynı | A1 |
| U5 | Astra `profile()` ile çapraz karar | Node (CLI varsa) | Aynı kararlar; CLI yoksa test atlanır | A1 |
| B-Y1 | Kaydet → sıfırla → yükle → kaydet | Chrome | `metin1===metin2`; `pixart:2` | A2 |
| B-Y2 | v1 dosyası yükleme | Chrome | 9 değer birebir; ifade sakin; sürgüyle kurulanla aynı `ekran` | A2 |
| B-Y3 | Geçersiz dosyalar | Chrome | Uyarı çıkar; `durum` ve `ekran` değişmez; konsol hatası yok | A2 |
| B-Y4 | Gömülü v1, v2 ve geçersiz profil | Chrome, geçici HTML | Doğru açılış; geçersizde varsayılan karakter ve uyarı (hata değil) | A2 |
| R1 | Portre testleri (T1–T14) ortak yol sonrası | Chrome | Değişmeden yeşil | A3 |
| B-I1 | İfade düğmeleri | Chrome | Tek basılı düğme; `cfg` sabit | A4 |
| B-I2 | 100 ifade geçişi | Chrome | `cfg`, `goz`, `kas`, `bas` ve `ekran` başlangıçtakiyle birebir; JSON'da kimlik ve görünüm aynı | A4 |
| B-I3 | Uç değerler × 4 ifade | Chrome | `sonlu`; 8 portre `denetlePng` geçer | A4 |
| B-I4 | Neşeli + Canlandır | Chrome | Göz ≤ ifade açıklığı; baş salınımı tabanın ±0,044 içinde; durunca taban birebir | A4 |
| B-I5 | Seçili ifadeyle tek portre | Chrome | `denetlePng` geçer; sakin'den farklı; `durum` aynı | A4 |
| B-I6 | Sıfırla | Chrome | ifade sakin; oynuyor ve odak false | A4 |
| B-I7 | WebGL yok | Chrome, getContext null | İfade ve paket düğmeleri disabled | A4/B2 |
| Z1 | CRC32 vektörleri ve `zlib.crc32` | Node | Eşit | B1 |
| Z2 | ZIP yaz → oku, determinizm, bsdtar listesi | Node, Windows | İçerik ve sıra aynı; aynı baytlar; tar listesi doğru | B1 |
| Z3 | Manifest anahtarları ve istem metni | Node | Anahtar listesi tam; kişisel veri yok; yedek yol anlatılmış | B1 |
| P1 | 512 paket, varsayılan profil, ifade asi seçili | Chrome 1280×800 | 6 girdi; 4× `denetlePng`; çiftlerde fark ≥ %0,5; kadraj sabit; gövde bandı aynı; durum ve ekran aynı; ağ isteği yok | B2 |
| P2 | 1024 paket | Chrome | 4× 1024 `denetlePng` | B2 |
| P3 | Art arda iki paket | Chrome, SwiftShader | Bayt olarak aynı | B2 |
| P4 | Farklı profil | Chrome | Manifest aynı, PNG'ler farklı | B2 |
| P5 | `window.pixartUret.paket` | Chrome | Düğmeyle inen ZIP ile aynı baytlar | B2 |
| P6 | Animasyon açıkken paket | Chrome | PNG'ler P1 ile benzer; oynuyor true | B2 |
| P7 | Gizlilik taraması | Node | Manifest, istem ve başlıklarda yasaklı desen yok | B2 |
| P8 | Dikey pencere, DPR 2 | Chrome 390×844 | P1 ile benzer; `pr` 1,7 geri geliyor | B2 |

**Komutlar (Git Bash, depo kökü):**

```bash
node --test tests/profil.test.mjs tests/paket-zip.test.mjs   # tarayıcısız birim testleri, hızlı
npm test                                                      # derleme + tüm testler, sıralı
PIXART_TARAYICI=msedge npm test
PIXART_GPU=1 npm test                                         # yalnızca SwiftShader açılmazsa
PIXART_KANIT=1 npm test                                       # A4 görsel kontrolü ve B3
git push -u origin gelistirme/v0.2-claude                     # her commit'ten sonra, açık hedefle
```

Tahmini toplam süre SwiftShader ile 3–6 dakika. Gerçek süre GELISIM'e yazılmalı.

---

## Riskler / açık sorular

- **İfade gücü sınırlı.** Ağız şekil anahtarı olmadan neşeli ifade gülümseyemiyor; göz kısma "uykulu" okunabilir. Kalıcı çözüm `model.py`'ye `Smile` anahtarı eklemek, ama bu GLB'yi yeniden üretmeyi gerektiren ayrı bir iş.
- **Göz ölçeği irisi de sıkıştırıyor.** Mevcut `eyes` davranışı ifadelere de taşınıyor.
- **Poz değerleri tahmin.** Tablodaki sayıları GLB sınırlarından hesapladım, görüntüyü görmedim. A4'teki gözle kontrol zorunlu. Kaş eğimi baş merkezi etrafında döndüğü için kaş yaklaşık 0,02 birim içe kayıyor.
- **Kodlayıcının gerçek kodunu görmedim.** 4. adım kodu henüz yazılmamıştı. İsimler farklıysa (`portrait`, `bust`, `pixartDurum`, test yardımcıları) uyarlama gerekir.
- **Sözleşmenin kayması.** Astra'nın `bin/pixart.cjs` ve `schemas/profile.schema.json` dosyaları henüz commit edilmemiş taslaklar. U5 testi birleştirmeden sonra iki doğrulayıcıyı aynı örneklerle karşılaştırıyor. Şema değişirse önce `profiller.json` güncellenmeli.
- **Entegrasyon çakışması.** `package.json` `scripts` alanı çakışacak: bizde `build` ve `test`, Astra'da `test:cli`. Çözümü kolay; birleştirmede elle yapılır.
- **Upstream ayarı.** v0.2-claude daha önce `origin/gelistirme/v0.2`'yi izliyor görünüyordu. Çıplak `git push` reddedilebilir ya da yanlış dala gidebilir; her zaman açık hedefle push yapılmalı.
- **Açık karar: v1 yüklenince ifade.** Şu an `sakin` olarak sıfırlanıyor. Kullanıcı mevcut ifadenin korunmasını isterse yalnızca A2'deki satır değişir.
- **Açık karar: geçersiz gömülü profil.** Şu an yalnızca konsola uyarı yazılıyor. Notebook kullanıcısı fark etmeyebilir; görünür bir bildirim kapsam dışında bırakıldı.
- **`window.pixartUret` yeni bir API yüzeyi.** Yalnızca yerel Blob döndürüyor ve ağ kullanmıyor. Boyutlar 512/1024 ile sınırlı ve ifade adları beyaz listeden geçiyor. CLI ile sözleşmesi Astra'yla teyit edilmeli.
- **ZIP uyumluluğu.** STORE yöntemi ve 1980 sabit tarihi en uyumlu seçenek. Kendi ayrıştırıcımız, `zlib.crc32` ve Windows bsdtar ile doğrulanıyor. iOS Dosyalar uygulamasında açılış denenmedi.
- **Widget tarafı.** Claude widget'ının görsel kabul ettiği hâlâ belgelenmemiş. Paket, cihazda doğrulanmış bir entegrasyon gibi sunulmayacak; istem yedek yolu anlatıyor.

### Uygulama için kritik dosyalar
- viewer.js
- profil.mjs (yeni)
- paket.mjs (yeni)
- template.html
- tests\yardimci.mjs (yeni)
- bin\pixart.cjs (Astra'nın taslağı, sözleşme referansı)
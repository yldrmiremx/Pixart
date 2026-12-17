> **Orkestra uyarlamaları (18 Aralık 2026, Claude Opus 5.5):** Bu plan Plan ajanı tarafından xhigh effort ile hazırlandı. Kodlama medium effort ile yapılacak. Plandan farklı olarak şunlar geçerli:
> - Temel dal `gelistirme/v0.2` (`e09bdba`), kodlama dalı `gelistirme/v0.2-claude`.
> - playwright-core ve pngjs zaten eklendi. 1. adımda yalnızca `scripts.build` / `scripts.test` ekleniyor.
> - Git kimliği yldrmiremx olarak ayarlı, dokunulmayacak.
> - README ve GELISIM düzenlemeleri entegrasyonda yapılacak.
> - Profil v2, ifadeler ve widget paketi ek planda (05).
> - npm CLI ve site Astra'nın dalında (`gelistirme/v0.2-astra`).

# Pixart: Claude widget'ının etkisi ve "Widget portresi" uygulama planı

Planı depoyu okuyarak hazırladım. Okuduğum dosyalar: README.md, CLAUDE-DEVAM.md, GELISIM.md, viewer.js, template.html, build.cjs, package.json, package-lock.json, .gitignore, .gitattributes, model.py ve Pixart-3D.ipynb. Pixart.glb'nin JSON bölümünü salt okunur bir node komutuyla çözdüm; düğüm adları ve konum sınırları oradan geliyor. Anthropic'in duyurusunu ve iOS yardım sayfasını da okudum. Hiçbir dosyayı değiştirmedim.

**Planı etkileyen bulgular**
- **Gövde tek parça:** Gövde GLB'de `TailoringParts` adlı tek bir nesne (9 parça). Bacaklar, eller ve botlar da bunun içinde. Alt gövdeyi gizleyerek değil, yatay bir kesim düzlemiyle çıkarmak gerekiyor.
- **Arka plan ve gölge zaten PNG'ye girmez:** İkisi de CSS ile çiziliyor (`main` arka planı ve `main:not(.closeup)::before`). WebGL sahnesinde yalnızca 4 ışık ve `root` var. Zemin, yardımcı nesne veya `scene.background` yok. Renderer `alpha:true` ve `preserveDrawingBuffer:true` ile kurulu.
- **Çene yüksekliği sabit:** `h.position.y=2.6+1.05*s` formülü yüzünden çene her baş boyutunda yaklaşık y≈2,59'da kalıyor. Omuzlar y≈2,28–2,56 arasında. Saç veya berenin tepesi y≈4,54 (size 85) ile 5,21 (size 114, bere) arasında. Genişlik ±0,80…±1,08.
- **WebGL yoksa sayfa sessizce bozuluyor:** viewer.js 4. satırda `new T.WebGLRenderer` en üstte çağrılıyor. WebGL yoksa betik hata verip duruyor ve kullanıcıya hiçbir mesaj gösterilmiyor.
- **Satır sonları karışık:** Çalışma ağacında bazı satırlar CRLF ile bitiyor (`git ls-files --eol` → `w/mixed`). Commit edilmiş Pixart.html de template'in son satırındaki `</html>\r\n` ile bitiyor. Temiz bir klonda (LF) derleme 1 bayt farklı çıkar.
- **Test ortamı:** node_modules yok. Chrome 159 `C:\Program Files\Google\Chrome\Application\chrome.exe` konumunda, Edge 159 `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` konumunda. Node 24.20, npm 11.19. playwright-core package.json'da yok.
- **Notebook işareti korunmalı:** Pixart-3D.ipynb, Pixart.html içindeki `window.pixartProfile=null;` metnini değiştirerek Profil.html üretiyor. Bu metin template'te aynen kalmalı.
- **Yer tutucular:** build.cjs `MODEL` ve `JSFILE` metinlerini ilk geçtikleri yerde değiştiriyor. template.html'e eklenen hiçbir metin bu iki kelimeyi içermemeli.

---

## 1. Claude widget'ının projeye etkisi

- **Ne olduğu:** Claude iOS uygulamasında sohbetle tarif edilip ana ekrana eklenen özel bir widget. Beta olarak yalnızca Pro, Max ve Ultra planlarında var. Güncel Claude uygulaması ve iOS/iPadOS 26.4 veya üstü gerekiyor; ekstra büyük boy iPhone'da iOS 27 istiyor. Gizli sohbette oluşturulamıyor.
- **Veri kaynakları sınırlı:** Widget tek bir bağlı uygulama ya da izin verilen siteler kullanabiliyor. Bunlara ek olarak konum (varsayılan olarak yaklaşık 1 km'ye yuvarlanmış), Claude'un kendisi ve zamanlanmış görev veya sohbet içeriği de kaynak olabiliyor. Claude Docs gibi bazı uygulamalar ve çoğu finans ve sağlık bağlantısı hariç.
- **Yerel dosya, Blender, kamera, Jupyter, WebGL:** Resmî sayfalar bunları kaynak olarak saymıyor. "Yasak" diye de yazmıyorlar ama desteklendiklerine dair tek bir ifade yok. Bu yüzden erişemeyeceğini varsayıyoruz.
- **Yenileme gerçek zamanlı değil:** Ne zaman yenileneceğine iOS karar veriyor. Sık bakılan bir widget için 15–60 dakika, gece daha seyrek. Claude yaklaşık 7 gün açılmazsa güncellemeler "Update in Claude" uyarısıyla durabiliyor. Canlı kil efekti ya da animasyon olmaz; yalnızca statik görsel ve metin.
- **Kullanım hakkı tüketir:** Widget'ı oluşturmak veya değiştirmek, Claude'dan alınan her yanıt ve her güvenlik kontrolü plan limitinden düşüyor. Cihaz başına widget başına günde 30 Claude isteği sınırı var. CLAUDE-DEVAM'daki "her yenilemede AI çağrısı yapma" kuralı bu yüzden doğru.
- **Paylaşılamıyor:** Widget ne uygulamada ne web'de paylaşılabiliyor; kopyalanan bağlantı yalnızca sahibinde açılıyor. Widget'ın kendisi ders için kanıt olamaz.
- **Görsel desteği belirsiz:** Duyuru da yardım sayfası da widget'ın kullanıcı görselini gösterip gösteremediğinden söz etmiyor (PNG, sohbete eklenen dosya ya da görsel URL'si). "Widget PNG kabul eder" diye yazmayacağız. Şeffaf portreyi sohbete elle eklemek bir deneme. Olmazsa CLAUDE-DEVAM §1'deki istem zaten basit şekil ve metin yedeğine düşüyor.
- **Ders teslimine etkisi:** Görüntü işleme çekirdeği değişmiyor: MediaPipe ölçümü, bölütleme ve parametre eşleme Jupyter ile Three.js tarafında kalıyor. Widget yalnızca isteğe bağlı bir mobil sunum katmanı.
- **Projenin sağlaması gerekenler:**
  - Gerçek modelden üretilmiş, şeffaf, 512 ve 1024 px baş-omuz PNG'si. Kullanıcı bunu bir Claude sohbetine kendisi ekleyecek.
  - Yeniden üretilebilir istem. Bu zaten CLAUDE-DEVAM §1'de var.
  - Kişisel veri içermeyen demo kanıtı: varsayılan profilden üretilmiş bir portre ve test raporu.
- **Gizlilik riski:** Kişisel ölçülerle üretilmiş bir portre ya da takvim verisi widget aracılığıyla Anthropic'e gider ve ana ekranda herkesin görebileceği yerde durur. Bu yüzden demo varsayılan profille yapılacak ve PNG'de meta veri olmayacak. Kişisel portreyi yüklemek, konum ve takvim izni vermek kullanıcının seçimi.
- **Otomatik senkron yok:** Pixart'ta yapılan değişiklik (yeni JSON ya da yeni portre) widget'a kendiliğinden gitmez. Her güncellemede portrenin elle yeniden eklenmesi gerekir. iPhone'da yerel JSON'un otomatik görüneceği varsayılmamalı.
- **Bizim doğrulayamayacağımız şeyler:** Cihazda kurulum, görselin widget'ta görünmesi ve yenileme davranışı. Bunları denemek için iPhone ve uygun plan gerekiyor. GELISIM'de "doğrulanmadı" diye işaretlenmeli.

---

## 2. Uygulama planı

### Genel kurallar (her adımda geçerli)

- **Dal:** `ilk-asama/yerel-calismalar` dalından `gelistirme/widget-portresi` açılacak. Her commit'ten hemen sonra push yapılacak: ilk seferde `git push -u origin gelistirme/widget-portresi`, sonra `git push`.
  - Geriye tarihli commit yok: `--date` ya da `GIT_COMMITTER_DATE` kullanılmayacak.
  - Git kimliğine dokunulmayacak; mevcut kimlik `Pixart Project <pixart@example.invalid>`.
  - Kullanıcı istemedikçe PR açılmayacak.
- **Pixart.html:** viewer.js ya da template.html'i değiştiren her commit, yeniden derlenmiş Pixart.html'i de aynı commit'te içerir.
  - Gerekçe: Derleme deterministik (esbuild 0.28.2 ve three 0.187.0 kilitli, GLB base64'ü sabit). Böylece her commit'te Pixart.html açılabilir ve kaynakla uyumlu olur. Git paketlerinde delta sıkıştırması olduğu için push boyutu küçük kalır.
  - Pixart.html asla elle düzenlenmez.
- **Kod stili:** Mevcut sıkışık stil korunacak. Var olan satırlar yeniden biçimlendirilmeyecek ve girintilenmeyecek. Dosyalar Edit/Write araçlarıyla, LF satır sonuyla yazılacak. PowerShell `Set-Content` ya da `Out-File` ile kaynak dosya yazılmayacak.
- **Commit mesajı:** Aşağıda verilen Türkçe tek satır. Kodlama oturumunun sistem hatırlatması bir atıf satırı istiyorsa (ör. `Co-Authored-By: Claude …`) mesajın sonuna eklenecek.

### Her commit öncesi gizlilik taraması (Git Bash)

```bash
git diff --cached --name-only
git diff --cached -- . ':(exclude)Pixart.html' ':(exclude)package-lock.json' \
  | grep -nEi "users[\\/]|appdata|desktop|onedrive|$USERNAME|@[a-z0-9.-]+\.[a-z]{2,}" || echo "metin temiz"
grep -c -aiE "users[\\/]|appdata" Pixart.html          # 0 beklenir
git diff --cached --name-only | grep -Ei '\.(png|jpe?g|heic|webp|ipynb|blend)$' || echo "görsel/defter yok"
```

- Bir eşleşme çıkarsa commit yapılmayacak; eşleşme temizlenecek.
- İzinli tek görsel, 6. adımdaki `kanit/widget-portresi-512.png`.
- Notebook'lara, Pixart-Olcum.json'a, model.py'ye ve Pixart.glb'ye bu işte dokunulmayacak.
- Mutlak yol testlere yazılmayacak; testler `import.meta.url` kullanacak.

### Demo PNG kararı

`kanit/widget-portresi-512.png` commit edilecek.
- Neden güvenli: Varsayılan profilden (size 94 …) üretiliyor. Bu, depoda zaten bulunan Onizleme.png ile aynı karakter; kişisel ölçü içermiyor. Testler PNG'de `tEXt/zTXt/iTXt/eXIf/tIME` blokları olmadığını doğruluyor.
- Neden gerekli: Widget paylaşılamadığı için tek tekrar üretilebilir kanıt bu.
- Nasıl üretilecek: `PIXART_KANIT=1 npm test`
- `.gitignore`'a eklenecek istisna: `!kanit/widget-portresi-512.png`
- 1024 px çıktılar ve diğer bütün test çıktıları depoya girmeyecek. Playwright'ın kendi geçici klasöründe kalacaklar.

---

### Adım 0: Ön kontrol (commit yok)

```bash
git status -sb                      # temiz ve ilk-asama/yerel-calismalar olmalı
git switch -c gelistirme/widget-portresi
npm ci
node -e "console.log(require('three/package.json').version)"   # 0.187.0
node build.cjs && git status --porcelain          # boş beklenir (kaynak ile Pixart.html uyumlu)
sha256sum Pixart.html; node build.cjs; sha256sum Pixart.html   # iki hash aynı olmalı = deterministik
grep -n "clippingPlanes\|getClearAlpha\|getClearColor( target\|setPixelRatio" node_modules/three/src/renderers/WebGLRenderer.js | head
```

- **Derleme sonrası Pixart.html değişirse:** Fark muhtemelen satır sonundan geliyor. `git restore Pixart.html` ile geri al, 2. adımı 1. adımdan önce yap.
- **three API'leri:** `getClearColor(target)` imzasını ve `clippingPlanes` alanını grep çıktısında gör. Düzlem anlamı şöyle: `Plane(normal, constant)` ile işaretli uzaklığı negatif olan noktalar kesilir.

---

### Adım 1: Test altyapısı

**(a) Dosyalar:** package.json, package-lock.json, `tests/widget-portresi.test.mjs` (yeni)

**(b) Yapılacaklar**

`npm install --save-dev playwright-core pngjs` çalıştır. playwright-core tarayıcı indirmez, yüklü Chrome'u kullanır. package.json'a şu betikleri ekle:

```json
"scripts": { "build": "node build.cjs", "test": "node build.cjs && node --test tests/widget-portresi.test.mjs" }
```

`npm test` önce derler, böylece test edilen Pixart.html her zaman güncel olur. Derleme deterministik olduğu için kaynak değişmediyse Pixart.html'de fark çıkmaz.

Test dosyası iskeleti (`node:test` ve `node:assert/strict`):

```js
import {test,before,after} from 'node:test'; import assert from 'node:assert/strict'
import fs from 'node:fs'; import path from 'node:path'; import {fileURLToPath,pathToFileURL} from 'node:url'
import {chromium} from 'playwright-core'; import pngjs from 'pngjs'; const {PNG}=pngjs
const kok=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'), ADRES=pathToFileURL(path.join(kok,'Pixart.html')).href
const kanal=process.env.PIXART_TARAYICI||'chrome'   // 'msedge' de olur
const args=process.env.PIXART_GPU==='1'?[]:['--use-angle=swiftshader','--enable-unsafe-swiftshader']
let tarayici; before(async()=>{tarayici=await chromium.launch({channel:kanal,headless:true,args})}); after(()=>tarayici?.close())
async function ac({w=1280,h=800,dpr=1,webgl=true}={}){
 const ctx=await tarayici.newContext({viewport:{width:w,height:h},deviceScaleFactor:dpr,acceptDownloads:true})
 if(!webgl)await ctx.addInitScript(()=>{const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return /webgl/i.test(String(t))?null:g.call(this,t,...a)}})
 const page=await ctx.newPage(),hatalar=[],disari=[]
 page.on('console',m=>{if(m.type()==='error')hatalar.push(m.text())}); page.on('pageerror',e=>hatalar.push(e.message))
 page.on('request',q=>{if(!/^(file|blob|data):/i.test(q.url()))disari.push(q.url())})
 await page.goto(ADRES)
 await page.waitForSelector(webgl?'body.ready':'body.nogl',{state:'attached',timeout:90000})
 await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))))
 return {ctx,page,hatalar,disari}
}
const kaydir=(page,id,v)=>page.$eval('#'+id,(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},String(v))
```

- Her testin sonunda `await ctx.close()` çağrılacak.
- Her teste `{timeout:180000}` verilecek.
- Bu adımın testleri (mevcut kodla geçmeli):
  - **T1 açılış:** `#sliders input` sayısı 7, `hatalar` boş, `disari` boş.
  - **T2 JSON kaydet/sıfırla/yükle:**
    1. `kaydir size 114`, `#hat` tıkla, `#beard` tıkla, `kaydir eyes 40`.
    2. `#save` tıkla ve indirmeyi yakala (`page.waitForEvent('download')`). JSON'u ayrıştır ve `{hat:true,beard:false,size:114,JawWidth:0,NoseDepth:0,Cheeks:0,eyes:40,brows:0,clay:52}` ile deepEqual yap. Dosya adı `pixart.json` olmalı.
    3. `#reset` sonrası `#size`=94 ve `#hat[aria-pressed=false]` olmalı.
    4. `page.setInputFiles('#load',{name:'pixart.json',mimeType:'application/json',buffer})` sonrası `waitForFunction(#size==='114')`, `#beard` aria-pressed false olmalı.
    5. Geçersiz dosya (`{"size":999}`) yüklenince `page.once('dialog')` mesajı "Geçerli bir Pixart profili seçin." olmalı.
    6. Konsol hatası olmamalı.

**(c) Doğrulama:**

```bash
npm test
PIXART_TARAYICI=msedge npm test
git status --porcelain    # yalnızca package*.json ve tests/ görünmeli
```

WebGL headless'ta açılmazsa önce `PIXART_GPU=1 npm test` denenecek. Seçilen yol rapora yazılacak.

**(d) Commit:** `Tarayıcıda otomatik test için playwright-core ve pngjs altyapısını ekle`

---

### Adım 2: Derlemeyi satır sonlarından bağımsız yap

**(a) Dosyalar:** build.cjs, Pixart.html

**(b) Yapılacaklar:** build.cjs'te template şöyle okunacak:

```js
fs.readFileSync('template.html','utf8').replace(/\r\n/g,'\n')
```

Başka hiçbir şey değişmeyecek. Yeniden derlenen Pixart.html'den sondaki tek `\r` kalkar. Sonuç: temiz bir klonda da çalışma ağacında da aynı bayt dizisi üretilir.

**(c) Doğrulama:**

```bash
npm test
node -e "process.exit(require('fs').readFileSync('Pixart.html','latin1').includes('\r')?1:0)" && echo CR-yok
git show HEAD:Pixart.html | wc -c; wc -c < Pixart.html     # fark 1 bayt
node build.cjs; sha256sum Pixart.html; node build.cjs; sha256sum Pixart.html   # aynı
```

**(d) Commit:** `Derleme çıktısını satır sonlarından bağımsız hâle getir`

---

### Adım 3: WebGL yokken anlaşılır uyarı

**(a) Dosyalar:** viewer.js, template.html, Pixart.html, test dosyası

**(b) viewer.js**

En üstteki bildirimi ikiye böl. `$` modül düzeyinde kalsın. Kalan bütün kod (5–78. satırlar) **girinti eklenmeden** `function start(){ … }` içine alınsın:

```js
const $=s=>document.querySelector(s)
function hasWebGL(){try{const c=document.createElement('canvas');return !!(c.getContext('webgl2')||c.getContext('webgl'))}catch{return false}}
function noWebGL(){document.body.classList.add('nogl');$('#nogl').hidden=false;for(const e of document.querySelectorAll('aside button,aside input'))e.disabled=true}
if(!hasWebGL())noWebGL()
else{try{start()}catch(e){console.warn('Pixart: WebGL başlatılamadı.',e);noWebGL()}}
function start(){
const stage=$('main'),r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
...mevcut satırlar aynen...
}
```

- Fonksiyon bildirimleri start() içinde de yukarı taşınır (hoisting). Bu yüzden `render`, `resize`, `view`, `update`, `animate` ve `let playing` mevcut haliyle çalışır.
- Ön kontrol başarısızsa three hiç çağrılmaz. Böylece three'nin kendi `console.error` kaydı da oluşmaz.

**(b) template.html**

`<small>…</small>` satırından sonra, `main` içine şu paragraf eklenecek:

```html
<p id=nogl role=alert hidden>Bu tarayıcıda WebGL kullanılamıyor. Pixart'ı güncel Chrome veya Edge ile açın; donanım hızlandırma kapalıysa tarayıcı ayarlarından açın.</p>
```

Eklenecek CSS:

```css
#nogl{position:absolute;left:10%;right:10%;top:42%;margin:0;text-align:center;font-size:16px;line-height:1.5}
body.nogl main small,body.nogl #face{display:none}
button:disabled{opacity:.45;cursor:not-allowed}
```

- `#nogl` kuralında `display` **verilmeyecek**; verilirse `hidden` özniteliği çalışmaz.
- `window.pixartProfile=null;` satırı korunacak.
- "MODEL" ve "JSFILE" kelimeleri kullanılmayacak.

**(b) Test T3:** `ac({webgl:false})` ile aç. Kontroller:
- `#nogl` görünür ve metni "WebGL" içeriyor.
- `#save` ve `#hat` disabled.
- `body.ready` yok.
- `hatalar` ve `disari` boş.

**(c) Doğrulama:** `npm test` (T1–T3). Ardından `git status`: Pixart.html değişmiş olmalı ve bu commit'e eklenmeli. Sonra gizlilik taraması.

**(d) Commit:** `WebGL kullanılamadığında açılışta anlaşılır uyarı göster`

---

### Adım 4: Widget portresi dışa aktarımı

**(a) Dosyalar:** viewer.js, template.html, Pixart.html, test dosyası

**(b) Tasarım kararları**

- **Ayrı kamera:** Ayrı bir `pcam` (OrthographicCamera) kullanılır. Ana kamera `cam`, OrbitControls `ctrl` ve `focus` hiç değişmediği için kamera ve zoom kendiliğinden aynen kalır.
- **"Göz hizası":** Bakış yönü yatay ve tam önden (pitch 0, yaw 0, kamera +z'de ve −z'ye bakıyor). Ortografik projeksiyonda kameranın yüksekliği perspektifi değiştirmez, yalnızca kadrajın merkezini belirler. Kullanıcı sahneyi döndürmüş olsa bile portre hep aynı açıdan çekilir.
- **Kadraj:**
  - Baş kısmı: `find('Head').traverseVisible` ile görünen baş parçalarının `geometry.boundingBox` değerleri dünya matrisiyle dönüştürülüp birleştirilir. GLTFLoader bu kutuları morph hedeflerini de kapsayacak şekilde hesaplar. Gizli Hair ya da Beanie kutuya girmez.
  - Gövde kısmı: `find('Tailoring')` köşeleri taranır; yalnızca `y ≥ CUT−0.1` olanlar alınır. Bu, kesimi çapraz geçen üçgenler için güvenli bir pay bırakır.
  - Sonra `box.min.y = CUT` atanır.
  - Kare kenar = büyük boyut / (1 − 2·MARGIN). MARGIN = 0,08, yani her yönde %8 boşluk.
- **Alt gövdeyi çıkarmak:** Çekim sırasında `r.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),-CUT)]` uygulanır; y<CUT kesilir. `CUT=1.95`: omuzlar ve kravat düğümü kalır, eller ve bacaklar gider. Kamera yatay olduğu için kesim düzlemi tam yandan görülür; gövdenin içi görünmez ve alt kenar düz çıkar.
- **Şeffaflık:** Çekim süresince `scene.background=null` ve `r.setClearColor(0x000000,0)`; sonra eski değerler geri yüklenir. Arka plan ve gölge CSS olduğu için zaten girmez. Düğmeler DOM'da olduğu için canvas'a girmez.
- **Animasyonun dondurulması:** Çekimin tamamı tek bir senkron görevde yapılır, dolayısıyla `requestAnimationFrame` araya giremez ve animasyon bu sürede fiilen durur. Döngüyü iptal etmeye gerek yoktur. Poz nötre alınır (`Head.rotation=0`, gözler `cfg.eyes`'a göre açık), sonra tam değerler geri yazılır: rotasyon, `blink` ve iki gözün `scale.y` değeri. `playing` hiç değişmez.
- **Titreme olmaması:** Renderer'ın boyutu `r.setSize(px,px,false)` ile değişir; CSS boyutu dokunulmadan kalır. Sonuç hemen 2D canvas'a kopyalanır ve geri yükleme tarayıcı ekranı çizmeden önce biter.

**viewer.js: start() içinde, en sona** (`$('#play').onclick` satırından sonra):

```js
const CUT=1.95,MARGIN=.08,pcam=new T.OrthographicCamera(-1,1,1,-1,.01,100)
function bust(){
 root.updateMatrixWorld(true);const box=new T.Box3(),part=new T.Box3(),v=new T.Vector3()
 find('Head').traverseVisible(o=>{if(!o.isMesh)return;if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();box.union(part.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld))})
 find('Tailoring').traverseVisible(o=>{if(!o.isMesh)return;const p=o.geometry.attributes.position
  for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld);if(v.y>=CUT-.1)box.expandByPoint(v)}})
 box.min.y=CUT;return box
}
function portrait(px){
 const head=find('Head'),eyes=[1,-1].map(i=>find('Eye'+i)),out=document.createElement('canvas')
 const was={rot:head.rotation.clone(),blink,eyes:eyes.map(e=>e.scale.y),pr:r.getPixelRatio(),size:r.getSize(new T.Vector2()),color:r.getClearColor(new T.Color()),alpha:r.getClearAlpha(),clip:r.clippingPlanes,bg:scene.background}
 out.width=out.height=px
 try{ // tek senkron görev: rAF araya giremez, animasyon bu sürede durur
  head.rotation.set(0,0,0);blink=1;for(const e of eyes)e.scale.y=Math.max(.055,cfg.eyes/100)
  const box=bust(),c=box.getCenter(new T.Vector3()),s=box.getSize(new T.Vector3()),h=Math.max(s.x,s.y)/2/(1-2*MARGIN)
  pcam.left=-h;pcam.right=h;pcam.top=h;pcam.bottom=-h;pcam.zoom=1;pcam.position.set(c.x,c.y,10);pcam.rotation.set(0,0,0);pcam.updateProjectionMatrix()
  scene.background=null;r.setClearColor(0x000000,0);r.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),-CUT)]
  r.setPixelRatio(1);r.setSize(px,px,false);r.render(scene,pcam)
  out.getContext('2d').drawImage(r.domElement,0,0)
 }finally{
  r.clippingPlanes=was.clip;r.setClearColor(was.color,was.alpha);scene.background=was.bg
  r.setPixelRatio(was.pr);r.setSize(was.size.x,was.size.y,false)
  head.rotation.copy(was.rot);blink=was.blink;eyes.forEach((e,i)=>e.scale.y=was.eyes[i]);render()
 }
 return new Promise((ok,no)=>out.toBlob(b=>b?ok(b):no(Error('PNG üretilemedi')),'image/png'))
}
function indir(blob,name){const a=document.createElement('a');a.download=name;a.href=URL.createObjectURL(blob);a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
for(const b of document.querySelectorAll('[data-px]'))b.onclick=async()=>{if(!root)return;b.disabled=true
 try{indir(await portrait(+b.dataset.px),'pixart-widget-portresi-'+b.dataset.px+'.png')}catch(e){console.warn(e);alert('Portre oluşturulamadı.')}finally{b.disabled=false}}
window.pixartDurum=()=>({kamera:[...cam.position.toArray(),cam.zoom,cam.left,cam.right,cam.top,cam.bottom],hedef:ctrl.target.toArray(),pr:r.getPixelRatio(),boyut:r.getSize(new T.Vector2()).toArray(),tampon:[r.domElement.width,r.domElement.height],stil:[r.domElement.style.width,r.domElement.style.height],oynuyor:playing,odak:focus,bas:root?find('Head').rotation.toArray().slice(0,3):null,goz:root?[1,-1].map(i=>find('Eye'+i).scale.y):null,kirpma:r.clippingPlanes.length,alfa:r.getClearAlpha(),cfg:{...cfg}})
```

Diğer viewer.js değişiklikleri:
- `#save` işleyicisi `indir(new Blob([JSON.stringify(cfg,null,2)]),'pixart.json')` olarak sadeleşir. Çıktı içeriği aynı kalır.
- GLTF parse geri çağrısında `view();update();` ile `$('body').classList.add('ready')` arasına `for(const b of document.querySelectorAll('[data-px]'))b.disabled=false` eklenir. Düğmeler `ready`'den **önce** açılmalı.
- `window.pixartDurum` salt okunur bir tanı kancasıdır; hiçbir yere veri göndermez.

**template.html:** `</footer>` satırından sonra:

```html
<div class=portre><span>Widget portresi · şeffaf PNG</span><button data-px=512 disabled aria-label="Widget portresini 512 piksel PNG olarak indir">512 px</button><button data-px=1024 disabled aria-label="Widget portresini 1024 piksel PNG olarak indir">1024 px</button></div>
```

CSS:

```css
.portre{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:16px}
.portre span{flex-basis:100%;font-size:13px;color:#6b5340}
```

Dosya adı sabit ve nötr: `pixart-widget-portresi-512.png` veya `-1024.png`. Ad, kullanıcı adı, tarih ya da cihaz bilgisi içermez. Yükleme yok; yalnızca blob indirme.

**Test yardımcıları (eklenecek):**

```js
async function portre(page,px){const [d]=await Promise.all([page.waitForEvent('download'),page.click(`[data-px="${px}"]`)]);return {ad:d.suggestedFilename(),buf:fs.readFileSync(await d.path())}}
function parcalar(b){const t=[];for(let i=8;i<b.length;){const n=b.readUInt32BE(i);t.push(b.toString('latin1',i+4,i+8));i+=12+n}return t}
function analiz(buf){const {width:w,height:h,data}=PNG.sync.read(buf),A=(x,y)=>data[(y*w+x)*4+3],N=Math.round(w*.04)
 let bant=0,orta=0,ortaTop=0,opak=0,x0=w,x1=-1,y0=h,y1=-1
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const a=A(x,y);if(a>0){if(x<N||y<N||x>=w-N||y>=h-N)bant++;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
  if(a===255)opak++;if(x>=w/4&&x<3*w/4&&y>=h/4&&y<3*h/4){ortaTop++;if(a===255)orta++}}
 return {w,h,N,koseler:[A(0,0),A(w-1,0),A(0,h-1),A(w-1,h-1)],bant,ortaOran:orta/ortaTop,opakOran:opak/(w*h),ust:y0,alt:h-1-y1,sol:x0,sag:w-1-x1,parcalar:parcalar(buf)}}
function denetle(p,px){assert.equal(p.ad,`pixart-widget-portresi-${px}.png`);const a=analiz(p.buf)
 assert.equal(a.w,px);assert.equal(a.h,px);assert.deepEqual(a.koseler,[0,0,0,0]);assert.equal(a.bant,0,'kenar bandında opak piksel: kırpılma')
 assert.ok(a.ortaOran>=.40,'karakter merkezde yeterince görünmüyor');assert.ok(a.opakOran>.10&&a.opakOran<.75)
 assert.ok(a.ust>=a.N&&a.ust<=.12*px);assert.ok(a.alt>=a.N&&a.alt<=.12*px);assert.ok(Math.abs(a.sol-a.sag)<=.03*px,'yatay ortalanmamış')
 for(const t of ['tEXt','zTXt','iTXt','eXIf','tIME'])assert.ok(!a.parcalar.includes(t),'PNG meta verisi: '+t);return a}
function benzer(b1,b2){const p=PNG.sync.read(b1),q=PNG.sync.read(b2);assert.equal(p.width,q.width);let f=0
 for(let i=0;i<p.data.length;i+=4){let d=0;for(let k=0;k<4;k++)d=Math.max(d,Math.abs(p.data[i+k]-q.data[i+k]));if(d>2)f++}
 assert.ok(f/(p.width*p.height)<=.001,`farklı piksel oranı ${f}`)}
const durum=page=>page.evaluate(()=>window.pixartDurum()), ekran=page=>page.evaluate(()=>document.querySelector('main canvas').toDataURL())
```

**Bu adımın testleri**

- **T4 varsayılan profil, 1280×800, DPR 1:**
  1. `d0=durum`, `e0=ekran`.
  2. Önce 512, sonra 1024 portre al; ikisini de `denetle` ile kontrol et.
  3. Her portreden sonra `deepEqual(durum, d0)` ve `ekran === e0`. Bu, ana kameranın, zoom'un, pozun ve çizilen karenin aynen döndüğünü kanıtlar.
  4. `d0.alfa===0` ve `d0.kirpma===0` olmalı.
  5. `hatalar` ve `disari` boş olmalı.
  6. `PIXART_KANIT==='1'` ise 512 PNG `kanit/widget-portresi-512.png` dosyasına yazılır (`fs.mkdirSync(...,{recursive:true})`).
  7. 512 PNG modül düzeyinde `referans` olarak saklanır. Tekrar kullanılabilsin diye bunu bir memoize promise ile yap.
- **T5 en kötü durum (size 114 + bere):** 512 ve 1024 portre `denetle`; durum aynı kalmalı.
- **T3 genişletmesi:** `[data-px]` düğmeleri de disabled olmalı.

**(c) Doğrulama**

```bash
npm test
PIXART_KANIT=1 npm test
```

- Üretilen PNG'yi Read aracıyla bir kez aç ve gözle kontrol et: baş, saç ve bere tam; omuzlar var; altta düz kesim; arka plan yok.
- Alt kesim çirkin görünürse CUT 1,85–2,10 aralığında ayarlanabilir; testler bu değere bağlı değil. Değiştirilirse GELISIM'e yazılmalı.
- `git check-ignore kanit/widget-portresi-512.png` hâlâ ignore edildiğini göstermeli; bu adımda commit edilmeyecek.
- Gizlilik taraması.

**(d) Commit:** `Widget portresi için şeffaf baş-omuz PNG dışa aktarımı ekle`

---

### Adım 5: Senaryo matrisini genişlet

**(a) Dosyalar:** test dosyası. Bir hata bulunursa düzeltme viewer.js'te yapılır, Pixart.html yeniden derlenir ve düzeltme ayrı bir commit olur: `Widget portresinde … düzelt`.

**(b) Eklenecek testler:** T6–T14, aşağıdaki tabloya göre.
- Fare sürükleme: `page.locator('main canvas').boundingBox()`, sonra `mouse.move`, `down`, `move(+120,+30,{steps:8})`, `up`. Sürüklemeden sonra `durum.kamera`'nın ilk değerden farklı olduğunu doğrula, ardından portre al.
- Animasyon testi: `bas` ve `goz` alanları karşılaştırmanın dışında tutulur. Portreden sonra `oynuyor===true` olmalı. 300 ms arayla alınan iki `bas` değeri farklı olmalı. Test sonunda `#play` tekrar tıklanır.

**(c) Doğrulama:**

```bash
npm test
PIXART_TARAYICI=msedge npm test
```

Toplam süre ve geçen test sayısı not edilecek.

**(d) Commit:** `Widget portresi senaryo testlerini genişlet`

---

### Adım 6: Demo kanıtı ve README

**(a) Dosyalar:** .gitignore, `kanit/widget-portresi-512.png`, README.md

**(b) Yapılacaklar**

`.gitignore`'da `!Onizleme.png` satırının altına şunu ekle:

```
!kanit/widget-portresi-512.png
```

PNG'yi `PIXART_KANIT=1 npm test` ile yeniden üret.

README "İnceleme sırası" 4. maddesinin sonuna tek cümle eklenecek:

> "Widget portresi bölümündeki 512 px veya 1024 px düğmesi, baş ve omuzları şeffaf PNG olarak yalnızca yerele indirir ([örnek](kanit/widget-portresi-512.png))."

İsteğe bağlı: "Yeniden üretim" kod bloğuna `npm test` satırı eklenebilir; yüklü Chrome ya da Edge gerekir.

**(c) Doğrulama:**

```bash
git check-ignore -v kanit/widget-portresi-512.png   # çıktı vermemeli
wc -c kanit/widget-portresi-512.png                 # yüzlerce KB bekleniyor
npm test
```

Gizlilik taramasında yalnızca bu PNG görünmeli.

**(d) Commit:** `Örnek widget portresini ve README notunu ekle`

---

### Adım 7: GELISIM.md kaydı (son commit)

**(a) Dosya:** GELISIM.md (sona eklenecek)

**(b) Başlık:** `## 18 Aralık 2026 · Widget portresi`

Kısa alt maddeler:
- **Amaç:** Claude iOS widget denemesine elle eklenebilecek, gerçek modelden üretilmiş şeffaf portre.
- **Widget'ın etkisi:** 2–3 cümle (1. bölümün özeti; görsel desteğinin belgelenmediği vurgulanacak).
- **Yöntem:** Ayrı ortografik kamera; görünen baş parçaları ile gövdenin kesim düzlemi üstü için sınır kutusu; %8 boşluk; y=1,95 kesim düzlemi; nötr poz; tek senkron çekim; durumun geri yüklenmesi.
- **Girdi türü:** Fotoğraf ya da kişisel ölçü yok; varsayılan ve elle seçilmiş parametreler.
- **Değişen dosyalar.**
- **Test:** Komut, tarayıcı ve sürüm, SwiftShader ya da GPU, geçen ve kalan test sayısı, örnek ölçümler (ör. üst boşluk px, merkez doluluk %). Değerler **gerçek çıktıdan** yazılacak; çalıştırılmayan test geçti diye yazılmayacak.
- **Sınırlamalar:**
  - iPhone'da denenmedi; widget'ın görsel kabul ettiği belgelenmemiş.
  - JupyterLab iframe'i indirmeyi engelleyebilir.
  - CUT değeri sabit; model.py değişirse yeniden kontrol edilmeli.
  - Yalnızca nötr poz.
  - GPU'da kenar yumuşatma birkaç piksel farklı olabilir.
- **Sonraki adım:** CLAUDE-DEVAM "Sonraki aşamalar" 1. madde (tek yüz, baş açısı, boyut ve keskinlik kontrolleri).
- **AI katkısı:** "Plan, kod ve testler Claude (Anthropic) yardımıyla hazırlandı; kararlar ve kontrol öğrenciye aittir." Ardından 1–6. adımların kısa commit hash'leri.

**(c) Doğrulama:** Markdown önizlemesi ve gizlilik taraması.

**(d) Commit:** `Gelişim günlüğüne 18 Aralık 2026 widget portresi kaydını ekle`

---

## 3. Test matrisi

| # | Senaryo | Pencere / DPR | Hazırlık | Beklenen | Adım |
|---|---|---|---|---|---|
| T1 | Temiz açılış | 1280×800 / 1 | yok | 7 sürgü; konsol hatası yok; http(s) isteği yok | 1 |
| T2 | JSON kaydet / sıfırla / yükle | 1280×800 / 1 | size 114, bere açık, sakal kapalı, eyes 40 | JSON birebir; sıfırlayınca 94; yükleyince değerler geri geliyor; geçersiz dosyada uyarı | 1 |
| T3 | İlk açılışta WebGL yok | 1280×800 / 1 | init script getContext('webgl*') → null | `#nogl` görünür; düğmeler disabled; hata yok | 3 (4'te genişler) |
| T4 | Varsayılan profil, 512 + 1024 | 1280×800 / 1 | yok | `denetle` geçer; durum ve ekran birebir; ad nötr; meta veri yok; ağ isteği yok | 4 |
| T5 | Baş 114 + bere (en kötü durum) | 1280×800 / 1 | kaydır + #hat | 512 ve 1024 `denetle`; üst bant boş (bere kırpılmamış) | 4 |
| T6 | Bere açık (94) | 1280×800 / 1 | #hat | `denetle`; durum aynı | 5 |
| T7 | Sakal kapalı | 1280×800 / 1 | #beard | `denetle`; durum aynı | 5 |
| T8 | Baş 85, bere kapalı | 1280×800 / 1 | kaydır size 85 | `denetle` (merkez ≥ %40) | 5 |
| T9 | Dikey pencere | 390×844 / 2 (pr 1,7) | yok | `denetle`; `benzer(referans)`; pr, tampon ve stil aynı | 5 |
| T10 | "Yüzü incele" açık | 1280×800 / 1 | #face | `benzer(referans)`; yakın plan kamera değerleri aynen geri | 5 |
| T11 | Kamera döndürülmüş | 1280×800 / 1 | fare sürükleme | `benzer(referans)`; `kamera` ve `hedef` birebir | 5 |
| T12 | Canlandır açık | 1280×800 / 1 | #play, 300 ms | `benzer(referans)` (nötr poz); `oynuyor` true; baş dönmeye devam ediyor | 5 |
| T13 | Sıfırla | 1280×800 / 1 | ayarlar + play + face → #reset | cfg varsayılan; oynuyor ve odak false; `benzer(referans)` | 5 |
| T14 | Art arda iki portre ve yükleme sonrası portre | 1280×800 / 1 | aynı ayarla iki kez; T2 akışından sonra | iki PNG benzer; yüklenen profilin portresi sürgüyle kurulanla benzer | 5 |

**Eşikler**
- Kenar bandı N = %4 (512'de 20 px, 1024'te 41 px). Bantta hiçbir pikselin alfası 0'dan büyük olmamalı.
- Köşelerde alfa = 0.
- Merkezdeki %50'lik karede tam opak piksel oranı ≥ %40.
- Toplam opak oran %10–75 arası.
- Üst ve alt boşluk N ile %12 arası.
- Sol ve sağ boşluk farkı ≤ %3.
- `benzer`: 2'den büyük kanal farkı olan piksel oranı ≤ %0,1.

**Komutlar (Git Bash, depo kökünde)**

```bash
npm ci
npm test
PIXART_TARAYICI=msedge npm test
PIXART_GPU=1 npm test
PIXART_KANIT=1 npm test
```

- `PIXART_GPU=1` yalnızca SwiftShader açılmazsa kullanılır.
- `PIXART_KANIT=1` yalnızca 6. adımda kullanılır.

---

## 4. Riskler / açık sorular

- **Doğrulayamadıklarım (npm ci çalıştırmadım):**
  - Yeniden derlemenin bayt olarak aynı çıkıp çıkmadığı (0. adımda ölçülecek).
  - three r187'de `getClearColor(target)` imzası, `clippingPlanes` anlamı ve WebGL açılmazsa kurucunun konsola hata yazıp yazmadığı. Kesim düzleminin işareti yanlışsa T4 bunu yakalar: baş kesilir, merkez ve bant testleri düşer.
- **Headless WebGL:** `--use-angle=swiftshader --enable-unsafe-swiftshader` bayraklarının Chrome 159'da hâlâ geçerli olduğunu doğrulamadım. Yedek yol `PIXART_GPU=1`.
- **Kesim yüksekliği:** CUT=1,95 değerini GLB sınırlarından tahmin ettim (omuzlar y≈2,28–2,56, çene ≈2,59). Görüntüyü görmedim. Düz kesim estetik bulunmazsa alttan alfa geçişli yumuşatma ayrı ve küçük bir iş olarak ele alınabilir.
- **Tanı kancası:** `window.pixartDurum` üretim dosyasında kalıyor. Salt okunur ve ağa bir şey göndermiyor, ama Profil.html'de kişisel `cfg` değerlerini sayfa içinde gösterir. Kullanıcı istemezse yalnızca tuval ve ekran karşılaştırmasına dayanan testlere dönülebilir.
- **Depo boyutu:** Pixart.html 9,5 MB ve 3–4 commit'te değişecek. Paket deltaları küçük olmalı; push süresi izlenmeli.
- **Widget tarafı:** Görselin widget'ta gösterilmesi resmî olarak belgelenmemiş ve cihazda denenemiyor. JupyterLab iframe'inde indirme engellenebilir (mevcut Kaydet düğmesi de aynı durumda).
- **Satır sonları:** Çalışma ağacında birkaç CRLF satırı var; git commit sırasında LF'ye çeviriyor. Derleme için 2. adım yeterli; ayrıca checkout ya da reset gerekmiyor.

### Uygulama için kritik dosyalar
- C:\Users\mustafa\Desktop\Pixart\viewer.js
- C:\Users\mustafa\Desktop\Pixart\template.html
- C:\Users\mustafa\Desktop\Pixart\build.cjs
- C:\Users\mustafa\Desktop\Pixart\package.json
- C:\Users\mustafa\Desktop\Pixart\tests\widget-portresi.test.mjs (yeni)
- C:\Users\mustafa\Desktop\Pixart\GELISIM.md
import {test,before,after} from 'node:test'; import assert from 'node:assert/strict'
import fs from 'node:fs'; import path from 'node:path'; import {fileURLToPath,pathToFileURL} from 'node:url'
import {chromium} from 'playwright-core'; import pngjs from 'pngjs'; const {PNG}=pngjs
const kok=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'), ADRES=pathToFileURL(path.join(kok,'Pixart.html')).href
const kanal=process.env.PIXART_TARAYICI||'chrome'   // 'msedge' de olur
const args=process.env.PIXART_GPU==='1'?[]:['--use-angle=swiftshader','--enable-unsafe-swiftshader']
const S={timeout:180000}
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
const basili=(page,id)=>page.$eval('#'+id,e=>e.getAttribute('aria-pressed'))
async function portre(page,px){const [d]=await Promise.all([page.waitForEvent('download'),page.click(`[data-px="${px}"]`)]);return {ad:d.suggestedFilename(),buf:fs.readFileSync(await d.path())}}
function parcalar(b){const t=[];for(let i=8;i<b.length;){const n=b.readUInt32BE(i);t.push(b.toString('latin1',i+4,i+8));i+=12+n}return t}
function analiz(buf){const {width:w,height:h,data}=PNG.sync.read(buf),A=(x,y)=>data[(y*w+x)*4+3],N=Math.round(w*.04)
 let bant=0,orta=0,ortaTop=0,opak=0,x0=w,x1=-1,y0=h,y1=-1
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const a=A(x,y);if(a>0){if(x<N||y<N||x>=w-N||y>=h-N)bant++;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
  if(a===255)opak++;if(x>=w/4&&x<3*w/4&&y>=h/4&&y<3*h/4){ortaTop++;if(a===255)orta++}}
 return {w,h,N,koseler:[A(0,0),A(w-1,0),A(0,h-1),A(w-1,h-1)],bant,ortaOran:orta/ortaTop,opakOran:opak/(w*h),ust:y0,alt:h-1-y1,sol:x0,sag:w-1-x1,parcalar:parcalar(buf)}}
function denetle(p,px){assert.equal(p.ad,`pixart-widget-portresi-${px}.png`);const a=analiz(p.buf)
 assert.equal(a.w,px);assert.equal(a.h,px);assert.deepEqual(a.koseler,[0,0,0,0]);assert.equal(a.bant,0,'kenar bandında opak piksel: kırpılma')
 assert.ok(a.ortaOran>=.40,'karakter merkezde yeterince görünmüyor: '+a.ortaOran);assert.ok(a.opakOran>.10&&a.opakOran<.75,'opak oran: '+a.opakOran)
 assert.ok(a.ust>=a.N&&a.ust<=.12*px,'üst boşluk: '+a.ust);assert.ok(a.alt>=a.N&&a.alt<=.12*px,'alt boşluk: '+a.alt);assert.ok(Math.abs(a.sol-a.sag)<=.03*px,'yatay ortalanmamış')
 for(const t of ['tEXt','zTXt','iTXt','eXIf','tIME'])assert.ok(!a.parcalar.includes(t),'PNG meta verisi: '+t);return a}
function benzer(b1,b2){const p=PNG.sync.read(b1),q=PNG.sync.read(b2);assert.equal(p.width,q.width);let f=0
 for(let i=0;i<p.data.length;i+=4){let d=0;for(let k=0;k<4;k++)d=Math.max(d,Math.abs(p.data[i+k]-q.data[i+k]));if(d>2)f++}
 assert.ok(f/(p.width*p.height)<=.001,`farklı piksel oranı ${f}`)}
const durum=page=>page.evaluate(()=>window.pixartDurum()), ekran=page=>page.evaluate(()=>document.querySelector('main canvas').toDataURL())
let referansSoz=null
// Varsayılan profilin 512 px portresi; T4 üretir, diğer testler aynı promise'i bekler.
function referans(){return referansSoz??=(async()=>{const {ctx,page}=await ac();try{return (await portre(page,512)).buf}finally{await ctx.close()}})()}

test('T1 açılış: 7 sürgü, konsol hatası ve dış istek yok',S,async()=>{
 const {ctx,page,hatalar,disari}=await ac()
 assert.equal(await page.locator('#sliders input').count(),7)
 assert.deepEqual(hatalar,[]); assert.deepEqual(disari,[])
 await ctx.close()
})

test('T2 JSON kaydet, sıfırla, yükle ve geçersiz dosya uyarısı',S,async()=>{
 const {ctx,page,hatalar,disari}=await ac()
 await kaydir(page,'size',114); await page.click('#hat'); await page.click('#beard'); await kaydir(page,'eyes',40)
 const [d]=await Promise.all([page.waitForEvent('download'),page.click('#save')])
 assert.equal(d.suggestedFilename(),'pixart.json')
 const buf=fs.readFileSync(await d.path())
 assert.deepEqual(JSON.parse(buf.toString('utf8')),{hat:true,beard:false,size:114,JawWidth:0,NoseDepth:0,Cheeks:0,eyes:40,brows:0,clay:52})
 await page.click('#reset')
 assert.equal(await page.$eval('#size',e=>e.value),'94'); assert.equal(await basili(page,'hat'),'false')
 await page.setInputFiles('#load',{name:'pixart.json',mimeType:'application/json',buffer:buf})
 await page.waitForFunction(()=>document.querySelector('#size').value==='114')
 assert.equal(await basili(page,'beard'),'false')
 const mesaj=new Promise(r=>page.once('dialog',async g=>{const m=g.message();await g.dismiss();r(m)}))
 await page.setInputFiles('#load',{name:'bozuk.json',mimeType:'application/json',buffer:Buffer.from('{"size":999}')})
 assert.equal(await mesaj,'Geçerli bir Pixart profili seçin.')
 assert.deepEqual(hatalar,[]); assert.deepEqual(disari,[])
 await ctx.close()
})

test('T3 WebGL yokken anlaşılır uyarı ve kapalı düğmeler',S,async()=>{
 const {ctx,page,hatalar,disari}=await ac({webgl:false})
 assert.ok(await page.isVisible('#nogl')); assert.match(await page.textContent('#nogl'),/WebGL/)
 for(const s of ['#save','#hat','[data-px="512"]','[data-px="1024"]'])assert.ok(await page.isDisabled(s),s+' açık kaldı')
 assert.equal(await page.$('body.ready'),null)
 assert.deepEqual(hatalar,[]); assert.deepEqual(disari,[])
 await ctx.close()
})

test('T4 varsayılan profil: 512 ve 1024 portre, durum ve ekran aynen geri',S,async()=>{
 const {ctx,page,hatalar,disari}=await ac()
 const d0=await durum(page),e0=await ekran(page)
 assert.equal(d0.alfa,0); assert.equal(d0.kirpma,0)
 const p512=await portre(page,512),a=denetle(p512,512)
 assert.deepEqual(await durum(page),d0); assert.ok(await ekran(page)===e0,'ana ekran değişti')
 denetle(await portre(page,1024),1024)
 assert.deepEqual(await durum(page),d0); assert.ok(await ekran(page)===e0,'ana ekran değişti')
 assert.deepEqual(hatalar,[]); assert.deepEqual(disari,[])
 referansSoz??=Promise.resolve(p512.buf)
 if(process.env.PIXART_KANIT==='1'){fs.mkdirSync(path.join(kok,'kanit'),{recursive:true});fs.writeFileSync(path.join(kok,'kanit','widget-portresi-512.png'),p512.buf)}
 console.log('ölçüm 512:',JSON.stringify({ust:a.ust,alt:a.alt,sol:a.sol,sag:a.sag,orta:+(a.ortaOran*100).toFixed(1),opak:+(a.opakOran*100).toFixed(1),bayt:p512.buf.length}))
 await ctx.close()
})

test('T5 en kötü durum: baş 114 ve bere',S,async()=>{
 const {ctx,page,hatalar}=await ac()
 await kaydir(page,'size',114); await page.click('#hat')
 const d0=await durum(page)
 for(const px of [512,1024]){denetle(await portre(page,px),px); assert.deepEqual(await durum(page),d0)}
 assert.deepEqual(hatalar,[])
 await ctx.close()
})

const ayarla={T6:async p=>p.click('#hat'),T7:async p=>p.click('#beard'),T8:async p=>kaydir(p,'size',85)}
for(const [ad,ac0] of Object.entries({'T6 bere açık (94)':ayarla.T6,'T7 sakal kapalı':ayarla.T7,'T8 baş 85, bere kapalı':ayarla.T8}))
 test(ad,S,async()=>{
  const {ctx,page,hatalar}=await ac(); await ac0(page)
  const d0=await durum(page); denetle(await portre(page,512),512); assert.deepEqual(await durum(page),d0)
  assert.deepEqual(hatalar,[]); await ctx.close()
 })

test('T9 dikey pencere 390×844, DPR 2',S,async()=>{
 const ref=await referans(),{ctx,page,hatalar}=await ac({w:390,h:844,dpr:2})
 const d0=await durum(page); assert.equal(d0.pr,1.7)
 const p=await portre(page,512); denetle(p,512); benzer(p.buf,ref)
 assert.deepEqual(await durum(page),d0)
 assert.deepEqual(hatalar,[]); await ctx.close()
})

test('T10 "Yüzü incele" açıkken portre ve yakın plan korunur',S,async()=>{
 const ref=await referans(),{ctx,page,hatalar}=await ac()
 await page.click('#face'); const d0=await durum(page); assert.equal(d0.odak,true)
 benzer((await portre(page,512)).buf,ref); assert.deepEqual(await durum(page),d0)
 assert.deepEqual(hatalar,[]); await ctx.close()
})

test('T11 kamera fareyle döndürülmüşken portre',S,async()=>{
 const ref=await referans(),{ctx,page,hatalar}=await ac()
 const ilk=await durum(page),k=await page.locator('main canvas').boundingBox(),x=k.x+k.width/2,y=k.y+k.height/2
 await page.mouse.move(x,y); await page.mouse.down(); await page.mouse.move(x+120,y+30,{steps:8}); await page.mouse.up()
 const d0=await durum(page); assert.notDeepEqual(d0.kamera,ilk.kamera)
 benzer((await portre(page,512)).buf,ref)
 const d1=await durum(page); assert.deepEqual(d1.kamera,d0.kamera); assert.deepEqual(d1.hedef,d0.hedef); assert.deepEqual(d1,d0)
 assert.deepEqual(hatalar,[]); await ctx.close()
})

test('T12 Canlandır açıkken nötr poz, animasyon sürer',S,async()=>{
 const ref=await referans(),{ctx,page,hatalar}=await ac()
 await page.click('#play'); await page.waitForTimeout(300)
 const sade=d=>{const {bas,goz,...k}=d;return k}, d0=sade(await durum(page))
 benzer((await portre(page,512)).buf,ref)
 const d1=await durum(page); assert.deepEqual(sade(d1),d0); assert.equal(d1.oynuyor,true)
 await page.waitForTimeout(300); const d2=await durum(page); assert.notDeepEqual(d2.bas,d1.bas,'baş dönmeyi bıraktı')
 await page.click('#play'); assert.deepEqual(hatalar,[]); await ctx.close()
})

test('T13 Sıfırla sonrası portre varsayılana döner',S,async()=>{
 const ref=await referans(),{ctx,page,hatalar}=await ac()
 await kaydir(page,'size',110); await page.click('#hat'); await kaydir(page,'eyes',30); await page.click('#play'); await page.click('#face')
 await page.click('#reset'); const d=await durum(page)
 assert.deepEqual(d.cfg,{hat:false,beard:true,size:94,JawWidth:0,NoseDepth:0,Cheeks:0,eyes:81,brows:0,clay:52})
 assert.equal(d.oynuyor,false); assert.equal(d.odak,false)
 benzer((await portre(page,512)).buf,ref)
 assert.deepEqual(hatalar,[]); await ctx.close()
})

test('T14 art arda iki portre ve JSON yükleme sonrası portre',S,async()=>{
 const {ctx,page,hatalar}=await ac()
 await kaydir(page,'size',114); await page.click('#hat'); await page.click('#beard'); await kaydir(page,'eyes',40)
 const a=await portre(page,512),b=await portre(page,512); denetle(a,512); benzer(a.buf,b.buf)
 const [d]=await Promise.all([page.waitForEvent('download'),page.click('#save')]),json=fs.readFileSync(await d.path())
 await page.click('#reset'); await page.setInputFiles('#load',{name:'pixart.json',mimeType:'application/json',buffer:json})
 await page.waitForFunction(()=>document.querySelector('#size').value==='114')
 benzer((await portre(page,512)).buf,a.buf)
 assert.deepEqual(hatalar,[]); await ctx.close()
})

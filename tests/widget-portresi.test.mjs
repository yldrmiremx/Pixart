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
 for(const s of ['#save','#hat'])assert.ok(await page.isDisabled(s),s+' açık kaldı')
 assert.equal(await page.$('body.ready'),null)
 assert.deepEqual(hatalar,[]); assert.deepEqual(disari,[])
 await ctx.close()
})

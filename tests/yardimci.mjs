import {before,after} from 'node:test'; import assert from 'node:assert/strict'
import fs from 'node:fs'; import path from 'node:path'; import {fileURLToPath,pathToFileURL} from 'node:url'
import {chromium} from 'playwright-core'; import pngjs from 'pngjs'; export const {PNG}=pngjs
export const kok=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'), ADRES=pathToFileURL(path.join(kok,'Pixart.html')).href
const kanal=process.env.PIXART_TARAYICI||'chrome'   // 'msedge' de olur
const args=process.env.PIXART_GPU==='1'?[]:['--use-angle=swiftshader','--enable-unsafe-swiftshader']
export const S={timeout:180000}
let tarayici
// Yalnızca tarayıcılı test dosyaları çağırır; birim testleri Chrome açmaz.
export function tarayiciKur(){before(async()=>{tarayici=await chromium.launch({channel:kanal,headless:true,args})}); after(()=>tarayici?.close())}
export async function ac({w=1280,h=800,dpr=1,webgl=true,adres=ADRES}={}){
 const ctx=await tarayici.newContext({viewport:{width:w,height:h},deviceScaleFactor:dpr,acceptDownloads:true})
 if(!webgl)await ctx.addInitScript(()=>{const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return /webgl/i.test(String(t))?null:g.call(this,t,...a)}})
 const page=await ctx.newPage(),hatalar=[],disari=[]
 page.on('console',m=>{if(m.type()==='error')hatalar.push(m.text())}); page.on('pageerror',e=>hatalar.push(e.message))
 page.on('request',q=>{if(!/^(file|blob|data):/i.test(q.url()))disari.push(q.url())})
 await page.goto(adres)
 await page.waitForSelector(webgl?'body.ready':'body.nogl',{state:'attached',timeout:90000})
 await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))))
 return {ctx,page,hatalar,disari}
}
export const kaydir=(page,id,v)=>page.$eval('#'+id,(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},String(v))
export const basili=(page,id)=>page.$eval('#'+id,e=>e.getAttribute('aria-pressed'))
export async function portre(page,px){const [d]=await Promise.all([page.waitForEvent('download'),page.click(`[data-px="${px}"]`)]);return {ad:d.suggestedFilename(),buf:fs.readFileSync(await d.path())}}
export function parcalar(b){const t=[];for(let i=8;i<b.length;){const n=b.readUInt32BE(i);t.push(b.toString('latin1',i+4,i+8));i+=12+n}return t}
export function analiz(buf){const {width:w,height:h,data}=PNG.sync.read(buf),A=(x,y)=>data[(y*w+x)*4+3],N=Math.round(w*.04)
 let bant=0,orta=0,ortaTop=0,opak=0,x0=w,x1=-1,y0=h,y1=-1
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const a=A(x,y);if(a>0){if(x<N||y<N||x>=w-N||y>=h-N)bant++;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
  if(a===255)opak++;if(x>=w/4&&x<3*w/4&&y>=h/4&&y<3*h/4){ortaTop++;if(a===255)orta++}}
 return {w,h,N,koseler:[A(0,0),A(w-1,0),A(0,h-1),A(w-1,h-1)],bant,ortaOran:orta/ortaTop,opakOran:opak/(w*h),ust:y0,alt:h-1-y1,sol:x0,sag:w-1-x1,parcalar:parcalar(buf)}}
export function denetle(p,px){assert.equal(p.ad,`pixart-widget-portresi-${px}.png`);return denetlePng(p.buf,px)}
export function denetlePng(buf,px){const a=analiz(buf)
 assert.equal(a.w,px);assert.equal(a.h,px);assert.deepEqual(a.koseler,[0,0,0,0]);assert.equal(a.bant,0,'kenar bandında opak piksel: kırpılma')
 assert.ok(a.ortaOran>=.40,'karakter merkezde yeterince görünmüyor: '+a.ortaOran);assert.ok(a.opakOran>.10&&a.opakOran<.75,'opak oran: '+a.opakOran)
 assert.ok(a.ust>=a.N&&a.ust<=.12*px,'üst boşluk: '+a.ust);assert.ok(a.alt>=a.N&&a.alt<=.12*px,'alt boşluk: '+a.alt);assert.ok(Math.abs(a.sol-a.sag)<=.03*px,'yatay ortalanmamış')
 for(const t of ['tEXt','zTXt','iTXt','eXIf','tIME'])assert.ok(!a.parcalar.includes(t),'PNG meta verisi: '+t);return a}
export function benzer(b1,b2){const p=PNG.sync.read(b1),q=PNG.sync.read(b2);assert.equal(p.width,q.width);let f=0
 for(let i=0;i<p.data.length;i+=4){let d=0;for(let k=0;k<4;k++)d=Math.max(d,Math.abs(p.data[i+k]-q.data[i+k]));if(d>2)f++}
 assert.ok(f/(p.width*p.height)<=.001,`farklı piksel oranı ${f}`)}
export const durum=page=>page.evaluate(()=>window.pixartDurum()), ekran=page=>page.evaluate(()=>document.querySelector('main canvas').toDataURL())
export function farkOrani(b1,b2,esik=8){const p=PNG.sync.read(b1),q=PNG.sync.read(b2);assert.equal(p.width,q.width);let f=0
 for(let i=0;i<p.data.length;i+=4){for(let k=0;k<4;k++)if(Math.abs(p.data[i+k]-q.data[i+k])>esik){f++;break}}
 return f/(p.width*p.height)}
let referansSoz=null
// Varsayılan profilin 512 px portresi; T4 doldurur, yoksa ilk çağrı üretir. Her test dosyası kendi sürecinde.
export const referansKoy=buf=>{referansSoz??=Promise.resolve(buf)}
export function referans(){return referansSoz??=(async()=>{const {ctx,page}=await ac();try{return (await portre(page,512)).buf}finally{await ctx.close()}})()}

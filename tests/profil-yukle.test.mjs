// Profil v2 kaydet/yükle, sürüm kuralı (REG-1), örnek setinin gerçek #load üzerinden paritesi ve gömülü profil.
import {test} from 'node:test'; import assert from 'node:assert/strict'
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import {pathToFileURL} from 'node:url'
import {kok,S,tarayiciKur,ac,kaydir,basili,durum,ekran} from './yardimci.mjs'
import {profilOku,profilYaz} from '../pixart-profil.mjs'
tarayiciKur()
const dir=path.join(kok,'tests','fixtures','profiller'),AD=/^(v1|v2|x)-(kabul|ret)-/
const vakalar=fs.readdirSync(dir).filter(f=>f.endsWith('.json')).sort().map(f=>({ad:f,yol:path.join(dir,f),surum:AD.exec(f)[1],kabul:AD.exec(f)[2]==='kabul'}))
const ornek=ad=>({name:'p.json',mimeType:'application/json',buffer:fs.readFileSync(path.join(dir,ad))})
async function kaydet(page){const [d]=await Promise.all([page.waitForEvent('download'),page.click('#save')]);return fs.readFileSync(await d.path())}
async function yukle(page,dosya){await page.setInputFiles('#load',dosya)}
const UYARI='Geçerli bir Pixart profili seçin.'

async function degistirilmis(){ // ifade asi (v2 yüklenerek), size 114, bere açık
 const o=await ac(); await yukle(o.page,ornek('v2-kabul-ifade-asi.json'))
 await o.page.waitForFunction(()=>window.pixartDurum().ifade==='asi')
 await kaydir(o.page,'size',114); await o.page.click('#hat'); return o
}

test('REG-1 düz v1 + pixart:3 reddedilir; değiştirilmiş ayarlar, ekran ve Kaydet baytları korunur',S,async()=>{
 const {ctx,page,hatalar,disari}=await degistirilmis()
 const d0=JSON.stringify(await durum(page)),e0=await ekran(page),k0=await kaydet(page)
 const mesaj=new Promise(r=>page.once('dialog',async g=>{const m=g.message();await g.dismiss();r(m)}))
 await yukle(page,ornek('v1-ret-surum-3.json')); assert.equal(await mesaj,UYARI)
 assert.equal(JSON.stringify(await durum(page)),d0); assert.ok(await ekran(page)===e0,'ekran değişti')
 assert.ok((await kaydet(page)).equals(k0),'Kaydet çıktısı değişti')
 assert.equal(await page.$eval('#size',e=>e.value),'114'); assert.equal(await basili(page,'hat'),'true')
 assert.equal(JSON.parse(k0.toString()).durum.ifade,'asi')
 assert.deepEqual(hatalar,[]); assert.deepEqual(disari,[]); await ctx.close()
})

test('Y-PAR 136 örnek gerçek #load üzerinden, önce retler',S,async t=>{
 const {ctx,page,hatalar}=await degistirilmis(), sira=[...vakalar.filter(v=>!v.kabul),...vakalar.filter(v=>v.kabul)]
 const sonuc=await page.evaluate(async vs=>{const input=document.querySelector('#load'),out=[]
  for(const v of vs){let uyari=null;window.alert=m=>{uyari=String(m)}
   const once=JSON.stringify(window.pixartDurum()),eOnce=v.ret?document.querySelector('main canvas').toDataURL():null
   const dt=new DataTransfer();dt.items.add(new File([new Uint8Array(v.bayt)],'p.json',{type:'application/json'}));input.files=dt.files
   await input.onchange({target:input})
   const sonra=window.pixartDurum()
   out.push({ad:v.ad,uyari,ayni:JSON.stringify(sonra)===once,ekranAyni:v.ret?document.querySelector('main canvas').toDataURL()===eOnce:null,cfg:sonra.cfg,ifade:sonra.ifade})}
  return out},sira.map(v=>({ad:v.ad,ret:!v.kabul,bayt:[...fs.readFileSync(v.yol)]})))
 const tablo={}
 for(const [i,s] of sonuc.entries()){const v=sira[i],k=(tablo[v.surum]??={n:0,dogru:0});k.n++
  if(v.kabul){const b=profilOku(JSON.parse(fs.readFileSync(v.yol,'utf8').replace(/^﻿/,'')))
   assert.equal(s.uyari,null,s.ad); assert.equal(JSON.stringify(profilYaz(s.cfg,s.ifade)),JSON.stringify(profilYaz(b.cfg,b.ifade)),s.ad)}
  else{assert.equal(s.uyari,UYARI,s.ad); assert.ok(s.ayni,'durum değişti: '+s.ad); assert.ok(s.ekranAyni,'ekran değişti: '+s.ad)}
  k.dogru++}
 for(const [s,k] of Object.entries(tablo))t.diagnostic(`${s}: ${k.dogru}/${k.n}`)
 assert.deepEqual(Object.fromEntries(Object.entries(tablo).map(([s,k])=>[s,k.n])),{v1:66,v2:64,x:6})
 assert.deepEqual(hatalar,[]); await ctx.close()
})

test('Y1 kaydet → sıfırla → yükle → kaydet metni birebir',S,async()=>{
 const {ctx,page,hatalar}=await degistirilmis()
 await kaydir(page,'NoseDepth',-30); await kaydir(page,'clay',10); await page.click('#beard')
 const m1=await kaydet(page); await page.click('#reset')
 await yukle(page,{name:'pixart.json',mimeType:'application/json',buffer:m1}); await page.waitForFunction(()=>document.querySelector('#size').value==='114')
 const m2=await kaydet(page); assert.equal(m2.toString(),m1.toString()); assert.equal(JSON.parse(m1.toString()).pixart,2)
 assert.deepEqual(hatalar,[]); await ctx.close()
})

test('Y2 v1 dosyası sürgüyle kurulan karakterle aynı görüntüyü verir',S,async()=>{
 const a=await ac(); await yukle(a.page,ornek('v1-kabul-size-min.json')); await a.page.waitForFunction(()=>document.querySelector('#size').value==='85')
 const d=await durum(a.page); assert.equal(d.ifade,'sakin'); assert.equal(d.cfg.size,85); const e1=await ekran(a.page); await a.ctx.close()
 const b=await ac(); await kaydir(b.page,'size',85); assert.ok(await ekran(b.page)===e1,'görsel fark'); await b.ctx.close()
 assert.deepEqual([...a.hatalar,...b.hatalar],[])
})

test('Y3 gömülü profil: v2, v1 ve geçersiz',S,async()=>{
 const html=fs.readFileSync(path.join(kok,'Pixart.html'),'utf8'),t=fs.mkdtempSync(path.join(os.tmpdir(),'pixart-'))
 try{
  for(const [ad,bek] of [['v2-kabul-ifade-asi.json',{size:94,ifade:'asi'}],['v1-kabul-size-min.json',{size:85,ifade:'sakin'}],['v1-ret-surum-3.json',{size:94,ifade:'sakin',uyari:true}]]){
   const p=JSON.parse(fs.readFileSync(path.join(dir,ad),'utf8').replace(/^﻿/,'')),yol=path.join(t,ad+'.html')
   assert.ok(html.includes('window.pixartProfile=null;'))
   fs.writeFileSync(yol,html.replace('window.pixartProfile=null;',()=>'window.pixartProfile='+JSON.stringify(p).replace(/</g,'\\u003c')+';'))
   const {ctx,page,hatalar}=await ac({adres:pathToFileURL(yol).href})
   const d=await durum(page); assert.equal(d.cfg.size,bek.size,ad); assert.equal(d.ifade,bek.ifade,ad)
   if(bek.uyari)assert.equal(d.cfg.hat,false); assert.deepEqual(hatalar,[],ad); await ctx.close()}
 }finally{fs.rmSync(t,{recursive:true,force:true})}
})

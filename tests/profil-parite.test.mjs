// Örnek seti, saf doğrulayıcı ve CLI paritesi (tarayıcı açmaz).
import {test,after} from 'node:test'; import assert from 'node:assert/strict'
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import {fileURLToPath} from 'node:url'
import {createRequire} from 'node:module'; import {execFileSync,spawnSync} from 'node:child_process'
import {profilOku} from '../pixart-profil.mjs'; import {vakalar} from './fixtures/uret-profiller.mjs'
const kok=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dir=path.join(kok,'tests','fixtures','profiller')
const AD=/^(v1|v2|x)-(kabul|ret)-[a-z0-9-]+\.json$/
const set=fs.readdirSync(dir).filter(f=>f.endsWith('.json')).sort().map(f=>{const m=AD.exec(f);return {f,yol:path.join(dir,f),surum:m?.[1],kabul:m?.[2]==='kabul',ham:fs.readFileSync(path.join(dir,f),'utf8')}})
const saf=ham=>{try{return {ok:true,s:profilOku(JSON.parse(ham.replace(/^﻿/,'')))}}catch{return {ok:false}}}
function cliBul(){const y=path.join(kok,'bin','pixart.cjs')
 if(fs.existsSync(y)&&fs.existsSync(path.join(kok,'schemas','profile.schema.json')))return {yol:y,kaynak:'çalışma ağacı'}
 const ref=process.env.PIXART_CLI_REF||'origin/gelistirme/v0.2-astra'
 try{const t=fs.mkdtempSync(path.join(os.tmpdir(),'pixart-cli-'))
  for(const f of ['bin/pixart.cjs','schemas/profile.schema.json']){const d=path.join(t,f);fs.mkdirSync(path.dirname(d),{recursive:true});fs.writeFileSync(d,execFileSync('git',['show',ref+':'+f],{cwd:kok,stdio:['ignore','pipe','ignore']}))}
  return {yol:path.join(t,'bin','pixart.cjs'),kaynak:ref,tmp:t}}catch{return null}}
const cli=cliBul(); after(()=>{if(cli?.tmp)fs.rmSync(cli.tmp,{recursive:true,force:true})})
const yok=cli?false:'CLI bulunamadı (çalışma ağacında ya da origin/gelistirme/v0.2-astra üzerinde yok)'

test('F1 örnek seti üreticiyle birebir; ad kuralı ve sayılar',()=>{
 const v=vakalar(); assert.deepEqual(set.map(o=>o.f),v.map(o=>o.ad+'.json').sort())
 for(const o of v)assert.equal(fs.readFileSync(path.join(dir,o.ad+'.json'),'utf8'),o.ham,o.ad)
 for(const o of set)assert.ok(o.surum,'ad kuralı: '+o.f)
 const say=s=>set.filter(o=>o.surum===s).length; assert.deepEqual([say('v1'),say('v2'),say('x')],[66,64,6])
})

test('F2 profilOku her örnekte etiketle aynı kararı verir; REG-1 saf',()=>{
 for(const o of set)assert.equal(saf(o.ham).ok,o.kabul,o.f)
 for(const f of ['v1-ret-surum-3.json','v1-ret-surum-2-duz.json'])assert.equal(saf(set.find(o=>o.f===f).ham).ok,false,f)
 const d=saf(set.find(o=>o.f==='v2-kabul-duz-alanlar-da-var.json').ham).s; assert.equal(d.cfg.size,94); assert.equal(d.cfg.hat,false)
})

test('F3 CLI profile() karar ve değerlerde profilOku ile aynı',{skip:yok},t=>{
 const {profile}=createRequire(import.meta.url)(cli.yol); t.diagnostic('CLI kaynağı: '+cli.kaynak)
 const esle=o=>Object.hasOwn(o,'pixart')?{cfg:{...o.kimlik,...o.gorunum},ifade:o.durum.ifade}:{cfg:{...o},ifade:'sakin'}
 const tablo={}
 for(const o of set){let c;try{c={ok:true,s:esle(profile(JSON.parse(o.ham.replace(/^﻿/,''))))}}catch{c={ok:false}}
  const s=saf(o.ham),k=(tablo[o.surum+' '+(o.kabul?'kabul':'ret')]??={n:0,saf:0,cli:0});k.n++;if(s.ok===o.kabul)k.saf++;if(c.ok===o.kabul)k.cli++
  assert.equal(c.ok,o.kabul,o.f); if(c.ok){const n=x=>JSON.parse(JSON.stringify(x));const a=n(c.s),b=n(s.s);for(const z of [a.cfg,b.cfg])for(const q in z)if(Object.is(z[q],-0))z[q]=0;assert.deepEqual(Object.keys(a.cfg).sort(),Object.keys(b.cfg).sort(),o.f);for(const q in b.cfg)assert.equal(a.cfg[q],b.cfg[q],o.f+' '+q);assert.equal(a.ifade,b.ifade,o.f)}}
 for(const [k,v] of Object.entries(tablo))t.diagnostic(`${k}: ${v.n} örnek, saf doğru ${v.saf}, CLI doğru ${v.cli}`)
})

test('F4 CLI validate çıkış kodu etiketle aynı',{skip:yok},()=>{
 for(const o of set){const r=spawnSync(process.execPath,[cli.yol,'validate',o.yol],{encoding:'utf8'});assert.equal(r.status===0,o.kabul,o.f+' (status '+r.status+')')}
})

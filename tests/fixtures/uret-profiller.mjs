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

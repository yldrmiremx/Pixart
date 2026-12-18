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

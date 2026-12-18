// Saf profil modülü birim testleri (tarayıcı açmaz). Dosya adı .gitignore'daki Profil.* kuralına takılmasın diye "profil-sozlesme".
import {test} from 'node:test'; import assert from 'node:assert/strict'
import {parameters,IFADELER,profilOku,profilYaz,ifadePoz} from '../pixart-profil.mjs'
const V1=Object.fromEntries([['hat',false],['beard',true],...parameters.map(p=>[p[0],p[4]])])
const V2={pixart:2,kimlik:{size:110,JawWidth:-20,NoseDepth:10,Cheeks:5,eyes:60,brows:-10},gorunum:{clay:30,hat:true,beard:false},durum:{ifade:'asi'}}
const red=x=>assert.throws(()=>profilOku(x))

test('U1 sürüm kuralı: düz v1 alanları + pixart 3, 1, null, "2", 2 reddedilir',()=>{
 for(const v of [3,1,null,'2',2])red({...V1,pixart:v})
})

test('U1b kabul: düz v1 ve tam v2; diğer şekiller ret',()=>{
 assert.deepEqual(profilOku(V1),{cfg:V1,ifade:'sakin'})
 assert.deepEqual(profilOku(V2),{cfg:{hat:true,beard:false,size:110,JawWidth:-20,NoseDepth:10,Cheeks:5,eyes:60,brows:-10,clay:30},ifade:'asi'})
 for(const x of [null,[],94,'pixart',{...V1,eyes:80.5},{...V1,size:'94'},{...V1,hat:0},{...V2,durum:{ifade:'constructor'}},{...V2,kimlik:[]}])red(x)
})

test('U2 gidiş-dönüş: profilYaz → profilOku → profilYaz aynı metin',()=>{
 for(const x of [V1,V2]){const a=profilOku(x),m1=JSON.stringify(profilYaz(a.cfg,a.ifade)),b=profilOku(JSON.parse(m1))
  assert.equal(JSON.stringify(profilYaz(b.cfg,b.ifade)),m1); assert.deepEqual(b,a)}
})

test('U2b uç değer taraması: sonlu, sınırlı, sakin eski formülle birebir',()=>{
 for(const f of IFADELER)for(const eyes of [0,1,81,120])for(const brows of [-50,0,60]){
  const P=ifadePoz({...V1,eyes,brows},f)
  for(const v of [P.goz,P.kas,P.egim,...P.bas])assert.ok(Number.isFinite(v),f)
  assert.ok(P.goz>=0&&P.goz<=120); assert.ok(P.kas>=-.09&&P.kas<=.15)
  if(f==='sakin'){assert.equal(P.goz,eyes);assert.equal(P.kas,brows*.0015);assert.equal(P.egim,0);assert.deepEqual(P.bas,[0,0,0])}}
 assert.deepEqual(ifadePoz(V1,'constructor'),ifadePoz(V1,'sakin'))
})

test('U2c 100 ifadePoz çağrısı dondurulmuş cfg ile hata vermez, cfg değişmez',()=>{
 const cfg=Object.freeze({...V1}),kopya={...cfg}
 for(let i=0;i<100;i++)ifadePoz(cfg,IFADELER[i%4])
 assert.deepEqual(cfg,kopya)
})

test('U2d profilOku girdiyi değiştirmez',()=>{
 for(const x of [V1,V2,{...V1,pixart:3},{...V2,durum:{}}]){const once=structuredClone(x);try{profilOku(x)}catch{}assert.deepEqual(x,once)}
})

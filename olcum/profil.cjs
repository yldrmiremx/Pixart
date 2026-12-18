const fs=require('node:fs'),path=require('node:path'),os=require('node:os')
const {execFileSync}=require('node:child_process'),{pathToFileURL}=require('node:url')
const {chromium}=require(require.resolve('playwright-core',{paths:[process.cwd()]}))
const git=(...args)=>execFileSync('git',args,{maxBuffer:30000000})
const ids=['astra','claude'].map((role,i)=>git('rev-parse','--verify',(process.argv[i+2]||'gelistirme/v0.2-'+role)+'^{commit}').toString().trim())
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'pixart-qc-'))
for(const f of ['bin/pixart.cjs','schemas/profile.schema.json','Pixart.html']){
 const dest=path.join(tmp,f)
 fs.mkdirSync(path.dirname(dest),{recursive:true})
 fs.writeFileSync(dest,git('show',ids[+(f==='Pixart.html')]+':'+f))
}
const {profile}=require(path.join(tmp,'bin/pixart.cjs'))
const cases=[]
const k={size:94,JawWidth:0,NoseDepth:0,Cheeks:0,eyes:81,brows:0},g={clay:52,hat:false,beard:true}
for(const v of [1,2]){
 function add(label,ok,patch={},extra={}){
 let x=v===1?{...k,...g,...patch}:{pixart:2,kimlik:{...k},gorunum:{...g},durum:{ifade:'sakin'}}
 if(v===2)for(const [field,val] of Object.entries(patch))x[field in k?'kimlik':'gorunum'][field]=val
 cases.push({v,label,ok,json:JSON.stringify({...x,...extra})})
 }
 add('normal',true);add('ek alan',true,{},{ek:12})
 for(const [key,min,max] of [['size',85,114],['JawWidth',-75,75],['NoseDepth',-65,65],['Cheeks',-75,75],['eyes',0,120],['brows',-50,60],['clay',0,100]]){
 for(const [value,ok] of [[min,true],[max,true],[min-1,false],[max+1,false],[min+.5,false],[undefined,false]])add(key+'='+value,ok,{[key]:value})
 }
 for(const field of ['hat','beard'])add(field+' sayı',false,{[field]:1})
 add('sürüm 3',false,{},{pixart:3})
 if(v===2)for(const ifade of ['neseli','asi','heyecanli','yanlis'])add(ifade,ifade!=='yanlis',{},{durum:{ifade}})
}
async function run(){
 const browser=await chromium.launch({channel:'chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']})
 try{
 const page=await browser.newPage()
 await page.goto(pathToFileURL(path.join(tmp,'Pixart.html')).href)
 await page.waitForSelector('body.ready',{state:'attached',timeout:60000})
 const result=await page.evaluate(async cases=>{
 const input=document.querySelector('#load')
 if(typeof input.onchange!=='function')throw Error('Yükleme yöntemi değişti')
 const out=[]
 for(const c of cases){
 let warning=false
 window.alert=()=>{warning=true}
 const dt=new DataTransfer()
 dt.items.add(new File([c.json],'test.json',{type:'application/json'}))
 input.files=dt.files
 await input.onchange({target:input})
 out.push(!warning)
 }
 return out
 },cases)
 const rows=cases.map(({json,...c},i)=>{
 let cli=true
 try{profile(JSON.parse(json))}catch{cli=false}
 return {...c,cli,viewer:result[i]}
 })
 const report={utc:new Date().toISOString(),ids,node:process.version,chrome:browser.version(),rows}
 const dir=path.join(__dirname,ids.map(x=>x.slice(0,8)).join('-'))
 fs.mkdirSync(dir,{recursive:true})
 fs.writeFileSync(path.join(dir,'sonuc.json'),JSON.stringify(report,null,2))
 const lines=['# Pixart · Profil kabul testi','',report.utc,'','CLI '+ids[0],'Atölye '+ids[1],'Node '+report.node+' · Chrome '+report.chrome,'','| Profil | Beklenen | Örnek | CLI doğru | Atölye doğru |','|---|---|---:|---:|---:|']
 for(const v of [1,2])for(const ok of [true,false]){
 const a=rows.filter(c=>c.v===v&&c.ok===ok)
 lines.push('| v'+v+' | '+(ok?'Kabul':'Ret')+' | '+a.length+' | '+a.filter(c=>c.cli===ok).length+' | '+a.filter(c=>c.viewer===ok).length+' |')
 }
 lines.push('','CLI doğrulama işlevi ve Chrome içindeki dosya yükleme işleyicisi aynı JSON örneklerini aldı. Atölyede uyarı çıkması ret sayıldı. Bu kontrol görsel doğruluğu, kaydetme işlemini veya model hızını ölçmez. v2 desteği tamamlanmadan elde edilen sayılar ara durumdur.','', '## Beklentiden sapmalar','',...rows.filter(c=>c.cli!==c.ok||c.viewer!==c.ok).map(c=>'- v'+c.v+' · '+c.label+' · '+[c.cli!==c.ok?'CLI':'',c.viewer!==c.ok?'Atölye':''].join(' ').trim()))
 fs.writeFileSync(path.join(dir,'RAPOR.md'),lines.join('\n')+'\n')
 console.log(lines.slice(0,13).join('\n'))
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>fs.rmSync(tmp,{recursive:true,force:true}))

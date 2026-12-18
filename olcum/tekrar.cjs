'use strict'
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),assert=require('node:assert/strict')
const file=(...p)=>path.join(__dirname,...p)
const read=p=>JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''))
const command=(cmd,args)=>cp.execFileSync(cmd,args,{windowsHide:true,timeout:180000,maxBuffer:22e6})
const git=(...args)=>command('git',args).toString().trim()
const before=read(file('64547984-61d9bf64','sonuc.json'))
const keys=rows=>rows.map(({v,label,ok})=>[v,label,ok])
function compare(after){
 assert.equal(before.rows.length,98)
 assert.deepEqual(keys(after.rows),keys(before.rows))
 const lines=['# Pixart · 98 profilin tekrar testi','', 'İlk ölçüm '+before.utc+'  ','Yeni ölçüm '+after.utc,'','| Bileşen | İlk commit | Yeni commit | İlk doğru | Yeni doğru | Düzelen | Gerileyen |','|---|---|---|---:|---:|---:|---:|']
 const changes=[],fails=[],csv=['surum;ornek;beklenen_kabul;cli_once;cli_sonra;atolye_once;atolye_sonra']
 for(const [i,key] of ['cli','viewer'].entries()){
 const name=['CLI','Atölye'][i]
 let a=0,b=0,plus=0,minus=0
 after.rows.forEach((c,j)=>{
 const prev=before.rows[j]
 assert.equal(typeof c[key],'boolean')
 const x=prev[key]===c.ok,y=c[key]===c.ok
 a+=x;b+=y;plus+=!x&&y;minus+=x&&!y
 if(x!==y)changes.push('- '+name+' · v'+c.v+' · '+c.label+' · '+(y?'düzeldi':'geriledi'))
 if(!y)fails.push('- '+name+' · v'+c.v+' · '+c.label+' · '+(c.ok?'geçerli örnek reddedildi':'geçersiz örnek kabul edildi'))
 if(!i)csv.push([c.v,c.label,+c.ok,+prev.cli,+c.cli,+prev.viewer,+c.viewer].join(';'))
 })
 lines.push('| '+[name,before.ids[i].slice(0,8),after.ids[i].slice(0,8),a,b,plus,minus].join(' | ')+' |')
 }
 lines.push('','| Sürüm | Beklenti | Sayı | CLI önce → sonra | Atölye önce → sonra |','|---|---|---:|---:|---:|')
 for(const v of [1,2])for(const ok of [true,false]){
 const select=r=>r.rows.filter(c=>c.v===v&&c.ok===ok)
 const scores=['cli','viewer'].map(k=>[before,after].map(r=>select(r).filter(c=>c[k]===ok).length).join(' → '))
 lines.push('| '+['v'+v,ok?'Kabul':'Ret',select(after).length,...scores].join(' | ')+' |')
 }
 lines.push('','Aynı test betiği kullanıldı. Örneklerin sırası, sürümü, etiketi ve beklenen sonucu ilk ölçümle eşleşiyor. 1 kabul, 0 ret anlamına gelir. Bu test yalnızca profil kabulünü ölçer.','', 'Node '+before.node+' → '+after.node+' · Chrome '+before.chrome+' → '+after.chrome,'','## Kalan hatalar','',...(fails.length?fails:['Yok.']),'','## Değişen sonuçlar','',...(changes.length?changes:['Yok.']))
 return {md:lines.join('\n')+'\n',csv:'\uFEFF'+csv.join('\r\n')+'\r\n'}
}
if(process.argv.includes('--check')){
 assert.match(compare(before).md,/Atölye.*78 \| 78 \| 0 \| 0/)
 assert.throws(()=>compare({...before,rows:before.rows.slice(1)}))
 console.log('Öz karşılaştırma ve eksik örnek kontrolü geçti.')
}else{
 const script=file('profil.cjs')
 assert.equal(git('hash-object','--no-filters',script),'0612e353d8fa23519a8479c4097a1dd973852516')
 const ids=['astra','claude'].map((role,i)=>git('rev-parse','--verify',(process.argv[i+2]||'gelistirme/v0.2-'+role)+'^{commit}'))
 const target=file(ids.map(x=>x.slice(0,8)).join('-'))
 assert.notDeepEqual(ids,before.ids)
 const html=git('show',ids[1]+':Pixart.html')
 if(!['kimlik','gorunum','ifade','heyecanli'].every(x=>html.includes(x))){console.log('V2 bekleniyor');process.exit(3)}
 command(process.execPath,[script,...ids])
 const result=read(path.join(target,'sonuc.json'))
 assert.deepEqual(result.ids,ids)
 const {md,csv}=compare(result)
 for(const dir of [target,__dirname]){
 fs.writeFileSync(path.join(dir,'KARSILASTIRMA.md'),md)
 fs.writeFileSync(path.join(dir,'ornekler.csv'),csv)
 }
 console.log(md.split('\n').slice(0,15).join('\n'))
}

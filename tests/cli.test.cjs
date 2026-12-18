const test = require('node:test')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const os = require('node:os')
const net = require('node:net')
const http = require('node:http')
const {once} = require('node:events')
const {spawnSync,spawn} = require('node:child_process')
const {profile,inject,studio} = require('../bin/pixart.cjs')
const root = path.resolve(__dirname,'..')
const cli = path.join(root,'bin/pixart.cjs')
const kimlik = {size:94,JawWidth:0,NoseDepth:0,Cheeks:0,eyes:81,brows:0}
const gorunum = {clay:52,hat:false,beard:true}
const v1 = {...kimlik,...gorunum}
const v2 = {pixart:2,kimlik,gorunum,durum:{ifade:'asi'}}
const bad = '</script><script>alert(1)</script>'
function temp(t) {
  const cwd = fs.mkdtempSync(path.join(os.tmpdir(),'Pixart ölçüm '))
  t.after(()=>fs.rmSync(cwd,{recursive:true,force:true}))
  return cwd
}
function run(cwd,args,status=0) {
  const r = spawnSync(process.execPath,args,{cwd,encoding:'utf8',timeout:30000})
  assert.equal(r.status,status,r.stderr || String(r.error))
  return r.stdout
}
test('iki sürüm ve ek alanlar',() => {
  for (const p of [v1,v2]) assert.deepEqual(profile({...p,extra:bad}),p)
})
test('hatalı alanlar',() => {
  for (const p of [null,[],{}, {...v1,pixart:1},{...v1,eyes:121},{...v1,size:93.5},
    {...v1,hat:0},{...v2,durum:{ifade:'x'}},{...v2,pixart:3}]) assert.throws(()=>profile(p))
})
test('gerçek HTML ve kaçış',() => {
  const html = fs.readFileSync(path.join(root,'Pixart.html'),'utf8')
  const out = inject(html,{...v2,extra:bad})
  assert.ok(out.includes('window.pixartProfile={"pixart":2'))
  assert.ok(out.includes('\\u003c/script>'))
  assert.ok(!out.includes(bad))
})
test('meşgul port, izinli yollar ve SIGINT',async t => {
  const busy = net.createServer().listen(0,'127.0.0.1')
  t.after(()=>busy.close())
  await once(busy,'listening')
  const port = busy.address().port
  const app = studio('OK',port,false)
  t.after(()=>{ if (app.listening) app.close() })
  await new Promise(resolve=>app.once('listening',resolve))
  assert.equal(app.address().address,'127.0.0.1')
  const actual = app.address().port
  assert.ok(actual > port)
  for (const route of ['/','/../package.json','/%2e%2e/bin','/Pixart.html']) {
    const req = http.get({host:'127.0.0.1',port:actual,path:route,agent:false})
    const [res] = await once(req,'response')
    res.resume()
    assert.equal(res.statusCode,route==='/'?200:404)
  }
  const closed = once(app,'close')
  process.emit('SIGINT')
  await closed
  const probe = net.createServer().listen(actual,'127.0.0.1')
  t.after(()=>probe.close())
  await once(probe,'listening')
})
test('Türkçe dosya yolu ve çıkış kodları',t => {
  const cwd = temp(t)
  assert.equal(run(cwd,[cli,'--version']).trim(),'0.2.0')
  assert.match(run(cwd,[cli,'--help']),/studio/)
  const file = 'çağrı ö.json'
  run(cwd,[cli,'validate',file],2)
  for (const p of [v1,v2,{},null]) {
    fs.writeFileSync(path.join(cwd,file),JSON.stringify(p))
    run(cwd,[cli,'validate',file],p===v1||p===v2?0:1)
  }
  fs.writeFileSync(path.join(cwd,file),'{')
  run(cwd,[cli,'validate',file],1)
  run(cwd,[cli,'studio','--port','65536','--no-open'],1)
})
for (const p of [v1,v2]) test('studio --profile v'+(p.pixart||1),async t => {
  const cwd = temp(t)
  fs.writeFileSync(path.join(cwd,'yüz.json'),JSON.stringify({...p,extra:bad}))
  const child = spawn(process.execPath,[cli,'studio','--no-open','--profile',path.join(cwd,'yüz.json'),'--port','4173'],{timeout:15000})
  t.after(()=>child.kill())
  const [line] = await once(child.stdout,'data')
  const url = String(line).match(/http:\/\/127\.0\.0\.1:\d+\//)[0]
  const html = await (await fetch(url)).text()
  const data = html.match(/window\.pixartProfile=(\{.*?\});<\/script>/)[1]
  assert.deepEqual(JSON.parse(data),p)
  assert.ok(!html.includes(bad))
})
test('npm pack ve dosya listesi',async t => {
  const cwd = temp(t)
  const npm = process.env.npm_execpath || path.join(path.dirname(process.execPath),'node_modules/npm/bin/npm-cli.js')
  const [pkg] = JSON.parse(run(cwd,[npm,'pack',root,'--cache',path.join(cwd,'cache'),'--json','--offline','--ignore-scripts']))
  assert.deepEqual(pkg.files.map(f=>f.path).sort(),[
    'Pixart.html','README.md','Three-LICENSE.txt','bin/pixart.cjs','package.json','schemas/profile.schema.json'
  ].sort())
  if (process.platform === 'win32') await t.test('arşivden cmd ve PowerShell ile başlatma',()=>{
    const tar = spawnSync('tar.exe',['-xf',pkg.filename],{cwd,encoding:'utf8'})
    assert.equal(tar.status,0,tar.stderr)
    for (const [cmd,flags] of [['cmd.exe',['/d','/c']],['powershell.exe',['-NoProfile','-Command']]]) {
      const result = spawnSync(cmd,[...flags,'node package/bin/pixart.cjs --help'],{cwd,encoding:'utf8'})
      assert.equal(result.status,0,result.stderr)
      assert.match(result.stdout,/studio/)
    }
  })
  await t.test('temiz çevrimdışı kurulum',s=>{
    const args = [npm,'install','--prefix',cwd,'--offline','--ignore-scripts','--no-audit','--no-fund','./'+pkg.filename]
    const install = a => spawnSync(process.execPath,a,{cwd,encoding:'utf8',timeout:30000})
    let r = install(args)
    if (r.status && /EPERM.*|EACCES/.test(r.stderr) && /_cacache/.test(r.stderr))
      r = install([...args,'--cache',path.join(cwd,'cache')])
    if (r.status && /ENOTCACHED/.test(r.stderr)) return s.skip(r.stderr.slice(0,350))
    assert.equal(r.status,0,r.stderr || String(r.error))
    assert.equal(run(cwd,['node_modules/pixart/bin/pixart.cjs','--version']).trim(),'0.2.0')
    if (process.platform === 'win32') {
      for (const cmd of ['cmd.exe','powershell.exe']) {
        const flags = cmd==='cmd.exe'?['/d','/c']:['-NoProfile','-Command']
        const result = spawnSync(cmd,[...flags,'.\\node_modules\\.bin\\pixart.cmd --help'],{cwd,encoding:'utf8'})
        assert.match(result.stdout,/studio/)
      }
    }
  })
})

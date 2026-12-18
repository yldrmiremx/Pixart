#!/usr/bin/env node
'use strict'
const fs = require('node:fs')
const http = require('node:http')
const path = require('node:path')
const {spawn} = require('node:child_process')
const schema = require('../schemas/profile.schema.json')
const host = '127.0.0.1'

// Yalnızca profil şemasındaki kuralları uygula ve tanımlı alanları kopyala.
function check(x, s, key = 'profil') {
  if (s.$ref) return check(x, schema.$defs[s.$ref.split('/').pop()], key)
  if (s.allOf) return Object.assign({}, ...s.allOf.map(r => check(x, r, key)))
  if (s.type === 'object' && x && typeof x === 'object' && !Array.isArray(x))
    return Object.fromEntries(s.required.map(k => [k, check(x[k], s.properties[k], key+'.'+k)]))
  if (s.type === 'integer' && Number.isInteger(x) && x >= s.minimum && x <= s.maximum) return x
  if (s.type === 'boolean' && typeof x === 'boolean') return x
  if (s.enum?.includes(x) || (Object.hasOwn(s,'const') && x === s.const)) return x
  throw Error('Geçersiz alan: '+key)
}

function profile(x) {
  if (!x || typeof x !== 'object' || Array.isArray(x)) throw Error('Profil nesne olmalı.')
  return check(x, schema.oneOf[Object.hasOwn(x,'pixart') ? 1 : 0])
}

function read(file) {
  let raw
  try { raw = fs.readFileSync(file, 'utf8') }
  catch { throw Object.assign(Error('Dosya okunamadı.'), {status:2}) }
  let x
  try { x = JSON.parse(raw.replace(/^\uFEFF/,'')) }
  catch { throw Error('Geçersiz JSON.') }
  return profile(x)
}

function inject(html, x) {
  const script = '<script>window.pixartProfile='+JSON.stringify(x).replace(/</g,'\\u003c')+';</script>'
  // Tek dosyalık atölyede açık bir </body> yok. Görüntüleyiciden önceki kancayı kullan.
  const hook = /<script>\s*window\.pixartProfile\s*=\s*null\s*;?\s*<\/script>/
  if (hook.test(html)) return html.replace(hook, () => script)
  if (!/<\/body>/i.test(html)) throw Error('Profil yükleme noktası bulunamadı.')
  return html.replace(/<\/body>/i, () => script+'</body>')
}

function openBrowser(url) {
  const [cmd,...args] = process.platform === 'win32' ? ['cmd.exe','/d','/c','start','',url]
    : [process.platform === 'darwin' ? 'open' : 'xdg-open',url]
  const child = spawn(cmd,args,{stdio:'ignore',windowsHide:true})
  const warn = () => console.error('Adresi tarayıcıda elle açın.')
  child.on('error',warn).on('exit',code => { if (code) warn() }).unref()
}

function studio(html,port,open) {
  const server = http.createServer((req,res) => {
    res.setHeader('Cache-Control','no-store')
    if (req.headers.host !== host+':'+port && !(port===80 && req.headers.host===host))
      return res.writeHead(403).end()
    if (req.url !== '/') return res.writeHead(404).end()
    if (!['GET','HEAD'].includes(req.method)) return res.writeHead(405).end()
    res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'}).end(html)
  })
  server.on('error',e => {
    if (e.code === 'EADDRINUSE' && port < 65535) return server.listen(++port,host)
    console.error('Sunucu başlatılamadı: '+e.code)
    process.exitCode = 1
  })
  server.once('listening',() => {
    const url = 'http://'+host+':'+port+'/'
    console.log('Atölye: '+url+' (Ctrl+C ile kapatın)')
    if (open) openBrowser(url)
  })
  const stop = () => {
    server.close()
    server.closeAllConnections?.()
  }
  process.once('SIGINT',stop)
  server.once('close',()=>process.off('SIGINT',stop))
  server.listen(port,host)
  return server
}

function main(args) {
  const cmd = args.shift() ?? 'studio'
  if (cmd === '--help') return console.log('Kullanım: pixart [studio [--profile dosya] [--port N] [--no-open] | validate dosya | --version]')
  if (cmd === '--version') return console.log(require('../package.json').version)
  if (cmd === 'validate' && args.length === 1) {
    read(args[0])
    return console.log('Profil geçerli.')
  }
  if (cmd !== 'studio') throw Error('Kullanım için pixart --help yazın.')
  let port = 4173, open = true, file
  while (args.length) {
    const flag = args.shift()
    if (flag === '--no-open') open = false
    else if (flag === '--profile' && args[0] && !args[0].startsWith('--')) file = args.shift()
    else if (flag === '--port' && /^\d+$/.test(args[0])) {
      port = Number(args.shift())
      if (port < 1 || port > 65535) throw Error('Geçersiz port.')
    } else throw Error('Eksik veya geçersiz seçenek: '+flag)
  }
  const p = file && read(file)
  const html = fs.readFileSync(path.join(__dirname,'../Pixart.html'),'utf8')
  studio(p ? inject(html,p) : html,port,open)
}

if (require.main === module) {
  try { main(process.argv.slice(2)) }
  catch (e) { console.error(e.message); process.exitCode = e.status || 1 }
}
module.exports = {profile,inject,studio}

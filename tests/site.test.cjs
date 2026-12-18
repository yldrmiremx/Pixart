const test = require('node:test')
const assert = require('node:assert/strict')
const http = require('node:http')
const fs = require('node:fs')
const path = require('node:path')
const {once} = require('node:events')
const {chromium} = require('playwright-core')
const root = path.resolve(__dirname,'..')
const portrait = 'kanit/widget-portresi-512.png'
const missing = !fs.existsSync(path.join(root,portrait))
const files = ['site/index.html','site/demo.html','site/site.css','site/pixart-avatar.js','Pixart.html','Onizleme.png',portrait]
const types = {'.png':'image/png','.html':'text/html','.css':'text/css','.js':'text/javascript'}
const pref = 'pixart-avatar-gizli'

test('Pixart statik site',async t=>{
  const server = http.createServer((req,res)=>{
    const file = req.url.replace(/^\/(?:Pixart\/)?/,'')
    if (!files.includes(file) || !fs.existsSync(path.join(root,file))) return res.writeHead(404).end()
    res.writeHead(200,{'Content-Type':types[path.extname(file)]})
    if (req.method==='HEAD') return res.end()
    fs.createReadStream(path.join(root,file)).pipe(res)
  }).listen(0,'127.0.0.1')
  t.after(()=>server.close())
  await once(server,'listening')
  const origin = 'http://127.0.0.1:'+server.address().port
  const browser = await chromium.launch({channel:'chrome',headless:true})
  t.after(()=>browser.close())
  if (missing) t.diagnostic('Entegrasyon portresi yok. Başarı senaryosunda yerel Onizleme.png kullanılıyor.')
  for (const prefix of ['/','/Pixart/']) for (const width of [390,1440]) {
    await t.test(prefix+' '+width,async s=>{
      const base = origin+prefix
      const page = await browser.newPage({viewport:{width,height:width===390?844:900},reducedMotion:'reduce'})
      s.after(()=>page.close())
      page.setDefaultTimeout(15000)
      const errors = []
      const requests = []
      page.on('pageerror',e=>errors.push(e.message))
      page.on('response',r=>{ if (r.status()>=400) errors.push(r.url()) })
      await page.route('**/*',route=>{
        const url = route.request().url()
        requests.push(url)
        if (!url.startsWith(base)) {
          errors.push(url)
          return route.abort()
        }
        if (missing && url===base+portrait) return route.fulfill({path:path.join(root,'Onizleme.png')})
        return route.continue()
      })
      const fits = async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
      await page.goto(base+'site/index.html')
      await fits()
      assert.equal(await page.locator('article').count(),6)
      const link = await page.locator('.action').evaluate(a=>a.href)
      assert.equal(link,base+'Pixart.html')
      assert.equal((await page.request.head(link)).status(),200)
      await page.getByText('Avatarı dene').click()
      await page.waitForLoadState('load')
      await fits()
      const avatar = page.locator('pixart-avatar')
      const img = avatar.locator('img')
      const button = avatar.getByRole('button')
      await img.waitFor()
      assert.ok(await img.evaluate(i=>i.naturalWidth>0))
      const before = await img.boundingBox()
      assert.ok(before.x>width/2 && before.y>page.viewportSize().height/2)
      await page.evaluate(()=>scrollTo(0,2000))
      assert.equal(await page.evaluate(()=>scrollY),2000)
      const after = await img.boundingBox()
      for (const k of ['x','y']) assert.ok(Math.abs(before[k]-after[k])<=1)
      assert.equal(await page.evaluate(()=>document.getAnimations().length),0)
      await page.locator('header a').last().focus()
      await page.keyboard.press('Tab')
      assert.ok(await button.evaluate(b=>b.matches(':focus')))
      await page.keyboard.press('Enter')
      assert.ok(await img.isHidden())
      assert.equal(await page.evaluate(k=>localStorage.getItem(k),pref),'true')
      await page.reload()
      await button.waitFor()
      assert.ok(await img.isHidden())
      await button.press('Space')
      await img.waitFor()
      assert.deepEqual(errors,[])
      for (const url of requests) assert.ok(files.includes(url.slice(base.length)),url)
    })
  }
  await t.test('demo SVG yedeği ve tek satırlık kullanım',async s=>{
    const page = await browser.newPage()
    s.after(()=>page.close())
    page.setDefaultTimeout(15000)
    if (!missing) await page.route('**/'+portrait,r=>r.abort())
    await page.goto(origin+'/site/demo.html')
    const avatar = page.locator('pixart-avatar')
    await avatar.locator('svg').waitFor()
    await avatar.evaluate(a=>a.remove())
    const urls = []
    page.on('request',r=>urls.push(r.url()))
    await page.evaluate(()=>new Promise(resolve=>{
      const script = document.createElement('script')
      script.src = 'pixart-avatar.js'
      script.dataset.src = '../Onizleme.png'
      script.dataset.alt = 'Örnek'
      script.onload = ()=>resolve()
      document.head.append(script)
    }))
    await avatar.getByAltText('Örnek').waitFor()
    assert.deepEqual(urls,[origin+'/site/pixart-avatar.js',origin+'/Onizleme.png'])
    await avatar.evaluate(a=>a.setAttribute('src','eksik.png'))
    await page.waitForFunction(()=>document.querySelector('pixart-avatar').shadowRoot.querySelector('img').complete)
    assert.ok(await avatar.locator('aside').isHidden())
  })
})

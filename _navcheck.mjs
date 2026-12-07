/**
 * One-off assertion for the mega-menu hover bridge.
 * Opens a mega menu with the pointer, then walks the pointer down through the
 * old dead band into the panel, checking the panel stays open at every step.
 */
import http from 'node:http'
import fs from 'node:fs'
import zlib from 'node:zlib'
import path from 'node:path'
import os from 'node:os'
import { spawn } from 'node:child_process'

const ROOT = path.resolve('mandys-house/_site')
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json',
  '.xml': 'application/xml',
  '.svg': 'image/svg+xml',
  '.jpg': 'image/jpeg',
  '.png': 'image/png',
  '.ico': 'image/x-icon',
  '.webmanifest': 'application/manifest+json',
}
const gz = new Map()
const server = http.createServer((q, s) => {
  let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]))
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html')
  if (!fs.existsSync(f)) {
    s.writeHead(404)
    return s.end()
  }
  const t = TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream'
  const h = { 'content-type': t, 'cache-control': 'no-store' }
  if (/gzip/.test(q.headers['accept-encoding'] || '') && /^(text\/|application\/(json|xml)|image\/svg)/.test(t)) {
    let b = gz.get(f)
    if (!b) {
      b = zlib.gzipSync(fs.readFileSync(f), { level: 9 })
      gz.set(f, b)
    }
    h['content-encoding'] = 'gzip'
    h['content-length'] = b.length
    s.writeHead(200, h)
    return s.end(b)
  }
  s.writeHead(200, h)
  fs.createReadStream(f).pipe(s)
})

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
await new Promise((r) => server.listen(0, r))
const base = `http://127.0.0.1:${server.address().port}`

const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'mh-nav-'))
const chrome = spawn(CHROME, [
  '--headless=new',
  '--remote-debugging-port=0',
  `--user-data-dir=${profile}`,
  '--no-first-run',
  '--hide-scrollbars',
  'about:blank',
])
chrome.stderr.on('data', () => {})
const pf = path.join(profile, 'DevToolsActivePort')
let port = 0
for (let i = 0; i < 150; i++) {
  if (fs.existsSync(pf)) {
    port = Number(fs.readFileSync(pf, 'utf8').split('\n')[0])
    if (port) break
  }
  await sleep(100)
}
const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()
const ws = new WebSocket(list.find((t) => t.type === 'page').webSocketDebuggerUrl)
const pending = new Map()
let id = 0
await new Promise((ok) => ws.addEventListener('open', ok))
ws.addEventListener('message', (ev) => {
  const m = JSON.parse(ev.data)
  if (m.id && pending.has(m.id)) {
    pending.get(m.id)(m.result)
    pending.delete(m.id)
  }
})
const send = (method, params = {}) =>
  new Promise((ok) => {
    pending.set(++id, ok)
    ws.send(JSON.stringify({ id, method, params }))
  })
const evaluate = async (expression) =>
  (await send('Runtime.evaluate', { expression, returnByValue: true })).result.value

await send('Page.enable')
await send('Runtime.enable')
await send('Emulation.setDeviceMetricsOverride', {
  width: 1440,
  height: 900,
  deviceScaleFactor: 1,
  mobile: false,
  screenWidth: 1440,
  screenHeight: 900,
})
await send('Page.navigate', { url: `${base}/` })
await sleep(3500)

const geom = await evaluate(`
  (function () {
    var item = document.querySelector('.nav__item--mega');
    var mega = item.querySelector('.mega');
    var header = document.querySelector('.site-header');
    var i = item.getBoundingClientRect();
    var m = mega.getBoundingClientRect();
    var h = header.getBoundingClientRect();
    return {
      item: { top: i.top, bottom: i.bottom, left: i.left, right: i.right },
      megaTop: m.top,
      megaLeft: m.left,
      headerBottom: h.bottom,
      gap: +(m.top - i.bottom).toFixed(2)
    };
  })()
`)

const open = () =>
  evaluate(`
    (function () {
      var mega = document.querySelector('.nav__item--mega .mega');
      var cs = getComputedStyle(mega);
      return { visibility: cs.visibility, opacity: cs.opacity, cv: cs.contentVisibility };
    })()
  `)

const x = Math.round((geom.item.left + geom.item.right) / 2)
const steps = [
  ['on the nav item', Math.round((geom.item.top + geom.item.bottom) / 2)],
  ['below the link text (old dead band)', Math.round(geom.item.bottom - 6)],
  ['1px above the panel', Math.round(geom.megaTop - 1)],
  ['inside the panel', Math.round(geom.megaTop + 40)],
]

console.log('geometry', JSON.stringify(geom))
console.log('')
let ok = true
for (const [label, y] of steps) {
  await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y })
  await sleep(300)
  const state = await open()
  const visible = state.visibility === 'visible' && Number(state.opacity) > 0.5
  if (!visible) ok = false
  console.log(`${visible ? 'PASS' : 'FAIL'}  y=${String(y).padStart(4)}  ${label}  ${JSON.stringify(state)}`)
}

console.log(ok ? '\nhover bridge holds' : '\nhover bridge BROKEN')
chrome.kill()
server.close()
fs.rmSync(profile, { recursive: true, force: true })
process.exitCode = ok ? 0 : 1

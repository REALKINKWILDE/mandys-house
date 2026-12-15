/**
 * Screenshot harness — renders pages from `_site` in a real browser and writes
 * PNGs to `_build/shots/`, so design decisions are made from the rendered page
 * rather than from the stylesheet.
 *
 *   npm run shots -- guides/starter/ news/ --width=1440 --height=900
 *   npm run shots -- about/ --width=390 --height=844
 *
 * Each page is captured at eight evenly spaced scroll positions.
 */
import http from 'node:http'
import fs from 'node:fs'
import zlib from 'node:zlib'
import path from 'node:path'
import os from 'node:os'
import { spawn } from 'node:child_process'

const HERE = path.dirname(new URL(import.meta.url).pathname)
const ROOT = path.resolve(HERE, '..', '_site')
const OUT = path.resolve(HERE, 'shots')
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
const server = http.createServer((req, res) => {
  let file = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]))
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html')
  if (!fs.existsSync(file)) {
    res.writeHead(404)
    res.end()
    return
  }
  const type = TYPES[path.extname(file).toLowerCase()] || 'application/octet-stream'
  const headers = { 'content-type': type, 'cache-control': 'no-store' }
  if (
    /gzip/.test(req.headers['accept-encoding'] || '') &&
    /^(text\/|application\/(json|xml)|image\/svg)/.test(type)
  ) {
    let body = gz.get(file)
    if (!body) {
      body = zlib.gzipSync(fs.readFileSync(file), { level: 9 })
      gz.set(file, body)
    }
    headers['content-encoding'] = 'gzip'
    headers['content-length'] = body.length
    res.writeHead(200, headers)
    res.end(body)
    return
  }
  res.writeHead(200, headers)
  fs.createReadStream(file).pipe(res)
})

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

const flags = Object.fromEntries(
  process.argv
    .slice(2)
    .filter((a) => a.startsWith('--'))
    .map((a) => a.replace(/^--/, '').split('='))
)
const slugs = process.argv.slice(2).filter((a) => !a.startsWith('--'))
const width = Number(flags.width || 1440)
const height = Number(flags.height || 900)
const outDir = flags.dir ? path.join(OUT, flags.dir) : OUT

fs.mkdirSync(outDir, { recursive: true })
await new Promise((r) => server.listen(0, r))
const base = `http://127.0.0.1:${server.address().port}`

const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'mh-shots-'))
const chrome = spawn(CHROME, [
  '--headless=new',
  '--remote-debugging-port=0',
  `--user-data-dir=${profile}`,
  '--no-first-run',
  '--no-default-browser-check',
  '--hide-scrollbars',
  '--force-device-scale-factor=1',
  'about:blank',
])
chrome.stderr.on('data', () => {})

const portFile = path.join(profile, 'DevToolsActivePort')
let port = 0
for (let i = 0; i < 150; i++) {
  if (fs.existsSync(portFile)) {
    port = Number(fs.readFileSync(portFile, 'utf8').split('\n')[0])
    if (port) break
  }
  await sleep(100)
}

const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()
const ws = new WebSocket(list.find((t) => t.type === 'page').webSocketDebuggerUrl)
const pending = new Map()
let nextId = 0
await new Promise((ok) => ws.addEventListener('open', ok))
ws.addEventListener('message', (ev) => {
  const msg = JSON.parse(ev.data)
  if (msg.id && pending.has(msg.id)) {
    pending.get(msg.id)(msg.result)
    pending.delete(msg.id)
  }
})
const send = (method, params = {}) =>
  new Promise((ok) => {
    pending.set(++nextId, ok)
    ws.send(JSON.stringify({ id: nextId, method, params }))
  })

await send('Page.enable')
await send('Runtime.enable')
await send('Emulation.setDeviceMetricsOverride', {
  width,
  height,
  deviceScaleFactor: 1,
  mobile: width < 600,
  screenWidth: width,
  screenHeight: height,
})
await send('Emulation.setTouchEmulationEnabled', {
  enabled: width < 600,
  ...(width < 600 ? { maxTouchPoints: 5 } : {}),
})
if (flags.theme) {
  await send('Emulation.setEmulatedMedia', {
    features: [{ name: 'prefers-color-scheme', value: flags.theme }],
  })
}

for (const slug of slugs) {
  await send('Page.navigate', { url: `${base}/${slug}` })
  await sleep(4200)
  const info = await send('Runtime.evaluate', {
    expression: 'document.documentElement.scrollHeight',
    returnByValue: true,
  })
  const total = info.result.value
  const span = Math.max(total - height, 0)
  const name = slug.replace(/\/$/, '').replace(/\//g, '-') || 'home'
  for (let i = 0; i < 8; i++) {
    const y = Math.round((span * i) / 7)
    await send('Runtime.evaluate', { expression: `scrollTo({top:${y},behavior:'instant'})` })
    await sleep(520)
    const shot = await send('Page.captureScreenshot', { format: 'png', fromSurface: true })
    fs.writeFileSync(path.join(outDir, `${name}-${i}.png`), Buffer.from(shot.data, 'base64'))
    console.log(`${name}-${i}.png`)
  }
}

chrome.kill()
server.close()
try {
  fs.rmSync(profile, { recursive: true, force: true })
} catch {
  /* best effort */
}

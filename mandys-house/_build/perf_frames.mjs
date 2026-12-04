/**
 * Frame-rate harness — measures real rAF pacing while scrolling and interacting.
 *
 * Zero dependencies: drives Chrome over raw CDP with Node's global WebSocket,
 * and serves _site from an in-process server with the same gzip + cache headers
 * GitHub Pages uses.
 *
 *   npm run perf:frames -- --both
 *   npm run perf:frames -- --mobile --page=search
 *   npm run perf:frames -- --cold            # first visit, no warm worker
 */
import http from 'node:http'
import fs from 'node:fs'
import zlib from 'node:zlib'
import path from 'node:path'
import { spawn } from 'node:child_process'
import os from 'node:os'

const HERE = path.dirname(new URL(import.meta.url).pathname)
const ROOT = path.resolve(HERE, '..', '_site')
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

const PAGES = {
  home: '',
  guides: 'guides/starter/how-stripchat-works/',
  guidebook: 'guidebook/',
  news: 'news/',
  faq: 'resources/faq/',
  search: 'search/',
  about: 'about/',
}

const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.jpg': 'image/jpeg',
  '.png': 'image/png',
  '.ico': 'image/x-icon',
  '.webmanifest': 'application/manifest+json',
}

/* ── static server ──────────────────────────────────────────────────────── */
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
  const headers = {
    'content-type': type,
    'cache-control': /\.(css|js|jpe?g|png|svg|ico)$/.test(file)
      ? 'public, max-age=31536000, immutable'
      : 'public, max-age=0, must-revalidate',
  }
  if (/gzip/.test(req.headers['accept-encoding'] || '') && /^(text\/|application\/(json|xml)|image\/svg)/.test(type)) {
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

/* ── CDP over raw websocket ─────────────────────────────────────────────── */
class Cdp {
  constructor(url) {
    this.ws = new WebSocket(url)
    this.id = 0
    this.pending = new Map()
    this.handlers = new Map()
    this.ready = new Promise((ok, fail) => {
      this.ws.addEventListener('open', () => ok())
      this.ws.addEventListener('error', fail)
    })
    this.ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data)
      if (msg.id && this.pending.has(msg.id)) {
        const { ok, fail } = this.pending.get(msg.id)
        this.pending.delete(msg.id)
        msg.error ? fail(new Error(JSON.stringify(msg.error))) : ok(msg.result)
      } else if (msg.method) {
        const fns = this.handlers.get(msg.method)
        if (fns) fns.forEach((f) => f(msg.params))
      }
    })
  }
  send(method, params = {}) {
    const id = ++this.id
    return new Promise((ok, fail) => {
      this.pending.set(id, { ok, fail })
      this.ws.send(JSON.stringify({ id, method, params }))
    })
  }
  on(method, fn) {
    if (!this.handlers.has(method)) this.handlers.set(method, [])
    this.handlers.get(method).push(fn)
    return () => {
      const arr = this.handlers.get(method)
      arr.splice(arr.indexOf(fn), 1)
    }
  }
  async eval(expression, awaitPromise = false) {
    const r = await this.send('Runtime.evaluate', {
      expression,
      awaitPromise,
      returnByValue: true,
      userGesture: true,
    })
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.text + ' ' + JSON.stringify(r.exceptionDetails.exception?.description || ''))
    return r.result.value
  }
  close() {
    this.ws.close()
  }
}

/* ── in-page probes ─────────────────────────────────────────────────────── */
const PROBE = `
window.__probe = {
  rec: null,
  start: function () {
    var r = { frames: [], last: performance.now(), on: true };
    window.__probe.rec = r;
    var tick = function (t) {
      if (!r.on) return;
      r.frames.push(t - r.last);
      r.last = t;
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    return true;
  },
  stop: function () {
    var r = window.__probe.rec;
    if (!r) return { frames: [], stops: [] };
    r.on = false;
    window.__probe.rec = null;
    var f = r.frames.slice(2);
    var stops = performance.getEntriesByType('long-animation-frame').map(function (e) {
      return Math.round(e.duration);
    });
    return { frames: f, stops: stops };
  },
  scroll: function (duration, from, to) {
    return new Promise(function (res) {
      var frames = [];
      var last = performance.now();
      var start = last;
      var step = function (t) {
        frames.push(t - last);
        last = t;
        var p = Math.min(1, (t - start) / duration);
        window.scrollTo({ top: from + (to - from) * p, behavior: 'instant' });
        if (p < 1) requestAnimationFrame(step);
        else
          res({
            frames: frames.slice(2),
            loaf: performance.getEntriesByType('long-animation-frame').map(function (e) {
              return {
                start: Math.round(e.startTime),
                duration: Math.round(e.duration),
                blocking: Math.round(e.blockingDuration),
                scripts: (e.scripts || []).map(function (s) {
                  return {
                    url: (s.sourceURL || '').replace(location.origin, ''),
                    fn: s.sourceFunctionName || '',
                    invoker: s.invoker || '',
                    dur: Math.round(s.duration)
                  };
                })
              };
            })
          });
      };
      requestAnimationFrame(step);
    });
  }
};
true;
`

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

function stats(frames) {
  if (!frames.length) return null
  const sorted = [...frames].sort((a, b) => a - b)
  const p = (q) => sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * q))]
  const dropped = frames.filter((d) => d > 20).length
  const bad = frames.filter((d) => d > 33.4).length
  const total = frames.reduce((a, b) => a + b, 0)
  return {
    n: frames.length,
    fps: +(1000 / (total / frames.length)).toFixed(1),
    p50: +p(0.5).toFixed(1),
    p95: +p(0.95).toFixed(1),
    worst: +sorted[sorted.length - 1].toFixed(1),
    dropped,
    bad,
  }
}

function fmt(label, s) {
  if (!s) return `${label.padEnd(26)} (no frames)`
  return (
    label.padEnd(26) +
    `${String(s.fps).padStart(5)}fps  p95 ${String(s.p95).padStart(5)}ms  worst ${String(s.worst).padStart(6)}ms  ` +
    `dropped ${String(s.dropped).padStart(3)}/${s.n}  stutter ${s.bad}`
  )
}

/* ── run ────────────────────────────────────────────────────────────────── */
const args = process.argv.slice(2)
const mode = args.includes('--desktop') ? 'desktop' : args.includes('--both') ? 'both' : 'mobile'
const only = args.find((a) => a.startsWith('--page='))?.split('=')[1]
const cold = args.includes('--cold')
const nosw = args.includes('--nosw')

await new Promise((r) => server.listen(0, r))
const base = `http://127.0.0.1:${server.address().port}`

const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'mh-fps-'))
const chrome = spawn(CHROME, [
  '--headless=new',
  '--remote-debugging-port=0',
  `--user-data-dir=${profile}`,
  '--no-first-run',
  '--no-default-browser-check',
  '--disable-extensions',
  '--disable-background-networking',
  '--window-size=1440,900',
  'about:blank',
])
chrome.stderr.on('data', () => {})

const portFile = path.join(profile, 'DevToolsActivePort')
let port = 0
for (let i = 0; i < 100; i++) {
  if (fs.existsSync(portFile)) {
    port = Number(fs.readFileSync(portFile, 'utf8').split('\n')[0])
    if (port) break
  }
  await sleep(100)
}
if (!port) throw new Error('Chrome did not expose a debugging port')

const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()
const target = list.find((t) => t.type === 'page')
const cdp = new Cdp(target.webSocketDebuggerUrl)
await cdp.ready
await cdp.send('Page.enable')
await cdp.send('Runtime.enable')

const VIEWPORTS = {
  mobile: { width: 412, height: 823, deviceScaleFactor: 2.625, mobile: true },
  desktop: { width: 1440, height: 900, deviceScaleFactor: 1, mobile: false },
}
const vps = mode === 'both' ? ['mobile', 'desktop'] : [mode]

async function navigate(url, vp) {
  await cdp.send('Emulation.setDeviceMetricsOverride', { ...vp, screenWidth: vp.width, screenHeight: vp.height })
  await cdp.send('Emulation.setTouchEmulationEnabled', {
    enabled: vp.mobile,
    ...(vp.mobile ? { maxTouchPoints: 5 } : {}),
  })
  const loaded = new Promise((res) => {
    const off = cdp.on('Page.loadEventFired', () => {
      off()
      res()
    })
  })
  await cdp.send('Page.navigate', { url })
  await loaded
  await sleep(700)
  await cdp.eval(PROBE)
}

const results = []

function showLoaf(run, label) {
  const hits = (run.loaf || []).filter((e) => e.duration >= 50)
  if (!hits.length) return
  for (const e of hits.slice(0, 4)) {
    const who = e.scripts.length
      ? e.scripts
          .map((s) => `${s.fn || s.invoker || 'script'}${s.url ? ' @' + s.url : ''} (${s.dur}ms)`)
          .join(', ')
      : 'rendering only'
    console.log(`      · ${label} long frame ${e.duration}ms at t=${e.start}ms (blocking ${e.blocking}ms): ${who}`)
  }
}

/* Warm the service worker once so its background precache of ~270 URLs does not
   contaminate the first page measured. `--cold` skips this on purpose, to
   measure what a genuine first visit feels like. */
if (nosw) {
  await cdp.send('Network.enable')
  await cdp.send('Network.setBlockedURLs', { urls: ['*/sw.js*'] })
}
if (!cold) {
  console.log('warming service worker …')
  await navigate(`${base}/`, VIEWPORTS[vps[0]])
  await sleep(5000)
}

async function interactions(vpName, name) {
  const out = []

  async function grab(label, expression) {
    const run = await cdp.eval(expression, true)
    if (run && run.frames && run.frames.length) out.push([label, run])
    await sleep(250)
  }

  // Mobile menu: open the full-screen panel, scroll it, close it again.
  if (vpName === 'mobile') {
    const has = await cdp.eval("!!document.querySelector('.drawer__toggle')")
    if (has) {
      await grab(
        'menu open',
        `(function(){var t=document.querySelector('.drawer__toggle');window.__probe.start();t.click();return new Promise(function(r){setTimeout(function(){r(window.__probe.stop());},900);});})()`
      )
      await grab(
        'menu scroll',
        `(function(){var p=document.querySelector('.drawer__panel');window.scrollTo({top:0,behavior:'instant'});var f=performance.now();var fr=[];var l=f;function s(t){fr.push(t-l);l=t;p.scrollTop=(t-f)/700*600;if(t-f<700)requestAnimationFrame(s);else r({frames:fr.slice(2),loaf:[]});}var r;return new Promise(function(ok){r=ok;requestAnimationFrame(s);});})()`
      )
      await grab(
        'menu close',
        `(function(){var t=document.querySelector('.drawer__toggle');window.__probe.start();t.click();return new Promise(function(r){setTimeout(function(){r(window.__probe.stop());},900);});})()`
      )
    }
  }

  // Instant search: type a query and let the debounced filter run.
  if (name === 'search') {
    await grab(
      'search typing',
      `(function(){
        var i=document.querySelector('[data-search-input]');
        i.focus();
        window.__probe.start();
        var q=['t','ti','tip','tip ','tip m','tip me','tip men','tip menu'];
        var n=0;
        var step=function(){
          if(n<q.length){i.value=q[n++];i.dispatchEvent(new Event('input',{bubbles:true}));setTimeout(step,140);}
        };
        step();
        return new Promise(function(r){setTimeout(function(){r(window.__probe.stop());},2000);});
      })()`
    )
  }

  // FAQ: open four accordions in sequence.
  if (name === 'faq') {
    await grab(
      'accordions',
      `(function(){
        var d=[].slice.call(document.querySelectorAll('main details')).slice(0,4);
        window.__probe.start();
        d.forEach(function(x,k){setTimeout(function(){x.open=true;},k*220);});
        return new Promise(function(r){setTimeout(function(){r(window.__probe.stop());},1600);});
      })()`
    )
  }

  // Home: catch one automatic hero slide change.
  if (name === 'home') {
    await grab(
      'hero slide',
      `(function(){
        var sl=document.querySelector('[data-slider]');
        window.__probe.start();
        return new Promise(function(r){setTimeout(function(){r(window.__probe.stop());},8200);});
      })()`
    )
  }

  return out
}

for (const vpName of vps) {
  for (const [name, slug] of Object.entries(PAGES)) {
    if (only && only !== name) continue
    const url = `${base}/${slug}`
    await navigate(url, VIEWPORTS[vpName])

    const height = await cdp.eval('document.documentElement.scrollHeight - innerHeight')
    if (height < 100) {
      console.log(`${name}: nothing to scroll`)
      continue
    }

    // 1. Steady reading scroll: ~2 viewport-heights per second
    const steadyDist = Math.min(height, VIEWPORTS[vpName].height * 2)
    const steadyRun = await cdp.eval(`window.__probe.scroll(1800, 0, ${steadyDist})`, true)

    // 2. Fast flick through the whole document
    await cdp.eval('window.scrollTo({top:0,behavior:"instant"})')
    await sleep(350)
    const flickRun = await cdp.eval(`window.__probe.scroll(1200, 0, ${height})`, true)

    // 2b. Scroll back up — exercises the header reveal path
    await cdp.eval(`window.scrollTo({top:${height},behavior:"instant"})`)
    await sleep(350)
    const upRun = await cdp.eval(`window.__probe.scroll(1000, ${height}, 0)`, true)

    // 3. Interaction: theme toggle
    await cdp.eval('window.scrollTo({top:0,behavior:"instant"})')
    await sleep(300)
    const toggle = await cdp.eval(
      `
      (function () {
        var b = document.querySelector('[data-theme-toggle]');
        window.__probe.start();
        b.click();
        return new Promise(function (r) {
          setTimeout(function () { b.click(); r(window.__probe.stop()); }, 600);
        });
      })()
    `,
      true
    )

    results.push({
      vp: vpName,
      name,
      steady: stats(steadyRun.frames),
      flick: stats(flickRun.frames),
      toggle: stats(toggle.frames),
    })
    console.log(`\n[${vpName}] ${name}`)
    console.log('  ' + fmt('steady scroll', results.at(-1).steady))
    showLoaf(steadyRun, 'steady')
    console.log('  ' + fmt('fast flick', results.at(-1).flick))
    showLoaf(flickRun, 'flick')
    console.log('  ' + fmt('scroll back up', stats(upRun.frames)))
    showLoaf(upRun, 'up')
    console.log('  ' + fmt('theme toggle', results.at(-1).toggle))

    const extra = await interactions(vpName, name)
    for (const [label, run] of extra) {
      console.log('  ' + fmt(label, stats(run.frames)))
      showLoaf(run, label)
    }
  }
}

/* mega-menu hover is desktop-only and only present above 62rem */
if (mode !== 'mobile') {
  await navigate(`${base}/`, VIEWPORTS.desktop)
  const box = await cdp.eval(`
    (function () {
      var a = document.querySelector('.nav__item--mega > .nav__link');
      if (!a) return null;
      var r = a.getBoundingClientRect();
      return { x: Math.round(r.left + r.width / 2), y: Math.round(r.top + r.height / 2) };
    })()
  `)
  if (box) {
    await cdp.eval('window.__probe.start()')
    for (let i = 0; i < 6; i++) {
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: box.x + i * 40, y: box.y })
      await sleep(160)
    }
    await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: 5, y: 700 })
    await sleep(300)
    const hover = stats((await cdp.eval('window.__probe.stop()')).frames)
    console.log('\n[desktop] home')
    console.log('  ' + fmt('mega menu hover', hover))
  }
}

/* Functional check of the auto-hiding header, because the frame-rate work
   replaced its `:hover`/`:focus-within` probes with event flags. */
if (mode !== 'mobile') {
  await navigate(`${base}/`, VIEWPORTS.desktop)
  const nav = await cdp.eval(`
    (function () {
      var a = document.querySelector('.nav__item--mega > .nav__link');
      if (!a) return null;
      var r = a.getBoundingClientRect();
      return { x: Math.round(r.left + r.width / 2), y: Math.round(r.top + r.height / 2) };
    })()
  `)
  const hidden = () => cdp.eval("document.querySelector('.site-header').classList.contains('is-hidden')")
  const checks = []
  if (nav) {
    await cdp.eval('window.scrollTo({top:0,behavior:"instant"})')
    await sleep(200)

    // Hover a mega trigger, then scroll down: the header must stay put.
    await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: nav.x, y: nav.y })
    await sleep(250)
    await cdp.eval('window.__probe.scroll(500, 0, 900)', true)
    checks.push(['header stays while mega is hovered', (await hidden()) === false])

    // Pointer away, keep scrolling down: it should slide away now.
    await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: 4, y: 820 })
    await sleep(250)
    await cdp.eval('window.__probe.scroll(400, 900, 1500)', true)
    checks.push(['header hides on downward scroll', (await hidden()) === true])

    // Scrolling up brings it back.
    await cdp.eval('window.__probe.scroll(400, 1500, 500)', true)
    checks.push(['header returns on upward scroll', (await hidden()) === false])

    // And it stays at the top of the page.
    await cdp.eval('window.scrollTo({top:0,behavior:"instant"})')
    await cdp.eval('window.__probe.scroll(200, 500, 0)', true)
    checks.push(['header visible at top', (await hidden()) === false])
  }
  for (const [label, pass] of checks) console.log(`\n  ${pass ? 'PASS' : 'FAIL'}  ${label}`)
}

cdp.close()
chrome.kill()
server.close()
try {
  fs.rmSync(profile, { recursive: true, force: true })
} catch {}

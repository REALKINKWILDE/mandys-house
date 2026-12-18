/* End-to-end PWA check: registers the service worker, warms a page,
   then kills the web server and verifies offline behaviour.
   Usage: node _build/pwa_check.js */

const { spawn } = require("child_process");
const fs = require("fs");
const http = require("http");
const https = require("https");
const os = require("os");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const SITE = process.env.MH_SITE
  ? path.resolve(process.env.MH_SITE)
  : path.join(ROOT, "_site");
const PORT = 8144;
const DEBUG = 9334;
const ORIGIN = `http://localhost:${PORT}`;
const CHROME =
  process.env.CHROME_PATH ||
  [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
  ].find((candidate) => fs.existsSync(candidate));

if (!CHROME) {
  console.error("FAILED: Chrome or Chromium not found. Set CHROME_PATH.");
  process.exit(1);
}

let cleanup = () => {};

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/* A single HTTP request on its own socket (no keep-alive pool), always reading
   the body to completion. The global fetch() in Node runs on undici, whose
   connection pool intermittently throws ERR_ASSERTION when the short-lived
   `http.server` process it is talking to is killed or restarted mid-run — a
   known flake in CI. node:http with `agent: false` has neither a pool to
   assert about nor an unconsumed body to collect, so the retry loop below is
   only for a server that is not listening yet. */
function request(url, options = {}, timeoutMs = 5000) {
  return new Promise((resolve, reject) => {
    const target = new URL(url);
    const lib = target.protocol === "https:" ? https : http;
    const req = lib.request(
      target,
      {
        method: options.method || "GET",
        agent: false,
        headers: { Connection: "close", Accept: "*/*" },
      },
      (res) => {
        const chunks = [];
        res.on("data", (chunk) => chunks.push(chunk));
        res.on("error", reject);
        res.on("end", () => {
          const status = res.statusCode || 0;
          resolve({
            ok: status >= 200 && status < 300,
            status,
            body: Buffer.concat(chunks).toString("utf8"),
          });
        });
      }
    );
    req.setTimeout(timeoutMs, () =>
      req.destroy(new Error(`request timed out after ${timeoutMs}ms`))
    );
    req.on("error", reject);
    req.end();
  });
}

async function waitFor(url, options = {}, timeoutMs = 20000) {
  const deadline = Date.now() + timeoutMs;
  let lastError;
  let attempt = 0;
  while (Date.now() < deadline) {
    attempt += 1;
    try {
      const response = await request(url, options);
      if (response.ok) return response;
      lastError = new Error(`HTTP ${response.status}`);
    } catch (err) {
      lastError = err;
    }
    await sleep(Math.min(1000, 150 * attempt) + Math.floor(Math.random() * 100));
  }
  throw new Error(
    `Timed out waiting for ${url}: ${lastError && lastError.message}`
  );
}

async function waitForJson(url, options = {}, timeoutMs = 20000) {
  const deadline = Date.now() + timeoutMs;
  let lastError;
  while (Date.now() < deadline) {
    try {
      const response = await request(url, options);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return JSON.parse(response.body);
    } catch (err) {
      lastError = err;
    }
    await sleep(300);
  }
  throw new Error(
    `Timed out waiting for JSON at ${url}: ${lastError && lastError.message}`
  );
}

function connect(wsUrl) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(wsUrl);
    let id = 0;
    const pending = new Map();
    ws.onopen = () =>
      resolve({
        ws,
        send(method, params = {}) {
          return new Promise((ok, no) => {
            const i = ++id;
            pending.set(i, { ok, no });
            ws.send(JSON.stringify({ id: i, method, params }));
          });
        },
      });
    ws.onmessage = (event) => {
      const msg = JSON.parse(event.data);
      if (msg.id && pending.has(msg.id)) {
        const p = pending.get(msg.id);
        pending.delete(msg.id);
        msg.error ? p.no(new Error(JSON.stringify(msg.error))) : p.ok(msg.result);
      }
    };
    ws.onerror = reject;
  });
}

const evaluate = async (send, expression) => {
  const res = await send("Runtime.evaluate", {
    expression,
    awaitPromise: true,
    returnByValue: true,
  });
  return res.result ? res.result.value : res;
};

(async () => {
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), "mh-pwa-"));
  const server = spawn("python3", ["-m", "http.server", String(PORT)], {
    cwd: SITE,
    stdio: "ignore",
  });
  let chrome;
  const launchChrome = () =>
    spawn(
      CHROME,
      [
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--no-first-run",
        "--no-default-browser-check",
        `--remote-debugging-address=127.0.0.1`,
        `--remote-debugging-port=${DEBUG}`,
        `--user-data-dir=${profile}`,
        "about:blank",
      ],
      { stdio: "ignore" }
    );

  cleanup = () => {
    try { server.kill("SIGTERM"); } catch (e) {}
    try { if (chrome) chrome.kill("SIGTERM"); } catch (e) {}
    try { fs.rmSync(profile, { recursive: true, force: true }); } catch (e) {}
  };

  await waitFor(`${ORIGIN}/`);
  /* A Linux CI runner occasionally starts Chrome without binding the debug
     port before the first 20s window closes. Launch it again rather than
     failing an otherwise healthy build. */
  let debugReady = false;
  for (let attempt = 1; attempt <= 3 && !debugReady; attempt += 1) {
    chrome = launchChrome();
    try {
      await waitFor(`http://127.0.0.1:${DEBUG}/json/version`, {}, 20000);
      debugReady = true;
    } catch (err) {
      if (attempt === 3) throw err;
      try { chrome.kill("SIGKILL"); } catch (e) {}
      await sleep(1500);
    }
  }

  const target = await waitForJson(
    `http://127.0.0.1:${DEBUG}/json/new?${encodeURIComponent(ORIGIN + "/")}`,
    { method: "PUT" }
  );
  const { send, ws } = await connect(target.webSocketDebuggerUrl);
  await send("Page.enable");
  await send("Runtime.enable");
  await sleep(2000);

  const registered = await evaluate(
    send,
    `(async () => {
       const meta = document.querySelector('meta[name="mh-sw"]');
       const ver = document.querySelector('meta[name="mh-sw-version"]');
       let url = meta ? meta.content : "/sw.js";
       if (ver && ver.content) url += (url.includes("?") ? "&" : "?") + "v=" + encodeURIComponent(ver.content);
       const reg = await navigator.serviceWorker.register(url);
       await navigator.serviceWorker.ready;
       await new Promise(r => setTimeout(r, 1200));
       const keys = await caches.keys();
       const out = { url, scope: reg.scope, active: !!reg.active, controlled: !!navigator.serviceWorker.controller, caches: keys };
       for (const k of keys) out[k] = (await (await caches.open(k)).keys()).map(r => new URL(r.url).pathname).sort();
       return JSON.stringify(out);
     })()`
  );
  const reg = JSON.parse(registered);
  if (!reg.active || !reg.caches.length) {
    throw new Error("Service worker did not activate or open its cache");
  }
  console.log(
    "REGISTER  :", JSON.stringify({ url: reg.url, scope: reg.scope, active: reg.active, controlled: reg.controlled, caches: reg.caches })
  );

  // Warm one guide into the runtime cache, then let the background pass finish
  // so the whole site is cached from a single visit.
  await send("Page.navigate", { url: ORIGIN + "/guides/starter/how-stripchat-works/" });
  await sleep(2000);
  let warmed = false;
  for (let i = 0; i < 40; i++) {
    warmed = await evaluate(
      send,
      `(async()=>{const ks=await caches.keys();if(!ks.length)return false;const c=await caches.open(ks[0]);const keys=await c.keys();return keys.some(k=>k.url.endsWith("__precached__"))})()`
    );
    if (warmed) break;
    await sleep(500);
  }
  if (!warmed) {
    throw new Error("Service worker did not finish pre-caching the site");
  }

  // The warm-up must not spend bandwidth on paginated archives, the search
  // page, the 404/thanks shells or anything outside the site's reading pages.
  // (/offline/ is in the worker's core list on purpose, as the fallback.)
  const cachedPaths = JSON.parse(
    await evaluate(
      send,
      `(async()=>{const ks=await caches.keys();const c=await caches.open(ks[0]);return JSON.stringify((await c.keys()).map(k=>new URL(k.url).pathname))})()`
    )
  );
  const unwanted = cachedPaths.filter(
    (p) =>
      /(^|\/)page\/\d+\/?$/.test(p) ||
      /^\/(search|thanks)(\/|$)/.test(p) ||
      /(^|\/)404\.html$/.test(p)
  );
  console.log(
    "PRECACHE  :",
    cachedPaths.length + " entries",
    unwanted.length ? "UNEXPECTED " + JSON.stringify(unwanted) : "(none excluded pages cached)"
  );
  if (unwanted.length) {
    throw new Error(
      "Precache warm-up cached pages that should be skipped: " + unwanted.join(", ")
    );
  }

  // Cache keys stay canonical: pages use the bare path (no ?q= or utm
  // variants) and assets are stored without their ?v= build stamp.
  const queryKeys = JSON.parse(
    await evaluate(
      send,
      `(async()=>{const ks=await caches.keys();const c=await caches.open(ks[0]);return JSON.stringify((await c.keys()).map(k=>new URL(k.url)).filter(u=>u.search).map(u=>u.pathname+u.search))})()`
    )
  );
  console.log(
    "CACHE KEYS:",
    queryKeys.length ? "UNEXPECTED " + JSON.stringify(queryKeys) : "(no query-string keys)"
  );
  if (queryKeys.length) {
    throw new Error(
      "Cache contains query-string keys that should have been normalised: " +
        queryKeys.join(", ")
    );
  }

  // Hard offline: the origin is gone, not merely throttled.
  server.kill("SIGTERM");
  await sleep(800);

  // Never visited before this run: this is the proof that one visit warms the site.
  await send("Page.navigate", { url: ORIGIN + "/guides/advanced/retention-engineering/" });
  await sleep(2200);
  const warm = await evaluate(
    send,
    `document.title + " | " + ((document.querySelector("h1") || {}).textContent || "")`
  );
  console.log("OFFLINE WARM:", warm);
  if (!warm || !warm.includes("Retention")) {
    throw new Error("Offline warm page was not served by the service worker: " + warm);
  }

  await send("Page.navigate", { url: ORIGIN + "/guides/starter/how-stripchat-works/" });
  await sleep(2200);
  const hit = await evaluate(
    send,
    `document.title + " | " + ((document.querySelector("h1") || {}).textContent || "")`
  );
  console.log("OFFLINE HIT :", hit);
  if (!hit || !hit.includes("How Stripchat Works")) {
    throw new Error("Offline cached page was not served by the service worker: " + hit);
  }

  console.log("PWA check passed");
  ws.close();
  cleanup();
  process.exit(0);
})().catch((err) => {
  cleanup();
  console.error("FAILED:", err && err.message);
  process.exit(1);
});

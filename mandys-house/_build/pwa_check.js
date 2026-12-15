/* End-to-end PWA check: registers the service worker, warms a page,
   then kills the web server and verifies offline behaviour.
   Usage: node _build/pwa_check.js */

const { spawn } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const SITE = path.join(ROOT, "_site");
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

async function waitFor(url, options = {}, timeoutMs = 20000) {
  const deadline = Date.now() + timeoutMs;
  let lastError;
  while (Date.now() < deadline) {
    try {
      const response = await fetch(url, options);
      if (response.ok) return response;
      lastError = new Error(`HTTP ${response.status}`);
    } catch (err) {
      lastError = err;
    }
    await sleep(250);
  }
  throw new Error(
    `Timed out waiting for ${url}: ${lastError && lastError.message}`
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
  const chrome = spawn(
    CHROME,
    [
      "--headless=new",
      "--disable-gpu",
      "--no-sandbox",
      `--remote-debugging-port=${DEBUG}`,
      `--user-data-dir=${profile}`,
      "about:blank",
    ],
    { stdio: "ignore" }
  );

  cleanup = () => {
    try { server.kill("SIGTERM"); } catch (e) {}
    try { chrome.kill("SIGTERM"); } catch (e) {}
    try { fs.rmSync(profile, { recursive: true, force: true }); } catch (e) {}
  };

  await waitFor(`${ORIGIN}/`);
  await waitFor(`http://127.0.0.1:${DEBUG}/json/version`);

  const target = await (
    await waitFor(
      `http://127.0.0.1:${DEBUG}/json/new?${encodeURIComponent(ORIGIN + "/")}`,
      { method: "PUT" }
    )
  ).json();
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
  if (!warm || !warm.includes("Retention Engineering")) {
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

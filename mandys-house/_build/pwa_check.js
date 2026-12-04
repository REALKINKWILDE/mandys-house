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
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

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

  const cleanup = () => {
    try { server.kill("SIGTERM"); } catch (e) {}
    try { chrome.kill("SIGTERM"); } catch (e) {}
    try { fs.rmSync(profile, { recursive: true, force: true }); } catch (e) {}
  };

  await sleep(3000);

  const target = await (
    await fetch(`http://127.0.0.1:${DEBUG}/json/new?${encodeURIComponent(ORIGIN + "/")}`, {
      method: "PUT",
    })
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
  console.log("REGISTER  :", registered);

  // Warm one guide into the runtime cache, then let the background pass finish
  // so the whole site is cached from a single visit.
  await send("Page.navigate", { url: ORIGIN + "/guides/starter/how-stripchat-works/" });
  await sleep(2000);
  for (let i = 0; i < 40; i++) {
    const warmed = await evaluate(
      send,
      `(async()=>{const ks=await caches.keys();if(!ks.length)return false;const c=await caches.open(ks[0]);const keys=await c.keys();return keys.some(k=>k.url.endsWith("__precached__"))})()`
    );
    if (warmed) break;
    await sleep(500);
  }

  // Hard offline: the origin is gone, not merely throttled.
  server.kill("SIGTERM");
  await sleep(800);

  // Never visited before this run: this is the proof that one visit warms the site.
  await send("Page.navigate", { url: ORIGIN + "/guides/advanced/retention-engineering/" });
  await sleep(2200);
  console.log(
    "OFFLINE WARM:",
    await evaluate(send, `document.title + " | " + ((document.querySelector("h1") || {}).textContent || "")`)
  );

  await send("Page.navigate", { url: ORIGIN + "/guides/starter/how-stripchat-works/" });
  await sleep(2200);
  console.log(
    "OFFLINE HIT :",
    await evaluate(send, `document.title + " | " + ((document.querySelector("h1") || {}).textContent || "")`)
  );

  ws.close();
  cleanup();
  process.exit(0);
})().catch((err) => {
  console.error("FAILED:", err && err.message);
  process.exit(1);
});

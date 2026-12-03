/* Verify the auto-hiding header in a real browser.
   Usage: node _build/header_check.js */

const { spawn } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const SITE = path.join(ROOT, "_site");
const SHOTS = path.join(ROOT, "_build", "shots");
const PORT = 8150;
const DEBUG = 9350;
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

const STATE = `(() => {
  const h = document.querySelector(".site-header");
  const cs = getComputedStyle(h);
  return JSON.stringify({
    scrollY: Math.round(window.scrollY),
    hidden: h.classList.contains("is-hidden"),
    translate: cs.translate,
    shadow: cs.boxShadow.slice(0, 40),
    supportsScrollTimeline: CSS.supports("animation-timeline: scroll()")
  });
})()`;

(async () => {
  fs.mkdirSync(SHOTS, { recursive: true });
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), "mh-head-"));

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
      "--hide-scrollbars",
      `--remote-debugging-port=${DEBUG}`,
      `--user-data-dir=${profile}`,
      "--window-size=1280,860",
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
  await sleep(1500);

  console.log("top        :", await evaluate(send, STATE));

  const shot = async (name) => {
    const res = await send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(path.join(SHOTS, name), Buffer.from(res.data, "base64"));
  };

  // Scroll down far enough to hide.
  await evaluate(send, "window.scrollTo(0, 1400)");
  await sleep(600);
  console.log("down 1400  :", await evaluate(send, STATE));
  await shot("header-hidden.png");

  // Scroll up a little: it should come back.
  await evaluate(send, "window.scrollTo(0, 1100)");
  await sleep(600);
  console.log("up 1100    :", await evaluate(send, STATE));
  await shot("header-shown.png");

  // Reduced motion: the header must never move.
  await send("Emulation.setEmulatedMedia", {
    features: [{ name: "prefers-reduced-motion", value: "reduce" }],
  });
  await send("Page.reload");
  await sleep(1800);
  await evaluate(send, "window.scrollTo(0, 1600)");
  await sleep(700);
  console.log("reduced    :", await evaluate(send, STATE));

  ws.close();
  cleanup();
  process.exit(0);
})().catch((err) => {
  console.error("FAILED:", err && err.message);
  process.exit(1);
});

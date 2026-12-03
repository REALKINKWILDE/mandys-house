/* Mandy's House service worker.
   Core shell is precached; pages are network-first with a cache fallback;
   other same-origin assets are stale-while-revalidate.
   Version bump = new cache, old caches cleared on activate. */

const VERSION = "mh-v1";

const CORE = [
  "",
  "offline/",
  "assets/css/main.css",
  "assets/js/main.js",
  "assets/img/favicon.svg",
  "assets/icons/icon-192.png",
  "assets/icons/icon-512.png",
  "assets/icons/apple-touch-icon.png",
  "manifest.webmanifest",
  "favicon.ico",
];

const abs = (path) => new URL(path, self.registration.scope).href;

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(VERSION);
      await Promise.all(
        CORE.map(async (path) => {
          try {
            await cache.add(abs(path));
          } catch (error) {
            /* a single missing asset must not fail the install */
          }
        })
      );
      await self.skipWaiting();
    })()
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const keys = await caches.keys();
      await Promise.all(keys.filter((key) => key !== VERSION).map((key) => caches.delete(key)));
      await self.clients.claim();
    })()
  );
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET") return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith("/sw.js")) return;

  /* Navigations: fresh HTML when possible, cached page when offline. */
  if (request.mode === "navigate") {
    event.respondWith(
      (async () => {
        try {
          const response = await fetch(request);
          if (response && response.ok) {
            const cache = await caches.open(VERSION);
            cache.put(request, response.clone());
          }
          return response;
        } catch (error) {
          const cache = await caches.open(VERSION);
          const cached = await cache.match(request, { ignoreSearch: true });
          if (cached) return cached;
          const offline = await cache.match(abs("offline/"));
          if (offline) return offline;
          return new Response("<h1>Offline</h1>", {
            status: 503,
            headers: { "Content-Type": "text/html; charset=utf-8" },
          });
        }
      })()
    );
    return;
  }

  /* Assets: serve from cache, refresh in the background. */
  event.respondWith(
    (async () => {
      const cache = await caches.open(VERSION);
      const cached = await cache.match(request);

      const network = fetch(request)
        .then((response) => {
          if (response && response.ok && response.type === "basic") {
            cache.put(request, response.clone());
          }
          return response;
        })
        .catch(() => null);

      if (cached) return cached;
      const fresh = await network;
      if (fresh) return fresh;
      return new Response("", { status: 504, statusText: "Offline" });
    })()
  );
});

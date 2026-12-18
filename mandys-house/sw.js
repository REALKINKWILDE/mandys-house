/* Mandy's House service worker.
   The core shell is precached on install. After the first visit the page sends
   PRECACHE, and the worker warms the offline set from `/precache.json` (the
   guide curriculum, reference pages, tools, topic hubs and newest journal
   posts), so one visit is enough to use those offline. Pages are
   network-first with a cache fallback; other same-origin assets are
   stale-while-revalidate, so an article or image outside the set is cached
   the first time it is read.

   The cache name is derived from the `v` query parameter that main.js appends
   to the registration URL. A new deploy means a new URL, which makes the
   browser install this worker again, open a fresh cache and drop the old one.
   It does not activate straight away: the page shows a "new version" prompt and
   only then sends SKIP_WAITING, so nobody loses what they were reading. */

const BUILD = new URL(self.location.href).searchParams.get("v") || "";
const VERSION = "mh-" + (BUILD || "dev");

const CORE = [
  "",
  "offline/",
  "assets/css/main.css",
  "assets/js/main.js",
  "assets/img/favicon.svg",
  "assets/img/favicon-dark.svg",
  "assets/icons/icon-192.png",
  "assets/icons/icon-512.png",
  "assets/icons/apple-touch-icon.png",
  "manifest.webmanifest",
  "favicon.ico",
];

const abs = (path) => new URL(path, self.registration.scope).href;

/* Asset URLs carry a `?v=<build>` query so a new deploy busts the HTTP cache.
   Assets are stored under the bare path so the install and warm-up steps can
   share keys with page requests. The build stamp is still checked before a
   cache hit: while an old worker is finishing its last page views after a
   deploy, a request for `main.css?v=NEW` must not be answered from the old
   cache just because `ignoreSearch` would ignore the new hash. */
const bare = (url) => url.origin + url.pathname;

const staleAsset = (url) => {
  const requested = url.searchParams.get("v");
  return Boolean(requested && requested !== BUILD);
};

/* Written once the warm-up finishes, so a returning visitor does not re-walk
   the whole manifest on every page view. */
const WARMED = abs("__precached__");
const MANIFEST = abs("precache.json");

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(VERSION);
      await Promise.all(
        CORE.map(async (path) => {
          try {
            /* no-store: a new worker must not precache the previous deploy's
               CSS/JS from the HTTP cache. This is the difference between an
               update that looks applied and one that is applied. */
            const response = await fetch(abs(path), { cache: "no-store" });
            if (response && response.ok) await cache.put(abs(path), response);
          } catch (error) {
            /* a single missing asset must not fail the install */
          }
        })
      );
      /* No skipWaiting here: an update waits until the page asks for it. */
    })()
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const keys = await caches.keys();
      await Promise.all(
        keys
          .filter((key) => key.startsWith("mh-") && key !== VERSION)
          .map((key) => caches.delete(key))
      );
      await self.clients.claim();
    })()
  );
});

/* ── background warm-up ────────────────────────────────────────────────────
   Fetches everything in precache.json that is not already cached. Pages come
   first because they are what "works offline" means; images follow. Small
   batches keep the connection and the worker alive without blocking anything. */

async function fill(cache, paths, batch) {
  let index = 0;
  const worker = async () => {
    while (index < paths.length) {
      const path = paths[index++];
      const url = abs(path);
      try {
        if (await cache.match(url, { ignoreSearch: true })) continue;
        const response = await fetch(url, { cache: "no-store" });
        if (response && response.ok) await cache.put(url, response);
      } catch (error) {
        /* offline mid-warm: whatever is left is picked up next visit */
      }
    }
  };
  await Promise.all(Array.from({ length: batch }, worker));
}

/* Pages that are never worth warming: paginated archives, the search page,
   the 404/thanks shells and the offline fallback (which the install step
   already caches, and which this worker serves itself). `precache.json` no
   longer lists them, but a manifest cached by an older worker might. */
const SKIP_WARM = /(?:^|\/)page\/\d+\/?$|^(?:search|thanks|offline)\/?$|^404\.html$/;

const warmable = (paths) =>
  (paths || []).filter((path) => {
    const clean = String(path).split(/[?#]/)[0];
    return !SKIP_WARM.test(clean);
  });

async function warm() {
  const cache = await caches.open(VERSION);
  if (await cache.match(WARMED)) return;

  let manifest;
  try {
    const response = await fetch(MANIFEST, { cache: "no-store" });
    if (!response.ok) return;
    manifest = await response.json();
  } catch (error) {
    return;
  }

  await fill(cache, warmable(manifest.pages), 4);
  await fill(cache, warmable(manifest.assets), 3);

  if (await cache.match(WARMED)) return;
  await cache.put(WARMED, new Response("ok", { status: 200 }));
}

/* The page sends this when the reader clicks "Refresh" on the update banner,
   and PRECACHE once the worker is ready. */
self.addEventListener("message", (event) => {
  if (!event.data) return;
  if (event.data.type === "SKIP_WAITING") {
    event.waitUntil(self.skipWaiting());
  }
  if (event.data.type === "PRECACHE") {
    event.waitUntil(warm());
  }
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
          const response = await fetch(request, { cache: "reload" });
          if (response && response.ok && response.type === "basic") {
            const copy = response.clone();
            const key = bare(url);
            const cacheable = !/^\/(?:search|thanks|offline)(?:\/|$)/.test(url.pathname);
            event.waitUntil(
              cacheable
                ? caches
                    .open(VERSION)
                    .then((cache) => cache.put(key, copy))
                    .catch(() => {})
                : Promise.resolve()
            );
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

  /* Assets: serve from cache, refresh in the background. A request carrying a
     newer build stamp than this worker bypasses the cache so a deploy is not
     answered with the previous CSS/JS; it still falls back to the cached copy
     only when the network is unreachable. */
  event.respondWith(
    (async () => {
      const cache = await caches.open(VERSION);

      if (staleAsset(url)) {
        try {
          const fresh = await fetch(request, { cache: "no-store" });
          if (fresh) return fresh;
        } catch (error) {
          /* offline: fall through to the cached copy below */
        }
        const fallback = await cache.match(bare(url));
        if (fallback) return fallback;
        return new Response("", { status: 504, statusText: "Offline" });
      }

      const cached = await cache.match(request, { ignoreSearch: true });

      const network = fetch(request, { cache: "no-cache" })
        .then((response) => {
          if (response && response.ok && response.type === "basic") {
            const copy = response.clone();
            cache.put(bare(url), copy).catch(() => {});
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

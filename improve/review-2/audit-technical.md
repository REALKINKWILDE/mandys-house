# Mandy's House — Review 2: technical, accessibility, performance & resilience audit

**Date:** 17 December 2026 (UTC)
**Scope:** whole site (`https://mandys.house` + `mandys-house/` source). Read-only audit — no site or source files were modified.
**Live build at time of audit:** commit `a8492dc` ("Remove repeated guide counts and fix the guides page summary", 17 Dec 2026 13:54 UTC). The build was moving while I worked (`_site` rebuilt at 13:36 and 13:46; `assets/css/main.css` live is 207,872 B, down from 223,085 B earlier the same afternoon). Anything marked *unverified* should be re-checked after the next deploy.
**Workspace:** `/Users/stephenbull/Desktop/mhc` (site source in `mandys-house/`, built output in `mandys-house/_site/`).

---

## 1. Method

| What | How |
| --- | --- |
| Accessibility | axe-core 4.10.3 injected into live pages over CDP (CSP bypassed for injection only). 11 URLs: `/`, `/guides/starter/how-stripchat-works/`, `/news/`, a journal post, `/tools/`, `/tools/tip-menu-builder/` (light **and** dark), `/tools/token-calculator/`, `/search/` (`?q=chargeback`, `?q=zzzzqqq`), `/resources/faq/`, `/contact/`, `/resources/tip-menu-templates/`. 390 px and 1280 px; home also in dark. |
| Behaviour | CDP: tab/focus inspection, tap-target and overflow measurement at 320/390/1280 px, keyboard mega-menu test, `aria-expanded`/`role` inspection, search interaction (results + zero state), Tip Menu builder add-item flow, mobile drawer open state, offline navigation, service-worker state, resource timings (`PerformanceResourceTiming`), `localStorage`/theme test. |
| Static | Python over all 248 built HTML files: heading order, landmarks, ids, alt text, `aria-*` references, labels, `style=` attributes, JSON-LD parse (0 invalid), canonical/title/description, sitemap coverage. All 252 unique outbound URLs status-checked (Chrome UA). CSS/JS/gzip sizes measured. |
| Reference | WCAG 2.2 AA/AAA, ARIA APG (disclosure, menu button), web.dev (LCP, CLS, font/CSS budgets), MDN (service worker Cache API, `content-visibility`). |

**Note on browser runs:** the browser was attached over CDP with a 5 s IPC timeout; pages that trigger the service-worker warm-up can block the main thread for several seconds, so all page scripts were run with long timeouts and the worker unregistered between tests. That blocking itself was measured and is reported (P1-3).

---

## 2. Measured snapshot

| Item | Value |
| --- | --- |
| Built HTML | 248 files. `sitemap.xml` index → 35 pages + 69 guides + 118 journal URLs = 222. |
| Home | 91,457 B raw / **18,957 B gzip**; 12 sub-resource requests; ≈ **250 KB** on the wire at 390 px (HTML 19 + CSS 37.5 + JS 13.5 + fonts 108.3 + hero AVIF 56.5 + icon 10.2 + manifest). |
| `assets/css/main.css` | 207,872 B built / **37,494 B gzip**; 14,567 source lines; 1,916 rule blocks; **8 `:root` blocks, 115 `@media` blocks, 426 selectors defined more than once**. Render-blocking. |
| `assets/css/reader.css` | 9,988 B / 2,362 B gzip — loaded on 242 of 248 pages. |
| JS | `main.js` 24,822 B / 8,248 gz; `reader.js` 19,094 B / 5,282 gz; `tools.js` 24,316 B / 6,010 gz; `resources.js` 7,057 B / 1,940 gz. All `defer`, all `?v=` versioned. |
| Fonts | Literata 85,780 B (preloaded, every page) + Atkinson 400 11,208 + 700 11,364 (preloaded 400 only) + 2 italics (12,068 / 12,284). Fonts = 108 KB of the home wire. |
| `/search/` | **288,771 B raw / 72,544 B gzip**, 177 `<li class="search__item">`, each carrying `data-body` (80 words) + `data-headings` + `data-sub`. |
| Offline precache | 236 pages + 177 assets = **21.0 MB decoded ≈ 9.6 MB gzip**, warmed in the background after first visit (skip only for `saveData`, 2g/3g, `deviceMemory < 4`). |
| axe | **0 violations on 10 of 11 URLs**, light and dark. 1 moderate on `/` (2 nodes): `landmark-complementary-is-top-level`. |
| Headings | Exactly one `<h1>` per page, 0 level jumps across all 248 files. |
| Images | 361 `<img>`: 34 with text alt, 327 `alt=""`, all with `width`/`height`; 40 AVIF/WebP/JPEG sets; all 40 AVIFs = 1.26 MB total. |
| Tables | 141 tables / 73 pages; single focusable scroller verified at 390 px (review-1 P0-1 fix holds). |
| Outbound links | 252 unique. 236 → HTTP 200. 15 → 403 and 1 → 406 to a scripted Chrome UA (Zendesk help-centre pages and a Stripchat profile — bot protection, **not** verified in a real browser; treat as unverified, not broken). Internal links: `_build/check_links.py` → all checks passed (0 broken, 0 dup ids). |
| Headers (live) | `cache-control: max-age=600` on everything, `vary: Accept-Encoding`, gzip on HTML/CSS/JS; **no** HSTS, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` or CSP header (meta CSP only). |

---

## 3. P0 — fix first

### P0-1. A saved theme that differs from the OS theme still downloads both image grades (review-1 P0-3, still open)

- **Where:** `_includes/picture.html:43` (`media_list` built from `prefers-color-scheme`), `assets/js/main.js:33-51` (`paintPictures()`), `_includes/head.html:10-18` (theme bootstrap sets `data-theme` only).
- **Why it is still wrong:** `<picture>` sources are selected from the OS media query at parse time. `data-theme` does not affect `@media (prefers-color-scheme)`. `paintPictures()` only runs after `main.js` (deferred) executes, i.e. after the browser has already requested the light frame.
- **Measured** (Chromium, `Emulation.setDeviceMetricsOverride` 390 px, OS scheme light, `localStorage["mh-theme"]="dark"`, fresh navigation to `/news/a-cheap-lighting-setup-that-looks-expensive/`):

  ```
  model-bw-mobile.avif       8,955 B   ← light frame, requested then discarded
  model-bw-mobile-dark.avif 10,989 B   ← dark frame, the one that paints
  icon-192.png              10,177 B
  ```

  Both frames are fetched: 45% of that image's bytes wasted, plus the wrong grade paints before the swap. On the home page the same thing happens to the hero: `heels-mobile.avif` 56,490 B + the dark twin. This is the most common returning-user state for anyone who has ever touched the toggle.
- **Fix (pick one):**
  1. Drop per-theme duplicates: ship one neutral frame per photo, do the dark grade in CSS (`filter`/tint); removes the second request and the flash entirely.
  2. Or emit the `<picture>` sources from an inline head script that reads `mh-theme` synchronously before the parser reaches the pictures (e.g. rewrite the `media`/`srcset` attributes there instead of in the deferred `main.js`). Do not rely on `paintPictures()`.
- **Verify after:** `performance.getEntriesByType('resource')` on a cold article page with `mh-theme=dark` + OS light should list **one** image frame.

---

## 4. P1 — fix next

### P1-1. The offline page links to `/search/`, which is deliberately not precached

- **Where:** `offline/index.html:37` links `/search/` under "Try first". `_plugins/precache.rb:29` excludes `search/` (`SKIP_PAGE_PREFIXES`), and `sw.js:106` repeats the exclusion (`SKIP_WARM = /(?:^|\/)page\/\d+\/?$|^(?:search|thanks|offline)\/?$|^404\.html$/`). Live `precache.json`: 236 pages, `search/` absent.
- **Evidence:** a reader who warms the site on first visit and then taps "Search the site" offline gets the offline fallback again (navigation → `fetch` fails → `cache.match` misses → `abs("offline/")`). I confirmed offline navigation to `/search/` only worked in a browser that already had `/search/` in its HTTP/SW cache from an earlier online visit; with a cold warm it is not there.
- **Fix:** either drop the Search link from `/offline/` (and from any other offline-rendered CTA), or cache `/search/` (cost: +72.5 KB gzip, see P1-2) — or add a 3-line note on the offline page: "Search needs a connection."

### P1-2. `/search/` is a 289 KB / 72.5 KB-gzip page with 177 results inlined — on every visit

- **Where:** `_layouts/search.html:248-350+` renders one `<li>` per guide, guide-track entry and post. Each `<li>` carries `data-body` = `content | strip_html | truncatewords: 80` plus `data-headings` plus `data-sub` and the visible title/meta/desc. Example attributes at `_layouts/search.html:262-266`, `:292-297`, `:321-326`.
- **Evidence:** `curl https://mandys.house/search/` → 288,771 B raw, 72,544 B gzip; 177 `.search__item` nodes in the DOM at `?q=chargeback` (only 3 visible). That is ~1.6 KB per result in the HTML, on a page that is `noindex` and is never precached. For comparison `/news/` is 15,892 B gzip and home is 18,957 B gzip.
- **Fix:**
  - Render only the first N hits (or none) in HTML and fetch a compact JSON index on first input; keep a short `<noscript>` list of titles + links (the no-JS fallback does not need 80-word excerpts).
  - If the index must stay inline, keep excerpts only (drop `data-headings`/`data-sub` duplication) and remove the duplicate visible `search__desc` where `data-body` already covers it.
  - Target: `/search/` under 25 KB gzip.

### P1-3. Offline warm-up balloons to 21 MB decoded / 9.6 MB gzip after a single visit

- **Where:** `_plugins/precache.rb:53-93` (adds every built HTML page except pagination/search/404/thanks/offline, plus every `.css .js .webmanifest .svg .png .ico .woff2` under `assets/`), `sw.js:83-99` (`fill`, batch 4 pages then 3 assets), `sw.js:114-140` (`warm`), triggered from `assets/js/main.js:1458-1476` unless `saveData`, `2g/3g` or `deviceMemory < 4`.
- **Evidence (live `precache.json`):** 236 pages = 14.7 MB raw → 3.65 MB gzip; 177 assets = 6.3 MB → 5.98 MB gzip. Total **21.0 MB stored, 9.6 MB on the wire**, including 127 journal pages, 69 guide pages, all 40 image sets in three formats × four art-directed frames (`assets/images/lifestyle/*-dark/mobile/…`), 5 fonts, iOS icons and the two `-wide` frames. On a 4G desktop this runs in the background every fresh install; a 4 GB-RAM phone on 4G is *not* excluded (`deviceMemory` is unreliable on iOS, where it is undefined).
- **Side effect observed:** while the warm is running, the page's main thread and CDP were blocked long enough to time out 5-second evaluations — i.e. it competes with whatever the reader does next.
- **Fix:**
  - Cap the manifest: all guide pages + the newest 20 journal posts + `main.css`, `main.js`, `reader.js`, fonts, icons. Drop every `-wide`, `-dark`/`-mobile` sibling the warm will never need before a page is visited (the per-page fetch handler already caches those on demand).
  - If a full offline library is wanted, make it opt-in ("Save the site for offline" button on `/offline/` or the footer) rather than automatic.
  - Also skip when `navigator.connection.downlink` is low or `deviceMemory` is undefined on iOS (treat unknown as frugal).
  - Target: < 2 MB gzip for the automatic warm.

### P1-4. Two `<aside>` landmarks sit inside `<main>` on the home page (axe: `landmark-complementary-is-top-level`, moderate, 2 nodes: `.callout`, `.support-cta`)

- **Where:** `_layouts/home.html:191` → `<aside class="callout mt-xl">`; `_layouts/home.html:476` → `{% include support-cta.html %}` and `_includes/support-cta.html:1` → `<aside class="support-cta" aria-labelledby="support-cta-title">`. Both render inside `<main id="main">` (`_layouts/home.html:14`).
- **Evidence:** live axe on `/` (light 1280 and dark 390), 2 nodes; every other page tested is clean. Review-1 fixed the article/roundup asides (P0-2) but these two were missed.
- **Fix:** change both to `<div>` (CSS targets the class, so no style change) or `role="region"` with the existing `aria-labelledby`. Re-run axe on `/`.
- **Impact:** screen-reader landmark lists show a "complementary" region buried inside main; the accessibility statement claims an axe-clean run at A/AA/AAA.

### P1-5. Mega menus are now JavaScript-only, and the trigger cannot open them with a click

- **Where:** `assets/css/main.css:911-917` (the original `:hover`/`:focus-within` reveal) is overridden by `assets/css/main.css:14027-14040` (`/* Mega menu: JS-controlled intent delay; no instant CSS :hover open */`), which sets both `:hover` and `:focus-within` back to `opacity: 0; visibility: hidden; pointer-events: none;` and reveals only `.nav__item--mega.is-open:not(.mega-dismissed)`. `.is-open` is only ever set by `assets/js/main.js:196-247`; the hover path additionally waits for a `pointermove` (`main.js:189-236`).
- **Evidence (live):** with scripting disabled, hovering or focusing "Guides" / "Journal" / "Resources" / "About" never reveals the panel (the only visible-state rule needs `.is-open`). In Chromium at 1280 px, `trigger.focus()` → `aria-expanded="false"`, panel `visibility: hidden; opacity: 0`. Inside the JS path only `:focus-visible` opens it (`main.js:240-245`), so a pointer click on the trigger follows the `<a href>` and navigates away — a hybrid touch laptop (reports `hover:hover`) gets a visible caret that cannot be tapped open. `(hover: none) and (min-width: 62.0625rem)` hides `.mega` entirely on touch-only tablets.
- **Why P1:** the accessibility statement says "no component requires a pointer" and "Navigation … work with scripting disabled". Top-level links still reach the hub pages, so nothing is unreachable — but the menu itself now fails those two claims.
- **Fix:**
  - Restore a CSS-only fallback as the baseline, e.g. add `.nav__item--mega:focus-within > .mega { opacity: 1; visibility: visible; content-visibility: visible; pointer-events: auto }` *after* the override block, and keep `.mega-dismissed` as the Escape suppressor.
  - For touch/hybrid, either add a separate chevron `<button aria-expanded aria-controls>` that toggles `.is-open` on click, or open on `click` when `matchMedia('(hover: hover)').matches` is false.
  - Consider `@media (hover: none)` showing the panel on `:focus-within` instead of `display: none`.

### P1-6. `main.css` is a 208 KB monolith built by appending override passes

- **Where:** `assets/css/main.css` (14,567 lines). Token block at `:root` line 167; the mega override at 14027; a second "EDITORIAL COMPONENT PASS" at 14056 that re-declares `:root { --radius-card: 0 }` and restyles cards; a "controls: pill buttons, chips, search" pass at 10313; a "target size" block at 4558.
- **Evidence:** 1,916 rule blocks; **8 `:root` blocks; 115 `@media` blocks; 426 selectors declared more than once** (`.hero__title` ×14, `.hero__copy` ×12, `.hero` ×11, `.hero__media` ×9, `.site-footer` ×8, `.article__title` ×8, `.level-switch__item` ×8, `.chapter__aside` ×8, `.site-header` ×6, `.card__cat` ×6 …). 207,872 B / 37,494 B gzip, one render-blocking request on all 242 pages; 14 class selectors have no markup anywhere (P2-4). The cascade now depends on source order between appended passes — e.g. the mega rule at 911 is dead because of the one at 14029 (P1-5); a future editor editing line 911 will see no effect.
- **Fix:**
  - Fold each appended pass back into the component's original rule (delete the overridden duplicates), starting with `.hero*`, `.cover*`, `.site-header`, `.site-footer`, `.mega`, `.card*`.
  - Then split: inline the `@layer reset/tokens/base` + header/hero rules (~12–15 KB), load the rest with `<link rel="preload" as="style" onload>` or media-switch, and re-measure. Target < 120 KB raw / < 25 KB gzip before splitting.
  - Add a stylelint guard (e.g. `no-duplicate-selectors` at warning level, or a reported count in CI) so the file cannot silently grow a ninth pass.

### P1-7. First load is ≈ 250 KB on a 390 px phone, and 43% of it is fonts

- **Where:** `_includes/head.html:186-199` (preloads `atkinson-hyperlegible-400-normal.woff2` and `literata-var-normal.woff2`), `assets/css/main.css:115-165` (`@font-face`, Literata `font-weight: 400 700`, one variable file).
- **Evidence (live, 390 px, cold cache, SW unregistered):** 12 requests / 453,886 B decoded. On the wire: HTML 18,957 + `main.css` 37,494 + `reader.css` 2,362 + `main.js` 8,248 + `reader.js` 5,282 + Literata **85,780** + Atkinson 400 11,208 + Atkinson 700 11,364 + `heels-mobile.avif` 56,490 + `icon-192.png` 10,177 + manifest ≈ 2,021 + Umami (external). Literata alone is 34% of the page; the three fonts together are 108,352 B (43%).
- **Fix:**
  - Check whether the Literata file can be instanced to the weights/sizes actually used (400–700 + italic is already a range; drop the italic axis if only `em` accents use it) or subset to the glyphs in the content. `font-display: swap` is already set.
  - Do not preload Literata on pages whose first paint is the body face (all journal posts); preload only Atkinson 400, or drop both preloads and rely on `unicode-range` + local fallback metrics (`size-adjust`) to keep CLS at 0.
  - Re-measure LCP/FCP at 390 px Slow-4G after the change (review-1 saw FCP 1.38 s / LCP 2.33 s with the same assets).

---

## 5. P2 — polish, hygiene and "don't lose this"

### P2-1. CSP is meta-only and still allows `'unsafe-inline'` for scripts *and* styles
- `_includes/head.html:4-7`: `script-src 'self' 'unsafe-inline' https://cloud.umami.is; style-src 'self' 'unsafe-inline'`.
- Executable inline scripts: the head theme bootstrap (`_includes/head.html:10-18`, every page) and the TOC-band script (`_includes/toc.html:26-33`, guide/page layouts). Everything else inline is `application/ld+json` data (3–6 blocks per page, all parse — verified 0 invalid).
- Inline styles: **273 `style="text-align: right"` attributes across 10 pages** (`resources/tip-menu-templates/`, `guides/myclub/myclub-pricing-bundles-tests/`, `guides/myclub/myclub-payouts-fees/`, `guides/starter/tokens-pricing-tip-menu/`, `guides/intermediate/advanced-pricing/`, `guides/intermediate/fanclub-recurring-revenue/`, …). Replace with an `.align-end` utility in the `@layer utilities` block.
- **Order of work matters:** the head bootstrap removes the `no-js` class (`_includes/head.html:11`). If `script-src` is tightened without hashing that script, the class stays, and `.no-js` hides `.search__form`/`.search__filters` (`main.css:2992-2993`) and the theme toggle. Move the two inline scripts to `'sha256-…'` allow-list entries (compute after minification, or move the bootstrap to the top of `main.js` with `<script src>` in `<head>`, no `defer`) *then* drop `'unsafe-inline'`.
- `frame-ancestors`, `report-to`, `sandbox` are ignored in a meta CSP — see P2-2.

### P2-2. No security headers at the origin
- Live `curl -D-` on `/` returns only `server`, `content-type`, `last-modified`, `etag`, `expires`, `cache-control: max-age=600`, `vary`. No `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy` (only the meta tag `no-referrer`), `Permissions-Policy`, or header CSP. GitHub Pages cannot set custom headers; the only fixes are a proxy/CDN in front (Cloudflare rules / Netlify `_headers`) or a different host. Note this is a hosting limitation, not a code defect — flagging so it is not re-litigated.

### P2-3. The service worker's `ignoreSearch` match neutralises `?v=` for the one load after a deploy
- `sw.js:31-36` (`bare`) and `sw.js:188-208`: assets are stored under `origin + pathname` and matched with `{ignoreSearch: true}`. The comment explains the cache name already changes per build — true once the new worker is active. **But** the new worker only activates after the page is reloaded/closed (`skipWaiting` is only sent from the update banner, `sw.js:143-152`). In the window between the new HTML arriving (network-first, `sw.js:157-179`) and the new worker activating, the *old* worker answers `main.css?v=NEW` from the old cache (because `ignoreSearch` ignores the new hash) and revalidates in the background. Result: one page view with new markup + previous CSS/JS — exactly the mismatch `?v=` was added to prevent.
- **Fix:** drop `ignoreSearch` for asset requests (or match on the exact query) so a new `?v=` is a cache miss and fetches straight through; keep `ignoreSearch` only for the page cache. Cheap, and makes the versioning meaningful for SW clients.

### P2-4. Navigation cache entries are keyed by the full URL including query strings
- `sw.js:157-169`: `caches.open(VERSION).then(cache => cache.put(request, copy))` on every navigation. `/search/?q=tip+menu`, `/search/?q=payout`, `?utm_*` each create a permanent entry in the current build's cache (entries survive until the next deploy replaces `VERSION`). Bounded by the deploy cadence, but a search-heavy reader can accumulate hundreds of 289 KB copies. **Fix:** `cache.put(bare(url) + search-normalised?)` or skip caching when `url.search` is non-empty (or store under `url.pathname` only). Ties to P2-17's `start_url: "./?source=pwa"`, which adds one new entry per install.

### P2-5. 31 image variants declare `width`/`height` that do not match the file
- 360 `<img>` checked against real pixel dimensions (`sips`): 31 distinct `(src, declared w×h)` mismatches, e.g.
  - `model-red.jpg` declared `1400×1750` (0.80) but the file is `1400×1055` (1.33) — 13 pages + 12 listing pages at `1400×933`;
  - `model-bw.jpg` declared `1400×1750` but is `933×1400` (portrait → the declared ratio is 0.8 vs 0.67);
  - `model-studio.jpg` declared `1400×1750` but is `1400×932`;
  - `heels.jpg` declared `1100×1375` but is `880×1100`; `accessories.jpg` declared `900×1125` but is `900×1200`; `coffee.jpg` declared `900×1125` but is `750×1000`.
- No CLS today because every container sets `aspect-ratio` + `object-fit: cover` (32 `aspect-ratio` declarations in `main.css`). The attributes are used as a placeholder box, so wrong ratios slip through without a symptom — until a container loses its `aspect-ratio`. **Fix:** have `_includes/picture.html` (or a build step) read the real dimensions per `name` instead of trusting the `width`/`height` parameters passed by layouts.

### P2-6. Dead CSS left behind by removed components
- 14 class selectors have no matching class in any built page or JS: `.notice`, `.notice__badge`, `.notice__text` (the notice bar is disabled via `ui.notice: ""`), `.tip-card`, `.tip-card__blurb`, `.tip-card__go`, `.tip-card__name`, `.tip-grid`, `.plate__img`, `.people__badge`, `.site-footer__support`, `.org`, `.woff2`, `.lace`. Remove them with the P1-6 consolidation pass.

### P2-7. Spacing drifts off the 9-step scale: 139 distinct literal `rem` values
- `main.css` uses the `--space-*` tokens 435 times (good: `--space-s` ×165, `--space-m` ×128, `--space-l` ×84), but also 139 distinct literal rem values, including near-neighbours 0.3/0.35/0.4/0.5/0.6/0.75 rem, 1.25/1.5/1.75 rem, 2.25/2.5/2.75 rem. 398 `padding*` declarations. The scale is coherent on paper and leaky in practice. Either map the odd values onto the scale or add a lint rule for `padding`/`margin` literals outside `@layer tokens`/components.

### P2-8. Geometry: pill controls (999 px) against square cards and square inputs
- `--radius-control: 999px` (line 273) drives `.btn`, `.chip`, `.pager__step`, `.lightbox__tools`, `.lightbox__close`; `--radius-card: 0.75rem` (272) is reset to `0` by the editorial pass at line 14060; inputs are `border-radius: 0` (`main.css:3131`, `:10366-10373`). So buttons/chips are pills, cards/inputs square, and 12 older rules still say `border-radius: var(--radius-card)` (now 0). If "square inputs, buttons, cards" is the standard, `--radius-control` is the odd one out; if "pill actions, square surfaces" is intentional, note it in the CSS and delete the `--radius-card: 0.75rem` remnant so nobody re-enables rounded cards by accident.

### P2-9. `reader.css` and `reader.js` ship to all 242 pages
- `_includes/head.html:204-209` (reader.css) and `:226` (reader.js) are unconditional; the guide index JSON is only emitted for `reader_layouts` (`home,guide,guide-safety,level,safety-hub,safety-pathway,myclub-hub,guidebook`) plus `/guides/` (`head.html:214-222`). 2,362 + 5,282 = **7.6 KB gzip** per page on the other ~230 pages. reader.js guards on element presence, so nothing breaks; gate both on `page.layout` or on the presence of `[data-checklist]`/`[data-guide-index]`/`[data-read-progress]` in the build.

### P2-10. 327 of 361 images have `alt=""`, including article lead photos with no caption
- Card/listing media is correctly `aria-hidden="true"` + `alt=""` (`_includes/card.html:14-16`) and the accessibility statement documents that choice. But the article **lead** photo is also `alt=""` with no `<figcaption>`: `_site/news/a-30-minute-weekly-review-ritual/index.html` (`model-studio`, `alt="" width="1400" height="933" loading="eager" fetchpriority="high"`, layout `_layouts/post.html:75`). Decorative is defensible (the `<h1>` carries the meaning), but the statement says "meaningful photographs have descriptive alt text" — either give lead photos an alt/caption or add a line to `/accessibility/` that lead photography is deliberately decorative.

### P2-11. Live regions announce on every keystroke in the calculators
- `tools/tip-menu-builder/index.html:134` `<div class="tool-out" aria-live="polite">` (totals), `tools/token-calculator/index.html:62,86,130` (three regions), `tools/revenue-per-hour/index.html:133`. `assets/js/tools.js:143-145,259` re-render on `input`. Every character typed re-writes the live region, so a screen reader queues the whole total block per keystroke. **Fix:** keep the region for errors/status; move `aria-live` to a single short summary element updated on `change`/debounced (~400 ms) or announce only the value, not the label+note.

### P2-12. Copy buttons confirm only by changing their own label
- `assets/js/main.js:886-909`: `btn.textContent = "Copied"` for 1,600 ms, then restored. No `role="status"`/`aria-live`, and a changing accessible name on the focused button is inconsistently announced. Add an `sr-only` status node (or `aria-live="polite"` span) and set it to "Copied to clipboard".

### P2-13. Mega-menu trigger semantics: an `<a>` with `aria-expanded` that cannot be toggled
- `assets/js/main.js:189-247` sets `aria-controls`/`aria-expanded` on the `<a class="nav__link">`. Keyboard focus opens the panel (`:focus-visible`), Escape closes it and returns focus (`main.js:252-274`), which works — but the control's own activation (Enter/click) navigates, so the `aria-expanded` state on a link is never user-toggleable; screen-reader users are told "collapsed/expanded" for something they cannot expand. ARIA APG's disclosure pattern expects a `<button>`. Either move the `aria-expanded` + chevron onto a sibling `<button>` (leaving the `<a>` as the hub link) or drop `aria-expanded` and expose the panel as a navigation region. (See P1-5 for the click/touch case.)

### P2-14. Tables: 13 of 141 have header cells without `scope`
- `<th>` inside `<thead>` with no `scope` on 13 tables (e.g. `/news/`-family and guide tables such as the account-appeals table, record-keeping table, invoice-field table). Browsers infer column scope from `thead`, axe passes, so this is hardening: add `scope="col"` to `thead th` and `scope="row"` to row headers in the markdown/liquid that generates tables. Table wrappers carry unique `aria-label="Table N: Stage"` (`_plugins/table_wrap.rb`), verified on `/resources/tip-menu-templates/` — 6 wrappers, labels 1-6, single scroller each (358 px viewport / 802 px content).

### P2-15. Sitemaps: no `lastmod`; paginated listings indexable but absent from the sitemap
- `sitemap-pages.xml`, `sitemap-guides.xml`, `sitemap-journal.xml` emit `<loc>` only (222 URLs). Adding `<lastmod>` from `page.last_modified_at`/`site.time` helps re-crawl on a site that changes daily. `/news/page/2…10/` are `index, follow` (self-canonical, not `noindex`) but skipped by `precache.rb:30` and not listed in any sitemap; if they are meant to be crawled, add them (with `lastmod`); if not, put `noindex` on them. `sitemap-images.xml` is an empty `<urlset>` and is correctly not referenced while `_data/images.yml` is `[]`.

### P2-16. Title lengths: 57 pages over 60 characters, 8 over 65
- Longest: `/guides/myclub/` 89, `/guides/intermediate/disabled-and-chronically-ill-models/` 81, `/guides/intermediate/male-models-on-stripchat/` 75, `/guides/myclub/myclub-video-calls/` 71, `/guides/intermediate/goal-rewards-and-scripts/` 70. Shortest are fine (22–27 for `/search/`, `/privacy/`, `/updates/`, `/community/`, `/corrections/`). Trim the long ones; they are truncated in SERPs and dilute the title's front-loaded keywords.

### P2-17. One share image for all 250 pages, and manifest details
- `og:image` / `twitter:image` is always `https://mandys.house/assets/img/og.png` (1200×630, 124 KB PNG) — verified 250/250. Fine as a default brand card; consider per-hub/per-guide share images later (the 40 lifestyle photos are already there).
- `manifest.webmanifest`: `theme_color` `#ff2e88` does not match the `<meta name="theme-color">` values (`#fdf6fb` light / `#0b070c` dark, `_includes/head.html:77-78`); no `screenshots` (install prompt stays plain); `start_url: "./?source=pwa"` adds a query to every launch, which becomes a new navigation-cache key each time the URL differs (see P2-4). Shortcuts are relative ("guides/…") which resolves correctly against the manifest URL.

### P2-18. `font-weight: 600` on faces that only ship 400 and 700
- 9 selectors ask for 600 on `--font-mono` (system monospace) or body faces, e.g. `.about-band__kicker` (line 2340), `.lightbox__count` (9404), `.mega__kicker`/`.mega__feature-kicker` (13260), plus lines 13296, 13455, 13520, 13562, 14134 → synthetic bold. (`--weight-display: 600` on Literata is fine: it is declared `font-weight: 400 700`.) Map mono/body 600s to 700.

### P2-19. Print: the in-page TOC is not hidden
- The print block (`main.css:10997-11064`) hides header/footer/notice/to-top/progress/article aside/docs sidebar/pager/search form and re-colours tokens (`--ink-3`, `--line`, `--accent`, `--gold` — review-1 P1-10 fixed, verified). It does not hide `.toc--band` (`_includes/toc.html:19`, used by `guide.html:97`, `guide-myclub.html:51`, `guide-safety.html:80`, `page.html:88`), so guide printouts carry an open `<details>` list of every heading next to the headings. Add `.toc--band` to the hidden list in print. (`@page { margin }` lives only in `reader.css:373`; since reader.css is loaded site-wide it applies, but it is fragile if P2-9 gates it.)

### P2-20. `overflow-x: clip` on `html` and `body` can hide a real overflow regression
- `main.css:30,34` (reset layer) sets `overflow-x: clip` on `body` and `html`. Measured at 320 and 390 px on `/`, `/guides/starter/how-stripchat-works/`, `/tools/tip-menu-builder/`, `/resources/tip-menu-templates/`: **no clipped content** (scrollWidth equals clientWidth; the only elements past the viewport are inside the closed drawer, which is `content-visibility: hidden`). Keep the clip, but note that any future wide element (table, code block, long URL) will be silently cut instead of revealing itself; a `@supports` fallback or an overflow test in CI would catch it.

### P2-21. Skip link focus handling depends on JavaScript
- `assets/js/main.js:84-89` adds `tabindex="-1"` to `#main` at runtime. Good — verified. With JS off, no layout has `tabindex` on `<main>` (`_layouts/*.html`, 18 occurrences of `<main id="main">`), so in Safari the skip link scrolls but leaves focus on `<body>`. One-line fix: put `tabindex="-1"` on the `<main>` elements in the layouts (the JS already tolerates it: `if (skipTarget && !skipTarget.hasAttribute("tabindex"))`).

### P2-22. `aria-live` duplicated on the search status
- `_layouts/search.html:107` uses `role="status" aria-live="polite"`; `role="status"` already implies `aria-live="polite"`. Harmless; keep one. Search behaviour otherwise verified: `?q=chargeback` → "3 results for “chargeback”", filters expose `aria-pressed`, zero-result state shows the recovery list, all 177 items are `<li>` with `hidden` toggling and the URL is updated via `replaceState`.

---

## 6. Verified good (do not re-litigate; re-check only after the changes above)

- **axe**: 0 violations on `/guides/starter/how-stripchat-works/`, `/news/`, a journal post, `/tools/`, `/tools/tip-menu-builder/` (light + dark), `/tools/token-calculator/`, `/search/` (results and empty), `/resources/faq/`, `/contact/`, `/resources/tip-menu-templates/`, at 390 and 1280 px; dark theme clean on home/guide/tool/FAQ. Only home has the two asides (P1-4).
- **Headings/landmarks**: one `<h1>` and no skipped levels in every one of the 248 HTML files; static audit found 0 duplicate ids, 0 images without `alt` attribute, 0 unlabelled inputs, 0 buttons without an accessible name, 0 `aria-*` references pointing at missing ids, 0 iframes, 0 third-party scripts.
- **Tables**: the review-1 nested-scroller bug is fixed — live at 390 px each `.table-wrap` is the single scroller (`role="region"`, `tabindex="0"`, unique labels, `table` `display: table`, `overflow-x: visible`).
- **FAQ / glossary / resources**: `<details>` accordions, `role="status"` count ("Showing N of M answers"), expand/collapse, FAQ schema = 13 questions matching 13 visible items on `/resources/faq/` (8/8 on `/guides/myclub/`).
- **Search**: works without JS (all results listed; form hidden with explanation), instant filter with `role="search"`, labelled input, `aria-describedby` hint, `aria-controls`, `role="status"` live count, `aria-pressed` filter chips, deep link `?q=`, zero-result recovery. Weight only (P1-2).
- **Tools**: Tip Menu builder add/remove/template flow tested — rows have per-row `<label class="sr-only">`, `aria-describedby` guidance, `aria-label="Remove …"`, error `role="alert"`, status `role="status"`; "Added Test item." announced; 18 rows after add; no horizontal overflow at 390/320. Token calculator and revenue-per-hour labels/hints complete.
- **Contact form**: real `<label for>`, `required`, `maxlength`, `autocomplete`, `aria-describedby` hints, `method="POST"` to `api.web3forms.com` allow-listed in `form-action`, honeypot `hidden` + `tabindex="-1"`, no JS dependency, no CAPTCHA.
- **Theme**: inline head script avoids a chrome flash; toggle updates `aria-label` ("Switch to dark/light theme"), `theme-color` metas and pictures; `localStorage` holds only `mh-theme`; `color-scheme` + `light-dark()` tokens for both themes.
- **Mobile drawer**: opens as a full-screen native `<details>`; closed content is not exposed (`checkVisibility()` false, links not focusable); open panel is 390 px wide with 44 px min targets (no target under 24 px in the open state; the 5 px "Elsewhere" button I first measured was inside the closed, `content-visibility: hidden` panel); summary `aria-label` flips Open/Close menu (`main.js:115-118`).
- **Tap targets / reflow**: no control under 24×24 px on `/` at 390 px apart from the closed-drawer artefact; no horizontal page overflow at 320 or 390 px on home, a long guide, the Tip Menu builder and the tables page.
- **Redirects / 404 / robots**: `/guides` → 301 `/guides/`; `http://` → 301 `https://`; unknown URL → **HTTP 404** with the styled 404 page (`noindex`, search form, starter links); `robots.txt` allows all and points at `sitemap.xml`; canonical, title and description present on 100% of pages and self-consistent (the one "mismatch" was the root URL artefact of my parser); 18 noindex pages are the intended set (404, thanks, offline, search, content-ideas redirect, 7 future-dated categories, 6 category aliases).
- **Structured data**: all JSON-LD blocks parse (0 invalid); 3–6 blocks per page; Organization, Person, WebSite+SearchAction (home), WebPage/CollectionPage, BlogPosting (guides + posts), BreadcrumbList, ItemList, FAQPage; breadcrumb trails match the visible crumbs.
- **PWA**: manifest valid (name, id, scope, standalone + override, icons incl. maskable/monochrome, 4 shortcuts); SW registered with `?v=<sha>`, `updateViaCache: "none"`, cache name `mh-<sha>`, old caches pruned on activate, update prompt only when controlled; `SKIP_WAITING` path; navigation network-first → cache → `/offline/`. Offline fallback page is styled and `noindex`.
- **Images**: AVIF/WebP/JPEG per art-directed frame (mobile/desktop × light/dark) generated and present (`.avif` 1.26 MB for 40 frames); hero `loading="eager" fetchpriority="high"`, everything else `loading="lazy" decoding="async"`; `width`/`height` on all 361; CLS was 0 in review-1.
- **Caching/versioning**: CSS, JS and `sw.js` all carry `?v=<asset_version>` on the live site. (Review-1 P1-6 fixed for CSS/JS after the earlier build; the SW caveat is P2-3.)
- **Print**: header/footer/notice/asides/pager/search hidden, links expand to `(url)`, 11 pt body, `break-after: avoid` on headings, `break-inside: avoid` on steps/figures, print colour tokens corrected.
- **Reduced motion / forced colours**: global `prefers-reduced-motion` rules (14 occurrences) and `@media (forced-colors: active)` blocks (7) present; `prefers-contrast: more` block at 12329.
- **Build hygiene**: `check_links.py` → 248 pages, 0 broken links, 0 duplicate ids, 0 unrendered Liquid, 0 third-party assets, sitemap problems 0; no source maps, README or package.json in `_site`; `_site` HTML minified, CSS/JS minified.

---

## 7. Build-in-flux notes

- `_build/check_links.py` reported **4 broken links (2 unique)** at 13:31 and **passed** at 13:52: `/guides/intermediate/goal-progression/` and `/guides/intermediate/goal-rewards-and-scripts/`, both referenced from the in-progress `resources/goal-progression-templates/index.md` (lines 12, 15, 43, 45). The guides landed while I was auditing (guide count 61 → 69 in `sitemap-guides.xml`, then 0 broken). Re-run `python3 _build/check_links.py` after the next deploy to confirm.
- `main.css` shrank by 15 KB during the audit (223,085 → 207,872 B); unused class count fell from 84 (review-1) to 14. The numbers in this report are from the 207,872 B build.
- Precache counts and page weights moved between rebuilds (227→236 pages; `/search/` 320,750→288,771 B; home 116,064→91,457 B). Treat the exact sizes as ±10%, not as fixed facts.

---

## 8. Not verified / could not test

- Real screen readers (NVDA/JAWS/VoiceOver/TalkBack) — as the accessibility statement itself says.
- Live Lighthouse scores: no Lighthouse CLI available offline; performance is reported from resource timings, gzip byte counts and the review-1 throttled run. FCP/LCP after these changes should be re-measured.
- The 15 × 403 and 1 × 406 outbound links (Zendesk help centre, Stripchat profile) — bot protection to a scripted client; open them in a normal browser before treating them as broken.
- Full offline warm end-to-end (21 MB fetch) — I verified install/activate/control, the offline fallback path and the manifest contents, not the complete warm in one session; `_build/pwa_check.js` is the project's own check.

---

## 9. Appendix — reproduction

```bash
# sizes that matter (live)
for u in / /assets/css/main.css /assets/css/reader.css /assets/js/main.js /assets/js/reader.js /search/ /news/; do
  printf "%-28s gz=%s raw=%s\n" "$u" \
    "$(curl -s -H 'Accept-Encoding: gzip' -o /dev/null -w '%{size_download}' https://mandys.house$u)" \
    "$(curl -s -o /dev/null -w '%{size_download}' https://mandys.house$u)"
done

# headers
curl -sS -D- -o /dev/null https://mandys.house/ | grep -iE 'cache-control|strict-transport|x-frame|x-content-type|referrer-policy|permissions-policy|content-security'

# precache contents
curl -s https://mandys.house/precache.json | python3 -c 'import json,sys; d=json.load(sys.stdin); print(len(d["pages"]), len(d["assets"]), "search/" in d["pages"])'

# internal checks
python3 _build/check_links.py

# css bloat
grep -o '\.[a-zA-Z][a-zA-Z0-9_-]\{2,\}' mandys-house/_site/assets/css/main.css | sort -u | wc -l
grep -c ':root {' mandys-house/assets/css/main.css

# theme/image double-fetch (DevTools console, OS light, localStorage mh-theme=dark, cold article)
# performance.getEntriesByType('resource').filter(r=>/\.(jpg|webp|avif)$/.test(r.name)).map(r=>r.name.split('/').pop())
```

**Key line references:** `_includes/head.html:4-18` (CSP + theme bootstrap), `:203-209`, `:226` (CSS/JS includes), `_includes/picture.html:43` (media list), `_layouts/home.html:14,191,476`, `_includes/support-cta.html:1`, `_plugins/precache.rb:27-30`, `sw.js:31-36,106,114-140,157-208`, `assets/js/main.js:33-51,84-89,189-274,886-909,1458-1476`, `assets/css/main.css:30-34,911-917,10997-11064,14027-14040,14056-14061`, `_layouts/search.html:107,248-350`, `offline/index.html:37`.

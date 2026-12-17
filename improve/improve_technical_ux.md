# Mandy’s House — technical, performance, accessibility, mobile, privacy & resilience audit

**Target:** https://mandys.house (source: `/Users/stephenbull/Desktop/mhc/mandys-house`, Jekyll + npm build, deployed to GitHub Pages by `.github/workflows/pages.yml`)
**Mode:** read-only. No repo files were edited, no form was submitted, no deploy/build was run against the repo.
**Date:** 17 December 2026

## 1. Method

| What | How |
|---|---|
| Static review | Read `_site` (built output, 369 files), `_config.yml`, `package.json`, `_layouts/*`, `_includes/*`, `_plugins/*`, `_build/*`, `assets/css/main.css` (15,560 lines), `assets/js/main.js`, `sw.js`, `manifest.webmanifest` |
| Build gates | `python3 _build/check_links.py` (223 pages: 0 broken links, 0 duplicate ids, 0 unrendered Liquid, 0 third-party assets), `node _build/pwa_check.js` (passes) |
| Live probes | Chrome 143 via CDP: mobile 390×844 @3x, 320×640 @2x, desktop 1280×900; cold cache; Slow-4G throttle (1.6 Mbps / 150 ms); offline emulation; script-disabled emulation; keyboard event dispatch; service worker cache inspection |
| Accessibility | axe-core 4.11.0 injected by `Runtime.evaluate` across 27 pages (light + dark). Lighthouse CLI was not installed, so Core Web Vitals were measured with PerformanceObserver/CDP (FCP, LCP element, CLS, long tasks, TTFB) and equivalent DOM checks |
| Network/headers | `curl -I` against live origin, runtime `performance.getEntriesByType('resource')` |

**Caveat:** the local `_site` was built with `mh-sw-version=ca5f7e1` (git HEAD is `e24b7f9`); `precache.json` on live and locally list the same 223 pages / 88 assets, and all structural findings below were reproduced against the live origin.

## 2. Measured numbers

| Metric | Value |
|---|---|
| `assets/css/main.css` | 360,030 B source (15,560 lines) → 222,991 B minified → **38,751 B gzip** (live transfer 40,164 B). One render-blocking stylesheet, no critical-CSS split |
| CSS class selectors | 614 distinct; **84 (14%) never used** in any built page, including the whole `.slider*` component (CSS lines 1818–1940, 5094–5200) and `guide-row*`, `hero__inset`, `bento--journal`, `lace`, `manifesto*`… |
| `assets/js/main.js` | 43,603 B source → 19,536 B min → **6,476 B gzip**; deferred (non-blocking) |
| Fonts | 5 woff2, self-hosted: Atkinson 400/700 + italics (11–12 KB each) and Literata var (85,780 B). 2 preloads (Atkinson 400-normal + Literata) with `crossorigin`; `font-display: swap`; latin `unicode-range` |
| HTML weight | home 67,063 B (15.2 KB gzip); median page 14,168 B gzip; largest `/search/` 140,482 B (29.6 KB gzip); 223 pages = 12.45 MB raw / 3.11 MB gzip |
| Images | 40 lifestyle JPEGs = 2.34 MB (`heels-wide.jpg` 147 KB, `heels.jpg` 129 KB, `accessories.jpg` 118 KB, `heels-mobile.jpg` 99.5 KB). No WebP/AVIF. All 361 site-wide `<img>` have `alt`; all have `width`/`height`; all but hero `loading="lazy"` |
| Requests (home, cold) | 15 total; only third-party hosts: `cloud.umami.is/script.js` and `gateway.umami.is/api/send` — the allow-listed pair. Console errors: 0 on every page tested |
| CWV, home, mobile Slow-4G, cold, SW removed | TTFB 158 ms, **FCP 1.38 s, LCP 2.33 s** (hero `IMG` with `loading=eager fetchpriority=high`), **CLS 0**, load 2.24 s, TBT 0 ms |
| CWV, article, mobile Slow-4G | FCP 176 ms, LCP 176 ms (`H1`), CLS 0; TBT 0 |
| Unthrottled / warm | FCP 140–684 ms, LCP 140–684 ms, CLS 0 on home, guide, post, search |
| Axe (27 pages, light + dark) | **0 violations on 24 pages**; 3 pages with findings (below) |
| Headings (all 223 pages) | exactly one `<h1>` per page, **0 heading-level jumps** |
| Tables | 96 tables on 73 pages; **68 tables on 54 pages have ≥3 columns and overflow at 390 px** |
| Mobile | no horizontal page overflow at 320 px (home, guide w/ tables, post, search, guidebook); header/footer controls measured 44×44 px; inputs 16.29 px font (no iOS zoom), 46–52 px tall |
| PWA / SW | registers `/sw.js?v=<sha>` on `load` with `updateViaCache:"none"`; cache `mh-<sha>`; 11 core files precached; **312 entries** after warm (223 pages + 88 assets + marker); `pwa_check.js`: REGISTER → OFFLINE WARM → OFFLINE HIT → **PWA check passed** |
| Precache cost | 223 pages = 12.45 MB raw / 3.11 MB gzip + 88 assets = 3.19 MB → **≈15.6 MB decoded, ≈6.3 MB on the wire** for a first-time visitor (skipped only for `saveData` or `2g`) |
| Storage | `document.cookie` empty; `localStorage` keys: `mh-theme` only (analytics claim holds). Theme toggle persists and survives reload |
| HTTP headers (live) | `cache-control: max-age=600` on HTML, CSS, JS and `sw.js`; `server: GitHub.com`; no HSTS, no `X-Content-Type-Options`, no header CSP (meta CSP only) |

## 3. P0 — defects to fix

### P0-1. Mobile tables scroll inside another scroll container, and the inner scroller is not keyboard-focusable
- **Severity:** high (axe **serious** `scrollable-region-focusable`; mobile UX break)
- **Where:** `assets/css/main.css:2452-2458` (`.prose table { display:block; overflow-x:auto; width:max-content; min-width:100% }` inside `@media (max-width: 47.99rem)`) stacked on `assets/css/main.css:4067-4110` (`.table-wrap { overflow-x:auto }` + `min-width: 26rem/34rem`). Wrapper is generated by `_plugins/table_wrap.rb:27` (`role="region" tabindex="0"`).
- **Reproduced:** https://mandys.house/resources/tip-menu-templates/ at 390 px:
  - `.table-wrap`: clientWidth 358, scrollWidth 544, `overflow-x: auto`
  - child `<table>`: `display: block`, `overflow-x: auto`, clientWidth 544, **scrollWidth 798**
  - ⇒ two nested horizontal scrollers; the outer `tabindex="0"` region scrolls only 544 px and the focusable wrapper does not control the real scroller. Axe: `scrollable-region-focusable` on `div[data-cols="5"] > table`.
  - Scale: 68 of 96 tables have ≥3 columns (across 54 pages, out of 73 pages that contain tables), so this affects nearly every guide with data.
- **Fix:** stop `.prose table` turning tables into scroll blocks when they are already wrapped. Either change the selector at `main.css:2446/2453` to `.prose > table` (wrapped tables are no longer direct children) or add a reset after it:
  ```css
  .table-wrap table { display: table; overflow: visible; }
  ```
  Keep `min-width` on `.table-wrap[data-cols] table` so `.table-wrap` stays the single scroller. Then verify with axe (`scrollable-region-focusable`) and keyboard arrows on focus.

### P0-2. Article `<aside>` is a complementary landmark nested inside `<main>`
- **Severity:** high (axe **moderate** `landmark-complementary-is-top-level`, affects **110 pages**)
- **Where:** `_layouts/post.html:135` and `_layouts/roundup.html:56` — `<aside class="article__aside">` renders inside `<article>` inside `<main id="main">` (`post.html:6-7`, DOM chain confirmed: `ASIDE.article__aside > DIV.wrap > ARTICLE.article > MAIN`).
- **Reproduced:** https://mandys.house/news/handling-leaks-of-your-teasers/ and https://mandys.house/news/seasonal-content-ideas/ (light and dark). `grep -rl 'class="article__aside"' _site` → 110 files.
- **Impact:** screen-reader landmark lists get a "complementary" region buried in the main landmark; violates the HTML-AAM top-level rule and the page’s own "axe-tested" claim.
- **Fix:** make it a plain container (CSS targets the class, so no style change): `<div class="article__aside">…</div>` in both layouts. If a landmark is wanted, use `role="region"` with an `aria-labelledby` pointing at its first visible heading. Re-run axe on a post and a roundup.

### P0-3. Saved theme ≠ OS theme: every image is downloaded twice and the wrong grade flashes
- **Severity:** high (visual defect + wasted bandwidth on the most common returning-user state)
- **Where:** `_includes/picture.html:28-51` picks art direction from `prefers-color-scheme` (OS, evaluated at parse time). `assets/js/main.js:78-80` calls `paintPictures()` (`main.js:33-50`) only after the deferred script runs, rewriting `srcset`/`src` to the saved theme.
- **Reproduced** (system light, saved `mh-theme=dark`): 6 image requests on home, **303 KB** total — light `heels-mobile.jpg` 99.5 KB + `model-pink-mobile.jpg` 47.6 KB + `model-bw-mobile.jpg` 22.7 KB fetched, then discarded and replaced by dark variants (140.7 KB). **≈166 KB (55%) wasted**, and the light hero visibly paints on the dark page before the swap. With `main.js` blocked, the page stays on light images with dark chrome (`<html data-theme="dark">`, 7 images resolved light).
- **Affected:** anyone who used the theme toggle; also any saved-theme device whose OS is the opposite scheme.
- **Fix options (static hosting, pick one):**
  1. Drop per-theme duplicates: ship one neutral asset per photo and do the dark grade in CSS (`filter`/tint layer). Removes the second download and the flash entirely.
  2. If art direction must stay: inline a tiny script in `<head>`/top of `<body>` that reads `mh-theme` synchronously and rewrites the `<source media>`/`srcset` attributes before the parser reaches the `<picture>` elements (e.g. emit the sources from that script), so only one variant is ever requested.
  - Do not simply preload the desktop variant; that increases the duplicate cost.

## 4. P1 — improvements (fix next)

1. **Accessibility statement contains false claims** (`accessibility/index.md:33-35`, `:25`, `:66-70`).
   - "search … work with scripting disabled" is not true: `assets/css/main.css:3266-3269` hides `.search__form`/`.search__filters` under `.no-js`, and filtering is `assets/js/main.js:442-551` only. `_layouts/search.html:16-24` at least tells the truth ("Search needs JavaScript").
   - "the slideshow’s autoplay" is referenced at `:34-35` and `:45`, but no slideshow markup exists anywhere in `_site` (only orphan CSS `.slider*`).
   - "Tested with axe-core … Levels A, AA and AAA" — current axe run returns a serious and two moderate violations (P0-1, P0-2, P1-2).
   - Fix: reword the no-JS line to "browsing … works without JavaScript; search filtering needs JavaScript; the search page lists every page as a fallback", delete the slideshow reference, and date-stamp the test note.
2. **Search indexes metadata only, not body text.** `_layouts/search.html:72/90/104/116` build `data-search` from title + description + level + subtitle. Evidence: query "chargeback" → **1 result** (`/news/your-first-chargeback-scare-what-to-know/`), but 8 pages’ body text contains it, e.g. `/guides/advanced/legal-tax-compliance/` (3 occurrences), `/resources/glossary/` (3), `/resources/faq/` (1). Fix: append `content | strip_html | normalize_whitespace | truncatewords: 120` (or headings + first N words) to `data-search`, and/or support multi-word AND so "menu tip" matches "tip menu".
3. **Offline warm-up is far heavier than it needs to be.** `_plugins/precache.rb:36-55` adds every built HTML page; `sw.js:78-114` then fetches all of them on first visit unless `saveData`/`2g` (`assets/js/main.js:1123-1126`): 223 pages (12.45 MB raw, 3.11 MB gzip) + 88 assets (3.19 MB) ≈ **15.6 MB stored, ~6.3 MB wire** — including `/news/page/2…9/`, category pagination, `/search/` (140 KB), `/404.html`, `/thanks/`, `/offline/`. Fix: exclude `news/page/`, `*/page/*`, `404.html`, `thanks/`, `search/`; consider warming only guides + the 24 newest posts (or a "Save this site for offline" button), and also skip on `effectiveType` `3g`/`slow-2g` or `deviceMemory < 4`.
4. **One 223 KB stylesheet blocks first paint.** 39 KB gzip is survivable, but 15.5k lines with 84 unused class selectors (14%), a dead slider component and no critical split is the biggest remaining perf lever. Fix: delete dead rules; inline above-the-fold tokens/layout (roughly `@layer reset/tokens/base` + header/hero) and load the rest asynchronously or split by page type; target <120 KB raw. Re-measure FCP/LCP on Slow-4G afterwards.
5. **No modern image formats.** 40 JPEGs (2.34 MB); `heels-mobile.jpg` is 99.5 KB for a 760 px-wide frame, `heels-wide.jpg` 147 KB. `sharp` is already a devDependency. Fix: generate AVIF/WebP alongside JPEG and add `<source type="image/avif">`/`webp` to `_includes/picture.html`; expect 35–60% reduction on mobile.
6. **Assets are unhashed and GitHub Pages sends `max-age=600` for everything** (HTML, CSS, JS, fonts, images). The SW masks this for PWAs, but non-SW or mid-update visits can pair fresh HTML with 10-minute-old CSS/JS, and repeat visits re-validate. Fix: append the existing build stamp to asset URLs (`main.css?v={{ site.asset_version }}` — same value already used for `sw.js` at `_includes/head.html:159-165`), and accept 10 min on HTML.
7. **Duplicate region labels from table wrapping.** `_plugins/table_wrap.rb:17-23` labels each region with only the first `<th>`; on `/resources/tip-menu-templates/` axe `landmark-unique` (moderate) fires on two `Table: Stage` and three `Table: Activity` regions. Fix: include the preceding heading or an index (`Table 2: Activity`) so every `aria-label` is unique.
8. **CSP is meta-only and permits `'unsafe-inline'` for scripts and styles.** `_includes/head.html:4-7`. The only executable inline scripts site-wide are the head theme bootstrap (`head.html:10-18`, every page) and the optional TOC-band script (`_includes/toc.html:26-33`, 48 guide pages); everything else inline is `application/ld+json` data (2–3 blocks per page). No `<style>` blocks exist on site pages (only the standalone `/resources/content-ideas/` redirect page, which ships its own `default-src 'none'` policy), but there are **190 `style="text-align: right"` attributes across 5 pricing pages** (`resources/tip-menu-templates/`, the three tip-menu guides, `guides/myclub/myclub-payouts-fees/`). Fix: move the two inline scripts to a hash allow-list (`'sha256-…'`), replace `style="text-align:right"` with an `.align-end` class, then drop both `'unsafe-inline'` values. Note that `frame-ancestors`/`report-uri`/`sandbox` are ignored in meta CSP and cannot be set on GitHub Pages (clickjacking protection not enforceable without moving to a host that allows headers).
9. **Referrer policy contradicts the privacy page.** `_includes/head.html:3` sets `referrer: no-referrer`, so `document.referrer` is always empty and Umami’s payload `referrer` is always blank; `privacy/index.md:13` says it records "the page that referred you" (while `privacy/index.md:65` correctly says outbound links send no referrer). Fix: either use `strict-origin-when-cross-origin` (internal referrer recorded, external origin only) or change the policy text on line 13 to "no referrer is sent".
10. **Print styles leave screen colours in place.** `assets/css/main.css:11955+` resets `--bg/--surface/--ink/--ink-2` but not `--ink-3` (muted captions, footer text), `--line`, `--accent`, `--gold`; muted text prints as `#5c4053` on white and links keep accent colour. Add `--ink-3: #333; --line: #bbb; --accent: #000` inside the `@media print` token block. Everything else prints correctly (header/footer/notice/aside/pager/search form hidden, 11pt, URL after external links, break-avoid on headings/steps).
11. **Lightbox script is shipped to 217 pages but used on one, and serves desktop assets on phones.** `data-lightbox` exists only on `/about/stephen/`; the ~400 lines of zoom/pan/pinch code (`main.js:581-988`) are in the shared `assets/js/main.js` (part of the 19.5 KB min). `show()` (`main.js:746-758`) assigns the thumbnail’s `src` (e.g. `coffee-dark.jpg`), so a 390 px viewport downloads the desktop frame. Fix: load the lightbox module only on pages with `[data-gallery]` (or dynamic import), and prefer a large `srcset`/`currentSrc` from the thumbnail.
12. **Skip link works, but focus is not placed on `<main>`.** Verified in Chrome: Enter on "Skip to content" sets `#main`, `activeElement` becomes `BODY`, and the next Tab lands on the first link inside main (breadcrumb "Guides") — acceptable, but fragile in Safari/older AT. No layout has `tabindex="-1"` on `<main>`; `main.js:401-405` already applies the pattern to back-to-top. Fix: add `tabindex="-1"` to `<main id="main">` (or set it once in `main.js`) so the target is programmatically focusable.
13. **Font weights outside the loaded set.** The CSS uses `font-weight: 650` (22×), `600` (29×), `550` (3×), `500` (7×); Atkinson Hyperlegible ships only 400 and 700, so those are synthetic bold. Map body-face semibold rules to 700, or use Literata (variable 400–700) where a true 600/650 is intended.
14. **Dead artefacts.** `_site/sitemap-images.xml` is an empty `<urlset>` (no URLs, not referenced from `sitemap.xml`); `_site/redirects.json` is generated but nothing reads it (`grep` in `_build`, `_includes`, `_layouts`, `assets`, `sw.js` → no references). Remove the generator or wire them up.
15. **Search page weight.** 140 KB HTML / 29.6 KB gzip, 158 `<li>` with duplicated `data-search` strings, rendered in full on every visit and precached for offline. Consider a small JSON index fetched on first input, or rendering only results; the no-JS fallback list could be trimmed to titles + links.
16. **Security headers not available on GitHub Pages.** No HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy` header, `Permissions-Policy`, or header CSP; meta CSP covers the rest. Moving to Cloudflare Pages / Netlify / a CDN in front would unlock headers, `frame-ancestors`, hashed immutable caching, and real 301s for the five `redirect_from` category aliases (currently 200 + meta-refresh + `noindex`, which is acceptable but not ideal).

## 5. P2 — nice-to-have

- Add `aria-describedby` linking `#search-q` to the status/hint text; announce filter changes ("3 results, Journal") via the existing `role="status"`.
- `meta name="referrer"` also strips outbound referrers to partner/help links — intentional? Document it in the privacy page if so.
- Consider `Speculation Rules`/prefetch for in-site links; home already has 0 long tasks so this is purely navigational polish.
- `content-visibility: auto` on below-fold article sections/long lists could trim initial layout on the 70 KB guide pages.
- Cap or expire navigation entries written by `sw.js:141-150`; query-string URLs (`?q=`, `?utm_*`) each create a new cache key, so the cache grows without bound over time.
- Add `screenshots` to the manifest to enrich the install prompt (installability itself is already satisfied).
- `manifest.webmanifest` `theme_color` (#ff2e88) does not match the light/dark `theme-color` metas (#fdf6fb / #0b070c); consider matching the dark value.
- Print: add `@page { margin: 14mm }` and hide `.toc--band` when it duplicates the visible headings.
- iOS splash set: verify a portrait image exists for each device in `_data/splash.yml` that has a landscape one.
- `favicon.ico` is 3 KB and decodes to 16/32; fine. Icons all present for 192/512/maskable/monochrome.
- Remove the stale `document.currentScript` inline script in `_includes/toc.html:26-33` once the TOC band is CSS-only (or keep it and hash it — see P1-8).
- `data-progress` reading bar, scroll spy, ripple, header hide/show all guard on `prefers-reduced-motion`; no change needed.

## 6. Verified good (so these don’t get re-litigated)

- **Third-party isolation:** runtime requests on home = 15, all same-origin except `cloud.umami.is/script.js` and `gateway.umami.is/api/send`; CSP `connect-src` matches Umami’s real endpoint (`gateway.umami.is/api/send` confirmed from the script); no external fonts, images, iframes or CSS `url()`; no `@import`; all `target="_blank"` carry `rel="me noopener"`.
- **Privacy:** no cookies (`document.cookie` empty), `localStorage` only `mh-theme`, Umami production-only, Web3Forms disclosure and access-key handling documented, `form-action` allows exactly `api.web3forms.com`, honeypot present with `tabindex="-1"`, hidden fields carry `redirect: https://mandys.house/thanks/`.
- **PWA:** manifest valid (name, short_name, id, start_url, scope, standalone + display_override, 5 icons incl. maskable 192/512 + monochrome, 4 shortcuts); SW registration versioned by build SHA; `updateViaCache: "none"`; old caches pruned on activate; update banner only when a controller exists; `SKIP_WAITING` path; navigation network-first → cache (`ignoreSearch`) → `/offline/`; `pwa_check.js` passes register/warm/offline offline-hit.
- **Theme:** inline head script sets `data-theme` before first paint (no page-chrome flash); toggle updates label, `theme-color` metas and pictures; persists in `localStorage`; follows OS until the user chooses; icon-only button is 44×44 at 390 px.
- **Keyboard/focus:** `:focus-visible` 3 px outline + offset on all controls, `:focus:not(:focus-visible)` suppressed; mega menus get `aria-controls`/`aria-expanded`, open on keyboard focus, close on Escape without moving the pointer (WCAG 1.4.13); mobile drawer sets `inert` on main + footer, traps Tab, closes on Escape and returns focus, locks scroll (`html.drawer-open { overflow: hidden }`, wheel test: scrollY stays 0); lightbox is a native `<dialog>` (focus returns to trigger, Escape closes, captions + zoom live region).
- **No-JS:** content, mobile menu (`<details>`/`<summary>`), FAQ accordions all work; search form hidden with a `noscript` explanation and all 158 items listed; theme toggle hidden via `.no-js`.
- **Axe:** 0 violations on home, guides index, guide, guidebook, journal post, roundup hub, category, archive, news index, sitemap, FAQ, glossary, profile, contact, privacy, terms, accessibility, offline, search, 404, myclub/safety hubs, in both light and dark, at 390 and 1280 px.
- **Structure:** one `<h1>` and no heading jumps on all 223 pages; skip link first in DOM and visible on focus; `main`/`nav[aria-label]`/`footer` landmarks; breadcrumbs with `aria-current="page"`; TOC with `aria-current="location"`; table wrappers `role="region"` + `tabindex="0"` (the wrapper itself is right — P0-1 is the CSS collision).
- **Forms:** real `<label for>`, `required`, `maxlength`, `autocomplete`, hints wired by `aria-describedby`, inputs 16.29 px (no iOS zoom), 46–52 px tall, no CAPTCHA, no JS dependency.
- **Mobile:** no horizontal overflow at 320 px; header controls and footer nav links ≥44 px; 2-column tables fit; text scales via `clamp()`; viewport meta does not block zoom; swipe/close on lightbox handled with pointer events; images use `width`/`height` so CLS stayed 0.
- **404 & redirects:** `https://mandys.house/this-page-does-not-exist-xyz/` → HTTP 404 with the styled 404 page (noindex, search form, guide links); missing trailing slash → 301; category aliases → 200 meta-refresh + `noindex` + canonical; `check_links.py` reports 0 broken links, 0 duplicate ids, 0 unrendered Liquid, 0 third-party assets, sitemaps clean.
- **Build hygiene:** `_site` contains no source maps, README, package.json or markdown; HTML minified conservatively (no `<pre>`/`<textarea>` damage); CSS/JS minifiers refuse output that shrinks too far; ESLint/Stylelint/Prettier/markdownlint gates in CI; `check_links.py` enforces the third-party and font allow-lists.
- **Reduced motion / forced colours:** global `prefers-reduced-motion` rule disables transitions/animations; JS checks it for header hide, smooth scroll and ripple; `@media (forced-colors: active)` block present.
- **Fonts:** `font-display: swap`, self-hosted woff2, latin subset, correct `crossorigin` preloads, licences shipped in `assets/fonts/`.

## 7. Evidence appendix

```
# axe (live, 390px, light unless noted)
/                                   0 violations
/guides/                            0
/guides/starter/how-stripchat-works/ 0 (dark: 0)
/guidebook/                         0
/news/seasonal-content-ideas/       landmark-complementary-is-top-level (moderate) x1 (dark: same)
/news/handling-leaks-of-your-teasers/ same
/resources/tip-menu-templates/      scrollable-region-focusable (serious) x1; landmark-unique (moderate) x2
/search/ /contact/ /404.html /roundups/ /about/ /about/stephen/ /privacy/ /terms/ /accessibility/
/offline/ /thanks/ /sitemap/ /news/categories/ /news/archive/ /resources/faq/ /resources/glossary/
/news/category/safety-and-legal/ /guides/myclub/ /guides/staying-safe/   0 violations

# table measurement (390px, /resources/tip-menu-templates/)
wrap: clientWidth 358, scrollWidth 544, overflow-x auto, tabindex 0
table: display block, overflow-x auto, clientWidth 544, scrollWidth 798

# theme mismatch (system light, localStorage mh-theme=dark), home
data-theme=dark; prefers-color-scheme dark = false
img requests: heels-mobile 99,537B / model-pink-mobile 47,580B / model-bw-mobile 22,733B
           +  model-bw-mobile-dark 26,319B / heels-mobile-dark 70,898B / model-pink-mobile-dark 43,451B
total 303 KB, wasted 166 KB; main.js blocked -> 7 imgs stay light on dark chrome

# slow 4G (1.6 Mbps / 150ms), cold cache, SW removed
/  ttfb 158ms, fcp 1376ms, lcp 2328ms (IMG), cls 0, load 2238ms
/guides/starter/how-stripchat-works/  fcp 176ms, lcp 176ms (H1), cls 0
/search/  fcp 104ms (warm/sw), cls 0

# service worker
caches: {'mh-e24b7f9…': {count: 312, hasWarmed: True}}
_build/pwa_check.js: REGISTER → OFFLINE WARM → OFFLINE HIT → PWA check passed

# headers (live)
/            : HTTP/2 200, cache-control: max-age=600
main.css     : HTTP/2 200, cache-control: max-age=600, content-length 40164 (gzip)
sw.js        : HTTP/2 200, cache-control: max-age=600
no strict-transport-security / x-content-type-options observed
```

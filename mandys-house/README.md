# Mandy's House

A static site for **Mandy's House** — straight-talking, safety-first guides for people
starting out on Stripchat. Built with Jekyll 4 and deployed to GitHub Pages with GitHub
Actions.

- **62 in-depth guides**: 14 starter, 18 intermediate (10 core systems, 8 special situations), 8 advanced, 7 safety-track and 15 My.Club pathway guides
- **365 daily articles** plus **12 monthly roundups**
- **No JavaScript required** — everything readable and navigable without it
- Light/dark theme that follows the OS and can be overridden
- **Umami analytics with no cookies** in production; no ad trackers, no external fonts

---

## Quick start

```bash
# CI uses Ruby 3.3 and Node 24; package.json also allows Node 22.22+, 24.15+ or 26+
bundle install
npm install

npm start          # jekyll serve --livereload --future → http://127.0.0.1:4000
```

`npm start` includes `--future` so the scheduled articles are visible locally. Use
`npm run serve` for a build with production dates, or `npm run build` for a one-off build.

`npm run build` runs Jekyll, then **Autoprefixer** and the minifiers over the generated
assets. They produce `_site/assets/css/main.css` with the vendor prefixes the browserslist
targets still need, plus minified CSS, JavaScript and HTML. Editing CSS in
`assets/css/main.css` never adds prefixes by hand; targets live in `.browserslistrc` and the
plugin list in `postcss.config.js`. `npm run serve` skips the asset build (it is a dev loop
only) — use `npm run build` when you want to inspect what ships.

The site itself has **no runtime npm dependencies** — Node is only used for formatting,
linting and the asset build.

If you use a project site (username.github.io/**repo**), serve with the base path:

```bash
bundle exec jekyll serve --baseurl /repo-name
```

---

## Scripts, formatting and linting

| Command | Does |
|---|---|
| `npm start` | Serve with live reload and scheduled posts |
| `npm run serve` | Serve exactly what production would show |
| `npm run build` / `build:future` | One-off build into `_site/`, then Autoprefixer and minification |
| `npm run css:prefix` | Prefix `_site/assets/css/main.css` only |
| `npm run format` | Prettier across templates, JS, CSS, YAML, JSON |
| `npm run format:check` | Fail if anything is unformatted (CI) |
| `npm run lint` | ESLint + Stylelint + markdownlint + prose checks |
| `npm run check` | Format check → lint → build → link/HTML checks |
| `npm run content` | Regenerate in a temp dir; list drift and refuse to overwrite if it differs |
| `npm run content:write` | Accept the regeneration and replace `_posts/`, `_guides/`, category pages |
| `npm run content:check` | Read-only drift check used by CI |
| `npm run icons` / `npm run splash` | Rebuild favicons / iOS launch images |
| `npm run pwa` | End-to-end offline test in headless Chrome |

**Prettier** formats `.html` (via `@shopify/prettier-plugin-liquid`, so `{% %}` inside tags
is preserved), `.js`, `.css`, `.yml`, `.json`. It deliberately ignores `_posts/`,
`_guides/`, `news/category/` and generated `_data` files: those are produced by
`_build/migrate.py`, and formatting them would drift on every regeneration.

**ESLint** covers `assets/js/`, `sw.js` and the build helpers, with browser, service-worker
and Node globals scoped per file. `no-restricted-globals` stops `window`/`document` leaking
into the service worker.

**Stylelint** extends `stylelint-config-standard`. `no-descending-specificity` and a few
formatting rules are off because the CSS is organised in cascade layers, where source order
is not a reliable signal.

**markdownlint** runs over all 439 markdown files in `mandys-house/`. Line length, inline HTML and
heading-in-front-matter rules are off because the guides are long-form prose; structural
rules (blank lines around headings, lists, tables and fences) are on. `_build/migrate.py`
normalises that spacing, so regenerated content stays clean.

CI runs formatting, linting (including prose), `npm audit --audit-level=high`, the content
drift check and the build/audit gates on every pull request and push via `.github/workflows/pages.yml`.
`.editorconfig` keeps editors consistent (2-space, LF, final newline).

---

## Deploying to GitHub Pages

This repository is set up for **`REALKINKWILDE/mandys-house`** and serves
<https://mandys.house/>. The GitHub project URL
(<https://realkinkwilde.github.io/mandys-house/>) redirects to the custom domain.

1. Create the repository (public — Pages on a private repo needs a paid plan), then push
   this folder to `main` for the initial import. Ongoing changes go through a branch and a
   pull request.
2. `.github/workflows/pages.yml` **at the repository root** runs three gates: format/lint/audit/content drift →
   build + PWA/link/sitemap audit → deploy. Only `main` deploys; pull requests run the checks
   without publishing. `main` is branch-protected: a pull request is required (zero approvals),
   **Format and lint** and **Build and audit** are strict required checks, admin bypass is
   disabled, and force pushes and deletions are blocked. Direct pushes to `main` are rejected.
   The `github-pages` environment only allows `main`. Daily 06:17 UTC runs (retried at 12:17
   UTC) publish the next scheduled article.
3. Pages itself is enabled once with `build_type: workflow`, and the workflow keeps reading
   its settings from then on.

The workflow passes `--baseurl "${{ steps.pages.outputs.base_path }}"`, so the sub-path is
applied automatically — do **not** hard-code `baseurl` in `_config.yml`. With a custom domain
the base path is empty and the site serves from `/`; on a project site it is `/<repo>/`.
`manifest.webmanifest` and the service worker use path-relative URLs for the same reason, so
the PWA installs correctly in either position without a code change.

If you rename the repository, nothing needs editing: the base path comes from Pages.

### Indexing is on

`noindex_site: false` in `_config.yml` is the live setting: the site is open to search
engines, `robots.txt` allows all crawlers and points at `https://mandys.house/sitemap.xml`,
and `sitemap.xml` is split into page, guide and journal maps. The site is registered in
Google Search Console and Bing Webmaster Tools. Individual pages opt out with `noindex: true`
in front matter — currently only `/404.html`, `/offline/`, `/search/` and `/thanks/` — and category
pages with no published articles yet get `noindex` automatically until their first post
goes live. Setting `noindex_site: true` emits `<meta name="robots" content="noindex, nofollow">` on every page
and a `Disallow: /` `robots.txt` if the site ever needs to come down politely; the deploy
log reports the current state on every run.

### Launch checklist

| Thing | Where | What to change |
|---|---|---|
| Canonical origin | `_config.yml` → `url` | `https://mandys.house`. Canonical URLs, sitemaps, feeds, `robots.txt` and social cards all derive from it, so keep it in step with the custom domain. |
| Email address | `_data/contact.yml` → `email` | `info@mandys.house`. `stephen@mandys.house` is on the founder's profile in `_data/people.yml`; `admin@mandys.house` is the technical and abuse address and is not published. |
| Contact form | `_data/contact.yml` → `endpoint`, `hidden` | Web3Forms is live; submissions redirect to `/thanks/` and are disclosed on the privacy page. |
| Analytics | `_includes/head.html` + `_build/check_links.py` | Umami Cloud website id `90799533-6aeb-4262-988f-7703d130096c`; production-gated. `cloud.umami.is` is the allowlisted script host, `gateway.umami.is` the event endpoint in the CSP. Change the privacy policy and public copy with it. |
| Tip links | `_data/support.yml` | Replace the placeholder URLs, then set `placeholder: false`. |
| Custom domain | GitHub → Settings → Pages | The domain is set there, not by a `CNAME` file in this repo: the Pages action takes the base path from the deployment, so moving to `mandys.house` also empties the project-path prefix. |
| Repo description / topics | GitHub repo settings | Optional, but helps discoverability. |

Nothing else needs editing for a first deploy.

### Security

- **Headers via meta:** every normal page carries `<meta name="referrer" content="no-referrer">`
  and a Content-Security-Policy meta tag from `_includes/head.html`. The CSP restricts
  scripts, styles, fonts, images and connections to the site, allows the Web3Forms form
  endpoint and the production-only Umami analytics hosts (`cloud.umami.is` for the script,
  `gateway.umami.is` for analytics events), and blocks objects and frames. GitHub Pages
  cannot set custom HTTP headers, so `frame-ancestors`, HSTS, COOP and similar header-only
  controls are not available.
- **Analytics:** production pages load the Umami Cloud script
  (`cloud.umami.is/script.js`, website id `90799533-6aeb-4262-988f-7703d130096c`), which
  sends analytics events with no cookies to `gateway.umami.is`. The snippet in
  `_includes/head.html` is gated on
  `jekyll.environment == "production"`, so local builds and previews do not load it.
  `check_links.py` allowlists `cloud.umami.is` as the only third-party subresource host,
  and the privacy policy (dated 16 December 2026) describes what is recorded. It sets no
  cookies and writes nothing to local storage.
- **Forms:** the only external form submission is the contact form's POST to Web3Forms. Its
  `access_key` is public by design; the redirect target is fixed to `/thanks/`. Inputs have
  length limits and the form carries a honeypot.
- **Supply chain:** GitHub secret scanning and push protection are enabled (zero open
  alerts); Dependabot alerts and security updates are enabled; CI runs
  `npm audit --audit-level=high`, and Ruby gems are pinned in `Gemfile.lock`.
- **Workflows:** Actions are pinned to commit SHAs with job-scoped permissions. The Telegram
  workflow uses `persist-credentials: false`, scopes the GitHub token to its state-branch
  steps with `gh auth git-credential`, and redacts bot tokens from logged errors. Triage
  passes untrusted issue text through env variables only.
- **Research tooling:** `scrape_common.py` enforces HTTPS-only URLs/redirects with normal
  certificate verification; `scrape_lrb.py` fails closed on an expired certificate.

---

## How content is organised

### Guides — `_guides/<level>/<slug>.md`

```yaml
---
title: "How Stripchat Works (and What It Really Takes)"
level: starter          # starter | intermediate | advanced
order: 1                # position within the level
subtitle: "Read this before you create an account."
description: "One or two sentences used for SEO and listings."
reading_time: 3
---
```

Permalinks are `/guides/<level>/<slug>/`. Ordering, the sidebar, prev/next, the mega menu
and the level hubs are all driven by `level` + `order`. Add a file, and it appears
everywhere automatically.

A level can also split its sequence into named halves for display with `groups:` in
`_data/levels.yml` (`label`, `range`, `blurb`, `start`, `stop` — the inclusive order
range). Intermediate uses this for Core systems 01–10 and Special situations 11–18; the
split shows in the header mega menu (which then lists every guide in the level), the level
hub and the guidebook. Groups are presentational only: the level stays one sequence of 18
and no new `level` value is created.

### Safety track — `_guides/staying-safe/<pathway>/<slug>.md`

A parallel branch, deliberately outside the three levels so it never appears in the
curriculum views. Source files live in `cam-guides/safety/<pathway>/` and are migrated by
`_build/migrate.py` with their own front matter shape:

```yaml
---
title: "Doxxing, harassment and leaks: the first 48 hours"
track: safety                 # keeps it out of `where: 'level'` queries
pathway: online               # online | in-person
stage: intermediate           # starter | intermediate | advanced
order: 2                      # position within the pathway
subtitle: "..."
description: "..."
reading_time: 6
layout: guide-safety
---
```

Safety orders run 01–09 online and 01–07 in person (sixteen guides across the two pathways).
`_build/migrate.py` maps each pathway and order to a stage through `SAFETY_STAGES`, so a
new order needs an entry for its pathway before the source will validate.

Permalinks are `/guides/staying-safe/<pathway>/<slug>/`. The hub is
`/guides/staying-safe/` (`layout: safety-hub`), each branch has a page at
`/guides/staying-safe/<pathway>/` (`layout: safety-pathway`), and the two pathways are
defined in `_data/safety.yml`. Add a guide file and it appears in the hub, the pathway
page, the sidebar, prev/next, search and the guidebook.

### My.Club pathway — `_guides/myclub/<slug>.md`

A dedicated parallel pathway for the separate My.Club platform, outside the three levels.
Source files live in `cam-guides/myclub/` and are migrated by `_build/migrate.py` with its
own front matter shape:

```yaml
---
title: "What My.Club Is and How It Fits"
track: myclub                 # keeps it out of `where: 'level'` queries
pathway: myclub
order: 1                      # position within the pathway
subtitle: "..."
description: "..."
reading_time: 6
layout: guide-myclub
---
```

Permalinks are `/guides/myclub/<slug>/`. The hub is `/guides/myclub/`
(`layout: myclub-hub`), and pathway metadata lives in `_data/myclub.yml`. Add a guide file
and it appears in the hub, the sidebar, prev/next, search, the guidebook and the sitemap.

### Journal articles — `_posts/YYYY-MM-DD-slug.md`

```yaml
---
title: "The 7 profile fields that move StripScore most"
date: 2026-09-02
category: "Tips & Tricks"
category_slug: tips-and-tricks
description: "Used for SEO, cards and search."
reading_time: 2
layout: post
---
```

URLs are `/news/<slug>/`. The date in the filename also sets the publish date.

### Roundups — also `_posts/`, with `category: Roundup`

They use `layout: roundup`, a custom `permalink: /roundups/<theme>/`, and a
`highlights:` list in the front matter that the homepage and sidebar use.

### Categories

`_data/categories.yml` drives the topic lists, and one page + Atom feed per topic lives in
`news/category/<slug>/`. The canonical twelve names, slugs and subtitles live in
`_build/categories.py`; article front matter and `cam-news/tracker.json` must use those
names. `npm run content:check` fails if they disagree, if a category slug has no canonical
entry, or if a category page has drifted or disappeared. Regenerate the pages with
`npm run content:write` after changing a category.

---

## Scheduling: how the daily articles work

All 365 articles and 12 roundups exist as files, but they are **future-dated**:

- `_config.yml` sets `future: false`, so Jekyll only builds posts dated today or earlier.
- The workflow runs on **daily crons (`06:17 UTC`, retried `12:17 UTC`)** as well as on
  push, so a scheduled article goes live on its date without anyone touching the repo.
- To publish early, change the date in the filename and front matter — or run
  **Actions → Build and deploy → Run workflow** after removing the date from the queue.

At launch roughly three months are published and nine are queued. The homepage, news
index, category pages, sitemap and feeds all reflect only what is live.

---

## Design system

- **One stylesheet**, `assets/css/main.css`, ~15,000 lines, organised in CSS cascade layers
  (`reset → tokens → base → layout → components → utilities`). No Sass, no build step.
- **Colour** uses `light-dark()` with `color-scheme`, so light and dark are declared once
  and the OS preference is followed. `html[data-theme]` overrides it; the choice is saved
  in `localStorage`. Older browsers fall back to the light palette.
- **Type** is two self-hosted webfonts: Atkinson Hyperlegible for body text and UI, Literata
  for the serif and display role. Both are OFL, latin-subset, served from `assets/fonts/`
  with no third-party request, and cached for offline. The reading toggle in the header
  switches on the wider letter and word spacing some readers need. `check_links.py` fails
  the build if a `@font-face` points off-origin or at a file that is not shipped.
- **Category colours** come from `--hue` set by `[data-cat]`, so every topic keeps a
  consistent accent without per-topic CSS.

### The editorial layer ("the house zine")

The magazine skin at the end of `main.css` adds six modules. All are decorative, all work
without JavaScript, and all are covered by the forced-colours block:

| Class | Used for |
| --- | --- |
| `.cover` | The magazine-cover opening on `/guidebook/` — copy on the left, art plate on the right |
| `.plates` / `.plate` | Editorial gallery cards; `.plate--wide` spans two columns |
| `.guidebook__rail` | Horizontal scroll-snap gallery (a focusable list, so it is keyboard scrollable) |
| `.sticker` | Rotated zine badges |
| `.quote-wall` | Oversized pull quote with a Didone quote mark |
| `.rooms` | Numbered contents/directory list |

Display type uses `--font-editorial`, a Didone-first stack (`Didot`, `Bodoni 72`, `Bodoni MT`,
Playfair Display, then the older serifs). macOS and iOS get a true high-contrast face; Windows
falls back to Georgia. Nothing is downloaded.

#### Plates are image-ready

Every plate draws its background from CSS: a duotone built with `color-mix()` on the category
hue, a halftone dot field, and an original line-art motif from `_includes/motifs.html`. There
are no stock photos and no licensing exposure.

To use a real photograph, pass `img` and `alt` to `_includes/plate.html`:

```liquid
{% include plate.html item=post motif="heel" img="/assets/img/profile-example.jpg"
   alt="Screenshot of the profile fields that matter most" %}
```

The `<img>` sits above the generated art, so the art becomes the fallback while the picture
loads and still renders if the file is missing. Put files in `assets/img/`, add an entry to
`_data/images.yml` so they land in `sitemap-images.xml`, and keep `alt` descriptive — the
motif and gradient are already `aria-hidden`.

#### Adding a motif

Motifs are 48×48 stroke-only symbols in `_includes/motifs.html`, named `m-<thing>`. They
inherit `currentColor` through the `.motif` class, so a plate can colour them without extra
CSS. A new motif only needs the symbol plus a name in the rotation list at the top of
`_layouts/guidebook.html`.

### JavaScript (`assets/js/main.js`)

Purely progressive. With JS disabled you still get: full content, working navigation,
the mobile menu (`<details>`), the FAQ accordions, the hero slideshow (radio inputs), and
the complete search index. JS adds:

1. Theme toggle + persistence
2. Mobile drawer polish (Esc to close, scroll lock, focus restore)
3. Reading-progress bar
4. Back-to-top button
5. Table-of-contents scrollspy
6. Instant search filtering
7. Hero slideshow autoplay, paused on hover/focus
8. Copy-to-clipboard
9. Collapsing the guide sidebar on small screens
10. Service-worker registration
11. Auto-hiding header on scroll down, returning on scroll up

### Scroll-aware header

The header slides away when you scroll down and returns the moment you scroll up. The
division of labour is deliberate:

- **CSS** does everything it can. Elevation (shadow + opacity) is driven by
  `animation-timeline: scroll(root block)` with `@supports` and a reduced-motion guard —
  no JavaScript at all. The hidden state itself is a single `translate` transition on
  `.is-hidden`, so `prefers-reduced-motion` can neutralise it in one rule.
- **JavaScript** adds only what CSS cannot express: scroll *direction*. It runs inside
  `requestAnimationFrame`, ignores sub-6px jitter, never hides below 240px of scroll, and
  refuses to hide while a mega menu or the mobile drawer is open. `:focus-within` forces
  the header back, so keyboard users are never stranded.

No JS, or reduced motion: the header is simply static and always visible.

### Search

`/search/` renders every guide, article and roundup into the page as a plain list, and JS
filters it as you type (title, description, category, year). No index fetch, no backend,
and a genuinely usable no-JS fallback.

---

## PWA and offline reading

- **`manifest.webmanifest`** is a static file using path-relative URLs (`id`, `scope`,
  `start_url` and icon paths), so it works at a domain root and at `/repo-name/` alike. It
  declares 192/512 icons in both `any` and `maskable` flavours plus four app shortcuts
  (guide 1, journal, roundups, search).
- **`sw.js`** precaches the shell (CSS, JS, icons, offline page) on install, then warms
  **the whole site** in the background: a Jekyll hook writes every page and asset into
  `_site/precache.json`, and the page posts `PRECACHE` once the worker is ready. Pages are
  fetched first, images after, in small batches, so nothing blocks. One visit is enough to
  read every guide and article offline. Navigations stay network-first with a cache fallback
  (fresh content when online, instant when not); other assets are stale-while-revalidate.
- **Warming is opt-in for the network.** `main.js` skips it when `navigator.connection`
  reports `saveData` or a 2G-class connection, so a metered visitor is not made to download
  ~11 MB. They still get the shell and anything they visit.
- **The manifest is generated, not hand-listed.** `_plugins/precache.rb` runs on
  `:site, :post_write` — so it covers `jekyll build`, the deploy workflow and every rebuild
  during `jekyll serve` — and writes `precache.json` with scope-relative paths, skipping
  `sw.js`, `precache.json` and the iOS splash screens. Generating it after the build rather
  than inside a template is what makes pagination pages appear and keeps the list from
  drifting; doing it in the same process as the build is what stops `serve` 404-ing on it.
- **Its cache name** comes from the `v` query parameter on its own URL.
- **Versions are automatic.** `_plugins/asset_version.rb` stamps each build with
  `SW_VERSION` (the commit SHA, set by the deploy workflow), falling back to the short git
  SHA, then the build time. `_includes/head.html` exposes it as
  `<meta name="mh-sw-version">`, and `main.js` registers `sw.js?v=<version>`. Every deploy is
  therefore a new script URL: the browser installs the new worker, opens a new cache and
  drops the old one on activate.
- **Updates are offered, not forced.** The new worker waits rather than taking over
  mid-read. When one is waiting, `main.js` shows a dismissible `role="status"` bar (“A new
  version of the site is ready”) with Refresh and Later; Refresh sends `SKIP_WAITING` and
  reloads once the new worker takes control. There is no automatic reload, so a reader never
  loses a page mid-scroll.
- **`offline/`** is the fallback page: it lists the main sections and is precached.
- **`favicon.ico`** (16/32/48) and the PNG set in `assets/icons/` are generated from
  vector sources — no binary assets need hand-editing.

### Light and dark artwork

Three variants ship for every surface that can adapt:

| Variant | Tile | Mark | Used by |
|---|---|---|---|
| brand | `#a82144` maroon | cream | `favicon.ico`, manifest `any` + `maskable`, Apple touch icon, OG |
| light | `#faf6f0` paper | `#7c142c` maroon | tab icon when the OS is light |
| dark | `#14100e` ink | `#d9f45c` lime | tab icon when the OS is dark |

- **Tab icons switch by scheme.** `head.html` emits `rel="icon"` pairs with
  `media="(prefers-color-scheme: dark)"` — SVG first, then 32px and 16px PNGs. Chrome and
  Firefox pick the matching one; Safari falls back to `safari-pinned-tab.svg` (a monochrome
  silhouette it tints itself).
- **Installed app icons cannot switch** — the web manifest has no colour-scheme switch. The
  manifest therefore declares the brand tile, which reads on both light and dark home
  screens, plus a `purpose: "monochrome"` icon so Android 13+ can tint the glyph to match
  the system theme.
- **The in-page mark follows the theme in CSS** (`.brand__mark`), maroon on paper and lime
  on the dark field, so it matches the artwork without a second file.
- **`assets/splash/`** holds iOS launch images for 17 device sizes in both orientations,
  rendered at native resolution from one vector template. `_data/splash.yml` carries the
  CSS size + DPR for each, and `_includes/head.html` emits the matching
  `apple-touch-startup-image` media queries.

Rebuild the icon and splash sets (macOS: uses Chrome + `sips`):

```bash
python3 _build/make_icons.py    # brand + light + dark favicons, app icons, maskable, monochrome
python3 _build/make_splash.py   # 34 iOS launch images + _data/splash.yml
```

Verify registration and true offline behaviour end-to-end. This spawns a local server and
headless Chrome, kills the server, then checks a cached page and an uncached one:

```bash
bundle exec jekyll build
node _build/pwa_check.js
```

Expected output: `OFFLINE WARM` resolves to the real page (a guide that was never opened,
served from the background cache with the origin killed) and `OFFLINE HIT` resolves to the
cached guide. If `OFFLINE WARM` shows *You're offline*, the warm pass did not finish — check
that `precache.json` exists in `_site` and that the worker was sent `PRECACHE`.

The app installs as a standalone window on Chrome/Edge/Android and via *Add to Home
Screen* on iOS, where `apple-touch-icon` and the `apple-mobile-web-app-*` metas apply.

### Photography (`_includes/picture.html`)

Every content photograph goes through one include. It emits a `<picture>` with four
sources — desktop and mobile, each in a light and a dark photograph — plus the `<img>`
fallback, so the same slot serves a phone in light mode and a desktop in dark mode with
different art.

```liquid
{% include picture.html name="model-pink"
   alt="A woman works at a laptop on a bright white desk."
   alt_dark="A woman works at a backlit laptop beside bright monitors in a dark room."
   width=1400 height=1750 %}
```

`name` is the stem only; the include builds the URLs. Four JPEGs must exist beside each
other in `assets/images/lifestyle/`, each with `.avif` and `.webp` siblings:

| File | Serves |
|---|---|
| `foo.jpg` | desktop, light — also the `<img>` fallback |
| `foo-mobile.jpg` | below 48rem, light — 3:4 crop at 760×1013 |
| `foo-dark.jpg` | desktop, dark — a separate dark photograph, not a grade of `foo.jpg` |
| `foo-mobile-dark.jpg` | below 48rem, dark — 3:4 crop at 760×1013 |

**Two source photographs per stem.** The light and dark frames come from separate
originals: `_build/image-sources/foo-light.jpg` and `_build/image-sources/foo-dark.jpg`.
That directory is git-ignored apart from its README, so originals stay on the authoring
machine. Do not derive the dark frame by grading the light one — use a darker photograph
with its own composition. Naming rules and the per-stem target sizes are in
`_build/image-sources/README.md`; sourcing and licensing for every photograph is recorded
in the repo-root [`images.md`](../images.md). Do not add a photograph that is not covered
there.

**Build.** After adding or replacing a source pair — and whenever the size table in the
include changes — run:

```bash
npm run images:build   # node _build/build_images.mjs
```

For each of the ten stems in `_build/build_images.mjs` it cover-crops the light and dark
originals to the desktop dimensions from the table in `_includes/picture.html` (sharp's
`attention` crop by default, EXIF orientation applied) and crops the same originals to
the 3:4 mobile frame at 760×1013. It then writes twelve files per stem: optimised
progressive mozjpeg JPEGs, plus AVIF (quality 52) and WebP (quality 80) siblings for
every frame. Stale frame/format files belonging to a stem are removed and unchanged files
are not rewritten, so repeated runs are idempotent. The script validates every source
first and fails without writing anything if a stem is missing its light or dark
photograph. `--only stem[,stem]` rebuilds a subset; `--sources DIR --out DIR` works on
another directory (useful for testing).

Crop position defaults to `attention` for each frame. Add `position` or `mobilePosition`
(sharp gravities such as `"centre"`, `"right"`, `"left top"`, `"entropy"`) to a stem's
entry in `STEMS`, or a normalised `focal: { x, y }` / `mobileFocal` point, when a
photograph needs a specific crop. When the light and dark photographs need different
crops, nest the same keys under `light:` or `dark:` for that stem. A new stem needs its
light and dark source files, an entry in `STEMS`, and a row in the size table in
`_includes/picture.html`.

`npm run images` is an alias for `npm run images:build`. The old Swift generator
(`npm run images:legacy-swift`, `_build/make_image_variants.swift`) grades dark frames
from the light ones and is kept only for reference; do not run it on the current
separate-light-and-dark set. `npm run images:optimise` and `npm run images:modern` still
exist for re-encoding existing JPEGs and their modern siblings; `images:build` already
produces the complete set.

**Source order matters.** The dark desktop and dark mobile sources come first, so a
visitor whose system is set to dark gets the dark art with JavaScript disabled. Then the
light desktop and light mobile sources, then the `<img>`.

**The manual toggle.** `<source media>` cannot see `data-theme`, so `main.js` rewrites
`srcset` from the `data-light` / `data-dark` attributes the include carries on every
source and on the image. Toggling the theme therefore swaps the art immediately; with JS
off the system preference still decides.

**<picture> is not a box.** The reset sets `picture { display: contents }`, so the `<img>`
stays the child of whatever contains it and every existing selector (`.card__media img`,
`.hero__media img`, `.opener__photo img`) and grid relationship keeps working.

Keep `alt` descriptive, or `alt=""` when the frame is decorative (the journal cards and
the guidebook cover pass an empty alt, because the heading and caption carry the meaning).
Because the light and dark frames are different photographs, pass `alt_dark` as well when
the stem is not decorative: the painter swaps the image alt text when the theme changes,
and the meta description fallback uses the light text.

## Sitemaps

`/sitemap.xml` is a **sitemap index** pointing at section sitemaps, all generated from
Liquid so they inherit `url` and `baseurl`:

| File | Contents |
|---|---|
| `sitemap-pages.xml` | Standalone pages: home, about, contact, support, resources, legal |
| `sitemap-guides.xml` | Every guide in `_guides/`, plus the guides index, three level hubs, the staying-safe hub and pathways, and the My.Club hub |
| `sitemap-journal.xml` | Published articles and roundups, the news index, category pages, the topics index, archive and roundups index (paginated URLs are deliberately excluded) |
| `sitemap-images.xml` | Optional — only linked once `_data/images.yml` has entries |

This replaced the `jekyll-sitemap` plugin, for three reasons:

1. It stamps `lastmod` with **the build time** on every single URL. A `lastmod` that
   changes on every deploy is noise, and Google learns to ignore it.
2. It emits one flat file, so you can't see guides vs. journal separately in Search
   Console.
3. It gives no control over inclusion — 404, the offline page and feeds all need
   excluding by convention.

What the generated files do instead:

- **`lastmod` only on posts and guides.** It is the `updated` date where a source sets
  one (guides take `updated:` in their front matter; articles already carry a shifted
  `updated`), otherwise the publish date. Pages carry none, since Jekyll has no reliable
  modification time without a plugin, and a wrong `lastmod` is worse than none. Guides
  carry `date` alone until their source adds `updated:`.
- **No `changefreq` or `priority`** — Google has stated it ignores both.
- **`sitemap: false` or `noindex`** in front matter excludes a page (used by `404.html`,
  `offline/`, `search/`, `thanks/`, the feeds and the manifest), and the guides and
  journal loops apply the same guard to collection items and category pages.
- **Sorted output**, so diffs stay stable between builds.

### About news and image sitemaps

These are different schemas, not just different files:

- **News sitemaps** (`<news:news>`) are only for publishers accepted into Google News,
  and only cover the last 48 hours. This isn't a news publication, so emitting one would
  be meaningless — and can read as spam. The journal is fully covered by
  `sitemap-journal.xml`.
- **Image sitemaps** matter when pages contain images worth indexing. This site is
  typographic: the logo, app icons and iOS launch screens are interface assets, not
  content. `sitemap-images.xml` is generated but deliberately **not linked** from the
  index; add entries to `_data/images.yml` and it appears automatically.

`robots.txt` points at the index, and `npm run check` parses every sitemap and verifies
that every `<loc>` resolves to a built file.

### The human-readable page

`/sitemap/` is the HTML counterpart — same structure, written for people. It lists every
section, every guide (numbered by level and pathway), the topics that actually have published
articles, the live roundups, resources and site pages, and an **expandable list of every
article**, grouped by month.

The article list is a native `<details>` element, so it works without JavaScript and keeps
one page from opening with 96 links already on screen. Links carry a subtle underline so
they read as links rather than body text. It's linked from the footer and is itself listed
in `sitemap-pages.xml`, so crawlers reach it too.

## Regenerating content

The `_build/` folder holds the scripts that produced the content from the research corpus:

```bash
python3 _build/migrate.py --check     # report drift against the tree without writing
python3 _build/migrate.py --force     # rebuild _guides/ and _posts/ from the sources
python3 _build/make_pages.py          # rebuild news/category/<slug>/ pages + feeds
```

Before writing anything, `migrate.py` validates every guide source under `cam-guides/`:
exactly one leading H1, a valid level/pathway and contiguous filename order, required
front matter (`description` 110–165 chars, `related` slugs that resolve, ISO `date`;
optional `title` and `updated`), no unknown front-matter keys, no duplicate slugs/orders and no orphan
guide files. It also validates article categories against `cam-news/tracker.json`.

`migrate.py` shifts every date, rewrites cross-links to site URLs, strips duplicate H1s
and writes front matter. It stages the output in a temporary directory and refuses to
replace `_guides/`, `_posts/` or `_data/categories.yml` when they differ unless `--force`
is passed, so hand edits in generated files are never silently destroyed. Hand-written data files (`levels.yml`, `safety.yml`, `myclub.yml`, `support.yml`, `contact.yml`) are left
alone. `make_pages.py --check` does the same comparison for the category pages.

---

## Accessibility notes

- Semantic landmarks, one `<h1>` per page, skip link, visible focus rings.
- Menus work by keyboard via `:focus-within`; the top-level items are real links to hub
  pages, so nothing is hover-only.
- All interactive controls are native elements (`<details>`, `<button>`, `<input>`).
- `prefers-reduced-motion` disables transitions and autoplay.
- Colour pairs are chosen for AA contrast on both schemes.
- Print stylesheet strips chrome and expands link URLs.

---

## What is deliberately missing

- **Ad tracking and cookies** — none. The only analytics is production-gated Umami Cloud
  with no cookies; see Security and the privacy policy.
- **Newsletter** — the RSS feed is the distribution channel.
- **Comments** — not needed for a reference site.
- **Explicit imagery** — this is an educational site; the design is typographic on purpose.

---

## Licence

Content © Mandy's House. Code (layouts, CSS, JS) is yours to reuse.

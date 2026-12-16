# Improvement TODO — Mandy's House audit

Generated 2026-12-15 from the cross-aspect repo audit. Check items off as they are fixed.

## Current baseline (healthy)

- Formatting/lint clean: prettier, eslint, stylelint, markdownlint all pass.
- `check_links.py` passes: 222 built pages, 0 broken internal links, 0 duplicate IDs, 0 unrendered Liquid, 0 disallowed third-party assets (the production-only Umami Cloud script is allowlisted), sitemaps valid.
- 48 guides (14 starter, 10 intermediate, 8 advanced, 6 safety-track, 10 My.Club) validate and migrate cleanly; all 365 articles have unique titles, contiguous daily dates and a `## Sources` section; all root-relative links resolve.
- Built HTML baseline passes: lang, single `<h1>`, image alt, canonical, meta description, JSON-LD, no duplicate IDs.

## P0 — Correctness / launch blockers

- [x] **Make `npm run content` non-destructive and reproducible.**
      `mandys-house/_build/migrate.py` originally ran `shutil.rmtree` on `_guides/` and `_posts/`, wiping hand-authored edits in 37 guides. Done: guide front matter (`title`, `description`, `related`, `date`) and edited bodies were backported into `cam-guides/` (master copy), `migrate.py` reads that optional front matter, stages output in a temp dir and refuses to overwrite without `--force` (`--check` for CI), `make_pages.py` gained `--check`, `npm run content:write` / `content:check` were added, and `pages.yml` runs `content:check`. Also fixed `normalise_spacing` splitting lists, restored `starts` in `categories.yml`, and regenerated the 227 drifted generated files.
- [x] **Reconcile indexing/launch state between config and docs.**
      `mandys-house/_config.yml:26` has `noindex_site: false` (indexable), while `README.md:90`
      and `mandys-house/README.md:109` say indexing is off. `README.md:96` also claims
      "GitHub Pages still does the building", contradicting the Actions build/deploy in
      `pages.yml:87-149`.
      *Fix: confirm the intended state, update the docs, and correct the deploy description.*
- [x] **Stop `categories.yml` regeneration from breaking category pages.**
      `migrate.py:499-503` writes only `name/slug/order/count`, dropping `starts`, which `mandys-house/news/categories/index.html:58` renders. Category names also disagree between article front matter, `tracker.json`, and `_build/make_pages.py:16-29`:
      - `Wellbeing` (15) + `Mindset & Health` (16) split one topic → 13 categories instead of 12.
      - `Tech` vs `Tech & Production`, `Safety` vs `Safety & Legal`, `Industry` vs `Industry Updates`, `StripScore` vs `StripScore & Discovery` produce slugs missing from `SUBTITLES`, so those pages get fallback copy.
      *Fix: normalise category names at source/tracker, emit `starts` in the generator, validate categories in CI.*
- [x] **Remove tracked third-party/unused files.**
      `cam-guides/tipdump.md` and `cam-guides/TIPMENU.md` were tracked despite the "original work only" policy (`README.md:23-29`, `.gitignore`), unused by `migrate.py`. Done: moved both to `examples/tip-menus/` with a README marking them as non-published third-party reference examples, and `git rm`ed the unreferenced `creative-noir-studio.webp`.

## P1 — CI, automation and security

- [x] **Make CI run all its own gates.**
      Done: `pages.yml` runs `npm run lint` (JS, CSS, Markdown and prose) and `npm run pwa` after the build/minify step. `_build/pwa_check.js` now finds Chrome/Chromium on macOS or Linux (or via `CHROME_PATH`), waits for the service worker pre-cache, and fails if offline pages are not served.
- [x] **Scope workflow permissions per job.**
      Done: `pages.yml` defaults to `contents: read`; `pages: write` and `id-token: write` are granted only to the `build` and `deploy` jobs.
- [x] **Pin GitHub Actions to commit SHAs.**
      Done: every `uses:` in `pages.yml` and `telegram.yml` is pinned to a full commit SHA with a version comment; the existing Dependabot `github-actions` group can keep them updated.
- [x] **Isolate PR builds from the deploy queue.**
      Done: `pages.yml` uses `group: pages-${{ github.ref }}` (each PR gets its own queue) and `actions/configure-pages` is gated to `github.event_name != 'pull_request'`.
- [x] **Harden Telegram posting.**
      Done: `telegram.py` retries `URLError`, timeouts, 5xx and 429 with bounded backoff, redacts bot tokens/URLs from all errors, and catches unexpected exceptions without printing tracebacks. Posted state now lives permanently on the `telegram-state` branch (outside `main`, so it never triggers Pages); the first run migrates the existing `telegram-seen-*` cache via `actions/cache/restore`, and state is saved even after a partial failure so retries never double-post.
- [x] **Remove or regenerate dead generated data; fix dead prose glob.**
      Done: removed `_data/manifest.json` and its generation/tracking from `migrate.py` (it was read by no template), cleaned up docs/prettierignore references, and dropped the nonexistent `news/categories/*.md` glob from `check_prose.py`.

## P2 — Hygiene, docs and tooling robustness

- [x] **Fix documentation drift.**
      Done: `mandys-house/README.md` now points at `.github/workflows/pages.yml`, reports the markdown files markdownlint actually checks (439 now; 427 when this audit ran; the audit's 493 included ignored vendor files), lists the CI Ruby 3.3 / Node 24 versions, and keeps the guide counts in step with the source set (48 after the My.Club pathway). Guide and contact docs agree with the guide set and the Web3Forms setup (`info@mandys.house`, `/thanks/` redirect). `.github/CONTRIBUTING.md` documents the six labels required by the issue forms and triage workflow (all exist in repo settings).
- [x] **Extend `.gitignore`.**
      Done: added `.env`, `.venv/`, `/node_modules/`, `telegram-seen.json`, `audit.txt` and root-anchored `/_build/` (so `mandys-house/_build/` stays tracked).
- [x] **Fix scrape scripts.**
      Done: added `scrape_common.py` with an honest bot User-Agent, robots.txt parsing (fail-closed when unavailable, Crawl-delay respected), a shared per-host throttle, Retry-After-aware 429/5xx/network backoff, and a `curl -fsSL --retry 3` wrapper. All seven scrapers now check robots before fetching, count failures and exit non-zero, and no longer create output directories at import time. Also fixed a Python 3.12+ f-string syntax error in `scrape_stripscore.py`.

## P3 — Content and editorial

- [ ] **Make article `status` meaningful.**
      All 365 articles and tracker rows say `published`, yet after the 93-day migration shift only 106 are live and 259 are future-dated (tracked `_posts` run 2026-09-02 → 2027-09-01).
      *Fix: derive status from the shifted date or add `scheduled`/`planned` and keep tracker consistent.*
- [x] **Enforce meta description lengths.**
      Done: rewrote all 57 out-of-range daily article descriptions (plus the short roundup, 7 guide descriptions and support page) to 110–165 chars in the master sources, regenerated `_posts/` and `_guides/`, and added a blocking description-length check to `check_prose.py` (422 descriptions checked, 0 out of range).
- [x] **Validate guide source metadata.**
      Done: `_build/migrate.py` validates every `cam-guides/` source before migration — exactly one leading H1, valid level/pathway and contiguous filename order, required description (110–165 chars), ISO date, non-empty `related` list whose slugs all resolve, no unknown front-matter keys, no duplicate slugs/orders and no orphan guide files. Errors fail `npm run content:check` (and block `content:write`) in CI; all 48 current source guides pass (37 when this audit ran).
- [x] **Do the missing frontend deep pass.**
      Done: ran Lighthouse 13.8 (mobile + desktop) and a manual keyboard/screen-reader/PWA pass. Fixed the guidebook cover numeral contrast (opacity .55; a11y 100), made above-fold opener/hero images eager with `fetchpriority="high"` (news mobile LCP 2.3s → 1.3s, 100), moved scroll measurements off startup, replaced the notice `offsetHeight` write with CSS clearance, switched back-to-top visibility to an IntersectionObserver on a static sentinel, and deferred offscreen home sections with `content-visibility`. Verified skip link, mega-menu focus/Escape, theme toggle, drawer focus trap/Escape, search filter, landmarks/heading order and PWA offline registration. Final Lighthouse run: every tested template scores 99–100 across Performance, Accessibility, Best Practices and SEO (home mobile 99; all other tested pages 100).

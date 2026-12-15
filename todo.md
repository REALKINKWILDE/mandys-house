# Improvement TODO — Mandy's House audit

Generated 2026-12-15 from the cross-aspect repo audit. Check items off as they are fixed.

## Current baseline (healthy)

- Formatting/lint clean: prettier, eslint, stylelint, markdownlint all pass.
- `check_links.py` passes: 202 built pages, 0 broken internal links, 0 duplicate IDs, 0 unrendered Liquid, sitemaps valid.
- All 365 articles have unique titles, contiguous daily dates and a `## Sources` section; all root-relative links resolve.
- Built HTML baseline passes: lang, single `<h1>`, image alt, canonical, meta description, JSON-LD, no duplicate IDs.

## P0 — Correctness / launch blockers

- [x] **Make `npm run content` non-destructive and reproducible.**
      `mandys-house/_build/migrate.py` originally ran `shutil.rmtree` on `_guides/` and `_posts/`, wiping hand-authored edits in 37 guides. Done: guide front matter (`title`, `description`, `related`, `date`) and edited bodies were backported into `cam-guides/` (master copy), `migrate.py` reads that optional front matter, stages output in a temp dir and refuses to overwrite without `--force` (`--check` for CI), `make_pages.py` gained `--check`, `npm run content:write` / `content:check` were added, and `pages.yml` runs `content:check`. Also fixed `normalise_spacing` splitting lists, restored `starts` in `categories.yml`, and regenerated the 227 drifted generated files.
- [x] **Reconcile indexing/launch state between config and docs.**
      `mandys-house/_config.yml:26` has `noindex_site: false` (indexable), while `README.md:90`, `mandys-house/README.md:109`, and `analytics.md:200,238` say indexing is off. `README.md:96` also claims "GitHub Pages still does the building", contradicting the Actions build/deploy in `pages.yml:87-149`.
      *Fix: confirm the intended state, update the three docs, and correct the deploy description.*
- [x] **Stop `categories.yml` regeneration from breaking category pages.**
      `migrate.py:499-503` writes only `name/slug/order/count`, dropping `starts`, which `mandys-house/news/categories/index.html:58` renders. Category names also disagree between article front matter, `tracker.json`, and `_build/make_pages.py:16-29`:
      - `Wellbeing` (15) + `Mindset & Health` (16) split one topic → 13 categories instead of 12.
      - `Tech` vs `Tech & Production`, `Safety` vs `Safety & Legal`, `Industry` vs `Industry Updates`, `StripScore` vs `StripScore & Discovery` produce slugs missing from `SUBTITLES`, so those pages get fallback copy.
      *Fix: normalise category names at source/tracker, emit `starts` in the generator, validate categories in CI.*
- [x] **Remove tracked third-party/unused files.**
      `cam-guides/tipdump.md` and `cam-guides/TIPMENU.md` were tracked despite the "original work only" policy (`README.md:23-29`, `.gitignore`), unused by `migrate.py`. Done: moved both to `examples/tip-menus/` with a README marking them as non-published third-party reference examples, and `git rm`ed the unreferenced `creative-noir-studio.webp`.

## P1 — CI, automation and security

- [ ] **Make CI run all its own gates.**
      `pages.yml:42-60` runs only `format:check`, `lint:js`, `lint:css`, `lint:md`; `npm run lint` also includes `lint:prose`, and `npm run pwa` is never run.
      *Fix: run `npm run lint` (or add `lint:prose`) and `npm run pwa` in CI.*
- [ ] **Scope workflow permissions per job.**
      `pages.yml:15-18` grants `pages: write` and `id-token: write` workflow-wide, including lint and PR `npm ci` jobs.
      *Fix: default `contents: read`; grant `pages/id-token` only to build/upload/deploy.*
- [ ] **Pin GitHub Actions to commit SHAs.**
      `pages.yml:32,36,69,75,81,95,133,149` and `telegram.yml:37,47` use floating major tags (including third-party `ruby/setup-ruby@v1`); the Telegram job has bot secrets.
      *Fix: pin full SHAs and let the existing Dependabot `github-actions` group update them.*
- [ ] **Isolate PR builds from the deploy queue.**
      `pages.yml:21-23` shares concurrency group `pages` with `cancel-in-progress: false`; `pages.yml:75-78` runs `actions/configure-pages` with `enablement: true` on PRs, which can fail for forks.
      *Fix: `group: pages-${{ github.ref }}` and gate Configure Pages to non-PR runs.*
- [ ] **Harden Telegram posting.**
      `telegram.py:121-145` retries only 429 and the outer handler catches only `SystemExit` (`:197`), so a `URLError` traceback can expose the bot token URL. `telegram.yml:46-51` keys the cache on `github.run_id`; after cache eviction the script re-seeds silently and skips articles published during the gap.
      *Fix: catch `URLError`/5xx with backoff, redact URLs in errors, use a stable restore/save cache key or persist state elsewhere.*
- [ ] **Remove or regenerate dead generated data; fix dead prose glob.**
      `_data/manifest.json` uses old title logic and is read by no template. `_build/check_prose.py` lists `news/categories/*.md`, which doesn't exist.
      *Fix: delete/regenerate manifest with a drift check; drop or correct the glob.*

## P2 — Hygiene, docs and tooling robustness

- [ ] **Fix documentation drift.**
      `mandys-house/README.md`: references missing `.github/workflows/lint.yml`, says 417 markdown files (actual 493), Node 22 vs CI 24, Ruby 3.1 vs 3.3. `guides-upgrade.md`: guide counts 13/8/8/8 vs actual 13/10/8/6 and contradictory link counts. `forms.md`: shows `contact.yml` as placeholder/example while actual is `placeholder: false`, `info@mandys.house`. `triage.yml` relies on labels existing in repo settings.
      *Fix: correct counts/paths, document or create required labels.*
- [ ] **Extend `.gitignore`.**
      Add `.env`, `.venv/`, `/node_modules/`, `telegram-seen.json`, `audit.txt`, root `_build/`.
- [ ] **Fix scrape scripts.**
      Chrome-UA spoofing with no `robots.txt` check (`scrape_academy.py:7,21-22`, lrb/ynot); fixed sleeps with no `Retry-After`; `curl -sSL` without `--fail`/retries (`scrape_bio_research.py:41-44`, `scrape_stripscore.py:56-60`); broad `except Exception` exits 0 on failure; import-time side effects (`scrape_stripscore.py:10-11`).
      *Fix: honest bot UA + robots parsing, shared backoff throttle, `curl -fsSL --retry 3`, count failures and exit non-zero, move side effects into `main()`.*

## P3 — Content and editorial

- [ ] **Make article `status` meaningful.**
      All 365 articles and tracker rows say `published`, yet after the 93-day migration shift only 105 are live and 260 are future-dated (tracked `_posts` run 2026-09-02 → 2027-09-01).
      *Fix: derive status from the shifted date or add `scheduled`/`planned` and keep tracker consistent.*
- [ ] **Enforce meta description lengths.**
      57/365 descriptions fall outside 110–165 chars (mostly too short, e.g. `day-002` at 98).
      *Fix: add a description-length check to `check_prose.py`/audit.*
- [ ] **Validate guide source metadata.**
      Guide sources have no front matter; titles/levels/order are inferred from H1s and directories.
      *Fix: validate every guide has an H1, level and order; reject orphans.*
- [ ] **Do the missing frontend deep pass.**
      Not covered beyond static checks: JS interaction edge cases, Lighthouse/performance budgets, real-device accessibility and PWA behaviour.
      *Fix: run Lighthouse and a short manual keyboard/screen-reader/PWA pass.*

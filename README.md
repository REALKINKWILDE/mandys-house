# Mandy's House — project repository

Source material and the published site for **Mandy's House**, a safety-first guide site
for people starting out on Stripchat. The whole project lives in this one repository;
the website is the `mandys-house/` folder and deploys to GitHub Pages from here.

> **18+.** This repository contains educational content about adult work. There is no
> explicit imagery in the site, but the writing discusses it in plain language.

## What's in the repo

| Path                        | What it is                                                                                      |
| --------------------------- | ----------------------------------------------------------------------------------------------- |
| `mandys-house/`             | The Jekyll site that gets published. This is what you edit to change the website.               |
| `cam-guides/`               | Source guides (starter / intermediate / advanced / safety / My.Club) as plain Markdown. Original writing. |
| `cam-news/`                 | Source daily articles and monthly roundups. Original writing.                                   |
| `scrape_*.py`               | Re-scrape helpers for the research corpora.                                                     |
| `examples/tip-menus/`       | Third-party reference examples only; not original writing and not published.                    |
| `.agents/skills/stripchat/` | The editorial skill that governs tone and sourcing rules for the writing.                       |

Everything outside `mandys-house/` is source material. Only the site is deployed.

### Deliberately not committed

The scraped research corpora — `stripchat-academy/`, `littlered-academy/`, `ynot/`,
`stripscore-guide/`, `webcam-bio-seo/`, `stripchat-bio-themes/`, `myclub/` — are third-party
content held locally to research platform rules and competitor copy. They are excluded via
`.gitignore` so the repository contains only original work and pages that are actually
published. Re-create them with the `scrape_*.py` scripts when needed:

```bash
python3 scrape_stripchat_support.py    # Support Center snapshot
python3 scrape_bio_research.py         # bio / SEO research
python3 scrape_myclub.py               # My.Club help centre, blog + references
```

The editorial skill still references those paths, so the sourcing workflow is described
even though the snapshots themselves live only on the working machine.

## How content reaches the site

The site does **not** read `cam-guides/` or `cam-news/` at build time. Those are migrated
into the site by a small generator:

```bash
cd mandys-house
npm run content     # cam-guides/ + cam-news/  ->  _guides/, _posts/, _data/
```

So the edit loop for a guide or article is:

1. Edit the source file in `cam-guides/` or `cam-news/`. Those directories are the
   master copy. Guide sources require YAML front matter (`description`, `related`, `date`;
   `title` optional) and exactly one leading H1. Level and order come from the path
   (`cam-guides/<level>/NN-slug.md`, `cam-guides/safety/<pathway>/NN-slug.md`, or
   `cam-guides/myclub/NN-slug.md`); `migrate.py` rejects orphan files, unknown keys, bad
   metadata and unresolved related slugs before regenerating.
2. Run `npm run content`. It builds into a temporary directory and compares the result
   with the tracked files. If nothing changed it exits cleanly; if the output drifted it
   lists the changed files and refuses to overwrite them.
3. Review the drift, then run `npm run content:write` to accept it. This replaces
   `_guides/`, `_posts/`, `_data/categories.yml` and the generated category pages.
4. Commit the source change and the regenerated files under `mandys-house/`.

`npm run content:check` is the read-only form used by CI; it validates guide metadata and
fails the build if the tracked generated files do not match the sources.

`_guides/` and `_posts/` inside the site are generated — don't hand-edit them, they'll be
overwritten.

## Content workflow: draft to live

Both `cam-guides/` and `cam-news/` follow the same rule: the source folder is the master
copy and the files under `mandys-house/` are generated. Journal articles add two editorial
fields — `status` and a publish date — which control the move from draft to live.

### Journal articles (`cam-news/articles/`)

Each article is a file named `day-NNN-<slug>.md`. Its front matter looks like this:

```yaml
---
day: 12
date: "2026-12-15"
updated: "2026-12-15"
category: "Tips & Tricks"
title: "A beginner's guide to private shows"
description: "…"
status: "planned" # planned while drafting, published when finished
---
```

1. **Plan.** The topic and day already exist in `cam-news/tracker.json` and
   `cam-news/EDITORIAL-CALENDAR.md`. `python3 cam-news/generate_calendar.py` creates a
   placeholder file with `status: "planned"` for any missing day; it never overwrites an
   existing article.
2. **Draft.** Write the article in place, following `cam-news/STYLE-GUIDE.md`. Leave
   `status: "planned"` until the article is complete, and update `updated` whenever the
   text changes.
3. **Mark it published.** When the article is finished, change `status` to `"published"`
   and sync the tracker and calendar:

   ```bash
   cd cam-news
   python3 sync_status.py        # front matter -> tracker.json + EDITORIAL-CALENDAR.md
   ```

   `status` is editorial bookkeeping: it is what the tracker and calendar display. It does
   **not** gate the Jekyll build — the date is the publish trigger.
4. **Regenerate the site copy.** From `mandys-house/`:

   ```bash
   npm run content        # builds in a temp dir, lists drift, refuses to overwrite
   npm run content:write  # accepts the regenerated _posts/, _guides/ and category pages
   ```

5. **Commit and open a pull request.** Commit the source change together with the regenerated
   files under `mandys-house/`. `main` is protected, so changes land through a pull request:

   ```bash
   git switch -c content/my-change
   git add .
   git commit -m "Describe the change"
   git push -u origin HEAD
   gh pr create --fill
   ```

   CI runs `npm run content:check` and the required **Format and lint** and **Build and
   audit** checks. Merge once they pass; the regenerated files must be in the same PR.

#### When does an article actually go live?

The site date is derived from the source date: `migrate.py` subtracts `SHIFT` (currently
93 days) from both `date` and `updated`, so `date: "2026-12-04"` is published on the site
as `2026-09-02`. Jekyll builds with `future: false`, so:

- **Date already passed (after the shift):** the generated post is included in the next
  build, so it goes live on the next merge to `main` or manual workflow run.
- **Date in the future:** the post is prepared but hidden. The daily scheduled workflow
  rebuilds the site at 06:17 UTC, with a 12:17 UTC retry in case the first build fails or
  is delayed; on the day the post's generated date arrives it is built and deployed
  automatically, with no commit needed.

The Telegram workflow runs at 15:07 and 19:07 UTC. The main slot is chosen for the
audience's two largest regions — 10:07 in Bogotá, 17:07 in Riga and 18:07 in Moscow —
and sits well after the 06:17 rebuild schedule so GitHub's queued Pages build (recent
finish times 07:50–08:45 UTC) has already deployed. The 19:07 slot is a retry for a failed
main post (14:07 Bogotá, 21:07 Riga, 22:07 Moscow) and catches anything that went live
later. Both runs read the Atom feed, post newly live articles to the channel and are
idempotent; each post has a button to the article and a second button to the discussion
group (@mandyshousegroup). Change its URL and label with `TELEGRAM_EXTRA_BUTTON_URL` and
`TELEGRAM_EXTRA_BUTTON_TEXT` in the workflow; set the URL empty to hide the button.
Telegram accepts an http(s) or `tg://` URL on an inline button, not a relative path or
`mailto:`. For native per-post comment threads, link @mandyshousegroup as the channel's
Discussion Group in Telegram's channel settings; Telegram then adds its own comment button
to each post. There is also a manual `workflow_dispatch` with `dry_run` and `force_latest`
inputs.

Because publishing is date-driven, keep a draft's date in the future until it is ready. A
`planned` file whose generated date has already arrived would still be built and deployed
with its placeholder content.

### Guides (`cam-guides/`)

Guides have no publish schedule and no status field. Edit the Markdown in
`cam-guides/<level>/NN-slug.md` (or `cam-guides/safety/<pathway>/NN-slug.md` or
`cam-guides/myclub/NN-slug.md`). Every source
needs YAML front matter with `description` (110–165 chars), `related` slugs that exist and
an ISO `date`; `title` is optional and defaults to the H1. The guide must have exactly one
leading H1, a valid level/pathway and contiguous order in its filename (see
`cam-guides/README.md`). Then run `npm run content` and `npm run content:write` in
`mandys-house/`, and commit the source and regenerated files together in a pull request.

## Running the site locally

```bash
cd mandys-house
bundle install
npm install
npm start           # http://localhost:4000 with live reload
```

Full checks (format, lint, build, link audit):

```bash
cd mandys-house
npm run check
```

## Deploying

Every pull request and every merge to `main` runs `.github/workflows/pages.yml`, which has
three gates:

1. **Format and lint** — `npm audit --audit-level=high`, prettier, eslint, stylelint,
   markdownlint, the prose lint, and the content drift check (Node 24).
2. **Build and audit** — Jekyll production build with the Pages base path, PWA offline check,
   then the link/duplicate-id/Liquid/sitemap audit against the built output. Its report is
   attached to the run summary.
3. **Deploy** — only on `main`, after both pass. Pull requests run gates 1–2 without deploying.

`main` is branch-protected: **Format and lint** and **Build and audit** are required, strict
(up-to-date) checks; a pull request is required (zero approvals, so solo work still flows);
admin bypass is disabled; force pushes and deletions are blocked. Direct pushes to `main` are
rejected — open a PR and merge after the checks pass. The `github-pages` environment only
allows `main`, and Dependabot alerts and security updates are enabled.

Scheduled runs at 06:17 UTC (primary) and 12:17 UTC (retry) rebuild so the next queued
article goes live on its date, with the retry landing before the Telegram announcement.
Pages is already enabled (`build_type: workflow`), so nothing needs clicking in Settings.

### Search indexing is on

The site is live and open to search engines: `noindex_site: false` in
`mandys-house/_config.yml` emits no site-wide robots tag, `robots.txt` allows all crawlers
and points at `https://mandys.house/sitemap.xml`. Pages that should stay out of the index
opt out individually with `noindex: true` in front matter — currently `/404.html`,
`/offline/`, `/search/` and `/thanks/` — and category pages with no published articles yet are
`noindex` automatically until their first post goes live. Setting `noindex_site: true`
flips the whole site back to a
`noindex, nofollow` meta tag and a `Disallow: /` robots file if it ever needs to come down
politely; the deploy log reports the current state either way.

The site is registered in Google Search Console and Bing Webmaster Tools, with
`https://mandys.house/sitemap.xml` as its sitemap index.

The site is served at **<https://mandys.house>**, published from the `mandys-house/`
folder in this repository. The `Build, test and deploy` workflow
(`.github/workflows/pages.yml`) builds the site with Jekyll in GitHub Actions and deploys
the built artifact to GitHub Pages; the custom domain is set in the repository's Pages
settings, so the deployment's base path is `/` and the `url` in
`mandys-house/_config.yml` is `https://mandys.house`.

The GitHub project URL (`https://realkinkwilde.github.io/mandys-house/`) redirects to the
custom domain. Nothing in `_config.yml` needs to change again unless the domain changes, in
which case `url` moves with it — canonical tags, sitemaps, feeds, `robots.txt` and social
cards all derive from that one value.

Email for the project lives on Migadu at `mandys.house`: `info@` is the public contact,
`admin@` is technical and abuse reports, and `stephen@` is the founder's address. None of it
is hosted here, and nothing in this repository receives mail.

## Security

- **Page headers:** `mandys-house/_includes/head.html` sends `<meta name="referrer"
  content="no-referrer">` and a Content-Security-Policy meta tag on every normal page. The
  CSP allows only same-origin scripts, styles, fonts, images and connections, the Web3Forms
  form endpoint, and the production-only Umami analytics hosts (`cloud.umami.is` for the
  script and `gateway.umami.is` for analytics events); objects and frames are blocked.
  GitHub Pages does not allow custom HTTP response headers, so `frame-ancestors`, HSTS,
  COOP and similar header-only controls remain hosting limitations.
- **One reviewed third-party script:** production pages load Umami Cloud analytics
  (`cloud.umami.is/script.js`, website id `90799533-6aeb-4262-988f-7703d130096c`), which
  sends analytics events with no cookies to `gateway.umami.is`. The snippet is gated on
  `jekyll.environment == "production"`. `check_links.py` fails the build on any other
  off-origin stylesheet, script, font, image or resource hint; `cloud.umami.is` is the only
  allowlisted host. Other external requests are user-triggered only: the contact-form POST
  to Web3Forms and outbound links. Its `access_key` in `mandys-house/_data/contact.yml` is
  public by design (it identifies the destination inbox, not a secret).
- **Secrets and dependencies:** no keys or credentials are tracked. GitHub secret scanning
  and push protection are enabled (zero open alerts); Dependabot alerts and security updates
  are enabled; CI runs `npm audit --audit-level=high`, and Ruby gems are pinned in
  `Gemfile.lock`.
- **Workflows:** Actions are pinned to commit SHAs and permissions are scoped per job. The
  Telegram workflow uses `persist-credentials: false`, exposes the GitHub token only to the
  state-branch restore/persist steps via `gh auth git-credential`, and redacts bot tokens
  from errors. `triage.yml` passes untrusted issue text through environment variables only.
- **Research scrapers:** `scrape_common.py` refuses non-HTTPS URLs and redirects and keeps
  normal certificate verification on. `scrape_lrb.py` fails closed if the remote certificate
  is expired rather than disabling TLS checks.

See `mandys-house/README.md` for the full site documentation: content structure, the
design system, the accessibility baseline and the pre-launch checklist.

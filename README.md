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
| `cam-guides/`               | Source guides (starter / intermediate / advanced / safety) as plain Markdown. Original writing. |
| `cam-news/`                 | Source daily articles and monthly roundups. Original writing.                                   |
| `scrape_*.py`               | Re-scrape helpers for the research corpora.                                                     |
| `pages.md`                  | Design brief for the site.                                                                      |
| `.agents/skills/stripchat/` | The editorial skill that governs tone and sourcing rules for the writing.                       |

Everything outside `mandys-house/` is source material. Only the site is deployed.

### Deliberately not committed

The scraped research corpora — `stripchat-academy/`, `littlered-academy/`, `ynot/`,
`stripscore-guide/`, `webcam-bio-seo/`, `stripchat-bio-themes/` — are third-party content
held locally to research platform rules and competitor copy. They are excluded via
`.gitignore` so the repository contains only original work and pages that are actually
published. Re-create them with the `scrape_*.py` scripts when needed:

```bash
python3 scrape_stripchat_support.py    # Support Center snapshot
python3 scrape_bio_research.py         # bio / SEO research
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

1. Edit the source file in `cam-guides/` or `cam-news/`.
2. Run `npm run content`.
3. Commit both the source change and the regenerated files under `mandys-house/`.

`_guides/` and `_posts/` inside the site are generated — don't hand-edit them, they'll be
overwritten.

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

Every push to `main` runs `.github/workflows/pages.yml`, which has three gates:

1. **Format and lint** — prettier, eslint, stylelint, markdownlint (Node 24).
2. **Build and audit** — Jekyll production build with the Pages base path, then the
   link/duplicate-id/Liquid/sitemap audit against the built output. Its report is attached to
   the run summary.
3. **Deploy** — only if both pass, and only on `main`. Pull requests run gates 1–2 without
   deploying.

A daily scheduled run at 06:17 UTC rebuilds so the next queued article goes live on its date.
Pages is already enabled (`build_type: workflow`), so nothing needs clicking in Settings.

### Search indexing is off

`noindex_site: true` in `mandys-house/_config.yml` keeps the whole site out of search results
while it is being prepared. It emits a site-wide `noindex, nofollow` meta tag and a
`Disallow: /` robots file. Set it to `false`, commit and push to launch — the deploy log
tells you which state you are in either way.

The site is served at **<https://mandys.house>**, published from the `mandys-house/`
folder in this repository. GitHub Pages still does the building; the custom domain is set in
the repository's Pages settings, so the deployment's base path is `/` and the `url` in
`mandys-house/_config.yml` is `https://mandys.house`.

The GitHub project URL (`https://realkinkwilde.github.io/mandys-house/`) redirects to the
custom domain. Nothing in `_config.yml` needs to change again unless the domain changes, in
which case `url` moves with it — canonical tags, sitemaps, feeds, `robots.txt` and social
cards all derive from that one value.

Email for the project lives on Migadu at `mandys.house`: `info@` is the public contact,
`admin@` is technical and abuse reports, and `stephen@` is the founder's address. None of it
is hosted here, and nothing in this repository receives mail.

See `mandys-house/README.md` for the full site documentation: content structure, the
design system, the accessibility baseline and the pre-launch checklist.

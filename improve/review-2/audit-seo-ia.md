# Organic SEO, information architecture and internal linking — Review 2 audit

**Date:** 17 December 2026
**Scope:** read-only audit of `/Users/stephenbull/Desktop/mhc` and https://mandys.house. No site or source file was edited by this audit.
**State audited:** the working tree at 13:54 GMT, rebuilt into a scratch directory (`r2sim3/site`, 255 HTML pages, 238 indexable): 61 guides, 107 live journal posts, 3 new resource pages. Live https://mandys.house checked at 13:53–13:54 GMT and aligned with that build (the 8 new intermediate guides and the 3 new resource pages return 200 live; `/topics/` reads "61 guides"; `sitemap-guides.xml` has 69 URLs). The repo was being committed to and rebased during the audit, so commit hashes are avoided here; re-verify §1 counts against the next HEAD.
**Concurrent edits:** other agents were editing during the audit. One uncommitted `cam-news` source edit (`day-097-clips-vs-stills-what-converts.md`) makes `npm run content:check` report 1 changed `_posts` file — see §8.
**Tools:** fresh Jekyll build, Python HTML parse of every built page (`r2_pages3.json`), parsed sitemaps and JSON-LD, source-side Markdown link analysis, `dig`/Cloudflare DoH, `curl` against the live host, Google Search Central docs for current structured-data rules. No Search Console or analytics export was available.

---

## 1. Headline numbers

| Metric | Value |
| --- | ---: |
| Built HTML pages | 255 |
| Indexable pages (`index, follow, max-image-preview:large`) | 238 |
| Noindex pages | 17 (404, /search/, /thanks/, /resources/content-ideas/, 8 unopened journal categories, 5 category redirect stubs) |
| Guides (14 starter · 18 intermediate · 8 advanced · 6 safety · 15 My.Club) | 61 |
| Live journal articles · live roundups | 107 · 3 |
| Pages in XML sitemaps (3 maps; pagination excluded by design) | 222 |
| Indexable pages missing from every sitemap | 16 (all `/news/page/N/` and category pagination) |
| Titles over 65 characters (incl. ` | Mandy’s House` suffix) | 8 |
| Description length failures (outside 100–165) / duplicate descriptions | 0 / 0 |
| Duplicate titles / pages with H1 ≠ 1 | 0 / 0 |
| Broken internal links or fragment links in the build | 0 |
| Indexable orphan pages (no contextual or nav inlink) | 0 |
| Pages with visible breadcrumbs but no `BreadcrumbList` | 32 |
| In-body links from guides → journal · tools · topics | 0 · 0 · 0 |
| Live journal posts with any in-body internal link | 0 of 107 |
| Contextual inlinks to `/tools/*` (all pages) · `/topics/*` (all pages) | 23 · 24 |
| Pages carrying the dead `ideas.mandys.house` nav link | 250 of 255 (500 anchors) |

---

## 2. What passes (verified, do not "fix")

- **Titles/descriptions:** all 238 indexable pages have a unique title and a unique description; every description is 100–165 characters; 0 duplicates. Only 8 titles exceed 65 characters (SEO-04).
- **Canonicals:** every indexable page is self-canonical with a trailing slash; 5 category redirect stubs canonicalise to their replacement; only `/resources/content-ideas/` has no canonical (SEO-27).
- **Headings:** exactly one H1 on every page (SEO-15 is about wording, not count).
- **Index control:** `noindex_site: false`; future category pages are auto-`noindex` until their first post; paginated pages are `index, follow`, self-canonical, with `rel=prev/next` (verified on `/news/page/5/`); `/search/` and `/thanks/` are noindex; `/404.html` is noindex.
- **Sitemaps/robots:** `robots.txt` allows `/` and points at the sitemap index; sitemap index lists pages/guides/journal maps; every sitemap URL is indexable (no noindex leaks); no pagination or non-HTML URLs inside sitemaps.
- **Host/redirects:** `http://` → `https://` 301; `www.` → apex 301; extensionless URLs 301 to the trailing-slash form; unknown URL returns a real 404 with a helpful internal link set.
- **Internal links:** 0 broken internal hrefs, 0 broken `#fragment` anchors, 0 orphan indexable pages in the current build (the two resource orphans seen in the 13:36 build were fixed by the 13:48 commit).
- **JSON-LD:** every JSON-LD block parses; ten schema types in use (Organization, Person, WebSite, WebPage, CollectionPage, ProfilePage, BlogPosting, FAQPage, ItemList, BreadcrumbList). No hidden-content or self-serving review markup.
- **Journal indexation controls:** `/news/page/N/` titles and descriptions are unique per page and page-numbered; category pages with posts are indexable; categories without posts are noindex and absent from nav/sitemap.

---

## 3. Findings index

Priority: **P0** = broken or losing significant equity now; **P1** = high-impact structural/metadata fix; **P2** = polish or future-proofing.

| ID | P | Area | Finding |
| --- | --- | --- | --- |
| SEO-01 | P0 | Internal links / redirects | Global nav, Resources hub and legacy URL point at `ideas.mandys.house`, which does not resolve |
| SEO-02 | P0 | Journal↔guide linking | 107 live posts have zero in-body internal links; the "guide behind this" callout has 4 targets for 107 posts |
| SEO-03 | P1 | Internal links | Guides never link to the 3 tools or the 4 topic hubs; My.Club's 15 guides have no reference shelf |
| SEO-04 | P1 | Titles | 8 titles exceed 65 chars, including 4 of the 8 new guides |
| SEO-05 | P1 | Pagination | Numbered pager links emit `/news/page/N/index.html` duplicate URLs (16 links) |
| SEO-06 | P1 | Structured data | 32 pages show breadcrumbs without `BreadcrumbList`; `/news/archive/` is the inverse |
| SEO-07 | P1 | Topic hubs | Topic hubs use `WebPage`+`ItemList` (no `CollectionPage`, no `BreadcrumbList`) and link none of the 8 new guides |
| SEO-08 | P1 | Series | No series hubs or series nav for 21 live series posts; Content Engine parts have no hub at all |
| SEO-09 | P1 | New guides 11–18 | One new guide has zero internal body links; two others have one each; new guides are bolted onto a linear 1–18 list |
| SEO-10 | P1 | Duplicate content | 141 near-duplicate pairs across the 377-post corpus (127 involve scheduled posts; ≥12% 8-gram containment), top pairs 19–26% |
| SEO-11 | P1 | Resources | Six recent resource/reference pages are linked only from the hub; no guide body links to them |
| SEO-12 | P1 | E-E-A-T | Post bylines say "Mandy's House" and link to `/about/stephen/`; posts have no author name, editorial or corrections link |
| SEO-13 | P1 | Structured data / E-E-A-T | Organization and Person omit description, founder, publishing principles, corrections policy; `logo` is SVG only |
| SEO-14 | P1 | Duplicate content | `starter/03` repeats the new `intermediate/15` couples material (322 shared 8-grams, 17% of the new guide) |
| SEO-15 | P2 | H1 alignment | 15 hub/tool pages have H1s that drop the title's keyword ("Starter", "One article a day", "Running threads", "Everything, in one place") |
| SEO-16 | P2 | IA / naming | `/news/categories/` is "Topics" in breadcrumb, "Running threads" in H1, "Stripchat journal topics" in title — collides with `/topics/` |
| SEO-17 | P2 | Duplicate hubs | `/guides/`, `/guidebook/` and `/sitemap/` are three indexable all-pages indexes (52 / 82 / 203 links) |
| SEO-18 | P2 | Thin hubs | Pathway hubs 171 words, `/news/categories/` 107, `/roundups/` 180, `/guides/staying-safe/` 312 |
| SEO-19 | P2 | Structured data | `WebSite` exists only on `/` but every page references `#website`; `SearchAction` targets noindex `/search/` (feature retired) |
| SEO-20 | P2 | Structured data | `FAQPage` no longer produces Google rich results (removed May 2026); current investment is inert |
| SEO-21 | P2 | Freshness | All 61 guides share one `datePublished`; no live post or guide uses `updated`; sitemap lastmod is one date for 62 URLs |
| SEO-22 | P2 | Sitemaps | 51 of 222 URLs have no `lastmod`; image sitemap is empty although 120 lifestyle images now exist |
| SEO-23 | P2 | Images / OG | 327 of 361 `<img>` are `alt=""`; one OG image shared by all 241 pages |
| SEO-24 | P2 | Link equity | Every article footer links `/support/` (112 contextual inlinks / 111 pages) while all tools together receive 23 |
| SEO-25 | P2 | Structured data | Safety hub/pathway pages lack `ItemList`; `/tools/` and `/topics/` are `WebPage`; category pages have no `ItemList` |
| SEO-26 | P2 | Anchors | Generic anchors: "FAQ" ×46, "RSS" ×11, "open it →" ×2, "open larger image:" ×3 |
| SEO-27 | P2 | Redirects | `/resources/content-ideas/` is a 200 meta-refresh, `noindex, nofollow`, with no canonical |
| SEO-28 | P2 | URLs | Two live series slugs are truncated mid-word (`…actually-sear`, `…burn-you-o`) |
| SEO-29 | P2 | Metadata | Authority/utility page titles are generic and 23–35 chars ("Privacy", "Updates", "Community", "Corrections") |
| SEO-30 | P2 | IA | 8 unopened categories are ~80-word noindex pages with 0 inlinks; verify the flip when Retention opens 2027-01-02 |

---

## 4. P0 findings

### SEO-01 · P0 · Global nav and Resources hub link to a subdomain that does not resolve
**Where:** `mandys-house/_includes/header.html:203-205` (Resources mega, "Content ideas gallery") and `:467-468` (mobile drawer); `mandys-house/resources/index.html:77` (Content ideas card); `mandys-house/resources/content-ideas/index.html:16` (meta refresh target).
**Evidence:**
- 500 anchors to `https://ideas.mandys.house/` across 250 of 255 built pages — i.e. two dead links on every page (desktop mega + drawer), plus the Resources card.
- `dig +short ideas.mandys.house A/CNAME` returns nothing; Cloudflare DoH returns no `Answer` and the Gandi SOA in `Authority` (NXDOMAIN). Apex `mandys.house` resolves to GitHub Pages normally. The same dead link is live on https://mandys.house/ and https://mandys.house/resources/.
- `/resources/content-ideas/` returns HTTP 200 with `<meta http-equiv="refresh" content="0; url=https://ideas.mandys.house/">` and no canonical. Before commit `ca5f7e1` (09:58 today) this URL was a full on-domain page, so its former content/search visibility has been replaced by a redirect into a dead end.
**Fix (pick one, quickly):**
1. If the Ideas microsite is not deployed yet: restore an on-domain `/resources/content-ideas/` page (the content is in git at `ca5f7e1^`) and point both nav links + the card at it. This is the lowest-risk fix.
2. If the subdomain is imminent: keep the in-page card/temporary nav link off until DNS answers, then re-add; and give `/resources/content-ideas/` a `<link rel="canonical" href="https://ideas.mandys.house/">` so the redirect page consolidates rather than being a noindex, nofollow dead end.
3. In all cases: until the host resolves, make `/resources/content-ideas/` a 200 page explaining the move with a link to `/resources/` or `/news/category/content/` — never a refresh to NXDOMAIN.

### SEO-02 · P0 · The journal still has no editorial link to the guides
**Where:** `mandys-house/_layouts/post.html:4` (`guide_anchor = site.data.article_guides[page.category_slug] | first`), `:166-171` ("Go deeper" three category guides), `:58` byline; `mandys-house/_data/article_guides.yml` (12 categories × 3 guides).
**Evidence:**
- Source analysis of all 107 live posts: **0 in-body internal links** (`/`, `{{ '…' }}` or relative) against **454 external citations** (mostly `support.stripchat.com`). 107/107 posts have zero internal body links. This is unchanged from Review 1 and is the single largest internal-linking gap on the site.
- Every post gets exactly 5 template links to `/guides/`, always the same 3 "Go deeper" guides for its category plus "Guide 1" in the aside. The "Read the guide behind this" callout resolves to only **4 unique targets across 107 posts**: 31 → `build-your-profile`, 31 → `advanced-pricing`, 29 → `getting-discovered`, 16 → `brand-content-scale`.
- Concrete mismatches: `/news/handling-leaks-of-your-teasers/` → `brand-content-scale` (should be `doxxing-harassment-and-leaks` / `resources/recordings-and-consent`); `/news/a-beginner-s-guide-to-private-shows/` and `/news/your-first-chargeback-scare-what-to-know/` and `/news/how-to-pick-a-schedule-you-can-actually-keep/` all → `build-your-profile`.
- Guides → journal: **0** in-body links across 61 guides (439 guide→guide links, 730 external).
**Fix:**
1. Add a single-valued `guide:` front-matter key (site-relative permalink, e.g. `/guides/starter/money-payouts-burnout/`) to each article source in `cam-news/articles/`, and optional `guides: []` for a second. Validate each value in `_build/migrate.py` (already validates `related` slugs) and carry it into `_posts`.
2. In `_layouts/post.html`, use `page.guide` for the callout; fall back to the current category default only when absent. Change the heading to "The guide behind this article" and add the article-specific one in the body once at the end.
3. Invert the map: build a `guide → posts` lookup (Liquid `where: 'guide'`) and render a "From the journal" list of 3–5 article titles under "Related guides" on each guide. That creates 107 specific post→guide links and roughly 100 guide→post links from one field.
4. Separately, add 1–2 contextual links inside each guide body to the most relevant `tool`, `resource` or `journal` article (see SEO-03).

---

## 5. P1 findings

### SEO-03 · P1 · Tools and topic hubs receive almost no contextual links; My.Club guides have no reference shelf
**Where:** `_layouts/guide.html:188` includes `_includes/guide-reference-shelf.html`; `_layouts/guide-safety.html:171` includes it; `_layouts/guide-myclub.html` does not. `_includes/guide-reference-shelf.html` lists 4 resources (glossary, first-week checklist, tip-menu templates, FAQ) and no tool.
**Evidence:**
- Guides → `/tools/*`: 0 in-body links. Contextual inlinks received: `/tools/` 6, `/tools/token-calculator/` 5, `/tools/tip-menu-builder/` 6, `/tools/revenue-per-hour/` 3 — almost all from `/tools/` itself, `/resources/faq/`, `/resources/tip-menu-templates/` and `/topics/pricing-money/`.
- Guides → `/topics/*`: 0. Topic hubs receive 4 contextual inlinks each (the `/topics/` index plus the three sibling hubs via the "other topics" block). None of the 61 guides or 107 posts links into a topic hub.
- Reference shelf links explain why `/resources/glossary/` (52), `/resources/first-week/` (55), `/resources/tip-menu-templates/` (53) and `/resources/faq/` (49) are well linked: 46 guides (40 level + 6 safety) carry the shelf. The 15 My.Club guides carry none — `/guides/myclub/myclub-payouts-fees/` has zero links to `/resources/*` or `/tools/*`.
- My.Club is the largest track (15 guides, 1,200+ words hub). Its guides also have no link to `/resources/tax-and-records/` or `/tools/token-calculator/`.
**Fix:**
1. Add the token calculator, revenue-per-hour calculator and tip-menu builder to the reference shelf (or a one-line "Work the numbers" strip) so all 61 guides link to the 3 tools.
2. Include `guide-reference-shelf.html` in `_layouts/guide-myclub.html`.
3. Add contextual links: `tokens-pricing-tip-menu` → `/tools/token-calculator/` + `/tools/tip-menu-builder/`; `money-payouts-burnout` → `/tools/revenue-per-hour/`; `advanced-pricing` → `/tools/tip-menu-builder/` + `/tools/revenue-per-hour/`; `myclub-payouts-fees` → `/resources/tax-and-records/`; `doxxing-harassment-and-leaks` → `/resources/takedown-and-leaks/`.
4. From 3–4 guides per topic (e.g. `getting-discovered` → `/topics/getting-seen/`, `tokens-pricing-tip-menu` → `/topics/pricing-money/`, `legal-privacy-safety` → `/topics/privacy-safety/`, `30-day-launch-plan` → `/topics/first-30-days/`) add "the topic hub for this is…" links, so the hubs earn links from the site's strongest pages.

### SEO-04 · P1 · Eight titles exceed 65 characters, four of them brand-new
**Where:** generated `<title>` in `_includes/seo.html:27` (`seo_title = seo_share_title + ' | ' + site_title`); page titles in `cam-guides/**` front matter.
**Evidence (full `<title>` length incl. the 16-char suffix):**

| URL | Len | Title | Suggested page-title part (≤49 chars) |
| --- | ---: | --- | --- |
| `/guides/intermediate/disabled-and-chronically-ill-models/` | 81 | Disabled and Chronically Ill Models: Setup, Pacing and Boundaries | "Disabled and Chronically Ill Models on Stripchat" |
| `/guides/intermediate/male-models-on-stripchat/` | 75 | Male Models on Stripchat: Category, Pricing and Positioning | "Male Models on Stripchat: Category and Pricing" |
| `/guides/intermediate/goal-rewards-and-scripts/` | 70 | Goal Rewards, Scripts and Troubleshooting on Stripchat | "Goal Rewards and Scripts on Stripchat" |
| `/guides/intermediate/interactive-toys-and-extensions/` | 67 | Interactive Toys, Extensions and Games on Stripchat | "Interactive Toys and Extensions on Stripchat" |
| `/guides/myclub/` | 89 | My.Club guides for creators: setup, earning, payouts and the Digital Twin | "My.Club Guides for Stripchat Models" |
| `/guides/myclub/myclub-video-calls/` | 71 | My.Club Video Calls: Price, Packs, Schedule and Scripts | "My.Club Video Calls: Pricing and Scripts" |
| `/guides/myclub/myclub-vs-stripchat/` | 68 | My.Club and Stripchat: Two Platforms, One Connection | "My.Club vs Stripchat: What Is Different" |
| `/tools/revenue-per-hour/` | 66 | Stripchat revenue per hour and real-net calculator | "Stripchat Revenue Per Hour Calculator" |

`/guides/myclub/` at 89 chars will be cut in every SERP; the four new guides are being indexed for the first time with truncated titles. Also note `/privacy/` and `/updates/` titles are only 23 chars ("Privacy | Mandy's House"), see SEO-29.
**Fix:** shorten the `title:` values in `cam-guides/intermediate/{14,16,18,11}-*.md` (source of truth), `cam-guides/myclub/` sources, the myclub hub page and `/tools/revenue-per-hour/`; keep H1s as they are if desired (they are separate). Re-run `npm run content:write` and check `len(title) + 16 ≤ 65`.

### SEO-05 · P1 · Numbered pagination links point at `/index.html` URLs
**Where:** `mandys-house/_includes/pagination.html:27` — `<a href="{{ trail.path | relative_url }}">`; jekyll-paginate-v2 exposes `page_trail[].path` with `/index.html` appended.
**Evidence:** built `/news/index.html` contains `<a href="/news/page/2/index.html">`, `…/page/3/index.html` … `…/page/5/index.html`; the "Older articles" link on the same page correctly uses `/news/page/2/` (`pagination.html:43`). Category pagers repeat it (`/news/category/monetisation/page/2/index.html` etc.). 16 distinct `/…/index.html` internal URLs are linked across the site; the pattern returns 200 live (`curl -I https://mandys.house/news/page/2/index.html`) while its canonical is the slash form.
**Impact:** duplicate URL paths for every paginated page in internal links and crawl paths; inconsistent with `rel=prev/next` and canonical.
**Fix:** in `_includes/pagination.html:27` use `{{ trail.path | replace: 'index.html', '' | relative_url }}` (or `append: '/'` after stripping). Add a built-HTML assertion to `_build/check_links.py` that no internal `href` contains `index.html`.

### SEO-06 · P1 · 32 pages show breadcrumbs but emit no `BreadcrumbList`; archive is the inverse
**Where:** `_includes/seo.html:337-525` — the breadcrumb JSON-LD if-chain covers post, category, roundup, level, safety-hub, safety-pathway, myclub-hub, news, archive, `/guides/`, `/news/categories/`, `/roundups/`, `/resources/`, and guides. `_layouts/page.html:37`, `_layouts/profile.html:10`, and the hand-built `topics/*`, `tools/*`, `resources/*` pages render visible `<nav class="crumbs">` but fall through to the WebPage branch with no `BreadcrumbList`. `_layouts/archive.html` has no visible breadcrumb.
**Evidence:** 32 indexable pages with `visible_crumb_nav=1` and no `BreadcrumbList`: all 11 `/resources/<slug>/` pages (incl. `/resources/faq/`, which has WebPage+FAQPage), all 4 `/tools/` pages, all 5 `/topics/` pages, and `/about/`, `/about/stephen/`, `/accessibility/`, `/community/`, `/contact/`, `/corrections/`, `/editorial/`, `/privacy/`, `/sitemap/`, `/support/`, `/terms/`, `/updates/`. `/news/archive/` has `BreadcrumbList` but no visible crumbs. `/guidebook/` has neither.
**Fix:** add a single generic branch to `seo.html` driven by the same crumb data the visible nav uses (e.g. `page.breadcrumbs` from front matter or a small include), and add `BreadcrumbList` for `page`/`profile` and the hand-built topics/tools/resources pages; either add visible crumbs to `archive.html` or drop its JSON-LD. 32 pages is enough for Google to start showing different breadcrumb treatments across the site.

### SEO-07 · P1 · Topic hubs: wrong schema type and not wired to the new guides
**Where:** `mandys-house/topics/index.html` and `topics/{getting-seen,pricing-money,privacy-safety,first-30-days}/index.html` all use `layout: default` and hand-written markup; `_includes/seo.html:195-211` only classifies `level`, `news`, `archive`, `myclub-hub`, `safety-hub`, `safety-pathway`, `category` as `CollectionPage`, and the URL list at `:204-208` does not include `/topics/*`.
**Evidence:**
- All 5 pages emit `WebPage` + `ItemList` (no `CollectionPage`, no `BreadcrumbList`) despite having visible breadcrumbs and an ItemList.
- None of the 4 hubs links any of the 8 new guides: grep for `goal-progression`, `goal-rewards-and-scripts`, `male-models-on-stripchat`, `couples-as-a-business`, `disabled-and-chronically-ill-models`, `non-nude-and-flirting-mode`, `seasonal-and-special-categories`, `interactive-toys-and-extensions` in `topics/**` returns nothing. `/topics/pricing-money/` omits the two Goal guides; `/topics/privacy-safety/` omits Flirting Mode; `/topics/getting-seen/` omits Seasonal Categories.
- The hubs are the only "by problem" navigation (the IA story of the change), but receive 4 contextual inlinks each (SEO-03).
**Fix:** treat `/topics/*` as `CollectionPage` with `BreadcrumbList`, and update the four hub bodies: pricing-money → goal-progression + goal-rewards-and-scripts (+ `/resources/goal-progression-templates/`); getting-seen → seasonal-and-special-categories + interactive-toys-and-extensions; privacy-safety → non-nude-and-flirting-mode + disabled-and-chronically-ill-models; add a "who this is for" list linking male-models and couples (or create a fifth hub, see §7).

### SEO-08 · P1 · Three journal series have no series navigation or hub
**Where:** `_posts/` slugs `seo-marketing-part-1..12`, `pricing-psychology-part-1..5`, `content-engine-part-1..4`; no `series:` front matter, no series hub page, no series block in `_layouts/post.html`.
**Evidence:**
- 21 live posts belong to series; 0 of them link to another part in the body (all posts have 0 in-body internal links, SEO-02).
- `/topics/getting-seen/` lists the 12 SEO & Marketing parts, `/topics/pricing-money/` lists the 5 Pricing Psychology parts (good). The 4 Content Engine parts are not listed in any topic hub, category hub or nav; their only link sources are `/news/page/2/`, `/news/archive/`, `/news/category/content/page/2/` and `/search/` (plus one in-text anchor each from `seo-marketing-part-12` and `brand-content-scale` pointing at `#the-content-engine`).
- No `rel=prev/next` or "Part N of M" component exists in `post.html`.
**Fix:** add `series: seo-and-marketing` (etc.) and `series_part: N` to the article sources, validate in `migrate.py`; add an auto-generated series block on posts ("This is part 3 of 12 — Series index") and three series hub pages (`/news/series/<name>/`) or a `/news/series/` index, each with `CollectionPage` + `ItemList` and the parts in order. Add the Content Engine series to a topic hub (content fits "Getting seen" or a new Content hub). Link series hubs from the relevant roundup and topic hub.

### SEO-09 · P1 · New guides 11–18: thin contextual links and a bolted-on sequence
**Where:** `cam-guides/intermediate/11..18-*.md` (now `_guides/intermediate/`), orders 11–18; `_guides/intermediate/disabled-and-chronically-ill-models.md` body.
**Evidence (in-body Markdown links, post-migration):**
- `disabled-and-chronically-ill-models`: **0 internal links at all** in its body; `male-models-on-stripchat` 1; `couples-as-a-business` 1; `seasonal-and-special-categories` 2; `non-nude-and-flirting-mode` 7; the other new guides 2–5.
- In-body inlinks received (from all 61 guides): `male-models` 1, `couples` 1, `seasonal` 2, `disabled` 2; `myclub-video-calls` 1, `myclub-pricing-bundles-tests` 2, `myclub-fan-retention-messaging` 2; `/guides/myclub/` and `/guides/staying-safe/` hubs 1 each. Every other guide receives 3–27 (max: `offer-architecture` 27, `tokens-pricing-tip-menu` 22). The new cluster is largely inward-facing: 11→12,13; 12→13; 13→11,12, with few links back into Starter/Advanced.
- The intermediate hub renders 18 flat entries in one sequence (`order` 11–18 appended after the 10 core systems): `interactive-toys-and-extensions` is guide 11, `seasonal` 12, `non-nude` 13, `male-models` 14, `couples` 15, `disabled` 16, `goal-progression` 17, `goal-rewards-and-scripts` 18. The hub intro says "18 guides · pick by problem" but the hub's own hero still says "Start guide 01". Goals (17–18) are pricing mechanics and sit at the very end; identity guides (14, 16) are mid-list; the content plan (`cam-guides/intermediate/CONTENT-PLAN.md`) only lists 1–10 and 14–16, so 11–13 and 17–18 are undocumented in the sequencing logic.
**Fix:**
1. Add 3–6 contextual in-body links to each new guide from its natural neighbours: from the disabled guide → `equipment-tech-setup`, `chat-moderation`, `legal-privacy-safety`, `non-nude-and-flirting-mode`, `longevity-sustainability`; from male-models → `persona-brand-positioning`, `getting-discovered`, `tokens-pricing-tip-menu`, `build-your-profile`; from couples → `streaming-with-other-people`, `studio-agency-operations`, `offer-architecture`; from seasonal → `getting-discovered`, `build-your-profile`; from toys → `tokens-pricing-tip-menu`, `offer-architecture`, `legal-privacy-safety`.
2. Split the intermediate hub into "Core systems (01–10)" and "Special situations (11–18)" (or "Focus tracks"), and update `CONTENT-PLAN.md` and the hub copy. This is also the IA recommendation in §7.
3. Add each new guide to a topic hub (SEO-07) and link the relevant tools/resources (goal guides → `/resources/goal-progression-templates/` and `/tools/revenue-per-hour/`; toys/seasonal → `/tools/tip-menu-builder/`).

### SEO-10 · P1 · The scheduled journal queue contains many near-duplicate pairs
**Where:** `cam-news/articles/` / `mandys-house/_posts/` — 267 scheduled posts (dates to 2027-09-01), plus 107 live.
**Evidence (8-word shingle containment, smaller document as denominator; pairs ≥0.12 across all 377 posts):** 141 pairs total; 14 pairs are both live, the other 127 involve at least one scheduled post. Highest pairs:

| Containment | Posts |
| ---: | --- |
| 0.26 | `2027-06-30-financial-independence-basics` ↔ `2027-08-15-financial-planning-for-the-year` |
| 0.24 | `2027-04-16-mobile-first-streaming` ↔ `2027-02-09-streaming-from-a-phone-when-it-s-enough` |
| 0.21 | `2027-04-07-age-verification-global-trends` ↔ `2027-04-27-what-new-regulations-could-mean` |
| 0.19 | `2026-10-28-refresh-your-profile-every-quarter` ↔ `2026-10-31-the-profile-refresh-checklist` (both live) |
| 0.19 | `2027-08-10-re-pricing-for-the-new-year` ↔ `2027-07-26-when-to-raise-prices` |
| 0.18 | `2027-03-07-chargebacks-what-you-re-protected-from` ↔ `2027-04-29-chargebacks-and-fraud-trends` |
| 0.18 | `2027-03-04-the-privacy-setup-every-model-needs` ↔ `2027-03-29-reviewing-your-privacy-quarterly` |

The top pair repeats whole H2s ("Retirement and long horizons", "What not to do", "Checklist", "Sources") and the token-value/payout-maths block. These pages will publish weeks apart in the same category and will be linked to each other as "related", creating self-cannibalising pairs with no canonical decision.
**Fix:** a de-duplication pass over the scheduled queue before each month opens: for each ≥0.12 pair pick one canonical page and (a) merge the other's unique material into it, (b) repoint the duplicate to a distinct angle, or (c) drop it and add a redirect. Put the check in CI (`_build/check_prose.py` or a new script) so future waves cannot regress. Consider also reducing cadence once the 2027 categories open rather than carrying 31 posts per category.

### SEO-11 · P1 · Six recent reference pages are linked only from the hub
**Where:** `mandys-house/resources/{account-appeals,tax-and-records,takedown-and-leaks,stream-troubleshooting,private-shows-and-cam2cam,recordings-and-consent}/`; guides `_guides/staying-safe/online/doxxing-harassment-and-leaks.md`, `_guides/advanced/legal-tax-compliance.md`, `_guides/starter/money-payouts-burnout.md`, `_guides/starter/legal-privacy-safety.md`.
**Evidence:** contextual inlinks: `/resources/takedown-and-leaks/` 1, `/resources/tax-and-records/` 1, `/resources/account-appeals/` 1, `/resources/stream-troubleshooting/` 1, `/resources/private-shows-and-cam2cam/` 2, `/resources/recordings-and-consent/` 3 — all from `/resources/` index (plus one cross-link). Zero guide bodies link to any of them. Meanwhile the two guide bodies that should link them discuss the same tasks (doxxing guide's takedown section; `legal-tax-compliance` takedown/DMCA section).
**Fix:** add in-body links from the 5–6 obvious guides (list above), and add the 6 pages to the guide reference shelf or a second "when it goes wrong" shelf row. That converts 6 one-hop pages into 30+ inlink targets and makes the hub's "reference" promise real.

### SEO-12 · P1 · Journal bylines don't name the author or link standards; guides do
**Where:** `_layouts/post.html:58` — `<a href="{{ site.author.profile | default: '/about/stephen/' }}">Mandy’s House</a>` inside the dateline; `_layouts/guide.html` + `_includes/guide-updated.html:35` ("By Stephen “KINK” Wilde, founder" + editorial + corrections links).
**Evidence:**
- All 107 live posts show a byline that says "Mandy's House" but links to `/about/stephen/`. The visible author name "Stephen “KINK” Wilde" never appears on a post.
- Posts have no link to `/editorial/` or `/corrections/` in the main content. Contextual inlinks site-wide: `/editorial/` 4 (all from about/corrections/community-type pages; **0 from guides or posts**), `/corrections/` 65 distinct pages (61 guides, 4 other, **0 posts**), `/about/stephen/` 170 (61 guides + 107 posts + 2).
- The authority pages exist and are good (editorial 1,074 words, corrections 1,809 words, profile 1,377 words) — they are simply not connected from the 107 articles that need them for E-E-A-T.
**Fix:** in `post.html:58` use the author display name (e.g. "Stephen “KINK” Wilde") linked to `/about/stephen/`, and add the same three small links `guide-updated.html` renders ("Editorial standards", "Report a correction") to the post footer or dateline. Consider a reusable `_includes/byline.html` used by both layouts so guides and posts cannot drift again.

### SEO-13 · P1 · Organization/Person omit the E-E-A-T properties now supported by the authority pages; logo is SVG-only
**Where:** `_includes/seo.html:118-151` (Organization + Person blocks, emitted on 249 pages); `_config.yml` author/social blocks; `mandys-house/assets/img/` (logo.svg only; no square PNG).
**Evidence:**
- Organization = `@id`, `name`, `url`, `logo` (SVG), `sameAs` (2 links). Missing: `description`, `founder` (`{"@id":"https://mandys.house/about/stephen/#person"}`), `publishingPrinciples` (`/editorial/`), `correctionsPolicy` (`/corrections/`), `foundingDate`, `contactPoint`/`email`.
- Person = `@id`, `name`, `alternateName`, `url`, `sameAs`. Missing: `description`, `jobTitle`, `knowsAbout`, `worksFor` (Organization), `image`. The ProfilePage at `/about/stephen/` already asserts `mainEntity` → `#person`, so the entity graph is otherwise sound.
- `logo.url` is `https://mandys.house/assets/img/logo.svg`. Google's Organization guidance recommends a crawlable image ≥112×112 in a format Google Images supports; a raster square logo is the safe choice for the knowledge-panel/logo slot (Google's own examples use `.png`).
**Fix:** add the properties above to the two JSON-LD blocks (values already exist in visible page content: founder bio, editorial page, corrections page, `info@mandys.house`), add `logo-512.png` (square, on white) and point `logo` at it with `width`/`height`; keep the SVG for the site header/favicon.

### SEO-14 · P1 · `starter/03` duplicates the new couples guide
**Where:** `mandys-house/_guides/starter/streaming-with-other-people.md:85-130` ("Couples as a business", H3s "Price the pair as one show", "Split the money before the first payout", "If the relationship ends") vs `mandys-house/_guides/intermediate/couples-as-a-business.md`.
**Evidence:** 322 shared 8-word shingles; containment 0.173 of the couples guide and 0.107 of `streaming-with-other-people` — the highest pair in the whole guide corpus (next highest 0.137). The starter section is a condensed copy of three H2s of the new guide, including the same recommendations list items.
**Fix:** cut the `starter/03` "Couples as a business" section to a 2–3 sentence summary with one link to `/guides/intermediate/couples-as-a-business/` (and `/resources/tax-and-records/`). Keep `starter/03` for account mechanics (single/couple/group accounts, who may appear, Current Show Persons) and let the intermediate guide own pricing/split/exit. Same review for `starter/07` "Goals set a target" vs the new goal guides (lower overlap, but ensure one canonical goal guide).

---

## 6. P2 findings

### SEO-15 · P2 · H1s drift from titles on 15 hub/tool pages
H1 count is correct everywhere (1 per page); the wording is the issue. Where the title carries the query, the H1 often drops it:

| URL | Title (page part) | H1 |
| --- | --- | --- |
| `/guides/starter/` | Starter guides: new to Stripchat | Starter |
| `/guides/intermediate/` | Intermediate Stripchat guides | Intermediate |
| `/guides/advanced/` | Advanced Stripchat guides | Advanced |
| `/guides/myclub/` | My.Club guides for creators: setup, earning, payouts and the Digital Twin | My.Club beside your Stripchat work |
| `/news/` | Stripchat journal for models | One article a day |
| `/news/categories/` | Stripchat journal topics | Running threads |
| `/guidebook/` | The guidebook: every guide at a glance | The whole guidebook, as a plate. |
| `/sitemap/` | Sitemap — every page on Mandy's House | Everything, in one place |
| `/tools/revenue-per-hour/` | Stripchat revenue per hour and real-net calculator | Revenue per hour and real net |
| `/tools/tip-menu-builder/` | Stripchat Tip Menu builder | Tip Menu builder |
| `/about/stephen/` | Stephen “KINK” Wilde, founder of Mandy's House | Stephen “KINK” Wilde |
| `/guides/staying-safe/online/` | Online safety for Stripchat models | Online safety |
| `/guides/staying-safe/in-person/` | In-person safety for Stripchat models | In person safety |
| `/news/category/*/` (4 category pages + 7 pagination pages) | Stripchat tips and tricks (etc.) | Tips & Tricks (etc.) |
| `/news/page/2–10/` | Page N of 10: Stripchat journal for models | One article a day (same on pages 2–10) |

**Fix:** let the H1 repeat the title's phrase on the three level hubs, `/news/`, `/news/categories/`, `/guidebook/`, `/sitemap/`, the two tools and the two pathway hubs; keep the creative line as a subtitle (they already exist as `.opener__kicker`/lede). For paginated index pages, add "Page N" to the H1 or leave it (low priority). Guide and post H1s are all aligned — do not touch those.

### SEO-16 · P2 · "Topics" means two different things
**Where:** `mandys-house/news/categories/index.html:2-5` (title "Stripchat journal topics"), `:26` (H1 "Running threads"), `_layouts/category.html:12` (breadcrumb "Topics"); `mandys-house/topics/index.html` (title "Stripchat Topics for Models").
**Evidence:** `/news/categories/` is 107 words, lists 4 categories, has breadcrumb `Home › Journal › Topics`, H1 "Running threads" and a meta description that promises "pricing, retention, safety, StripScore, tech, mindset and more" (six categories that are not on the page — they open in 2027). `/topics/` is the separate problem-hub layer with the same word "Topics" in its title. Two indexable pages now compete for "stripchat topics", and internal labels collide.
**Fix:** rename the journal-category layer to "Threads" or "Journal topics" consistently (nav starter label, breadcrumb in `_layouts/category.html:12`, H1, title); rewrite the description to describe what is shown today; consider making `/news/categories/` an "all threads, incl. opening dates" page (it already has the data) rather than hiding the 8 future categories entirely, so the page has a reason to exist before 2027.

### SEO-17 · P2 · Three indexable all-pages indexes
`/guides/` (52 main links, 734 words, `CollectionPage`+`ItemList`), `/guidebook/` (82 links, 1,386 words, `CollectionPage`, no crumbs), `/sitemap/` (203 links, 1,212 words, `WebPage`). All three list every guide and overlap in intent; `/sitemap/` additionally duplicates the XML sitemap's job and links `/sitemap.xml`. `/topics/` (10 links) is a fourth entry index.
**Fix:** keep `/guides/` as the canonical curriculum hub. Either (a) `noindex, follow` `/sitemap/` (an HTML sitemap is a utility page; it still passes link equity and helps users), and (b) differentiate `/guidebook/` (add the rounds/sequence value it has — the "plate" with level cards — or merge it into `/guides/`). At minimum, make sure the internal anchor text and titles are distinct so they don't compete on "stripchat guides". Measure in Search Console after 4 weeks; do not delete URLs without redirects.

### SEO-18 · P2 · Thin hub pages
Word counts (main content): `/guides/staying-safe/online/` 171, `/guides/staying-safe/in-person/` 171, `/news/categories/` 107, `/roundups/` 180, `/guides/staying-safe/` 312, `/topics/` 357, `/resources/` 383. For comparison `/guides/starter/` 964, `/guides/intermediate/` 1,230, `/guides/myclub/` 1,218. The two pathway hubs are just an intro and three cards; they are the landing pages for "online safety" / "in person safety".
**Fix:** add 100–250 words of orientation to each pathway hub (who it is for, the order, what to do first, a short FAQ with 2–3 Q&As) and 3–5 internal links to related guides/tools; same lighter treatment for `/roundups/` (what a roundup is, when published) and `/resources/` (already improved by the 3 new cards).

### SEO-19 · P2 · `WebSite` only on the home page while every page references it; `SearchAction` is obsolete
**Where:** `_includes/seo.html:152-169` emits `WebSite` only when `page.url == '/'`; `:67` builds `seo_website_id`; every WebPage/BlogPosting/CollectionPage has `"isPartOf": {"@id": "https://mandys.house/#website"}`.
**Evidence:** `WebSite` count = 1 (home) in the 255-page build; 250 built pages contain `#website` references. `potentialAction.target.urlTemplate` = `https://mandys.house/search/?q={search_term_string}` and `/search/` is `noindex`. Google retired the sitelinks search box on 21 Nov 2024 (Search Central blog), so the SearchAction produces no feature.
**Fix:** either emit the `WebSite` node on every page (harmless, makes `@id` resolution local) or drop `isPartOf` from non-home pages. Keep `WebSite` on home for site-name purposes; remove the `SearchAction` or leave it knowing it is inert — do not build more on it.

### SEO-20 · P2 · `FAQPage` is now inert for Google rich results
`/resources/faq/` (from `_data/faq.yml`) and `/guides/myclub/` (hand-written in `_layouts/myclub-hub.html:243-260`) emit `FAQPage`. Google restricted FAQ rich results to authoritative government/health sites in Aug 2023 and removed the FAQ rich result entirely as of May 2026 (Search Central changelog / FAQ documentation). The markup is valid and harmless but will not show FAQ rich results.
**Fix:** no removal needed. Don't invest in adding `FAQPage` to more pages; put the effort into Q&A-shaped H2s with 40–60 word answers (which can still win featured snippets/PAA), and into `Article`/`BreadcrumbList`/`ItemList` which still produce features. If the myclub FAQ block is ever edited in the visible HTML, remember the hand-written schema at `_layouts/myclub-hub.html:243` must be edited in step — or generate it from the same data.

### SEO-21 · P2 · Date signals are flat
**Where:** `_guides/**` front matter `date: 2026-12-17`; `_includes/seo.html:180-181` (`datePublished`/`dateModified` = `page.updated | default: page.date`); `sitemap-guides.xml` lastmod uses `g.updated | default: g.date`.
**Evidence:** all 61 guides have `datePublished` = `dateModified` = 2026-12-17T00:00:00+00:00; 0 of 107 live posts have `updated` (so `dateModified` equals the publish date on every one), even though the 13:48 "article rewrite wave" rewrote 100+ `cam-news` articles. Sitemap lastmod is 2026-12-17 for 62 URLs (the 61 guides plus the latest post).
**Fix:** set `updated:` on revised guides/posts (it already drives the visible "Updated" date in `_layouts/post.html:44-52`, `dateModified`, and sitemap lastmod). For guides that predate the migration, use the real first-publication date if known; otherwise accept the uniform date but start recording revisions from now on. This is also what makes a "latest updates" signal honest.

### SEO-22 · P2 · Sitemap lastmod gaps and an empty image sitemap
**Evidence:** 51 of 222 sitemap URLs have no `<lastmod>`: all 35 `sitemap-pages.xml` URLs, the 8 guide hubs in `sitemap-guides.xml`, and the 8 hub URLs in `sitemap-journal.xml` (`/news/`, `/news/archive/`, `/news/categories/`, `/roundups/`, and the 4 live category pages). `_data/images.yml` is comments only, so `sitemap-images.xml` has 0 URLs and `sitemap.xml` omits it — while the site now ships 120 files in `assets/images/lifestyle` and uses lifestyle photos on hubs, home and `/about/stephen/`.
**Fix:** add a `lastmod` to static pages (from `page.updated | default: page.date` or the build date) and to hub templates; add entries for the 10–15 genuinely useful images (e.g. `/about/stephen/`, `/`, level hubs) to `_data/images.yml` so the image sitemap turns on. Don't list decorative card images.

### SEO-23 · P2 · Image alt text and social images
**Evidence:** 361 `<img>` elements in the built site; 327 have `alt=""` (mostly the decorative journal hero, card thumbnails and motifs), 34 have text. All 250 pages that render a head share one `og:image` (`/assets/img/og.png`). Journal hero images are set `alt=""` at `_layouts/post.html:74`.
**Fix:** `alt=""` is correct for purely decorative photos; audit the few content-bearing images (e.g. about/stephen gallery captions, guide figures) and give those descriptive alt. Consider generating per-guide/per-level OG images (the headline can be rendered) or at least per-section OG images so shares and Discover-like surfaces do not all show the same card. If per-guide OG is added, update `_includes/seo.html:33` (`page.image`) — already supported.

### SEO-24 · P2 · Link-equity flow is dominated by the support CTA
Contextual inlinks received (main content anchors, 238 indexable pages, excluding pure index pages `/sitemap/`, `/guidebook/`, `/news/archive/`, `/search/`): `/support/` 112 anchors on 111 pages, `/about/stephen/` 170, `/guides/*` 2,869, `/news/*` 1,321, `/resources/*` 241 (the four shelf resources absorb 209 of those), `/topics/*` 24, `/tools/*` 23. Every article footer carries the same "Ways to help" link (`_layouts/post.html:140-150`), which is fine for a donation model but it is the only site-wide editorial link slot. `/support/` is also only 355 words.
**Fix:** in the same footer slot, add one contextual "Next step" callout per article (guide → tool/resource/topic; post → guide/topic) so the slot carries topical equity instead of only support. No need to remove the support link.

### SEO-25 · P2 · Remaining schema-type gaps
- `/guides/staying-safe/`, `/guides/staying-safe/online/`, `/guides/staying-safe/in-person/` are `CollectionPage` but emit no `ItemList` (level hubs and the My.Club hub do). Add an `ItemList` of the pathway guides.
- `/tools/` is `WebPage` (it lists 3 tools) and has no `BreadcrumbList`; `/topics/*` are `WebPage`+`ItemList` (SEO-07).
- Journal category pages are `CollectionPage` with no `ItemList` of their posts; optional, but consistent with the guide hubs.
- `/guides/myclub/` now has hand-written `ItemList` + `FAQPage` in `_layouts/myclub-hub.html:229-260`; if My.Club guides are re-ordered the JSON-LD will drift. Generate it from `site.guides` in `seo.html` like the level hubs rather than hard-coding.

### SEO-26 · P2 · Generic anchor text in the reference shelf
`FAQ` is the anchor text on 46 links to `/resources/faq/` (all from the guide reference shelf), `RSS` on 11, `open it →` on 2, `open larger image:` on 3. The shelf's other anchors are fine ("glossary", "first-week checklist", "Tip Menu templates"). The "open larger image:" anchors on `/about/stephen/` point at full-size `.jpg` files (they exist; the links are not broken) but the accessible name is weak.
**Fix:** in `_includes/guide-reference-shelf.html` change `FAQ` → "FAQ for new models" and `glossary` → "glossary of platform terms"; keep the rest. Add `aria-label`/hidden text on the lightbox links. Low effort, helps both anchor diversity and screen-reader names.

### SEO-27 · P2 · `/resources/content-ideas/` is a 200 meta-refresh with no canonical
**Where:** `mandys-house/resources/content-ideas/index.html` — `noindex: true`, `sitemap: false`, no canonical, `<meta http-equiv="refresh">`.
**Evidence:** Returns 200, `noindex, nofollow`, no canonical. The five category redirect stubs generated by jekyll-redirect-from (`/news/category/safety/` etc.) do it better: 200 + meta refresh + `<link rel="canonical" href="…target">` + noindex.
**Fix:** as part of SEO-01. If the target exists, add the canonical; if not, restore the old page (content recoverable from git `ca5f7e1^`). Document the GitHub Pages constraint (no server-side 301) in `README.md` so future moves use the canonical-bearing stub pattern.

### SEO-28 · P2 · Two truncated live slugs
`/news/seo-marketing-part-2-choosing-keywords-viewers-actually-sear/` and `/news/seo-marketing-part-8-content-calendars-that-don-t-burn-you-o/` (both live). The source article headlines exist in full; the slugifier cuts at 60 chars.
**Fix:** optional. If renamed, add `redirect_from:` in the article source (the redirect stub carries the canonical), and fix the slug trim to cut on a word boundary in `_build/migrate.py`. Low priority — do not change a URL just for cosmetics.

### SEO-29 · P2 · Authority page titles are generic and short
`/privacy/` 23 chars, `/updates/` 23, `/community/` 25, `/corrections/` 27, `/accessibility/` 29, `/editorial/` 35, `/terms/` 34, `/about/` 35. These are trust pages, not ranking targets, but "Privacy | Mandy's House" and "Updates | Mandy's House" tell a searcher nothing and the H1s ("Privacy", "Updates") match the generic pattern.
**Fix:** e.g. "Privacy and data use | Mandy's House", "Site updates and changelog | Mandy's House", "Editorial standards and sourcing | Mandy's House", "Corrections log | Mandy's House". Do not touch `/about/stephen/` (62 chars, good).

### SEO-30 · P2 · Eight unopened category pages: expected state, verify the flip
The 8 future categories (`retention`, `safety-and-legal`, `tech-and-production`, `industry-updates`, `stripscore-and-discovery`, `mindset-and-health`, `business-and-scaling`, `review-and-planning`) are 78–86-word `noindex` pages with 0 inlinks (only their redirect stubs point at them); `_includes/head.html:63-72` lifts `noindex` when a category has ≥1 published post, and `sitemap-journal.xml` includes it at that point. `/news/categories/` shows only live categories.
**Action:** nothing to fix. Add a verification step when the first post of each category goes live (Retention opens 2027-01-02 per `_data/categories.yml`): confirm the `noindex` meta is gone, the category appears in `/news/categories/` and the sitemap, and its title/description (currently template strings) read well with 1 post.

---

## 7. Information architecture: current map and rework recommendation

### 7.1 Current structure (255 built pages)

```
/                                       home (WebSite; no breadcrumb schema)
├── /guides/                            curriculum hub — 61 guides, 8 hub pages
│   ├── /guides/starter/                14 guides, linear 01–14
│   ├── /guides/intermediate/           18 guides, linear 01–18 (01–10 core, 11–18 new)
│   ├── /guides/advanced/               8 guides, linear 01–08
│   ├── /guides/staying-safe/           6 guides: /online/ 3, /in-person/ 3
│   └── /guides/myclub/                 15 guides
├── /news/                              "Journal" in nav; 107 posts + 3 roundups
│   ├── /news/category/<slug>/          12 categories (4 live, 8 noindex, 7 pagination pages, 5 redirect stubs)
│   ├── /news/categories/               "Topics" breadcrumb, "Running threads" H1, 4 categories, 107 words
│   ├── /news/archive/                  110 posts by date, no visible crumbs
│   ├── /news/page/1–10/                110 posts, 12/page
│   └── /roundups/                      3 live monthly roundups
├── /topics/                            "by problem" hubs: getting-seen, pricing-money, privacy-safety, first-30-days
├── /resources/                         12 reference pages (3 added today)
├── /tools/                             3 calculators/builders
├── /guidebook/                         all guides as a "plate" (82 links)
├── /sitemap/                           HTML sitemap (203 links)
├── /search/                            noindex client-side search
├── /about/ → /about/stephen/, /editorial/, /corrections/, /updates/, /community/, /contact/, /support/
└── /privacy/, /terms/, /accessibility/, /thanks/, /404.html
```

Nav (desktop + drawer): Guides mega (3 level columns × 6 + My.Club/safety/30-day/roundups), Journal mega (latest 4, by topic ≤8, roundups/archive/RSS/search), Resources mega (quick reference, tools, find things, about), **Guidebook** top-level, About mega. Footer repeats guides/journal/site/legal columns. Result: every page carries ~60–70 internal links before content (mega + footer), `/support/` and `/about/stephen/` are the two most-linked editorial targets, and `/topics/*` and `/tools/*` are effectively nav-only.

### 7.2 What is working, so keep it
- The three-track curriculum (`/guides/<level>/<slug>/`) plus two parallel branches (staying-safe with pathways, My.Club) is clean, deep, and mirrored in breadcrumbs, megamenu, hub templates, `ItemList`, sitemap, and prev/next. Guide URLs are hierarchical and readable.
- The `/topics/` idea is the right second axis: problem-first entry points that mix guides, journal and tools. The four hubs are well written (1,100–1,400 words) and the ItemLists are accurate.
- Reference layer (`/resources/`) + tools (`/tools/`) are the right third axis, and the "Reference shelf" is a good pattern; it is simply missing from My.Club guides and doesn't include tools.
- Authority pages (`/about/`, `/about/stephen/`, `/editorial/`, `/corrections/`, `/community/`, `/updates/`) give the E-E-A-T story something to link to; the gap is schema and bylines, not content.

### 7.3 Where the IA is fighting itself
1. **Three overlapping browse layers with overlapping names.** Level curriculum (`/guides/*`), problem hubs (`/topics/*`), journal categories (`/news/category/*` under `/news/categories/` whose breadcrumb is "Topics"). "Topics" labels two different pages; the same user intent (e.g. "pricing") has a guide track, a topic hub, a category, a topic-hub series list, and a roundup. That is fine as a graph but the labels must not compete.
2. **The journal has no cross-links into the rest of the site.** 107 posts are a self-contained daily stream: 0 body links out, template links only to 4 guide targets. The series, which are the journal's most structured asset (21 posts, 12 of them in one series), have no series home.
3. **New guides were appended to a linear list with no grouping.** Intermediate "01–18" now mixes core systems (1–10) with identity/feature branches (11–18) under one "Start guide 01" hero. My.Club (15) and Advanced (8) are now unbalanced; the intermediate hub is the biggest guide hub and the least scannable.
4. **Tools and topic hubs are leaves, not hubs.** `/tools/*` receives 23 contextual links and no guide links; `/topics/*` receives 24 and no guide links. They cannot become the problem-solving layer the copy promises without editorial links from the strongest pages.
5. **Three all-pages indexes** (`/guides/`, `/guidebook/`, `/sitemap/`) plus `/resources/` and `/topics/` create 5 "browse everything" entry points, only one of which (`/guides/`) is the canonical curriculum.
6. **"Journal" vs `/news/`.** Every label says Journal; every URL says `/news/`. This is survivable (the URL is 4 months old and short) but it leaks into breadcrumbs, RSS titles, schema names and the `/news/categories/` naming. Decide which word wins and use it in labels; do not rename URLs.

### 7.4 Recommended target structure (P1/P2 IA rework)

Keep URLs. Change grouping, labels, and links.

```
/  →  Start here (guide 01)  +  three doors: Guides (by level) · Topics (by problem) · Journal (by thread)
│
├── /guides/
│   ├── Starter 01–14
│   ├── Intermediate
│   │     ├── Core systems 01–10 (persona, offers, pricing, production, chat, content, analytics, Fan Club, collabs, finance)
│   │     └── Special situations 11–18 (toys/devices, seasonal categories, non-nude/Flirting Mode,
│   │                                         male models, couples, disabled & chronically ill, Goal ladders 17–18)
│   ├── Advanced 01–08
│   ├── Staying safe → online 3 / in-person 3
│   └── My.Club 01–15
│
├── /topics/  (5–6 problem hubs; canonical "by problem" layer)
│   ├── Getting seen            (add seasonal, toys)
│   ├── Pricing and money       (add goal-progression, goal-rewards, myclub pricing)
│   ├── Privacy and safety      (add non-nude/Flirting Mode)
│   ├── Your first 30 days
│   └── NEW: Identity & access  (male, couples, disabled, non-nude, persona positioning) — or fold into "Your situation"
│   └── NEW: My.Club            (the 15-guide pathway + myclub journal + tools) — optional, hub already exists at /guides/myclub/
│
├── /news/ (label: Journal)
│   ├── /news/categories/  → rename label "Journal threads" (or "Journal categories"); show all 12 with opening dates
│   ├── /news/series/<series>/   NEW: 3 series hubs (seo-and-marketing, pricing-psychology, content-engine)
│   ├── /roundups/  (monthly hub)
│   └── /news/archive/
│
├── /resources/   ← guides link to it contextually (all 61, incl. My.Club)
├── /tools/       ← guides link to it contextually + reference shelf
├── /guidebook/   → differentiate or noindex,follow (utility)
├── /sitemap/     → noindex,follow or accept as utility
└── /about/…, legal pages, /search/
```

Concrete sequence:

1. **One field, two directions (SEO-02)** — `guide:` (and `series:`) in article front matter; the post callout and a generated "From the journal" list on guides. This is the highest-leverage change and takes one template + one data field.
2. **Label the journal categories "Threads"** and keep "Topics" for `/topics/` only (SEO-16); update breadcrumb in `_layouts/category.html:12`, the H1, title, description and the mega-menu starter ("By topic" → "By thread").
3. **Series hubs** for the three series, generated from `series:`; add a part navigator to `post.html`; link Content Engine from a hub (SEO-08).
4. **Group Intermediate**: add a `group:` front-matter key (`core` / `situation`) and render two sections on `/guides/intermediate/`; update `CONTENT-PLAN.md`. Move goal guides next to pricing conceptually (they can stay order 17–18 in the list if grouped with "systems" or labelled "Goal systems").
5. **Wire the hubs both ways**: from 3–4 key guides into each topic hub; from each guide into one tool; add the reference shelf to `guide-myclub.html`; link the 8 new guides from topic hubs (SEO-03, SEO-07, SEO-09).
6. **De-duplicate the index layer**: `/guides/` canonical; `/sitemap/` and `/guidebook/` become clearly utility (noindex,follow or merged), not "another guides page" (SEO-17).
7. **Add "Identity & access" or "Your situation" as a fifth topic hub** if the new identity guides are to be findable by problem; otherwise fold them into "Your first 30 days"/"Privacy and safety" and say so.
8. **Normalise H1s** on the hub/tool pages (SEO-15) and add hub intro content (SEO-18) as part of the same pass.
9. **Clean the nav**: remove the dead `ideas.mandys.house` link (SEO-01); the top nav has room for 4 items (Guides · Topics · Journal · Resources) plus "Start here" CTA; Guidebook belongs inside the Guides mega as "The guidebook map" (it already links there from the hub).

---

## 8. Deployment and working-tree notes

- **Snapshot:** the 13:54 rebuild produced the numbers above; the live site was serving the same state at 13:53 (new guides/resources 200; `/topics/` = "61 guides"; `sitemap-guides.xml` = 69 URLs). The earlier 13:36 snapshot (53 guides, 2 orphan resource pages, `/topics/` saying 59) is superseded — the 13:48 and 13:52 commits fixed the counts and the orphan cards.
- **Uncommitted edits at audit time:** at 13:54 `git status` showed a modified `cam-news/articles/day-097-clips-vs-stills-what-converts.md` and `npm run content:check` reported `content drift: 1 changed … _posts/2026-12-07-clips-vs-stills-what-converts.md`. More `cam-news` rewrites (day-049 onward) were landing while this report was written, so the drift set will have changed. Run `npm run content:write` before committing, or CI's `content:check` will fail.
- **Do not re-run migration from a dirty tree without checking** `_data/categories.yml` counts and the generated `_guides/intermediate/` set — the 8 new guides are now tracked and committed.
- **Live alignment:** at 13:53 the live site already carried the 13:48 content (new guides, new resources, corrected counts); the findings in §4–§6 were checked against that live state where they are live-visible (notably SEO-01, which is live on the header of every page).

---

## 9. Method and evidence limits

- **Build-based evidence:** I rebuilt the site from the working tree with `bundle exec jekyll build --destination <scratch>` (never touching `_site`), ran `_build/migrate.py --force` and `_build/make_pages.py` in a scratch copy that symlinks `cam-guides/` and `cam-news/`, and parsed all 255 built HTML pages with a stdlib `HTMLParser` script (`r2_scan_sim.py`, stored outside the repo in the scratch dir). Counts quoted come from that build.
- **Source-based evidence:** Markdown link counts were taken from `_guides/**/*.md` and `_posts/*.md` bodies (front matter stripped), so "in-body" excludes layout/nav/footer/related modules. Template inlinks were counted from the built HTML's `<main>` anchors and are quoted separately where relevant.
- **Live evidence:** `curl -I`/`curl` for status codes, redirects, `robots.txt`, sitemap counts and specific pages; `dig` and Cloudflare DoH for DNS; these were read-only.
- **Best-practice references:** Google Search Central — FAQ rich results removal (May 2026 changelog; restricted to gov/health since Aug 2023), sitelinks search box retirement (21 Nov 2024), Organization logo guidance (image ≥112×112, crawlable, Google Images format).
- **Not available:** Search Console, analytics (Umami is installed but no export was available), keyword volumes, index coverage data. Demand/impact statements are structural (link counts, orphans, duplication) rather than traffic estimates. No claim in this report rests on invented numbers.
- **Transient state:** other agents were editing during the audit; the counts describe the working tree at 13:54 GMT (repo hashes were changing during the audit). Re-verify §1 metrics after the next deploy.

---

## 10. Pre-deploy checklist for the next change touching SEO/IA

1. `npm run content:check` passes (no content drift) and `npm run check` passes (format, lint, build, `check_links`).
2. No `href` in the built HTML points to `ideas.mandys.house` until DNS resolves; `/resources/content-ideas/` returns a useful 200 page (SEO-01).
3. No internal `href` contains `/index.html` (SEO-05).
4. Every indexable page has: 1 H1, self-canonical, `BreadcrumbList` where visible crumbs exist, title ≤65 chars incl. suffix, description 100–165 (SEO-04, SEO-06).
5. New/changed guides: `title`, `description`, `related`, `order` in the source front matter; no body H1 (the generator strips it); at least 3 contextual internal links to guides/tools/resources; a `guide`-level link from at least 2 existing guides; title/description uniqueness.
6. New/changed resources: appears in `/resources/index.html`, in `sitemap-pages.xml`, and linked from at least one guide body.
7. New/changed journal posts: `guide:` set; `series:`/`series_part:` if applicable; no duplicate slug; `updated:` set if revised after publication.
8. `sitemap-guides.xml` / `sitemap-journal.xml` URL counts equal the number of indexable guides/posts + hubs; no noindex URL in any sitemap; `sitemap.xml` index lists every non-empty map.
9. Spot-check live: `curl -I https://mandys.house/<new-url>/` → 200; `/topics/` count matches `/guides/`; the `sitemap-guides.xml` count matches the build.

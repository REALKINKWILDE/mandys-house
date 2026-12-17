# Mandy’s House — Reader Experience Audit

**Site:** https://mandys.house (Jekyll, repo `/Users/stephenbull/Desktop/mhc/mandys-house`)
**Date:** 17 December 2026
**Mode:** Read-only audit. No repo files were edited.
**Scope:** Information architecture, navigation, reading flow, usefulness features, search, resources, hubs, guide templates, mobile/desktop, CTAs, trust and wayfinding. Built output in `_site/` was inspected alongside templates and data.

---

## 1. Verdict

Mandy’s House already has the hard part: a real, sequenced curriculum (48 guides across Starter / Intermediate / Advanced / My.Club / Staying safe), a 30-day launch plan, cited sources, a strong editorial voice, an explicit privacy stance, a 404 that helps, and a print stylesheet. The visual identity is distinctive and the technical performance is good (home is ~15 KB gzipped HTML, CSS ~40 KB gzipped, fonts preloaded, service-worker offline reading).

What is missing is the **reader layer between the content and the person**:

- **Search cannot find most of the site.** It indexes only title + description + subtitle, so `geoblock` (defined in the glossary and in two guides), `DMCA` (mentioned in 13 pages) and `chargeback` (17 pages) return 0 or 1 result. The four resource pages are not in the search index at all, so searching for *glossary*, *checklist*, *FAQ* or *tip menu template* never surfaces them. Evidence: `_layouts/search.html:69-127`, `assets/js/main.js:441-552`; see §3.
- **The site has no memory of the reader.** Progress exists only as a page-scroll bar (`_layouts/guide.html:4`). There is no “read” state, no “continue where you left off”, no tickable checklist. The only persisted value is the theme (`localStorage.setItem("mh-theme", …)`, `assets/js/main.js:58`).
- **Guide pages push the article below the fold.** The hero plus the 12-item “On this page” band means the first paragraph starts at roughly 850 px on a 1280×900 desktop; on mobile the hero, an expanded-height level switcher and a guide-drawer row put the first paragraph at roughly 880 px, just outside an 844 px viewport.
- **Useful artefacts are static.** The first-week checklist and the 30-day plan render disabled checkboxes (`_site/resources/first-week/index.html` — `task-list-item-checkbox disabled`), cannot be ticked, cannot be printed via a button, and nothing links them from the curriculum (0 guide files link to `/resources/first-week/`, `/resources/glossary/` or `/resources/faq/`).
- **Trust CTAs dead-end.** The header Support button appears on every page and points to `/support/`, which currently says “Tip links are being set up.” (`_data/support.yml:5`, `_config.yml` support flag, `_includes/header.html:273`). A sitewide footer notice also says “This website is still under construction, so pages and guides may change.” (`_config.yml:151`). Both undercut the otherwise strong “checked by working models / sources on every guide” position.

**Overall: B− for content and structure, C for reader utility, D+ for search.**

| Dimension | Grade | One-line reason |
|---|---|---|
| Find the right guide in 30 seconds | B− | Clear levels and paths, but search is meta-text only and cannot find terms in the body. |
| Start-here path | B | Strong hero CTA and 30-day plan; no explicit “which of these is you?” router. |
| Level hubs | B+ | Ordered lists and next-level callouts; no time estimate, top start CTA, progress or outcome summary. |
| Guide reading flow | B | Good TOC/sidebar/pager, but TOC band and mobile controls delay the first paragraph. |
| Guidebook | B | Beautiful and unique, but overlaps the other complete indexes and has no progress or time totals. |
| Search | D+ | Searches 158 items using title/description only; resources absent; weak empty state. |
| Resource pages | B− | Excellent content; no TOC on 200–250-line pages; missing Resources breadcrumb; static checklists; no copy tools. |
| Category / roundup pages | B+ | Good related-guide cards and roundup sidebars. Journal has no curated “start here” for newcomers. |
| Mobile vs desktop | B− | Mobile TOC collapse is right; three stacked controls before the article are not. |
| Next-step CTAs | C+ | Support dead-end; no cross-level handoff at the end of a series; retention only via footer socials/RSS. |
| Printable / worksheets | C | Print CSS exists; no print button, disabled checkboxes, no print header. |
| Saved progress / bookmarking | F | None. |
| Glossary tooltips / deep links | F | None; glossary terms have no `id` anchors. |
| Empty states | C | Search zero-result state points only at Journal topics; category “not open yet” state is good. |
| Trust and wayfinding | B− | Strong sources and editorial policy, weakened by construction notice, support placeholder and no byline on guides. |

---

## 2. What a new model actually experiences

1. **Home → first guide (works).** Hero says “The honest guide to starting on Stripchat” with “Start with How Stripchat Works” and “Jump to the 30-day plan” (`_layouts/home.html:38-54`). A new model can be inside guide 1 in one click. This is the strongest part of the journey.
2. **Home → “which guide?” (mostly works).** The “Start here” ledger (`_layouts/home.html:146-199`) explains Starter / Intermediate / Advanced in plain language, and the guides mega menu exposes six titles per level plus “All 14 / 10 / 8 guides”. A reader who does not know the vocabulary (“StripScore”, “geoblock”, “chargeback”) has no fast way to get an answer unless they open the glossary themselves.
3. **Search (fails).** Query `geoblock` shows “0 of 0 results” and “Nothing matched. Try a shorter phrase, or browse by topic.” (screenshot of `/search/?q=geoblock`, 17 Dec 2026). “By topic” links to Journal topics, not to the glossary entry that defines geoblock or the privacy guide that explains it.
4. **Reading a guide (content is good; framing is heavy).** Hero 460 px + TOC band 250–300 px before any prose. Sidebar is a 14-item guide list, the TOC is a 12-item band, and the pager is at the end. The actual writing is clear, cited, and ends with a checklist and sources.
5. **First-week checklist (can’t use it).** `/resources/first-week/` looks like a checklist but the 34 boxes are `disabled`; there is no print button and no way to save ticks. Same for the 30-day plan and every guide’s `## Checklist` section.
6. **Returning the next day (nothing remembers).** No page knows you read guides 1–4. The home page still says “Start with How Stripchat Works”; the sidebar does not mark read guides; the guidebook does not show progress.
7. **Finishing the starter series (soft dead end).** Guide 14’s pager says “End of the series — Back to the starter hub” (`_layouts/guide.html:140-147`). The hub has a callout to Intermediate (`_layouts/level.html:103-110`), so the handoff exists one click late and only if the reader goes back to the hub.
8. **Supporting the site (dead end).** Header Support → `/support/` → “Tip links are being set up.” Even the home page’s “If this helped, you can leave a tip” block (`_layouts/home.html:476`, `_includes/support-cta.html`) leads there.

---

## 3. Friction inventory with evidence

Severity: **H** = blocks a core task, **M** = adds friction or erodes trust, **L** = polish.

### Find and search

**F1 — Search only indexes title, description and subtitle. (H)**
`_layouts/search.html:72` builds `data-search` from `g.title`, `g.description`, `g.level`, `g.subtitle`; posts at `:116` use title, description, category and year. `assets/js/main.js:452` lowercases that attribute into the only haystack; `:478` does a plain `indexOf`.
Measured against the built index (158 items = 48 guides + 107 articles + 3 roundups):

| Query | Search results | Pages containing the term in body |
|---|---:|---:|
| `geoblock` | 0 | 2 |
| `dmca` | 0 | 13 |
| `chargeback` | 1 | 17 |
| `glossary` | 0 | (resource page absent from index) |
| `checklist` | 2 | (first-week checklist absent) |
| `tip menu` | 6 | 88 |

**F2 — Resource pages and hub pages are not searchable at all. (H)**
`/resources/glossary/`, `/resources/first-week/`, `/resources/tip-menu-templates/`, `/resources/faq/`, `/guidebook/` and `/guides/` do not appear as `<li data-type=…>` entries in `_layouts/search.html`. The resources index card claims “Everything on the site, filtered as you type.” (`resources/index.html:118`). It is not true today.

**F3 — Search default state is a firehose, not a way in. (M)**
On `/search/` with no query the page says “24 of 158 results” and renders the first 24 guide/journal rows. No popular queries, no grouping by type, no “Start here” cards, no count per type. Filters only cover All / Guides / Journal / Roundups (`_layouts/search.html:52-61`), with no level or platform filter (Starter, Intermediate, Advanced, My.Club, Safety).

**F4 — Zero-result state offers the wrong escape route. (M)**
`_layouts/search.html:130-133`: “Nothing matched. Try a shorter phrase, or browse by topic.” The only link is `/news/categories/` (Journal topics). It should offer the glossary, the first-week checklist, popular guides and a way to report a missing term. Confirmed live with `geoblock`.

**F5 — No search entry point except a page. (M)**
Header has an icon link to `/search/` (`_includes/header.html:253-257`); mobile drawer lists “Search the site” under Resources (`:415`). There is no inline field, no `/` or `⌘K` shortcut (`assets/js/main.js` has no such key handler), and the user must load a separate page before typing. The 404 page does have a real form (`404.html:30-44`), which is better than the header.

### Choose and start

**F6 — No explicit “which of these is you?” routing. (M)**
Home has a level ledger and a good hero; `/guides/` has a clear lede and path cards. Neither asks the three questions a new model can actually answer: *I’ve never broadcast*, *I just got approved*, *I’ve streamed for a month*. The information exists in blurbs; the reader has to translate it.

**F7 — Level hubs lack time and outcome framing. (M)**
`_layouts/level.html` opens with kicker, name, blurb, “14 guides · read in sequence”, then the list. It does not say how long the level takes (Starter is 14 guides / ~1 h 49 min; Intermediate 10 / ~1 h 12 min; Advanced 8 / ~58 min; Safety 6 / ~51 min; My.Club 10 / ~1 h 42 min) or what the reader can do at the end. There is no primary “Start guide 01” button at the top; the reader must find row 01 in a 14-row list.

**F8 — End of a level is a dead end in the pager. (M)**
`_layouts/guide.html:140-147` sends the last guide back to the level hub rather than to the first guide of the next level. The “Continue to intermediate” callout only exists on the hub (`_layouts/level.html:103-117`). The 30-day plan is guide 14 and is labelled “Capstone” in the mega menu, but no guide page points to it as “next” from guide 13.

**F9 — Two complete indexes compete. (L)**
`/guides/` and `/guidebook/` both answer “show me everything”; `/sitemap/` is a third. The guidebook is the most distinctive of the three and is not linked from any guide page or level hub (only header nav and footer “All guides”). The guidebook has no progress, no total reading time, and no “continue” affordance (`_layouts/guidebook.html:124-294`).

### Read

**F10 — TOC band consumes the first desktop viewport. (H)**
`_layouts/guide.html:59-61` renders `_includes/toc.html` with `class="toc--band"` before `.docs__layout`. `_includes/toc.html:20` ships `<details class="toc toc--band" open>` and only removes `open` below 48 rem (`:26-33`). At 1280×900 the hero ends at ~460 px and the 12-link, 3-column band ends at ~850 px; the first paragraph begins at ~865 px. Every one of the 48 guides has this band.

**F11 — Mobile puts three controls between hero and prose. (H)**
At 390×844: "On this page" row, then the `level-switch` rendered as three full-width stacked buttons (Starter / Intermediate / Advanced, ~130 px tall), then the "All 14 starter guides & this page" drawer row. First prose starts at ~880 px. The level switcher is a navigation control, not content, and the reader is already told the level in the breadcrumb and “Starter · Guide 1 of 14”.

**F12 — No byline or review signal in the guide hero. (M)**
The guide hero shows title, subtitle, reading time and level (`_layouts/guide.html:37-50`). Authorship exists only in the footer (“Written by KINKWILDE…”), the home quote and the About page. The Sources section is at the very bottom after the checklist. “Last updated” is printed at `_layouts/guide.html:111-112` but every guide currently shows the same date (17 December 2026), because guides use `date` and none have `updated:`; the footer date therefore reads as a build artifact rather than a review date.

**F13 — Related guides show titles only and silently drop two of four. (L)**
Each guide declares four related slugs; `_includes/related-guides.html:19-27` skips the previous/next guide, so the reader typically sees two. The rows show title + reading time only (`:36-41`) even though front matter has a useful `subtitle` and the level is known.

### Act and return

**F14 — Checklists are decorative. (H)**
`resources/first-week/index.md` uses GFM `- [ ]`; kramdown emits `<input … disabled>` for each item. `assets/js/main.js` never enables them. The 30-day plan (`_guides/starter/30-day-launch-plan.md`) and most guide “Checklist” sections use the same syntax. There is no print button anywhere (`window.print` does not appear in the repo), although a print stylesheet exists (`assets/css/main.css:11955-12002`).

**F15 — No saved progress, bookmarking or “continue reading”. (H)**
Only `mh-theme` is written to localStorage (`assets/js/main.js:58`). The “progress” bar (`_layouts/guide.html:4`, `main.js:296-360`) is scroll position, not curriculum progress. The site is offline-capable and privacy-first, so local-only progress would fit perfectly.

**F16 — Zero curriculum → resource links. (H)**
Across all 48 guides: 0 links to `/resources/glossary/`, 0 to `/resources/first-week/`, 0 to `/resources/faq/` (only 2 guides link the tip-menu templates). A model reading “geoblock” in the privacy guide has no path to the definition unless they happen to open the Resources mega menu first.

**F17 — Resource pages lack in-page navigation and the right breadcrumb. (M)**
`_layouts/page.html:9-14` hard-codes `Home → page.title`. On `/resources/glossary/` the crumb is “Home / Stripchat glossary for models”, with no “Resources” rung. `page.html` never includes `toc.html`, so the 203-line glossary, 251-line tip-menu templates and 12-question FAQ have no jump links or scrollspy. Print styles hide the header but the resource page opens with a large decorative opener on A4.

**F18 — Tip-menu templates cannot be taken away. (M)**
Four complete menus plus a pricing ladder, priced in tokens and USD (`resources/tip-menu-templates/index.md:72-196`). The JS already has a `[data-copy]` clipboard helper (`assets/js/main.js:554-579`) used only for the email address. No table has a copy/CSV/print control. The table scrolls horizontally on mobile (`main.css:2446-2456`).

**F19 — Glossary terms are not addressable or reusable. (M)**
`resources/glossary/index.md:17-198` uses `<dl class="glossary">` with no `id` on any `<dt>`, so you cannot link a guide to `#geoblock` or `#stripscore`. “Chargeback” appears twice (`:43` and `:170`, the second says “See above”). There is no glossary filter, A–Z index or search box. Nothing inline in guides offers a definition.

**F20 — FAQ is a closed accordion with no overview. (L)**
12 `<details>` items (`resources/faq/index.md`), all closed by default, no theme grouping, no jump links, no expand-all. Good answers, hidden doors.

**F21 — Guidebook is not connected to reading. (L)**
`_layouts/guidebook.html` renders 48 plates + roundups, jump bar at top (`:93-119`), “Where everything else lives” rooms at bottom. It is a showcase, not a reading tool: no read state, no time totals, no “continue”, and no link in from guide pages.

### Trust, CTAs and retention

**F22 — Sitewide “under construction” notice. (M)**
`_config.yml:151` sets `ui.notice: "This website is still under construction, so pages and guides may change."`; `_includes/notice.html` renders it as a visible aside after the footer on every page (confirmed in `_site/index.html` and every built page). For a site whose pitch is “sources checked, written with working models”, this is the loudest trust signal on the page and it contradicts the pitch.

**F23 — Support CTA dead-end. (H)**
`_data/support.yml:5` sets `placeholder: true`. The footer support band is correctly hidden (`_includes/footer.html:92`), but the header Support button (`_includes/header.html:273-278`) is unconditional, the home support block (`_layouts/home.html:476`, `_includes/support-cta.html`) is unconditional, and every article footer has “Did this help? … Support the site” (`_layouts/post.html:126-132`). All three lead to `/support/`, which says “Tip links are being set up.” (`_site/support/index.html`).

**F24 — “Journal” is a firehose with no start-here for a new reader. (M)**
107 live articles at one a day; `/news/` opens with a lead story then a contact sheet of 40 cards, plus “Page 1 of N”. Topics exist (`/news/categories/`, 12 topics) and roundups exist (3 live). There is no “start with these ten” or “best of” entry point; a new model arriving from a search result has no sense of where the durable guides are versus the daily notes. Naming “Journal” also reads as diary rather than articles, though the mega menu labels it “Latest” and “By topic”.

**F25 — Next-step / stay-in-touch options are footer-only. (L)**
No email capture is a stated house rule (`privacy/index.md:17`), and that should stay. The alternatives — Telegram channel and subreddit (`_data/social.yml`) plus RSS — appear in the footer and mobile drawer but not at the end of a guide or article. A reader who finishes guide 1 gets a pager, related guides and a support CTA, but no “new guides / weekly digest” option.

**F26 — Checkbox accessible names lose spacing around bold text. (L)**
Kramdown's generated `aria-label` for task items reads “Build a tip menu with actions , not just prices.” (space before comma) because the label is assembled from text nodes around `<strong>`. Cosmetic for screen readers, but easy to fix when checklists are upgraded.

---

## 4. Ranked improvements

Impact 1–5 (5 = changes the reader journey). Effort S = under a day, M = 1–2 days, L = 3–5 days. Priority is ordered by impact ÷ effort with uniqueness to this audience weighted in.

| # | Improvement | Impact | Effort | Evidence | Why it matters / uniqueness |
|---|---|---|---:|---|---|
| **R1** | **Search 2.0:** full-text + headings + resource pages in a generated JSON index; match snippets with `<mark>`; section deep links; level/platform filters; real zero-result recovery; header field + `/` shortcut | 5 | L | F1–F5 | The single biggest failure. Makes 48 guides, 107 articles and 4 resources findable by the words cam models actually use (“geoblock”, “chargeback”, “DMCA”, “tip menu”). |
| **R2** | **“Find your starting point” router + level hubs 2.0:** 3-question chooser on `/guides/` and 404; hub top CTA, total time, “what you’ll be able to do”, progress strip, next-level handoff | 5 | M | F6–F8 | Delivers the 30-second promise; uses content that already exists; no new writing required. |
| **R3** | **Guide reading flow + trust block:** compact sticky “Contents” (sidebar accordion on desktop, one-row sheet on mobile), compress mobile level switcher, move first paragraph into first viewport; byline/review/sources/correction row in hero | 5 | M | F10–F12 | Touches every one of the 48 guides and every future guide. Highest impressions per line of code. |
| **R4** | **Reading progress & “Continue reading”** (local-only): mark-as-read, ticks in sidebar/hubs/guidebook, home continue card, `Mark as read → Next` at end | 4 | M | F15 | Turns a library into a course. Privacy-first (localStorage, no accounts) is on-brand and rare among guide sites. |
| **R5** | **Interactive, printable checklists:** enable task-list checkboxes with local persistence on first-week, 30-day plan and guide `## Checklist`; progress count; `Print this checklist`; print header/footer | 4 | M | F14, F16, F26 | Directly useful off-screen — the moment a model sits down to set up an account. Currently the boxes are disabled. |
| **R6** | **Glossary as a data source:** `_data/glossary.yml` → page + `glossary.json`; `id` anchors, search/filter, A–Z; first-mention inline definition popovers in guides; deep links | 4 | L | F19, F16 | Removes the biggest comprehension barrier (“what is a geoblock?”) without writing new content. Genuinely useful, not a gimmick if restrained to first mention. |
| **R7** | **Trust hygiene:** remove/reword construction notice; hide Support CTA while placeholder; add real `reviewed:` dates, author and “sources checked” count to guide hero; add “Report a correction” link | 5 | S | F12, F22, F23 | Zero-risk, high-trust. Removes two contradictions that currently make the site look unfinished. |
| **R8** | **Fix support dead-end without hiding generosity:** if tips are not ready, point header/support CTAs at a short “How this stays free” section on `/support/` (or `/about/#support`) that explains the model and says tips are coming | 4 | S | F23 | Keeps the free/no-ads promise visible without a broken button. |
| **R9** | **Resource cross-links from guides:** “Reference” sidebar card (Glossary, First-week checklist, Tip-menu templates, FAQ) + inline links where terms appear; resource pages link back to starter guides | 4 | S | F16 | Connects the two halves of the site; zero guide → glossary links today. |
| **R10** | **Search entry points:** inline header search field (or overlay) with `/` and `⌘K`; search field at top of mobile drawer; keep `/search/` as the full results page | 3 | M | F5 | Removes a page load from every lookup. |
| **R11** | **Level hub factual upgrade:** add total reading time to `_data/levels.yml` (or sum in Liquid), “Start guide 01” primary button, “you are here” progress strip, outcome bullets pulled from `blurb` | 3 | S | F7 | Makes the 30-second decision concrete. |
| **R12** | **Cross-level pager handoff:** last guide of each level → first guide of next level with its reading time; keep hub link as secondary | 3 | S | F8 | Readers who follow “Next guide” currently hit a wall. |
| **R13** | **Rich related guides:** show `subtitle`, level chip and reading time; present 3 cards; add one line explaining the relation when a cross-track link is used | 3 | S | F13 | Better next-read conversion from the bottom of a guide. |
| **R14** | **Resource page structure:** `Home › Resources › Page` crumbs; `On this page` TOC for glossary/tip-menu/FAQ; end-of-page next step | 3 | S | F17 | Long reference pages become scannable; fixes wrong breadcrumb. |
| **R15** | **Tip-menu take-away tools:** “Copy menu” and “Copy as CSV” per table (reuse `[data-copy]`), print button, and a small token → USD calculator in the intro | 3 | M | F18 | The templates are already excellent; making them exitable as text is the missing last step. |
| **R16** | **FAQ upgrade:** group by theme (money, safety, hours, equipment), jump links, expand/collapse all, search box; keep `<details>` | 2 | S | F20 | 12 good answers, currently behind 12 closed doors. |
| **R17** | **Guidebook as the course map:** add progress, total time per level, “continue” and a link from every guide/sidebar; differentiate its job from `/guides/` (map vs decision page) | 3 | M | F9, F21 | Turns the strongest design asset into a reading tool. |
| **R18** | **Curated entry for the Journal:** “Start with these” / “Best of” card on `/news/`; clearer nav label “Articles (Journal)”; link roundups from the top | 3 | S | F24 | Protects newcomers from the 107-article firehose and showcases the durable pieces. |
| **R19** | **Retention without email:** “New guides” card at guide/article end with Telegram channel + RSS; optional weekly digest posted to Telegram; no email capture (respects house rule) | 3 | S | F25 | Gives a repeat visit path that matches the site’s privacy promise. |
| **R20** | **Search default / empty state as a browse page:** on `/search/` with no query show 3 start cards + popular terms; on zero results show glossary, checklist, tip-menu, first guide and “ask me” | 3 | S | F3, F4 | Converts dead ends into routes. |
| **R21** | **Reading utilities:** “Copy link to section” on H2 hover/focus, “Print guide”, reading-time-remaining in the sticky TOC | 2 | S | — | Small, expected reading affordances; low risk. |
| **R22** | **Print polish:** print header with guide title, URL and checked date; hide TOC/related/pager/testimonial/support blocks; force black-on-white tables; page-break rules for checklists | 2 | S | F14 | Makes the “printable” claim true and clean. |
| **R23** | **Image delivery:** serve AVIF/WebP with JPEG fallback for hero and lifestyle images (build step), keep `<picture>` art direction | 2 | M | performance | Home LCP image is a 126 KB JPEG (97 KB mobile); performance is already decent, so this is last. |

### Priority sequence

1. **This week (R7, R8, R12, R14, R9, R20, R19):** trust fixes, dead-end fixes, resource links, zero-result fallback. All S, nearly all template/CSS text changes.
2. **Next sprint (R3, R11, R13, R16, R18):** reading flow + hub facts + FAQ + Journal entry. High visible impact.
3. **Then the flagship (R1, R2, R4, R5, R6, R10, R15, R17):** search 2.0, router, progress, checklists, glossary data model. These deserve design time and are what would make the site best-in-class.

---

## 5. Wireframes for the top five

### R1 — Search 2.0 (full-text, section-aware, resource-aware)

**Page: `/search/` (results) and header overlay**

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [logo]   Guides  Journal  Resources  Guidebook  About   [🔍 q: geoblock…]  │
├──────────────────────────────────────────────────────────────────────────────┤
│  FIND THINGS                                                                 │
│  Search                                                                      │
│  ┌──────────────────────────────────────────────┐  ┌────────┐                │
│  │ 🔍 geoblock                                  │  │ Search │                │
│  └──────────────────────────────────────────────┘  └────────┘                │
│  [All results] [Guides] [Resources] [Journal] [Roundups]                     │
│  [Starter] [Intermediate] [Advanced] [My.Club] [Staying safe]               │
│                                                                              │
│  7 results for “geoblock”                                    Most relevant   │
│  ─────────────────────────────────────────────────────────────────────────── │
│  GLOSSARY · RESOURCE                                                         │
│  Geoblock                                             → /resources/glossary/  │
│  Blocking your stream in specific countries or regions, usually to keep…     │
│  ─────────────────────────────────────────────────────────────────────────── │
│  GUIDE · STARTER · 9 min · § “Geoblock and privacy”                          │
│  Cam Safety, Privacy and Legal Basics                                        │
│  …a [geo-block] is a visibility control, not anonymity. It can be bypassed…   │
│  → opens /guides/starter/legal-privacy-safety/#geoblock-and-privacy          │
│  ─────────────────────────────────────────────────────────────────────────── │
│  …                                                                            │
└──────────────────────────────────────────────────────────────────────────────┘
```

**Default state (no query):**
```
  Start with one of these
  [ Guide 01 · How Stripchat Works · 8 min ]  [ First-week checklist ]
  [ The guidebook · all 48 guides ]            [ Tip menu templates ]
  Popular:  tip menu · StripScore · chargeback · geoblock · DMCA · payout
```

**Zero results:**
```
  Nothing on the site uses “<term>” yet.
  Try:  Geoblock (glossary)  ·  First-week checklist  ·  Tip menu templates
  Still missing? Tell me what you were looking for →  /contact/
```
(Only show terms that actually exist; if a near-match exists, show “Did you mean …”.)

**Interaction and implementation**
- Build `/assets/search-index.json` (Liquid page with `layout: null`, `permalink: /assets/search-index.json`, `---` front matter). For each guide, post, roundup and resource page emit:
  `{url, type, title, description, level, track, minutes, headings:[{id,text}], body}` where `body` is `strip_html | truncatewords: 400` and `headings` come from `content` h2 splits (same logic as `_includes/toc.html`). `jsonify` every value.
- `main.js` fetches once (`fetch('/assets/search-index.json')`, cache in memory), normalises, and scores: title match ×5, heading ×3, description ×2, body ×1; prefix boost; tie-break by reading order. Results paginate 20 at a time; keep `data-search-more`.
- When the match is in a heading, render the heading as a section link (`url#id`) so the reader lands exactly on “What a token is worth”.
- Snippet: find first match in body, take ~140 chars around it, wrap term in `<mark>`, encode HTML via DOM text nodes (never `innerHTML` with raw content).
- Keep the URL sync (`history.replaceState`) and `?q=` deep link already in `main.js:546-551`.
- Add search field to header (desktop ≥ 70 rem) and mobile drawer top; `/` when focus is not in an input opens the field; `⌘K`/`Ctrl+K` same. Enter goes to `/search/?q=…` only from non-search pages; on `/search/` filter live.
- Add `SearchAction` structured data only if the page consumes `?q=` (it does).
- Privacy: all filtering stays client-side; do not send queries to analytics. Track only `search_zero_result` count if desired.
- Test: the five vocabulary queries in F1 must return their pages; check `dmca`, `geoblock`, `chargeback`, `glossary`, `first week`, `tip menu template`. Measure index size (target < 250 KB raw / < 60 KB gzip).

---

### R2 — “Find your starting point” router + level hubs 2.0

**`/guides/` top section (before the existing path cards):**

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  THE CURRICULUM                                                              │
│  Every Stripchat guide, in reading order                                     │
│  32 Stripchat guides · 3 levels · 6 safety guides · 10 My.Club guides        │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────────┐│
│  │  START HERE — WHICH OF THESE IS YOU?                                    ││
│  │  ┌────────────────────────┐ ┌────────────────────────┐ ┌───────────────┐││
│  │  │ I've never broadcast   │ │ I just got approved    │ │ I've streamed │││
│  │  │ → Guide 01: How        │ │ → First-week checklist │ │ a month or    │││
│  │  │   Stripchat Works      │ │ → 30-day launch plan   │ │ more          │││
│  │  │ 8 min · Starter        │ │ 10 min · printable     │ │ → Intermediate│││
│  │  └────────────────────────┘ └────────────────────────┘ └───────────────┘││
│  │  Also: [Adding My.Club →]  [Staying safe →]                             ││
│  └──────────────────────────────────────────────────────────────────────────┘│
│                                                                              │
│  (existing Starter / Intermediate / Advanced / Safety / My.Club paths)       │
└──────────────────────────────────────────────────────────────────────────────┘
```

**Level hub (`/guides/starter/`):**

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  Home / Guides / Starter                                                     │
│  START HERE                                                                  │
│  Starter                                                                     │
│  Everything you need before and during your first month on Stripchat…       │
│  14 guides · read in sequence · about 1 h 49 min                              │
│                                                                              │
│  [ Start guide 01: How Stripchat Works  → ]    [ See the guidebook ]         │
│  Your progress (this device only)  ▢▢▢▢▢▢▢▢▢▢▢▢▢▢  0 of 14  · Reset          │
│                                                                              │
│  01  How Stripchat Works (and What It Really Takes)        8 min   [Read]    │
│  02  Sign-Up, Age Verification & Account Security          7 min   [Read]    │
│  …                                                                           │
│  ✓ 04  Cam Setup: Camera, Light and Microphone              3 min   [Read]   │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────────┐│
│  │ NEXT · Finished the starter series?                                     ││
│  │ Intermediate — 10 guides · about 1 h 12 min · the machine, offers,      ││
│  │ pricing and retention.                [ Start Intermediate guide 01 → ] ││
│  └──────────────────────────────────────────────────────────────────────────┘│
└──────────────────────────────────────────────────────────────────────────────┘
```

**Interaction and implementation**
- Router is static HTML links (no JS required); place on `/guides/`, at the top of `/guides/starter/` on mobile, in the mobile drawer as the first entry, and in the `404.html` “Start a guide” panel. Do **not** add a fifth top-level nav item.
- Add `total_time: 109` (etc.) to each level in `_data/levels.yml` and `stages` counts or derive with a Liquid `inject: 0 | plus` loop if preferred. The numbers above are the current sums of `reading_time`.
- Progress uses the R4 store; without JS the strip simply does not render (no broken boxes).
- Hub copy: add one “By the end you can…” sentence per level using existing blurbs; avoid new claims.
- Next-level CTA at the bottom replaces the current generic callout, and the last guide’s pager (R12) points at the same destination.

---

### R3 — Guide reading flow + trust block

**Before (measured 1280×900):**
```
header 72  ·  hero 388  ·  TOC band 300  ·  first prose at ≈865px
sidebar (14 links)  |  article
```

**After (desktop):**
```
┌──────────────────────────────────────────────────────────────────────────────┐
│ header (auto-hides on scroll down, returns on scroll up)                     │
├──────────────────────────────────────────────────────────────────────────────┤
│ Guides / Starter                                     Starter · Guide 1 of 14 │
│ 01                                                                           │
│ How Stripchat Works (and What It Really Takes)                               │
│ Understand the platform before you create an account.                        │
│ 8 min read · By KINKWILDE · Reviewed 17 Dec 2026                            │
│ Sources: 8, checked 17 Dec 2026 · Found an error? Tell me →                  │
├──────────────────────────────────────────────────────────────────────────────┤
│  ┌───────────────────┐  ┌──────────────────────────────────────────────────┐  │
│  │ ▾ On this page    │  │  Stripchat is a live cam platform where models   │  │
│  │   01 What Stri…   │  │  broadcast on camera and viewers watch, chat and  │  │
│  │   02 Who can join │  │  spend tokens. …                                  │  │
│  │   03 Who the Ac…  │  │                                                   │  │
│  │   … (sticky)      │  │                                                   │  │
│  │ ─────────────     │  │                                                   │  │
│  │ ▸ All 14 guides   │  │                                                   │  │
│  │ ▸ Reference       │  │                                                   │  │
│  └───────────────────┘  └──────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

**After (mobile 390×844):**
```
header
Guides / Starter                    Starter · Guide 1 of 14
01
How Stripchat Works (and What It Really Takes)
Understand the platform before…
8 min · By KINKWILDE · Reviewed 17 Dec 2026
[ Starter ▾ ]   [ Contents ▾ ]   [ 14 guides ▾ ]     ← one 44px row, three sheets
Stripchat is a live cam platform…                    ← first prose at ≈520px
```
- Keep the full TOC as an accessible `<details>` on mobile (existing pattern works; it is only 1 row). On desktop move it into the sticky sidebar above the guide list; delete the full-width band. The scrollspy in `main.js:409-439` works unchanged if links point to `.prose h2[id]`.
- Level switch becomes a compact `<details>`/`select`-style control on mobile; on desktop keep the three-item segmented control in the sidebar.
- Trust row is generated from front matter: `author` (site author), `reviewed` (new field; fall back to `date`), and a `sources` count (either new `sources:` field in generated guides or Liquid count of `<li>` after `## Sources`). “Report a correction” links to `/contact/` with a `topic=Correction` query or a prefilled subject.
- Remove the duplicated “Last updated” footer or keep it and make it a real review date; do not show the build date.
- Keep the progress bar (`data-progress`), but it should sit directly under the header, not under the hero.

---

### R4 — Reading progress and “Continue reading” (local-only)

**End of guide:**
```
┌──────────────────────────────────────────────────────────────────────────────┐
│  Last updated …                                                              │
│  ┌──────────────────────────────────────────────────────────────────────────┐│
│  │  ✓ Mark as read          Next guide →  Sign-Up, Age Verification… (7 min)││
│  └──────────────────────────────────────────────────────────────────────────┘│
│  Related guides …                                                            │
└──────────────────────────────────────────────────────────────────────────────┘
```
**Sidebar:**
```
  ▾ All 14 starter guides             3 of 14 read  ███░░░░░░░░░
    01  How Stripchat Works            ✓
    02  Sign-Up, Age Verification…     ✓
    03  Streaming With Other People    ✓
    04  Cam Setup…                     ○  ← current
```
**Home (when returning):**
```
┌──────────────────────────────────────────────────────────────────────────────┐
│  CONTINUE WHERE YOU LEFT OFF                                                 │
│  Guide 04 · Cam Setup: Camera, Light and Microphone · 3 min                  │
│  [ Read it → ]                                                   3 of 14 done│
└──────────────────────────────────────────────────────────────────────────────┘
```
**Guidebook / level hubs:** plates and rows get a small “Read” tick or 2 px top rule; level header shows `3 of 14 read`.

**Interaction and implementation**
- Store `localStorage["mh-progress:v1"] = {"read": {"how-stripchat-works": "2026-12-17", …}}`; no cookie, no account, no server. Wrap all access in `try/catch` (private mode). Key by guide slug (available from `page.url` or a new `data-slug="{{ page.slug }}"` on `.docs__main`).
- Mark as read: explicit button at end of guide, plus the pager’s “Next guide” marks the current guide read when clicked (optionally only if the reader reached the footer — the button is at the footer). Do not auto-mark on scroll.
- Sidebar list items: `main.js` reads the store on load and adds `.is-read` and a `✓` via CSS `::after`; no-JS shows the plain list.
- Home “Continue” card: compute the most recently read guide and the next unread guide in the same level; if none, show the existing “Start here” path. Render statically as a hidden template and hydrate, or render the latest-unread server-side is impossible (local data), so a small JS block that inserts into a reserved slot is right. Keep an SSR fallback (the current hero) if JS is off.
- Privacy page: add one sentence under a “Stored on your device” heading: progress and checklist ticks are saved in your browser only; clearing site data removes them. This is a feature, not a caveat.
- Reset control: “Reset progress” on `/guidebook/` or the `/guides/` footer, with `confirm()`.

---

### R5 — Interactive, printable checklists

**`/resources/first-week/`:**
```
┌──────────────────────────────────────────────────────────────────────────────┐
│  Home / Resources / First-week checklist                                     │
│  CHECKLIST                                                                   │
│  Stripchat first-week checklist                                              │
│  Seven days from approved to actually streaming.                            │
│  [ Print this checklist ]   [ Reset ]             12 of 34 done  ████░░░░░   │
│                                                                              │
│  Before day one                                            3 of 5 done       │
│  ☑ Decide what you will never do on camera, and write it down.              │
│  ☑ Pick a work email you have never used anywhere else.                     │
│  ☐ Pick a username that isn't your real name…                               │
│                                                                              │
│  Day 1 — verification                                      2 of 5 done       │
│  ☑ Complete ID and age verification…                                        │
└──────────────────────────────────────────────────────────────────────────────┘
```
**Print output (A4):**
```
  Mandy's House · Stripchat first-week checklist          mandys.house/resources/first-week/
  Printed 17 December 2026                                12 of 34 done
  ──────────────────────────────────────────────────────────────────────────
  ☑ Decide what you will never do on camera, and write it down.
  ☐ …
```
**Interaction and implementation**
- Mark the container: add `data-checklist` to `_layouts/page.html`’s `.prose` when `page.checklist: true` (front matter on first-week), and to `.prose--guide` on guides that contain `## Checklist` (or always; script no-ops if no inputs). Add `data-checklist-id` from `page.url`.
- `main.js`: for each `.task-list-item-checkbox` inside `[data-checklist]`, remove `disabled`, assign `id=cl-<page>-<index>`, set `aria-label` from the adjacent text (fixes F26), restore checked state from `localStorage["mh-checklist:v1:"+page]`. On change, save `{index: true}` and update the count + per-section counts. Add `.is-done` on the `<li>` for strike/opacity.
- Buttons: `[data-print]` → `window.print()`; hidden if no print support is irrelevant (all browsers support). Place at top of resource page and after guide hero for checklist guides. No-JS fallback text “Print with Ctrl/⌘+P”.
- Print CSS (`assets/css/main.css:11955`): add `[data-checklist] .task-list-item-checkbox { -webkit-appearance: auto; appearance: auto; }` so checked boxes print as boxes; hide `.toc`, `.related`, `.guide-pager`, `.support-cta`, `.testimonial`, `.article__support`, `.guide-updated` on print; `.task-list-item { break-inside: avoid; }`; `@page { margin: 18mm 16mm; }`; add print-only header via CSS `body::before` is fragile — better add a `<div class="print-only print-head">` in the layout populated with `{{ page.title }}` and `{{ site.url }}{{ page.url }}` plus a `data-print-date` span filled by JS.
- The 30-day plan and guide checklists use the same mechanism; keep the wording as is.

---

## 6. R6 — Glossary tooltips and deep links (design sketch)

Because the glossary is a key part of “useful, not gimmicky”, here is the shape without making it noisy:

```
Glossary page
[ Jump to: Money & scoring · Shows & offers · Discovery · Safety · Tech ]
[ Filter terms…                                              ]  A–Z

  Geoblock                                         #  ← copyable anchor
  Blocking your stream in specific countries or regions, usually to keep
  it away from where you live… [Read the privacy guide →]
```

**Inline in a guide (first mention only):**
```
  …review your [geoblock] before you broadcast.
                   ▲ dotted underline
                   └─ popover on hover / focus / tap:
                      ┌───────────────────────────────────────┐
                      │ Geoblock                              │
                      │ Blocking your stream in specific      │
                      │ countries or regions…                 │
                      │ Glossary → #geoblock                  │
                      └───────────────────────────────────────┘
```
- Single source: `_data/glossary.yml` with `term`, `anchor`, `group`, `summary`, `body` (markdown/HTML), `related` (optional guide URL). Render the page from it, and `assets/glossary.json` for the JS.
- Inline matching: only first occurrence per page, only in `.prose p, .prose li`, skip `a`, `strong`, `h1-h3`, `code`, and existing `.term`. Wrap as `<a class="term" href="/resources/glossary/#geoblock" data-term="geoblock">geoblock</a>`; JS enhances to popover, link still works without JS. Do not auto-link inside the glossary page itself.
- Keep definitions short in popovers (the first sentence or `summary` field), with a “Read more” link. No auto-link inside quotes/examples.
- Deep links: every `<dt id="…">` gets a `#` anchor link on hover/focus; add “Copy link” to the glossary; update guide links to use anchors.
- Fix the duplicate “Chargeback” entry and cross-reference it properly.

---

## 7. Quick wins (ship first)

1. **Remove the under-construction notice** (`_config.yml:151`) or replace it with a real freshness line (“Every guide lists its sources and last-checked date”).
2. **Stop the Support dead-end:** hide the header Support button and home/post support blocks while `support.placeholder` is true, or point them at a “How this stays free” section that is actually useful.
3. **Add body text to the existing search haystack** immediately: in `_layouts/search.html`, append `{{ g.content | strip_html | escape | truncatewords: 150 }}` (and same for posts) to `data-search`; add four resource list items. This alone fixes `geoblock`, `DMCA`, `chargeback`, `glossary`, `checklist`.
4. **Collapse the TOC band by default on desktop too**, or move it into the sticky sidebar; first paragraph moves up ~250 px on 48 pages.
5. **On mobile, replace the stacked 3-button level switch with a compact `Starter ▾` control** and fold the guide-drawer to one row; first prose moves up ~350 px.
6. **Make the last guide in a level point to the next level’s guide 1** (with the hub link as a secondary link).
7. **Add a “Print this checklist” button** and enable task-list checkboxes with localStorage on `/resources/first-week/`, the 30-day plan and guide checklists; fix the `aria-label` spacing.
8. **Add a “Reference” card to the guide sidebar/footer** linking Glossary, First-week checklist, Tip-menu templates and FAQ — currently 0 guides link to glossary/first-week/FAQ.
9. **Give resource pages a `Home › Resources › Page` breadcrumb and an “On this page” TOC**; add a print button.
10. **Add “Copy menu” / “Copy as CSV” buttons to each tip-menu table** using the existing `[data-copy]` helper.
11. **Add `id` anchors to glossary `<dt>` terms** and link one term from a guide to prove the pattern.
12. **Add time totals to level hubs and guidebook** (Starter ~1 h 49, Intermediate ~1 h 12, Advanced ~58 min, Safety ~51 min, My.Club ~1 h 42).
13. **Make the hero’s “Starter · Guide 1 of 14” a link to the hub**, and add “All 48 guides · Guidebook” to the sidebar summary.
14. **Replace the zero-result message** with links to Glossary, first-week checklist, tip-menu templates and the first guide.
15. **Add a Telegram + RSS “new guides” line at the end of guides/articles** (no email capture, consistent with the no-email stand).

---

## 8. What not to build

- **No email capture, popups, exit-intent or “free PDF in exchange for your email”** — it contradicts the house rule and the privacy promise.
- **No AI chatbot/“Ask Mandy”** — without a retrieval layer and editorial control it will invent platform rules, which is the one thing this site must never do. Search + glossary answers the same need safely.
- **No streaks, badges that shame, or engagement counters** — the audience is new models; pressure mechanics are the opposite of the tone.
- **No comments, forums or user profiles** — moderation burden and privacy risk; Telegram/Reddit already exist as the community layer.
- **No infinite scroll on the Journal** — the paginated contact sheet is fine; keep URLs stable.
- **No fake scarcity, fake testimonials, earnings screenshots or “as seen on” badges** — the current restraint is the brand.
- **No redesign of the visual identity** — the editorial/magazine system is distinctive and works; this audit is about reader mechanics, not a restyle.

---

## 9. Measurement plan

The site already loads Umami in production (`_includes/head.html`; Cloudflare/Umami endpoints in CSP). Add a small set of cookieless, non-identifying events:

| Event | Where | What it tells you |
|---|---|---|
| `search_query` | `/search/` | Volume of search use; do **not** send the query text (privacy). |
| `search_zero_result` | `/search/` | Count only; pair with manual sampling. |
| `search_result_click` | result list | Which result types win. |
| `router_click` | `/guides/` router | Which starting point new readers pick. |
| `guide_mark_read` | guide footer | Completion rates per level. |
| `checklist_tick` | checklists | Whether the printable tools are used. |
| `tip_menu_copy` | templates | Whether the take-away tools land. |
| `glossary_term_open` | inline term | Whether tooltips help or annoy. |

Qualitative checks: run five first-time readers through “find the geoblock answer”, “start from zero”, “print the first-week checklist” and time them; re-run after R1–R5.

Technical checks for the implementation: `npm run check` (repo gate), link checker for new glossary anchors, JSON index parse/weight budget, print preview of first-week at A4, mobile screenshots at 390×844, keyboard-only pass on search and TOC, and no-JS pass on checklists/search fallback.

---

## 10. Appendix — inventory and audit notes

- 48 guide pages: Starter 14 (109 min), Intermediate 10 (72 min), Advanced 8 (58 min), My.Club 10 (102 min), Staying safe 6 (51 min). Every guide page has a TOC band, related section and pager.
- 107 live journal articles + 3 live roundups + 158 search entries total (48 + 107 + 3).
- 4 on-site resources: Glossary (203 lines), First-week checklist (91), Tip-menu templates (251), FAQ (12 questions). All use `layout: page`, which has no TOC and no progress bar.
- Search built page: ~137 KB HTML (>30 KB gzip); index is attribute-based; no server.
- CSS: 15,560 lines, ~218 KB raw / ~40 KB gzip; print rules at `assets/css/main.css:11955`.
- JS: 1,257 lines, ~19 KB; features: theme, drawer, mega menu, scroll progress, search, copy-to-clipboard, lightbox, service worker, auto-hiding header, ripple. No progress store, no search shortcut, no print control.
- Guidebook: 82 KB HTML, plates for all 48 guides + roundups, jump index, no progress.
- Support: placeholder true (`_data/support.yml:5`); site notice at `_config.yml:151`.
- Tests performed: parsed `_site/search/index.html` for `data-search` haystacks; compared against `_guides`/`_posts`/`resources` body text; inspected `_site` guide/resource/guidebook/search HTML; live screenshots at 1280×900 and 390×844 of home, guide, search results, empty search, and mobile guide; curl size checks for CSS/JS/HTML; grep for `data-copy`, `window.print`, `localStorage`, glossary `id`s.

*Report written to `/Users/stephenbull/.hermes/cache/scratch/improve_reader_experience.md`. No repository files were modified.*

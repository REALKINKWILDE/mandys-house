# Mandy's House — organic SEO and distribution growth plan

Read-only audit. No repo file was edited. Written 17 December 2026 against `mandys-house/_site` (build
11:15), `_includes/seo.html`, `_data/*`, `_layouts/*`, the 48 master guides in `cam-guides/`, the 377
post sources in `_posts/`, and the live site at https://mandys.house.

**What this report is not.** It does not re-audit titles, descriptions, canonicals or JSON-LD validity —
those already pass (205 indexable pages, 0 title/description budget failures, 0 duplicate descriptions,
valid JSON-LD on every page, 327 guide links). It looks for the next layer: demand coverage, cluster
architecture, editorial formats, tool assets, freshness, and the authority/distribution work that has
not started.

---

## 0. Method and evidence limits

| Evidence | How it was gathered |
| --- | --- |
| Site inventory | Parsed all 222 built HTML pages' `<head>` and body word counts; counted live vs scheduled posts from `_posts/`; grepped guide masters for links, H2s and FAQ sections. |
| Live checks | `curl` of `/`, `/robots.txt`, `/sitemap-guides.xml`, a guide page (HTTP 200, 68 KB HTML, GitHub Pages cache HIT). |
| Demand / SERP patterns | `web_search` for 24 cluster queries. Result sets were used to identify the page types that rank (calculator, help-centre answer, comparison, list) and the named competitors holding them. |
| Reddit demand | Thread titles from r/CamGirlProblems and r/CreatorsAdvice surfaced in the same searches (tax, new tag, verification, payout complaints). |
| Brand footprint | Quoted-domain search for `"mandys.house"` excluding the site. |

**No search volumes are quoted anywhere in this report.** No keyword-volume tool was available, Google
Suggest returned empty for these terms (adult filtering), and any "X searches per month" figure would be
invented. Demand is argued from four observable signals instead: (a) the existence and type of
commercial pages ranking for a query, (b) repeated Reddit question threads, (c) YouTube how-to results,
(d) the site's own gaps relative to those SERPs. Where a number appears it comes from the repository or
from a count in this audit.

**No analytics or Search Console data.** Umami is installed (site id in `README.md`) and GSC/BWT are
described as the intended verification route, but no export was available here. Every prioritisation below
is therefore a hypothesis ranked by expected impact and effort, with the measurement step attached so the
first 30 days can replace guesswork with data.

---

## 1. Baseline: the six facts that define the next layer

| # | Fact | Evidence | Consequence |
| --- | --- | --- | --- |
| 1 | **The metadata layer is finished.** | 205 indexable pages; 0 titles >65; descriptions all 110–165; 0 duplicates; eight schema types in use (Organization, Person, WebSite, BlogPosting, WebPage/CollectionPage/ProfilePage, FAQPage, ItemList, BreadcrumbList). | Further gains must come from coverage, architecture and authority, not from tags. |
| 2 | **The corpus is large but two-layered, and the layers do not talk to each other.** | 48 deep guides (~2,100–3,400 words) + 107 live journal posts (~718 words avg) + 3 roundups + 5 resources. **Guides contain 0 links to journal articles** (2 links to `/resources/` across 48 guides). **107 live journal posts contain 0 in-body internal links**; the 109 internal links in `_posts` come from the 3 roundups. Journal posts cite the help centre 355 times and link internally only through the sidebar module. | The site has depth and freshness but no editorial bridge between them. The single largest internal-linking and authority flow gain available. |
| 3 | **There is a year of inventory already written.** | 377 posts in `_posts/`: 107 live, **267 scheduled** daily to 2027-09-01; 12 categories open one per month (4 live; Retention opens 2027-01-02 … Review & Planning 2027-08-04). | Supply is not the constraint; targeting, hubs and pre-publication fact checks are. A scheduled post published in July 2027 about payout timing was written in December 2026. |
| 4 | **There are no tools.** | No `/tools/`, no calculator, no newsletter signup, tip-menu templates are static markdown tables. `newsletters.md` is a research memo, not an implementation. | Tools are the cheapest link-earning asset in this niche — every SERP checked for token value is held by a calculator page. |
| 5 | **There are no earned mentions.** | A quoted-domain search for `"mandys.house"` returned no third-party page; the brand name is shared with a GTA 6 mission ("Mandy's House") and a sober-living home (mandyshousefl.com). | Zero backlinks detected is the binding constraint on head terms. It also makes brand SERP ownership an explicit workstream, not a side effect. |
| 6 | **Several live decisions suppress trust or crawler signal.** | Config `ui.notice` publishes "This website is still under construction…" on every page. `/search/` is `noindex` while `WebSite.potentialAction` declares a `SearchAction` to `/search/?q=`. `/news/categories/` is indexable and lists 8 categories that open in 2027. | Cheap fixes with direct E-E-A-T and indexing consequences (sections 12–16). |

**Demand context (from SERPs, not from the site).** The model-side query space is held by programmatic
competitors with dedicated answer pages: `camhustle.com` (how to become a model, tags, rules, private
shows, token calculator, payout, burnout, "Stripchat Guides for Models" hub), `flashmodelpay.com`
(help-centre style pages per question: verification length, geo-blocking, new model promotion, fan club),
`camlyvo.com` (requirements), `stchatmodels.com`, `webcamreviewhub.com`, `camranks.com`, `playgfs.com`,
`herfans.com`, `camranks`/`statbate` data pages. None of them has 48 guides of 2,000+ words or a
journal; all of them outrank a site with no links. The strategy that follows from that is: **do not fight
head-on for the pages they templated; take the question layer, own the model-side depth, and build the
two asset classes they cannot copy (calculators and first-hand, sourced depth) plus the distribution that
produces links.**

---

## 2. Strategic read: three bets

1. **Own the question layer.** Every PAA-style question in the cluster ("how long does verification
   take", "how much is a token worth", "what gets you banned") gets one precise, sourced answer inside a
   deep page, with a question-form H2 and a 40–60 word answer block. Competitors answer these with
   600-word affiliate pages; the site can answer them with 2,500-word sourced guides.
2. **Build the assets that earn links.** A token calculator, a revenue-per-hour calculator, a tip menu
   builder, printable checklists, a monthly Stripchat changelog derived from the help-centre snapshots the
   repo already scrapes, and one original data study. These are the only realistic ways to earn the 20–50
   referring domains a head term needs.
3. **Turn the journal into a feeder, not a separate site.** 107 live posts with 355 official citations
   are an untapped citation and internal-link reservoir. Wire each post to its canonical guide, wire each
   guide back to the posts that support it, and turn the three multi-part series into series hubs.

---

## 3. Keyword clusters and query intent

Intent codes: **I** informational, **C** commercial investigation (comparing options), **T** transactional
(tool/download), **N** navigational.

### 3.1 Cluster map

| Cluster | Representative queries | Intent | What ranks today (evidence) | Current asset | Gap | Target |
| --- | --- | --- | --- | --- | --- | --- |
| **A. Start & eligibility** | how to become a stripchat model; stripchat model requirements; how long does stripchat verification take; stripchat age verification | I | camhustle "How to Become a Model on Stripchat"; camlyvo "Model Requirements & Eligibility"; flashmodelpay "How Long Does Stripchat Verification Take?"; outseeker verification guide; blog.amateur-cam-girls | `signup-verification-security` (2,274 w) — title/H1 say "Sign-Up, Age Verification & Account Security" | No query wording in title; no numbered route; no verification-timing answer; no FAQ | Retitle + restructure existing guide (no new URL) |
| **B. Discovery & traffic** | how to get viewers on stripchat; stripchat tags; best stripchat tags for new models; stripchat new model promotion; new tag stripchat; how to rank higher on stripchat; best time to stream on stripchat | I | camhustle "Best Stripchat Tags", "How to Get More Viewers"; stchatmodels "Models by Category"; flashmodelpay new-model-promotion, get-more-viewers; stripexplorer `/traffic` "Peak 10 AM–2 PM EST"; statbate best-time; Reddit "NewTag stripchat" (1x528nc) | `getting-discovered` (3,022 w), `understanding-stripscore`, journal "How to use the New Model window" (527 w) | No tags reference page; no promotion page; no thumbnail-specific page; no schedule data page | New `stripchat-tags`, `new-model-promotion`; retitle/answer blocks on existing |
| **C. Tokens & pricing** | stripchat token value; stripchat token calculator; how much is 1000 tokens; stripchat tip menu; how much to charge for private shows; stripchat fan club | I/T | camhustle token-calculator; webcamtracker token-calculator; guidecamgirl token-value; playgfs calculator; camhustle private-shows; flashmodelpay fan-club | `tokens-pricing-tip-menu` (2,258 w), `advanced-pricing` (2,225 w), `fanclub-recurring-revenue` (2,395 w), `/resources/tip-menu-templates/` | **No calculator** on a SERP defined by calculators; private-show pricing and Fan Club not named in titles | `/tools/token-calculator/`; retitle `advanced-pricing`, `fanclub-recurring-revenue`; quick-answer blocks |
| **D. Earnings, payout, tax** | how much do stripchat models make; stripchat model salary; stripchat payout; when does stripchat pay; stripchat payout minimum; cam model tax; 1099 | I/C | playgfs "How Much Do Stripchat Models Make"; cammodelagency; herfans "Stripchat Earnings"; camhustle "Stripchat Payout for Models"; wecamgirls "Getting paid on Stripchat"; tax pages (discreetcareers, lrtalentt, modelssignup, todaynews.co.uk); Reddit tax threads (1s2edh5, 1r249yd, 1qp631k) | `money-payouts-burnout` (2,190 w), journal "month-one income" (396 w), `legal-tax-compliance` (2,478 w), `/resources/faq/` | No earnings page (only a 396-word post); payout guide doesn't say "Stripchat Payout"; no tax reference page; no calculator | New `how-much-do-stripchat-models-make`, retitle `money-payouts-burnout`, new `/resources/cam-model-tax/`, `/tools/revenue-per-hour-calculator/` |
| **E. Privacy & safety** | stripchat privacy settings; stay anonymous on stripchat; stripchat geo block; someone recorded my stream; my cam show was leaked; doxxing | I | baileybae "Recordings and leaks" and "How to Cam Anonymously"; takedownguide; guidacamgirl piracy-protection; flashmodelpay geo-blocking; modelssignup geo-blocking | `legal-privacy-safety`, `accounts-devices-trail`, `opsec-as-a-system`, `doxxing-harassment-and-leaks` (all ~2,200–2,600 w) | Titles don't carry the queries ("Cam Safety, Privacy and Legal Basics"; "Doxxing, harassment and leaks: the first 48 hours"); no geo-block answer section | Retitle 3 guides; add geo-blocking section + quick answer |
| **F. My.Club** | myclub for models; myclub review; myclub vs onlyfans; myclub payout; myclub not paying; myclub digital twin | C/I | my.club blog and help.my.club (official); flashmodelpay My.Club help pages; chatalystar review; wecamgirls review; **no "My.Club vs OnlyFans" page ranks**; Reddit payout complaints (1wn9ckh, 1wk45r1, 1wqpm4x) | 10-guide My.Club pathway, 2,375–3,432 w each — the deepest asset on the site | No comparison page; no honest payout-risk page; hub doesn't link the journal | New `myclub-vs-onlyfans`; new `myclub-payouts-what-to-check`; upgrade `/guides/myclub/` hub |
| **G. Rules & enforcement** | stripchat rules for models; what gets you banned on stripchat; stripchat shadowban | I | camhustle "Stripchat Rules for Models"; guidacamgirl rules; flashmodelpay model-rules; modelajewebcam rules; support.supportlivecam | `legal-privacy-safety` (partial), journal seo-part-11 shadowban (736 w) | No rules reference page, though the topic is one of the most-repeated Reddit questions | New `stripchat-rules` |
| **H. Business, mindset, scale** | cam model burnout; studio vs independent; cam model schedule; cam model advice | I | camhustle burnout; ratemycams burnout; xbiz feature; otrmodels | Advanced track (8 guides), journal (Mindset & Health opens 2027-06) | Titles are close; low search volume but high internal-link value | Directory-side role only (topic hub + linking), not new pages this quarter |

### 3.2 Query intent rules to apply consistently

- **Model-side only.** Do not target viewer-intent queries ("stripchat review", "is stripchat safe",
  "stripchat free tokens"). They are high volume, wrong audience, and the site's own homepage says
  everything assumes Stripchat only. Viewer-side SERPs are full of affiliate review sites the site cannot
  and should not outrank.
- **T distinguishes tools.** Calculator and template queries get a tool page that is genuinely usable and
  is linked from the editorial guide, not a page that only describes a calculator.
- **C is where the site is weakest and most defensible.** "My.Club vs OnlyFans", "Should I add a second
  cam site", "Studio or independent" are decisions with high reader value and low-quality competition.
  Each C page needs a comparison table and an explicit "who this is not for" paragraph.
- **I questions become H2s, not pages.** A question query only earns its own URL when it has (a) a
  distinct intent from every existing page, (b) enough substance for 600+ useful words, and (c) at least
  two places to link it from. Otherwise it is an H2 plus a 40–60 word answer block on an existing guide.

### 3.3 Head vs long-tail gaps

| Layer | Status | Action |
| --- | --- | --- |
| Brand ("mandys house") | Collides with GTA 6 mission and a sober-living facility; no third-party mentions found | Own the SERP: consistent "Mandy's House" + descriptive titles, `alternateName`, subreddit and Telegram already exist; add the newsletter and an updates page so the brand query returns owned properties rather than a game mission |
| Model head terms ("stripchat tags", "stripchat payout", "how to become a stripchat model", "how much do stripchat models make", "stripchat token calculator") | 0 pages targeted by query wording; competitors hold all of them | 6 new/retargeted pillar pages (section 6) |
| Mid-tail ("stripchat fan club", "stripchat private show price", "stripchat new model promotion", "stripchat geo block", "stripchat rules") | Partially covered inside guides under different wording | Retitles + 3 new pages |
| Long-tail questions ("how long does verification take", "can you see who viewed your profile", "what happens if you get reported") | Covered in prose but not in a snippet-shaped answer | Question H2s + answer blocks on 15 pages (section 10) |
| Demand the site has **no** content for at all | No tax reference page, no comparison page, no "best time to stream" data, no My.Club risk page, no rules page | Listed in section 6; the tax and rules pages are the highest-value additions |

---

## 4. Guide title/H1/description opportunities

All 48 guide titles already fit the 65-character budget and all descriptions fit 110–165. What is left
is **query alignment**: the H1 is the title, and 8 titles use internal vocabulary where a model would
type a platform term or a question. Each proposed title below was length-checked in code
(`len(title) + 16 <= 65`); slugs and URLs stay unchanged, so no redirects and no ranking reset.

| URL (unchanged) | Current title | Proposed title (total chars) | Query it unlocks | Also change |
| --- | --- | --- | --- | --- |
| `/guides/starter/signup-verification-security/` | Sign-Up, Age Verification & Account Security | **How to Become a Stripchat Model: Sign-Up & ID** (61) | how to become a stripchat model; model requirements; verification | Add numbered route, "how long verification takes" answer, FAQ block |
| `/guides/starter/tokens-pricing-tip-menu/` | Tokens, Pricing & Your Tip Menu | **Stripchat Tokens: Value and Tip Menu Pricing** (60) | stripchat tokens worth; tip menu | Quick answer + link to token calculator |
| `/guides/starter/money-payouts-burnout/` | Money, Payouts, Taxes & Burnout | **Stripchat Payout: Timing, Methods and Records** (61) | stripchat payout; when does stripchat pay | Move burnout emphasis to a section; link earnings pillar |
| `/guides/starter/legal-privacy-safety/` | Cam Safety, Privacy and Legal Basics | **Stripchat Privacy: How to Stay Anonymous** (56) | stripchat privacy; stay anonymous | Add geo-blocking H2 + answer |
| `/guides/staying-safe/online/doxxing-harassment-and-leaks/` | Doxxing, harassment and leaks: the first 48 hours | **Someone Recorded Your Stream? What to Do Now** (60) | recorded stream; cam show leaked | Keep 48-hour structure as H2s |
| `/guides/intermediate/fanclub-recurring-revenue/` | Fan Club: Build Subscription Income That Renews | **Stripchat Fan Club: Tiers, Pricing and Renewals** (63) | stripchat fan club | Add tier table |
| `/guides/intermediate/advanced-pricing/` | Pricing Tests: Tokens, Tip Menu, Private Shows | **Private Show Pricing and Tests on Stripchat** (59) | private show price per minute | Move per-minute pricing to the top |
| `/guides/starter/how-stripchat-works/` | How Stripchat Works (and What It Really Takes) | **How Does Stripchat Work? A Guide for Models** (58) | how does stripchat work | Add 40-word definition answer |

**Do not retitle** `getting-discovered`, `understanding-stripscore`, `first-broadcast`,
`build-your-profile`, `converting-viewers`, `tokens` (after above), `stream-production`,
`chat-moderation`, `30-day-launch-plan` — they are already query-aligned and were deliberately tuned in
the December pass.

**Journal title/H1 opportunities.** The 107 live posts are titled as advice columns ("The psychology of
round numbers", "Why 'I'm live' posts underperform"). That is right for a journal and wrong as a search
asset. Do not rewrite 107 titles. Instead: (a) the 12 part SEO series, 5 part pricing series and 4 part
content series get series hubs whose H1 carries the query ("Stripchat SEO and Marketing Series"); (b) the
15 highest-value posts get a question-form H2 near the top that matches the query while the title stays
editorial; (c) post descriptions stay as written — they already pass budget and read human.

---

## 5. New page specifications

Every title below is checked: `title + " | Mandy's House"` ≤ 65 chars, description 110–165.

### 5.1 New pillar guides (add to existing tracks)

| # | URL | Title (total) | Target queries | Spec | Effort |
| --- | --- | --- | --- | --- | --- |
| N1 | `/guides/starter/how-much-do-stripchat-models-make/` | How Much Do Stripchat Models Make? (50) | how much do stripchat models make; stripchat model salary; cam model earnings | 1,800–2,200 w. Answer block first: no single number; revenue per hour is the metric. Sections: what a token pays, what revenue per hour is, month 1 vs month 3 ranges expressed as factors not promises, what moves it (profile, conversion, retention, hours), what does not (equipment spend, hours alone). Cite the help-centre earnings, revenue-per-hour, token value and payout pages. Link: `tokens-pricing-tip-menu`, `money-payouts-burnout`, `understanding-stripscore`, `analytics-experimentation`, journal "month-one income", and the revenue calculator. **Restrictions: no invented averages; only platform-published figures and clearly-labelled worked examples.** | M |
| N2 | `/guides/starter/stripchat-tags/` | Stripchat Tags: Best Picks for New Models (57) | stripchat tags; best stripchat tags; stripchat categories | 1,200–1,500 w reference page. How tags differ from categories, topics and interests; a table of tag families with "who it suits"; how many to pick; when to change them; common tag mistakes; a picker worksheet. Link `getting-discovered` (strategy) and `understanding-stripscore`. **Differentiate intent: this page is the reference, `getting-discovered` is the strategy; cross-link both and keep this page's H2s about specific tags.** | M |
| N3 | `/guides/starter/new-model-promotion/` | Stripchat New Model Promotion: How to Use It (60) | stripchat new model promotion; new tag stripchat; new model boost | 1,200 w. What the promotion gives, the window (hours/days as the help centre states), how to plan the first week around it, what to do when it ends. Links to `30-day-launch-plan`, `first-broadcast`, `getting-discovered`, journal "new model window". The journal post becomes the first-person companion and links here. | M |
| N4 | `/guides/starter/stripchat-rules/` | Stripchat Rules for Models: What Gets You Banned (64) | stripchat rules; what gets you banned on stripchat | 1,500 w reference. Rule areas in plain English with links to the official guidelines: age/identity, content limits, off-platform promotion, recording, account sharing, payment. What a warning vs suspension vs ban looks like; how to appeal; how to get your account closed cleanly. Links `legal-privacy-safety`, `accounts-devices-trail`, journal seo-part-11. | M |
| N5 | `/guides/myclub/myclub-vs-onlyfans/` | My.Club vs OnlyFans for Stripchat Models (56) | myclub vs onlyfans; best subscription site for cam models | 1,600 w comparison. Table: discovery, fees, payout timing, content rules, AI tools, audience fit. "Who this is not for." **No "My.Club vs OnlyFans" page currently ranks** (the SERP is all MYM vs OnlyFans). Verify every figure against both official help centres before publishing; date the comparison. | M |
| N6 | `/guides/myclub/myclub-payouts-what-to-check/` | My.Club Payout Problems: What to Check First (60) | myclub payout; myclub not paying | 1,200 w, careful and factual: verification, payout method, documents, records, what creators report publicly (attribute to the threads, do not generalise), and the questions to ask support. Turns a reputational risk for the existing pro-My.Club pathway into a trust asset and captures a real query. | M |

### 5.2 New reference pages

| # | URL | Title (total) | Target queries | Spec | Effort |
| --- | --- | --- | --- | --- | --- |
| R1 | `/resources/cam-model-tax/` | Cam Model Tax: Records, Reserves and Questions (62) | cam model tax; tax for cam models | 1,500–2,000 w, jurisdiction-neutral: what to record weekly, what a reserve is, the questions to ask an accountant, UK/US/EU differences kept as prompts not advice. Cite official guidance pages, add a disclaimer, date it. Links `money-payouts-burnout`, `financial-management`, `legal-tax-compliance`, and the first-week checklist. **Do not give tax advice; give the record-keeping system and the questions.** | M |

### 5.3 Tools (the link-earning layer)

| # | URL | Title (total) | Target queries | Spec | Effort |
| --- | --- | --- | --- | --- | --- |
| T1 | `/tools/token-calculator/` | Stripchat Token Calculator (42) | stripchat token calculator; how much is 1000 tokens | Input tokens → model pay at the published $0.05; reverse: monthly target → tokens → hours at your rate. Show the formula on page, date the rate, cite the help-centre token article, and note viewer-side prices differ by package. No cookies, no storage, works without login; URL parameters make results shareable (`?tokens=1000`). Copy/print button. | S–M |
| T2 | `/tools/revenue-per-hour-calculator/` | Revenue Per Hour Calculator for Cam Models (58) | cam model income calculator | Hours, tokens, tips, private shows → $/hr, monthly projection, and "hours needed to hit target". Link from `understanding-stripscore`, `analytics-experimentation`, `money-payouts-burnout`, earnings pillar. | M |
| T3 | `/tools/tip-menu-builder/` | Stripchat Tip Menu Builder (42) | stripchat tip menu template | Pick one of the four existing template shapes, edit items/prices, live subtotal and "you receive" column, export as plain text / CSV / print. The existing `/resources/tip-menu-templates/` page links to it and keeps the worked examples. | M |

### 5.4 Hub and topic pages

| # | URL | Title (total) | Job | Spec | Effort |
| --- | --- | --- | --- | --- | --- |
| H1 | `/topics/` | Stripchat Topics for Models (44) | Index of the problem clusters below | CollectionPage + ItemList, 150-word intro, no index of thin categories | S |
| H2 | `/topics/getting-seen/` | Getting Seen on Stripchat: Start Here (53) | Discovery cluster | Cluster hub: definitional intro (200 w), "start with this guide", ordered guide list (getting-discovered, understanding-stripscore, tags, stream-production, persona, content-social-funnel), matching journal posts (SEO series), the new-model window page, one answer block per question | M |
| H3 | `/topics/pricing-money/` | Stripchat Pricing and Money: Start Here (55) | Pricing/earnings cluster | Same shape: tokens guide, tip menu builder, pricing tests, offer ladder, Fan Club, payouts, earnings pillar, tax reference, both calculators, pricing psychology series | M |
| H4 | `/topics/privacy-safety/` | Stripchat Privacy and Safety: Start Here (56) | Safety cluster | Same shape: privacy, accounts, opsec, doxxing, meeting in person, collaborating, safety track, journal privacy and leak posts, printable checklist | M |
| H5 | `/topics/first-30-days/` | Your First 30 Days on Stripchat: Start Here (59) | New model cluster | Ordering hub: signup → profile → pricing → first stream → promotion → 30-day plan → first payout, plus first-week checklist | M |
| H6 | `/start/` | Start Here: Stripchat Guides by Situation (57) | Path chooser | Four paths: brand new / already streaming / quiet room / My.Club. Links to the four topic hubs, the 30-day plan, and tools. This is the page the header CTA should point at. | S–M |
| H7 | `/news/series/seo-marketing/` | Stripchat SEO and Marketing Series (50) | Series hub for the 12-part series | Intro, ordered ItemList, next/previous, "the guide this series supports" link to `getting-discovered` | S |
| H8 | `/news/series/pricing-psychology/` | Pricing Psychology Series for Stripchat Models (61) | Series hub, 5 parts | Same shape, links to `advanced-pricing`, `fanclub`, token calculator | S |
| H9 | `/news/series/content-engine/` | Content Engine Series for Stripchat Models (58) | Series hub, 4 parts | Same shape, links to `content-social-funnel`, `brand-content-scale` | S |

### 5.5 Authority and freshness pages

| # | URL | Title (total) | Job | Spec | Effort |
| --- | --- | --- | --- | --- | --- |
| A1 | `/about/methodology/` | How Mandy's House Guides Are Researched (55) | Trust page and schema target | Research process, help-centre checking with dates, the working-model review, what the site will not claim (earnings promises, legal or medical advice), correction policy, AI-use disclosure, how the site makes money (currently: nothing). Link to `/about/stephen/`. Set as `Organization.publishingPrinciples`. | S |
| A2 | `/updates/` | What Changed: Stripchat and Site Updates (56) | Freshness log and link magnet | Reverse-chronological log: platform changes that affect the guides, with links to the affected guides and the official source; plus site changes. Monthly entry generated from a data file. This is the seed for the industry-press pitch. | M |
| A3 | `/newsletter/` | The Mandy's House Newsletter (44) | Email capture landing | Provider decision already researched in `newsletters.md` (Buttondown, double opt-in, no tracking). One page, plain HTML POST, no-JS, what you get, how often, unsubscribe. Plus an inline block at the end of the 12 most-read guides. | M |

**Explicitly not proposed:** per-question thin answer pages, programmatic "stripchat model [city]" pages,
per-tag landing pages, or any page whose only content is a rephrased FAQ. They are doorway risk, they
dilute the 205-page index, and the SERPs above do not reward them.

---

## 6. Internal linking at cluster level

The guide-to-guide graph is in good shape (297 in-body links, no orphans, 2+ inbound each). The unused
graph is **journal ↔ guide** and **cluster ↔ hub**.

### 6.1 Three structural changes

1. **`_data/clusters.yml`** — one file mapping each cluster (getting-seen, pricing-money, privacy-safety,
   first-30-days, myclub) to: guides, journal categories, tools, hub URL, and 3 "key questions". Every hub
   page (section 5.4), every guide's "in this cluster" module and every journal post's "read the full
   guide" block reads from this file. One source of truth; the link checker validates the URLs.
2. **Post → guide inline link, not just sidebar.** Today 107 live posts have 0 in-body internal links and
   the sidebar map covers 12 categories × 2–3 guides. Add a `guide:` front-matter key to each post (a
   script can seed from `_data/article_guides.yml` by category), render a one-sentence contextual link at
   the end of the body ("This is the short version. The full guide on [subject] covers [x]."), and keep
   the sidebar as the "more guides" module. Expected: +107 in-body links to guides, one per post, with
   descriptive anchors.
3. **Guide → journal back-links.** Add a "From the journal" module to `_layouts/guide.html` that lists
   the 3–5 posts whose `guide:` key matches, built at render time. Today **0 guides link to any journal
   article**. This is the authority flow in the other direction: a 2,500-word guide cites the shorter
   first-person posts that support it, and those posts return the link.

### 6.2 Cluster-level rules

| Rule | Why |
| --- | --- |
| Every hub links down to every item in its cluster and up to `/topics/`. | Makes the hub the crawl-strong entry point and gives each spoke a second inbound path. |
| Every spoke links up to its hub once, in body or in a "part of" line, not only in a sidebar. | Sidebar links are sitewide boilerplate and carry little contextual signal. |
| Each cluster keeps 1 canonical "start" guide; other pages in the cluster link to it in the first 200 words. | Prevents the cluster competing with itself once new pages exist (`getting-discovered` vs `stripchat-tags`; `tokens-pricing-tip-menu` vs the token calculator). |
| Series parts get prev/next and a link to the series hub in body. | The 12-part SEO series, 5-part pricing series and 4-part content series currently have no links between parts at all (verified: 0 internal links in `seo-marketing-part-1..12`). |
| Roundups keep linking to every article in the month plus the 4 guides (already 37–42 links each) and add the series hubs. | Roundups are currently the only internal-linking asset in the journal. |
| Tools get a "how this is calculated" section linking to the two or three guides that explain the inputs, and those guides link the tool in context. | Tool pages are the most likely inbound-link targets; internal links keep them attached to the cluster. |

---

## 7. Hub/topic architecture

```
/  (homepage — level-based curriculum)
├── /start/                      ← new: situation chooser
├── /topics/                     ← new: cluster index
│   ├── /topics/first-30-days/   ← new
│   ├── /topics/getting-seen/    ← new
│   ├── /topics/pricing-money/   ← new
│   └── /topics/privacy-safety/  ← new
├── /guides/                     ← existing curriculum index (ItemList)
│   ├── /guides/starter/ ...     ← existing level hubs (ItemList)
│   ├── /guides/staying-safe/…   ← existing safety track
│   └── /guides/myclub/          ← existing pathway hub (upgrade: journal + comparison + risk page)
├── /news/                       ← journal
│   ├── /news/category/<slug>/   ← existing 12 topic hubs (4 live) — upgrade to cluster feeders
│   └── /news/series/<series>/   ← new: 3 series hubs
├── /resources/                  ← glossary, FAQ, first-week, tip-menu templates, (+ cam-model-tax)
├── /tools/                      ← new: 3 calculators/builders
├── /roundups/                   ← existing monthly roundups
├── /guidebook/                  ← existing whole-curriculum view
├── /about/methodology/          ← new
└── /updates/                    ← new
```

**Two architectural decisions.**

1. **Topic hubs are new pages under `/topics/`, not retrofitted journal categories.** Journal categories
   are time-gated (Retention opens January 2027, Review & Planning August 2027) and their content is
   posts only. A cluster hub that mixes guides, tools, journal and answers cannot live inside that
   schedule, and the 8 closed category pages should not be presented as hubs at all (section 13).
2. **The journal category pages still get upgraded, but as feeders.** Each live category page gets: a
   120–160 word intro paragraph (not just the meta description), a "Start with the guide" module reading
   `_data/clusters.yml`, and a link to the matching topic hub. That converts 11 currently thin index
   pages (580 words of card markup) into real cluster pages without a new URL.

**Existing hub gaps found:** `/guides/staying-safe/online/` and `/in-person/` are 673-word index pages
with no ItemList schema (only `/guides/` and the three level hubs have it); `/guides/myclub/` likewise has
no ItemList. Add ItemList to both pathway hubs and the My.Club hub, and 150 words of intro each.

---

## 8. Journal-to-guide authority flow

Current state: 110 live journal pages, 107 of them with **zero in-body internal links** (the roundups
are the exception), 355 external citations to official help pages, 24 sidebar guide links from a category
map, 1 CTA link to `how-stripchat-works`. The journal is a citation-rich, link-poor silo.

Proposed flow, in order of impact:

1. **`guide:` front matter on every post** (mapping to one canonical guide), seeded by category from the
   existing `_data/article_guides.yml` and then hand-corrected. 107 posts → 107 contextual links.
2. **Reverse module on guides** — "From the journal" listing matching posts (3–5 each), ordered by date.
   Gives every guide 3–5 fresh internal links and gives each post an inbound link from a deep page.
3. **Series hubs and prev/next** for the 12 + 5 + 4 multi-part series; series parts get `series:`
   front matter so the hub and the pager can be generated rather than hand-listed.
4. **"Start with the guide" on category pages** (from `clusters.yml`).
5. **Roundup → guide flow:** roundups already link 4 guides each via `_data/roundup_guides.yml`. At the
   end of the published year, add a `/roundups/` index of months with the guides each month supports, and
   link the three live roundups from the relevant level hubs.
6. **Journal → tool links.** The posts that explain a calculation ("The economics of a 1,000-token
   goal", "Token-to-cash", "Your revenue mix target for month three", "Reading your earnings page")
   should link the token and revenue calculators. That is 4–6 natural tool links from existing, relevant
   prose.
7. **Do not** copy the "all 107 posts link to one guide" pattern blindly: each post's `guide:` must be
   the guide that actually covers its topic, and the anchor sentence must differ by category, or the
   links read as boilerplate to both readers and algorithms.

---

## 9. Featured-snippet and People Also Ask formats

Google's featured snippets and PAA are won by the shape of the answer, not by schema. The site currently
has no answer blocks: guides open with a lede paragraph and go into `##` sections, and there is no FAQ
section on any of the 48 guides (verified: 0 guides contain an FAQ H2).

### 9.1 The three formats to standardise

| Format | Where | Spec |
| --- | --- | --- |
| **Answer block** | Immediately under the H1 on every pillar page | 40–60 words, declarative, starts with the question's own words ("A Stripchat token is worth $0.05 to a model…"). No "in this guide we will…". One block per page, targeting the page's head query. Mark it up visually (existing `callout` component) so it reads as deliberate, not hidden. |
| **Question H2** | 4–8 per pillar page, phrased as the PAA question | H2 text is the question; the first two sentences answer it completely; the rest elaborates. This is what gets lifted into PAA. |
| **Answer table** | Where the answer is comparative or numeric | Tokens/pay, payout methods and timing, Fan Club tiers, tag families, "what gets you banned" matrix. Tables are the most-scraped and most-snippet-friendly format the site has none of on guides (only on `/resources/tip-menu-templates/`). |

### 9.2 Specific question targets (map to H2s, not new pages)

| Page | Questions to answer in an H2 + answer block |
| --- | --- |
| `signup-verification-security` | How long does Stripchat verification take? What ID does Stripchat accept? Can I stream before verification finishes? Can I use a stage name instead of my real name? |
| `tokens-pricing-tip-menu` | How much is a Stripchat token worth? How much is 1,000 tokens in cash? How many tokens should a tip menu item cost? |
| `money-payouts-burnout` | When does Stripchat pay? What is the minimum payout? Which payout methods are fastest? What records do I need for tax? |
| `understanding-stripscore` | What is a good StripScore? How often does StripScore update? Does taking a day off hurt my rank? |
| `getting-discovered` | What tags should a new Stripchat model use? Do tags affect ranking? How long should a stream be to get seen? |
| `legal-privacy-safety` | Can you geo-block a country on Stripchat? Can viewers find my real name? Are blocks anonymous? |
| `doxxing-harassment-and-leaks` | What do I do if someone records my stream? Should I pay an extortion demand? How do I get a recording taken down? |
| `how-much-do-stripchat-models-make` | How much does a new Stripchat model earn in month one? What is a normal revenue per hour? Is it worth it in 2026? |
| `myclub-payouts-what-to-check` | Why is my My.Club payout late? How does My.Club pay creators? Does My.Club take a commission? |
| `stripchat-rules` | What gets you banned on Stripchat? What happens if you get reported? Can you appeal a ban? |
| `cam-model-tax` | Do cam models pay tax? How much should I set aside? What counts as an expense? |

**FAQ blocks.** Add a FAQ section (`<details>` + question H3s) to the 8 pillar pages using the same
`_data` pattern as `/resources/faq/` — the visible markup and the JSON-LD must come from one data file
per the skill rule. Two honesty notes for the plan: Google has limited FAQ rich results to a small set
of authoritative sites since August 2023, so this is for PAA extraction, AI answer surfaces and Bing, not
for stars in the SERP; and a guide-level FAQ must not duplicate `/resources/faq/` questions verbatim, or
the site competes with itself for the same accordion query.

**Do not** mark up HowTo as a rich-result play (Google retired HowTo rich results in 2023); use ordered
lists in visible markup for checklists.

---

## 10. Schema opportunities beyond the current five types

Current: Organization, Person, WebSite (+ SearchAction), BlogPosting, WebPage/CollectionPage/ProfilePage,
FAQPage (only `/resources/faq/`), ItemList (only `/guides/` and the three level hubs), BreadcrumbList
(posts, categories, roundups, guides).

| # | Opportunity | Where | Why it earns its keep | Effort |
| --- | --- | --- | --- | --- |
| S1 | **`citation` and `isBasedOn`** on BlogPosting/Article, generated from the guide's Sources section | All 48 guides, plus posts with Sources | The guides already cite `support.stripchat.com` 231 and `help.my.club` 116 times; the markup does not say so. Every one of those is a machine-readable provenance link and supports the "checked against official docs" claim. Generator can extract the Sources list into `citation[]`. | S |
| S2 | **`about` / `mentions`** entity links | Guides (Stripchat Organization, My.Club Organization with `sameAs` to their official sites), trade-press pages in the updates log | Ties each page to the platforms as entities rather than strings. | S |
| S3 | **`DefinedTermSet` + `DefinedTerm`** | `/resources/glossary/` (5 sections, ~1,750 words) | The glossary is the site's one true reference asset and has no term markup. Add per-term anchors, `alternateName` for abbreviations ("SC", "OF", "privates"), `inDefinedTermSet`. Also the fix for snippet capture on "what is a Stripet…"/"what are StripPoints". | S–M |
| S4 | **`CreativeWorkSeries` + `ItemList` (`hasPart`)** | 3 series hubs | Declares the 12-part SEO series as one work with ordered parts; parts declare `isPartOf`. Currently nothing tells a crawler the parts belong together. | S |
| S5 | **`dateModified` on WebPage/CollectionPage** | All non-article pages, especially hubs and `/updates/` | Only articles currently carry dates. | S |
| S6 | **Organization expansion**: `foundingDate` (2025, already in `people.yml`), `founder` → Person `@id`, `publishingPrinciples` → `/about/methodology/`, `correctionsPolicy`, `alternateName` ("Mandy's House Stripchat guides") | Homepage Organization block | The `alternateName` is a direct mitigation for the GTA 6 / sober-living brand collision; publishingPrinciples is the standard E-E-A-T hook for the new methodology page. | S |
| S7 | **Person expansion**: `knowsAbout` (Stripchat, cam modelling, content pricing, privacy and opsec, My.Club), `hasOccupation` from the facts already on the profile, `worksFor` Organization | Person block | The profile page already states the experience; the schema doesn't. Only claims already visible on `/about/stephen/` may be used. | S |
| S8 | **`HowTo`** | First-week checklist, printable pack | Honest note: no Google rich results since 2023; still parsed by Bing and AI answer engines. Low priority, pure completeness. | S |
| S9 | **`VideoObject`** | If/when video is published (section 17) | Only worth adding with real video, `thumbnailUrl`, `uploadDate`, `duration` and a transcript on page. Do not add for an embedded third-party clip with no transcript. | M |
| S10 | **`Dataset`** | The original data study (section 17) | One of the few schema types that earns citations in this niche; requires real, documented data. | L |
| S11 | **`QAPage`** | Only if single-question pages are ever built | Recommend against for now (thin-page risk). Listed so the decision is explicit. | — |
| S12 | **`FAQPage` extended from a data file** | 8 pillar pages via `_data/faq*.yml` | Same pattern as `/resources/faq/`. Visibility note as in section 9. | S–M |

Non-opportunities (do not add): fake `Review`/`AggregateRating`, `SoftwareApplication`, `Speakable`,
`Product` offers, or a second `WebSite` node. The site's no-fake-ratings rule is correct and the SERP does
not reward it here.

---

## 11. Freshness signals

| Signal | Current state | Change |
| --- | --- | --- |
| Visible "Last updated" | Present on guides via `guide-updated.html` | Keep; add "Checked against Stripchat Help Centre on <date>" derived from the Sources line (the guides already state "(checked 17 December 2026)"). |
| `dateModified` | Present on articles, uses `updated` | Ensure `updated` only moves on a material change; add a changelog entry when it does. |
| Site notice | **"This website is still under construction, so pages and guides may change." is live on every page** | **Remove.** It contradicts 48 finished guides, undermines trust on a YMYL-adjacent topic, and adds no benefit. Highest ratio of credibility gain to effort in this report. |
| Review dates in future | All 48 guides dated 15–17 December 2026 | Not fake dating — do not backdate or spread artificially. Instead, stagger the *next* review via `review_by` (section 12) so `updated` changes land over months, not in one batch. |
| Changelog | None | `/updates/` with monthly entries; each entry links the affected guides and the official source. Feeds GSC via sitemap `lastmod`. |
| Scheduled posts | 267 posts pre-dated to 2027-09 | Add a pre-publication fact-check gate: any post flagged `platform_facts: true` gets re-checked at T-7 days. See section 12. |
| Sitemap lastmod | Guides and journal only; pages sitemap has none | Add `lastmod` to `/sitemap-pages.xml` from `updated`/`date`, and to hub entries in `sitemap-guides.xml`. |
| Feed | `jekyll-feed`, 40 posts | Fine. Per-category feeds exist. |

---

## 12. Content decay

**The structural risk specific to this site:** 267 posts are already written and scheduled up to
September 2027, daily. Posts about payouts, verification, contests, tag systems and fees dated July 2027
were researched in December 2026. When they publish, they will be nine months stale and will enter the
index asserting platform facts that may have changed. Nothing in the build catches that today.

**Decay tiers and review SLA**

| Tier | Pages | Facts that rot | SLAs |
| --- | --- | --- | --- |
| T1 — platform mechanics | `signup-verification-security`, `money-payouts-burnout`, `tokens-pricing-tip-menu`, `stripchat-rules`, `new-model-promotion`, `myclub-payouts-*`, `myclub-payouts-what-to-check`, My.Club fee pages, `advanced-pricing`, `fanclub-recurring-revenue`, anything in Industry Updates (opens 2027-04) | Fees, $0.05/token, payout timing and minimums, verification documents, promotion length, contest rules, tax thresholds, AI features | Review every 90 days (`review_by`), re-check against help centre, bump `updated`, add changelog entry |
| T2 — process | `getting-discovered`, `understanding-stripscore`, `first-broadcast`, `stream-production`, pricing series, `analytics-experimentation` | Platform UI names, feature availability, "what StripScore weights today" | Every 180 days |
| T3 — evergreen | Advanced track, safety track (excluding legal specifics), mindset, business model | Legal/tax references age fastest inside otherwise evergreen pages | Annual, plus whenever a cited official page changes |

**Mechanisms to add**

1. `review_by: 2027-03-17` in guide front matter + a `_build/check_*` failure (or warning) when
   `review_by` is in the past. Same for `_posts` at publication time: `_build/check_platform_facts.py`
   flagging any scheduled post with `platform_facts: true` whose source-check date is >90 days before its
   publish date.
2. A refresh protocol: update the page → append a line to `_data/updates.yml` → bump `updated` →
   IndexNow ping → add one new internal link from the hub or `/updates/` → re-request indexing in GSC.
3. Signals to drive the sprint: GSC queries with falling impressions but stable position (stale answer),
   Umami pageviews and "was this helpful" votes (section 16), and help-centre diffs. The repo already
   scrapes the Stripchat help centre (`stripchat_help_2026-12-17.md`, 309 articles; `myclub_help_2026-12-17.md`,
   90 articles) — a monthly diff of those snapshots is the cheapest decay detector the site could have,
   and it doubles as the `/updates/` content.
4. Consolidation candidates (differentiate or fold; do not delete):
   - journal "How to use the New Model window properly" (527 w) → becomes the companion to the new
     `new-model-promotion` pillar.
   - journal "Token-to-cash" + "The economics of a 1,000-token goal" → link both to the token calculator
     and the tokens guide; keep as worked examples.
   - journal seo-part-4 "Tags and categories" vs new `stripchat-tags` → the guide is the reference, the
     post stays the strategy walk-through; retitle the post if it starts competing in GSC.
   - `legal-privacy-safety` vs journal "privacy settings to lock before day one" (418 w) → same pattern.
   - Watch for `money-payouts-burnout` vs the new earnings pillar vs `/resources/cam-model-tax/`: three
     distinct intents (how you get paid / how much you make / what to do about tax). If GSC shows them
     swapping positions for one query, merge the weakest into the strongest rather than adding more.

---

## 13. Canonical, noindex and indexation

Verified state: 205 indexable, 16 noindex (search, thanks, offline, `/resources/content-ideas/` redirect,
13 category pages of which 5 are legacy redirects).

| Item | Finding | Recommendation |
| --- | --- | --- |
| SearchAction vs noindex | Homepage WebSite schema declares `SearchAction` → `/search/?q=`, while `/search/` is `noindex` | Decide one: either drop the `SearchAction` (it cannot produce a sitelinks searchbox if the target is noindex) or keep the search page indexable with a unique title and the full noscript list. **Prefer dropping the SearchAction** unless search is upgraded to a body-text engine (section 15), then reconsider. |
| Legacy category redirects | 5 zero-word meta-refresh pages (`/news/category/safety/` → `safety-and-legal`, etc.), `noindex` | Keep noindex, add `<link rel="canonical">` to the destination, confirm no internal link still points at the old slug. |
| `/news/categories/` | Indexable, 609 words, lists 12 topics of which 8 open in 2027 | Keep but make it useful: one-line description per topic and an "opens <date>" label; link the 4 live ones. Consider `noindex` until 6+ topics are live if it stays at this length. |
| `/resources/content-ideas/` | 30-word meta-refresh to ideas.mandys.house; noindex | Correct as is. Confirm the target microsite itself stays `noindex` (separate property). |
| Pagination | 11 category/index pages self-canonical, indexable, unique titles | Fine. Page 2–3 of categories with 12–19 items are thin; leave indexable but do not link them from hubs. |
| Pathway hubs | `/guides/staying-safe/online/`, `/in-person/` are 673 words, no ItemList | Add intro + ItemList schema; otherwise they are hub pages thinner than the pages they list. |
| Path canonicalisation | `/index.html` → `/` handled in `seo.html`; `guides/index.html` exists in build | Verified canonical strips `/index.html`. No change. |
| Trailing slashes | Consistent directory URLs | No change. |
| 404 | Carries the full guide index | Good UX and crawl recovery; keep. |
| US vs UK spelling | `en-GB` locale, British spellings throughout ("optimisation", "favourites") | Demand is US-heavy. Do not switch locale; add the US spelling once in body prose where the query is US-phrased (e.g. "optimization" in a heading or sentence) rather than in metadata. |
| Index coverage | Unknown (no GSC export) | Day 1 task: verify both properties, submit the sitemap index, check "Crawled – currently not indexed" and "Discovered – not indexed" for the 267 future posts (they should not be discovered before publish — `future: false` handles it locally, confirm live). |
| IndexNow | Not implemented | Add an IndexNow key and ping on deploy for new/updated URLs; Bing indexing is fast and cheap to maintain. |

---

## 14. Sitemaps

Current structure is sound: index → pages / guides / journal / images; guides and journal carry real
`lastmod`; noindex and generated pages excluded; pagination excluded.

| Change | Detail |
| --- | --- |
| `lastmod` on `/sitemap-pages.xml` | Currently none. Add from `updated`/`date` front matter; without it the 15 static pages (resources, about, methodology, updates) give crawlers no freshness signal. |
| `lastmod` on hub entries in `sitemap-guides.xml` | `/guides/`, level hubs, safety hubs, My.Club hub currently have no `lastmod`. |
| New URL families | `/topics/`, `/tools/`, `/start/`, `/about/methodology/`, `/updates/`, `/newsletter/`, `/news/series/` will be picked up by `sitemap-pages.xml` automatically (they are pages, not under the excluded prefixes) — verify they are not filtered out by the extension or prefix rules. |
| `/news/series/` placement | Series hubs are journal-shaped; put them in `sitemap-journal.xml` next to `/news/categories/` so the journal map lists them, and keep them out of the pages map. |
| Image sitemap | `sitemap-images.xml` exists and is gated on `_data/images.yml` being non-empty. Verify entries include the guide photography and that `image:loc` URLs return 200. |
| New pages in sitemap on day one | When a pillar or tool ships, it should be in the sitemap in the same deploy (pages sitemap is automatic). |
| Don't | Do not add `changefreq`/`priority`; Google ignores both. Do not list `/search/`, `/thanks/`, `/offline/`, or the legacy category redirects. |

---

## 15. Site search

**Current:** `/search/` is a client-side filter over a static list; index fields are title, description,
level and subtitle (from `_layouts/search.html`); the filter chips split guide/post/roundup; the noscript
fallback is the full list. No body text is indexed, so a search for a term that only appears in a guide
body (e.g. "chargeback", "geo-block", "1099") can fail to surface the page that answers it. The page is
`noindex` and carries 5,953 words of list markup.

| Change | Why | Effort |
| --- | --- | --- |
| Build a real search index at build time | Emit a JSON (or embedded) index containing title, description, H2s, and the first ~60 words of body per page. All 222 pages is small. H2s matter most: they are where the answers live. | M |
| Synonym map | "privates" → private shows; "OF" → OnlyFans; "SC" → Stripchat; "tips" → tokens; "ban" → rules; "leak" → recorded; "verify" → verification; "tax" → tax, HMRC, 1099. | S |
| Ranking and instant match | Title matches first, then H2, then description, then body; if one result is a strong title match, surface it first with a one-line answer. | S |
| Zero-result recovery | Show the 5 most relevant guides and the FAQ link, never a blank page. | S |
| Instrument it | Umami custom events for search performed and zero-result queries. Those are free keyword research from real readers. | S |
| Snippet on the results | Show the matching H2 text under each result so the reader can see why it matched. | S |
| Decide indexation | If search is upgraded, either keep `/search/` noindex and drop the `SearchAction`, or give it a static H1/intro and index it. Do not leave the current mismatch. | S |

---

## 16. UX signals

| Signal | Observation | Recommendation |
| --- | --- | --- |
| Construction notice | Live on every page | Remove (see section 11). |
| Core Web Vitals | 68 KB HTML for a guide; self-hosted fonts, CSS and JS; no third-party requests except the production-gated analytics; service worker precache list is 12 KB | Already in good shape. Measure LCP/INP in GSC once verified; do not "optimise" speculatively. Watch the 1.6 MB `/assets/splash/` (iOS only, excluded from precache) — fine. |
| TOC | Guides have `_includes/toc.html` | Add to journal posts over 750 words (the pricing series and post-October posts are 800–1,100 words). |
| "Was this page helpful?" | Absent | Add a two-button feedback control on guides, wired to an Umami event with the page path. This is the cheapest content-decay signal available and takes a reader one click. |
| Search entry point | Header icon + menu item | Point the header search at the upgraded search page; add a search box to the 404. |
| First-party next step | Guide pager + related guides exist | Add "What to read next" from `clusters.yml` so the next step reflects the reader's cluster rather than the pager neighbour. |
| Printable assets | First-week checklist and tip menu templates are prose tables | Print stylesheet + a "print this" link on both; a printable checklist is a link and share magnet. |
| Age notice | Config flag exists | Confirm it is a plain notice and not an interstitial; an interstitial on first visit is a UX and indexation cost. |
| Newsletter capture | Absent | One inline field at the end of the 12 most-read guides, plus `/newsletter/`. Must be no-JS POST and double opt-in per the privacy promise. |
| Mobile tables | `table_wrap` plugin exists | New comparison tables (section 9) must use it. |

---

## 17. Ethical authority and distribution

The site's existing rules are the right ones: white-hat, visible content, no invented statistics, official
help-centre sources only, no third-party links in citations. Everything below keeps that line.

### 17.1 Assets that earn links rather than chase them

| Asset | Why it earns a link | Effort |
| --- | --- | --- |
| Token calculator + revenue-per-hour calculator | The SERP for "stripchat token calculator" is made of calculators. A model-side calculator that states the formula and dates the $0.05 rate is the most linkable thing on the site. | S–M |
| Tip menu builder | Exportable output, printable, used in Discord/Reddit answers. | M |
| Printable first-week and safety checklists | People link checklists. | S |
| Monthly Stripchat changelog (`/updates/`) | Built from help-centre diffs the repo already captures. Genuinely new information on a schedule, and the natural target for industry press and forum links. | M (after the diff tooling) |
| Original data study (one, not five) | E.g. a review of what changed across 309 Stripchat help-centre articles in a period, or a small anonymous survey of new models' first-month revenue-per-hour (with methodology, n, and raw aggregate; no promises). Needs real data only — if the data isn't real, don't publish it. | L |
| The newsletter | An owned channel that survives algorithm changes, and a reason to return. | M |

### 17.2 Channels and rules of engagement

| Channel | Play | Guardrails |
| --- | --- | --- |
| **Reddit** (r/CamGirlProblems, r/CamModelCommunity, r/CreatorsAdvice; own r/mandyshouse) | Answer the question fully in the comment. Link only when the guide adds something the comment cannot (a table, a calculator, a checklist), and disclose that it's the site. One or two comments a day across the clusters; never drop bare links; never post from an account that pretends not to be affiliated. | Subreddit rules on promotion and on adult content vary and change; read each community's rules before posting and accept no-link answers as the default. Do not scrape or copy thread content into pages. |
| **Telegram** (`t.me/mandyshousechannel`) | Weekly digest: new guide, one platform change, one tool. Use it to seed the first visits and shares on launch days. | No spam DMs; the group stays invitation-only as designed. |
| **X/Twitter** | Thread-per-guide in the style the journal already teaches ("X/Twitter threads that convert"): hook, 4–6 steps, link to the guide. 3–4 a week. | Don't post explicit media; link with context, not a bare URL. |
| **Pinterest** | SFW pins only: tip menu templates, checklists, glossary cards, calculator screenshots. | Pinterest's adult policy is strict and enforced by classifiers; treat this as an experiment with a low ceiling, not a core channel. |
| **YouTube** | Screen-recorded walkthroughs: using the calculator, setting up a tip menu, reading the earnings page. Description links the guide; on-page transcript. Age-restricted videos get reduced reach — plan for that rather than expecting discovery. | No nudity; platform ToS on adult content; do not embed a video without a transcript and `VideoObject`. |
| **Industry press** (YNOT, XBIZ, AVN, cam-trade newsletters) | Pitch the changelog and the data study, not the guides. These outlets cover platform changes; they do not cover advice sites. A "what changed in Stripchat's help centre this month, and what it means for models" pitch is on-beat. | One pitch, real news only. No pay-for-coverage. |
| **Newsletter** | Buttondown per `newsletters.md`; RSS-to-email of the journal plus one guide/tool a week; double opt-in; no open tracking. | Adult-content provider policy was the deciding factor in the provider choice; keep the monitoring note. |
| **Community** | r/mandyshouse + Telegram are already linked in schema `sameAs`. Use them for "what should we build next" polls — which doubles as keyword research. | Keep it small and moderated; an unmoderated community on this topic is a liability. |
| **Brand disambiguation** | Consistent "Mandy's House" plus a descriptive phrase in titles, `alternateName` in schema, subreddit/Telegram/newsletter as owned brand results. Do not add "not the GTA house" copy. | If a reader-facing "about" line already disambiguates, leave it; the fix is SERP ownership, not a disclaimer. |

### 17.3 What not to do

- No paid guest posts, PBNs, link exchanges, comment-spam, or directory blasts. The niche's SERPs are
  full of affiliate sites that do this; a site whose whole proposition is honesty cannot buy its way in.
- No invented earnings averages, no fake testimonials, no "as seen in" claims.
- No scraping Reddit threads into "answers" pages.
- No bulk AI expansion of the 48 guides to chase terms; depth is the site's one advantage over
  programmatic competitors.

---

## 18. Prioritised 30/60/90-day plan

Effort: S = under a day, M = 1–3 days, L = a week+. Impact: expected effect on organic growth relative to
the other items, not a traffic forecast.

### Days 1–30 — fix the signal, wire the graph, ship the first assets

| # | Action | Effort | Impact | Done when |
| --- | --- | --- | --- | --- |
| 1 | Remove the "under construction" notice | S | Med | Live pages no longer carry it |
| 2 | GSC + Bing verification, sitemap submit, check "crawled not indexed" on the 267 future posts; Umami goals for guide→tool clicks, outbound official links, search queries | S | High (baseline) | Baseline export saved |
| 3 | `_data/clusters.yml` + `guide:` front matter on 107 live posts + inline post→guide link + "From the journal" module on guides | M | High | Every live post has one in-body guide link; every guide lists its matching posts |
| 4 | Series hubs (3) + prev/next between parts of the 12/5/4-part series | S–M | Med | 21 series posts linked to a series hub and to neighbours |
| 5 | Retitle the 8 guides in section 4 (slugs unchanged) and add the answer block to each | M | High | Titles live, answer blocks render under H1 |
| 6 | Question H2s + answer blocks on `signup-verification-security`, `tokens-pricing-tip-menu`, `money-payouts-burnout`, `understanding-stripscore`, `legal-privacy-safety`, `doxxing-harassment-and-leaks` | M | High | 6 pages carry 4–5 PAA-style questions each |
| 7 | Ship `/tools/token-calculator/`; link it from the tokens guide, three pricing posts and the tip-menu templates page | S–M | High | Tool live, indexed, linked from 5 pages |
| 8 | New pillar: `/guides/starter/how-much-do-stripchat-models-make/` + link from `money-payouts-burnout`, FAQ and 3 posts | M | High | Live, in sitemap, 2 internal links minimum |
| 9 | New pillar: `/guides/starter/new-model-promotion/`; repoint the September journal post to it as the companion | M | Med–High | Live; the post's first-body link goes to the pillar |
| 10 | `/about/methodology/`; set `Organization.publishingPrinciples`; drop the `SearchAction` (or index the search page) | S | Med | Page live and referenced in JSON-LD |
| 11 | Sitemap `lastmod` on pages + hubs; IndexNow key and deploy ping | S | Med | Both maps carry lastmod; ping returns 200 |
| 12 | Category pages: intro paragraph + "Start with the guide" module on the 4 live categories | S | Med | 4 category pages link ≥2 guides |

### Days 31–60 — the hub layer, the second tool, and distribution start

| # | Action | Effort | Impact | Done when |
| --- | --- | --- | --- | --- |
| 13 | New pillar: `/guides/starter/stripchat-tags/`; cross-link with `getting-discovered` and seo-part-4 | M | High | Live; all three pages link each other |
| 14 | New pillar: `/guides/starter/stripchat-rules/` | M | Med–High | Live; links official guidelines |
| 15 | Topic hubs: `/topics/`, `/topics/getting-seen/`, `/topics/pricing-money/`, `/topics/privacy-safety/`, `/topics/first-30-days/` + `/start/` | M–L | High | 6 pages live, each linking all cluster items; header CTA points at `/start/` |
| 16 | `/tools/revenue-per-hour-calculator/`; link from earnings pillar, `understanding-stripscore`, `analytics-experimentation` | M | Med–High | Live + 3 contextual links |
| 17 | Restructure `signup-verification-security` into the "how to become a model" route with the verification-timing answer; add FAQ block from a data file | M | High | Answer block + FAQ render; FAQPage valid on the page |
| 18 | `/resources/cam-model-tax/` reference page | M | Med–High | Live with disclaimer, dated, linked from money + financial guides |
| 19 | My.Club: `/guides/myclub/myclub-vs-onlyfans/` + `/guides/myclub/myclub-payouts-what-to-check/`; upgrade the My.Club hub with ListItem/ItemList and journal links | M | Med–High | 2 pages live; hub has ItemList; journal links present |
| 20 | Schema batch: `citation`/`isBasedOn` on guides, `DefinedTermSet` on glossary, `dateModified` on hubs, Organization/Person expansion, `alternateName` | S–M | Med | JSON-LD re-parse clean; new types present |
| 21 | Search index upgrade: H2s + body, synonyms, zero-result recovery, Umami search events | M | Med | Search for "chargeback", "geo-block", "1099" returns the right page |
| 22 | Newsletter: Buttondown, `/newsletter/`, inline capture on 12 guides, welcome email | M | Med–High | Double opt-in works without JS; first 50 subscribers target |
| 23 | Distribution start: Reddit comment cadence (1–2/day, disclosure), Telegram digest, X threads 3×/week | M ongoing | Med–High | 20 substantive comments, 1 digest, 12 threads in the month |
| 24 | "Was this page helpful?" + print styles on checklists and templates | S | Med | Events visible in Umami; print preview clean |

### Days 61–90 — link assets, freshness engine, first refresh sprint

| # | Action | Effort | Impact | Done when |
| --- | --- | --- | --- | --- |
| 25 | `/tools/tip-menu-builder/` exported from the existing templates | M | Med–High | Builder live; templates page links it |
| 26 | `/updates/` changelog + monthly help-centre diff (from the scraped snapshots) | M | Med–High | 2 entries published; diff script runs |
| 27 | `review_by` field + build check + first refresh sprint on T1 pages | S–M | Med | Check fails on overdue; ≥6 pages refreshed with changelog entries |
| 28 | Pre-publication fact-check gate for scheduled posts with `platform_facts: true` | S | High (risk) | Script blocks a stale-dated post in a test |
| 29 | One original data study (help-centre change analysis or small model survey), with Dataset markup and methodology | L | High (links) | Published with data, method and limits stated |
| 30 | Pitch the changelog/study to 10 trade and community targets (YNOT, XBIZ, AVN, 3 subreddits, 2 Discords/forums, 2 newsletters, 1 podcast) | M | High (links) | 10 personalised pitches sent, responses logged |
| 31 | YouTube (or self-hosted) walkthrough of the calculators with transcript, `VideoObject` on the tool pages | L | Med | 1–2 videos live with transcript |
| 32 | GSC/Umami review: identify pages with impressions but poor CTR (rewrite title/description), pages stuck on page 2 (internal links), queries with zero results (new H2 or page); update the cluster plan from evidence | S | High (compounding) | Findings file + next quarter's list |

---

## 19. Pages to create, merge or improve (summary)

**Create — pillars and references (9)**
1. `/guides/starter/how-much-do-stripchat-models-make/` — how much do Stripchat models make
2. `/guides/starter/stripchat-tags/` — stripchat tags
3. `/guides/starter/new-model-promotion/` — stripchat new model promotion / new tag
4. `/guides/starter/stripchat-rules/` — stripchat rules for models
5. `/guides/myclub/myclub-vs-onlyfans/` — myclub vs onlyfans
6. `/guides/myclub/myclub-payouts-what-to-check/` — myclub payout problems
7. `/resources/cam-model-tax/` — cam model tax
8. `/about/methodology/` — E-E-A-T / publishing principles
9. `/updates/` — freshness log and changelog

**Create — tools (3 + newsletter landing)**
10. `/tools/token-calculator/` — stripchat token calculator
11. `/tools/revenue-per-hour-calculator/` — cam model income calculator
12. `/tools/tip-menu-builder/` — stripchat tip menu template (interactive)
13. `/newsletter/` — email capture (Buttondown, no tracking)

**Create — hubs (6)**
14. `/topics/`
15. `/topics/getting-seen/`
16. `/topics/pricing-money/`
17. `/topics/privacy-safety/`
18. `/topics/first-30-days/`
19. `/start/`

**Create — series hubs (3)**
20. `/news/series/seo-marketing/`
21. `/news/series/pricing-psychology/`
22. `/news/series/content-engine/`

**Improve — retitle and restructure, same URLs (8)**
- `signup-verification-security` → "How to Become a Stripchat Model: Sign-Up & ID" (+ route, verification answer, FAQ)
- `tokens-pricing-tip-menu` → "Stripchat Tokens: Value and Tip Menu Pricing" (+ answer block, calculator link)
- `money-payouts-burnout` → "Stripchat Payout: Timing, Methods and Records"
- `legal-privacy-safety` → "Stripchat Privacy: How to Stay Anonymous" (+ geo-blocking H2)
- `doxxing-harassment-and-leaks` → "Someone Recorded Your Stream? What to Do Now"
- `fanclub-recurring-revenue` → "Stripchat Fan Club: Tiers, Pricing and Renewals"
- `advanced-pricing` → "Private Show Pricing and Tests on Stripchat"
- `how-stripchat-works` → "How Does Stripchat Work? A Guide for Models"

**Improve — structural, no new URL**
- All 48 guides: answer block, question H2s on the 15 highest-value, `citation` markup, `review_by`
- `/guides/myclub/`, `/guides/staying-safe/online/`, `/guides/staying-safe/in-person/`: intro + ItemList
- 4 live journal category pages: intro + "Start with the guide"
- 107 live posts: `guide:` front matter + one in-body guide link
- `/news/categories/`: descriptions and "opens <date>" labels; reconsider noindex while thin
- `/resources/glossary/`: DefinedTerm markup, anchors, abbreviation aliases
- `/resources/tip-menu-templates/`: link the builder, add print styles
- `/search/`: body + H2 index, synonyms, zero-result recovery, event tracking
- Homepage: link `/start/` and `/topics/`; remove construction notice; add `alternateName`

**Merge/consolidate — differentiate, then measure (no new URLs, no deletions yet)**
- Journal "How to use the New Model window" → companion to the new promotion pillar
- Journal "Token-to-cash" and "The economics of a 1,000-token goal" → link the token calculator
- Journal seo-part-4 "Tags and categories" → points at the new tags reference
- Journal "Privacy settings to lock" → points at the retitled privacy guide
- Watch `money-payouts-burnout` / earnings pillar / tax reference: three intents, one cluster — merge
  only if GSC shows them competing for the same query
- Do not merge any of the 48 guides: the similarity audit found no duplicate-topic pairs

---

## 20. Measurement

| KPI | Source | 90-day target (directional) |
| --- | --- | --- |
| Indexed pages / coverage errors | GSC | 205 → ~230 indexed; 0 "crawled not indexed" on live pages; future posts not discovered early |
| Non-brand impressions and clicks | GSC | Baseline in week 1; 2–3× by day 90 (from a low base) |
| Queries with a top-10 position | GSC | Track the 24 cluster queries; goal: ≥8 in the top 10, ≥3 in the top 5 |
| Referring domains | Any backlink tool or manual mention search | ≥10 new domains (tools, changelog, data study, community) |
| In-body internal links from journal to guides | Repo script | 0 → ≥107 (one per live post) |
| Guides with 3+ inbound journal links | Repo script | 0 → ≥20 |
| Tool usage | Umami | Token calculator is a top-10 page by pageviews within 60 days of launch |
| Newsletter subscribers | Buttondown | 50 by day 60, 150 by day 90 |
| Search zero-result rate | Umami events | Measured; each top zero-result query becomes an H2 or a page |
| Refresh SLA | Build check | 0 guides past `review_by` |

Guardrails: adult niche traffic is volatile and season-dependent (the journal's own "Seasonal marketing"
post says so); judge by trend over 90 days, not week to week, and never by one head term's position.

---

## 21. Risks

| Risk | Mitigation |
| --- | --- |
| Cannibalisation after new pillars (`tags` vs `getting-discovered`, `earnings` vs `money-payouts-burnout` vs tax, `new-model-promotion` vs the journal post) | One canonical "start" page per cluster, explicit cross-links, differentiated titles, watch GSC for query overlap, merge the weaker page if it happens |
| Scheduled posts publish stale platform facts | `platform_facts` flag + T-7 fact check (day-60 item 28) |
| E-E-A-T in a sensitive niche | Methodology page, dated help-centre checks, no earnings/legal promises, corrections log, visible authorship — already largely in place; make it explicit |
| Reddit/community promotion backfires | Comment-first, disclose affiliation, read each sub's rules, stop if moderators object |
| Authored pages look like doorway content | Only 6 new pillar pages, each distinct intent and 1,200+ words; no programmatic Q&A pages |
| Batch re-titling damages existing rankings | Slugs untouched; only 8 guides; monitor those 8 URLs weekly for 4 weeks and revert any that drop |
| Time cost of tools | Each tool is static HTML/JS with no backend, reuses existing data files, and is scoped at 1–3 days |
| Brand name collision (GTA 6) | `alternateName`, consistent descriptive titles, owned properties for brand SERP; no disclaimer copy |

---

## 22. Appendix — evidence log

**Site facts established in this audit**

- 222 built HTML pages: 205 indexable, 16 noindex, 1 redirect stub (`/resources/content-ideas/`).
- 205 indexable = 56 guide & guide-hub pages + 107 journal posts + 3 journal hubs + 11 category pages
  (4 first pages + 7 pagination) + 9 journal index pagination + 3 roundups + 1 roundups index +
  5 resources + 10 static/utility pages.
- 48 guides: starter 14, intermediate 10, advanced 8, My.Club 10, safety 6; 2,103–3,432 words each;
  657 H2 sections; 0 FAQ sections; 0 links to `/news/`; 2 links to `/resources/`.
- Journal: 377 sources; 107 live posts + 3 live roundups; 267 scheduled to 2027-09-01; 12 categories,
  4 live; live posts average 718 words; 355 external citations to official help pages; 0 in-body
  internal links in the 107 posts; the 3 roundups carry 109 internal links between them.
- Series with no inter-part links: seo-marketing-part 1–12, pricing-psychology-part 1–5,
  content-engine-part 1–4.
- No `/tools/`, no newsletter, no `/topics/`, no `/start/`, no methodology page, no updates page.
- Precache manifest: 12 KB (pages + assets); splash assets 1.6 MB excluded from precache.
- Live checks: `/` 200 via GitHub Pages with `cache-control: max-age=600`; `robots.txt` allows all and
  points at the sitemap index; `/guides/starter/first-broadcast/` 200, 68 KB HTML.

**SERP evidence (sampled 17 December 2026, results are illustrative of page type, not exhaustive)**

| Query | Ranking page types observed |
| --- | --- |
| how to become a stripchat model / requirements / verification | camhustle, camlyvo, flashmodelpay question pages, outseeker, amateur-cam-girls |
| stripchat tags | camhustle "Best Stripchat Tags", stchatmodels categories |
| stripchat new model promotion / new tag | flashmodelpay, blog.amateur-cam-girls, cammingacademy, stcamslive, bcams-magazine; Reddit r/CamGirlProblems "NewTag stripchat" |
| how to get viewers on stripchat | camhustle, ewohub, ynotcam, statbate research |
| stripchat token calculator / token value | webcamtracker, camhustle, playgfs, guidecamgirl, camranks, camchief, webcamreviewhub |
| how much do stripchat models make | playgfs, cammodelagency, herfans, adultseo.company, statbate tracked earnings |
| stripchat payout | camhustle, wecamgirls, adultperformercareers |
| stripchat rules for models | camhustle, guidacamgirl, flashmodelpay, modelajewebcam, support.supportlivecam |
| stripchat private show pricing | camranks, camchief, safecamguide, camhustle, camchatreviews |
| stripchat geo blocking | flashmodelpay, adultindustryuniversity, modelssignup |
| myclub review / payout | my.club blog, help.my.club, flashmodelpay, chatalystar, wecamgirls; Reddit r/CreatorsAdvice 1wn9ckh, 1wk45r1; r/CamGirlProblems 1wqpm4x (payout complaints) |
| myclub vs onlyfans | **no My.Club-vs-OnlyFans page in results** — all results are MYM vs OnlyFans |
| cam model tax | discreetcareers, todaynews.co.uk, lrtalentt, modelssignup, online-webcam, camcashgrl; Reddit tax threads |
| someone recorded my stream / leaked | baileybae, takedownguide, guidacamgirl, takedowns.vesamuni |
| best time to stream on stripchat | stripexplorer `/traffic`, statbate, divatraffic, camologie |
| "mandys.house" -site (brand mention check) | No third-party result; results are a GTA 6 mission and mandyshousefl.com (sober living) |

**Files inspected (read-only):** `mandys-house/_includes/seo.html`, `_includes/head.html`,
`_includes/guide-updated.html`, `_layouts/{guide,guide-myclub,guide-safety,post,category,roundup,search}.html`,
`_data/{categories,levels,faq,article_guides,roundup_guides,people,social}.yml`, `_config.yml`,
`sitemap*.xml`, `robots.txt`, `resources/*`, `guidebook/index.md`, `cam-guides/**`, `_posts/*`,
`newsletters.md`, `README.md`, and prior audits `seo_internal_links_plan.md`, `seo_metadata_plan.md`,
`review_links_meta.md`, `crosslink_audit_round2.md`.

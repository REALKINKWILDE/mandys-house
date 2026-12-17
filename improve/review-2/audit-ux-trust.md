# Mandy’s House — Reader Experience, Trust, Inclusivity, Conversion & Editorial Design Audit

**Review:** Review 2 · 17 December 2026
**Scope:** reader experience, trust, emotional support, inclusivity, conversion/funnels, editorial design, dark patterns, My.Club/Stripchat separation
**Mode:** read-only. No site or source file was edited. Report written to `improve/review-2/audit-ux-trust.md`.
**Sources used:** live site `https://mandys.house` (desktop 1440/1280, mobile 390×844, curl-fetched HTML and rendered DOM), the Jekyll source in `mandys-house/`, `_site/`, `_guides/`, `_posts/`, `_data/`, the updated `.agents/skills/stripchat/SKILL.md`, and `improve/review-1/` reports.

**Caveats on a moving tree:** other agents were editing during this audit. The working tree contained uncommitted new guides (`_guides/intermediate/male-models-on-stripchat.md`, `disabled-and-chronically-ill-models.md`, `couples-as-a-business.md`, plus seasonal/goal/flirting/interactive-toy guides) and a 53 → 59 guide count in `_guides/`/`_data/levels.yml`. Everything counted below is what the **live site and committed source** showed when checked: **53 guides, 110 journal entries, 4 live journal topics, 35 glossary terms, 169 search entries**. Findings about discoverability of the new identity guides are written so they stay true once those ship.

---

## 1. Verdict

The Review 1 quick wins mostly landed, and the site now has a real trust shell: `/editorial/`, `/corrections/`, `/updates/`, `/community/`, `/support/` (Ways to help), a reader layer (progress, checklists, print), a search page that now searches body text, tools, a start router, and a guide trust footer. The reading flow is fixed: the first paragraph of a guide now starts at **681 px on a 1280×900 desktop** and **753 px on a 390×844 phone** (hero ends at 558 / 489 px). Guide pages, hubs, tools and the search page all feel like one publication; the bold editorial system is intact and the square-input tools are the best-executed new surface on the site.

The remaining trust problems are not in the writing. They are at the **edges of the brand promise**:

1. **The testimonials are back, with names, ages and cities.** Thirteen quotes sit on seven surfaces (home, About, Support, Resources, three level hubs). They are attributed like real people — “— Ingrid, 21, Stockholm”, “— Amelie, 18, Vienna” — but the only provenance is a comment in `_data/testimonials.yml:1-4` (“Reader quotes supplied by Stephen … Keep the reader’s permission on file”). Meanwhile `/corrections/` still says the testimonial block was “removed sitewide and emptied”, `/editorial/` promises “We do not publish … testimonials from people we cannot verify”, and `/community/` tells readers never to post a town. This is either the strongest trust asset on the site (if consent and provenance are documented) or the single most damaging one. **It is a P0 until the founder confirms consent.**
2. **“Stripchat only” is still a headline promise while 15 My.Club guides, three tools and a My.Club hub are live.** Home says “Everything here is about one platform”, the About meta says “Stripchat only” and has a “Why Stripchat only” section, and the hero facts bar says “Platform: Stripchat + My.Club”. The My.Club work itself is scrupulously separated (“My.Club is a separate platform… not a Stripchat feature”). The brand rule did not move with the library.
3. **The site’s central claim — “By a former cam model, checked by working ones” — still has no on-page evidence in any guide.** No guide contains the words “working model”, “checked by” or any reviewer line; `/editorial/` explains why contributors stay anonymous (good) but the guide footer reads only “By Stephen ‘KINK’ Wilde, founder”. Review 1’s improvement 5 is unresolved on the page.

There are also two structural leaks that cost readers real time: the **six newest reference pages (appeals, troubleshooting, private shows, recordings, takedown, tax) are linked from zero guides and zero posts, are not in the search index and are not in the header mega menu**; and **no guide or post links to `/tools/`**. They exist, they are good, and nobody reading a guide can reach them.

| Dimension | Grade | One-line reason |
|---|---|---|
| Find the right guide in 30 seconds | B | Home → guide 01 in one click works; router helps; “I just got approved” points at a guide you already finished. |
| Start-here / router | B | Three clear questions on `/guides/` and 404; not on home; no identity-based starts. |
| Level hubs | A− | Time totals, outcome line, primary CTA, progress, cross-level handoff — all present and accurate. |
| Guide reading flow | A− | Prose in the first viewport at both sizes; TOC folded; only nit is the sidebar level switcher’s weight. |
| Search | B− | Body/heading search, filters, snippets, recovery all work — but 6 reference pages, 3 tools and 4 topic hubs are not indexed, while the copy claims “every … resource page”. |
| Resources / reference | B− | Eleven good reference pages; six are orphans; guides link only via a one-line “Reference shelf”. |
| Topic hubs | C+ | Good hubs, buried in mega-menu corners, and “topic” means two different things sitewide. |
| Journal | C+ | 110 entries, no curated start-here on `/news/`; topics help but are not linked from the journal page. |
| Trust blocks | C+ | Standards, corrections, updates, community, sources, byline all exist; testimonials, “Stripchat only”, uniform review dates and unevidenced model-checking hold it back. |
| Emotional support | B− | Excellent tone and burnout content; repetition of reassurance; no canonical “hard week” page; crisis signposting has no route to a directory. |
| Inclusivity | C+ | Identity notes exist (male, trans/non-binary, older, plus-size, disabled, neurodivergent, non-native English) but only inside one Intermediate guide; five guides still say “she/her”; imagery and testimonials are monolithic. |
| Conversion / funnels | B | Strong primary CTAs, no dark patterns, honest “Ways to help”; leaks: guides → tools/resources/topics absent; contact page lacks a safety route. |
| Visual hierarchy / consistency | B+ | Distinctive magazine system, strong type hierarchy, consistent cards; two competing “Issue” numbers; stock photos labelled “Illustration”. |
| Dark patterns / pressure | A | No pop-ups, no email capture, no fake urgency; the site actively argues against them. |

---

## 2. What is working — protect this

- **30-second start:** happy path `home → “Start with How Stripchat Works”` is one click; at 390×844 the H1, lede and both CTAs are above the fold (hero 880 px, CTA at 534 px; hero image sits below).
- **Level hubs are now genuinely useful:** `/guides/starter/` shows “about 2 h 9 min”, “By the end you can…”, a primary “Start guide 01” button, progress, and a next-level handoff. Time totals match the guidebook (2 h 9 + 1 h 30 + 1 h 5 + 51 min + 2 h 39 = 8 h 14).
- **Reading flow fixed:** `_layouts/guide.html:96-106` folds the TOC band; mobile stacks only a 44 px controls row before prose. Measured first-paragraph top: 681 px (1280×900) / 753 px (390×844), both inside the first viewport.
- **Reader layer works and is honest:** `Mark as read and continue`, sidebar ticks, `Continue where you left off`, interactive checklists (39 boxes on `/resources/first-week/`, 0 disabled), print button, print header, reset with confirm, and a privacy page that documents `mh-progress:v1` and `mh-checklist:v1` (`privacy/index.md:23-38`). Nothing leaves the browser.
- **Tools are excellent:** `/tools/token-calculator/`, `/tools/tip-menu-builder/`, `/tools/revenue-per-hour/` carry the Tip Menu rule up front, show running totals, gate copy behind “Every item on this menu is something I am happy to perform”, and state their limits on `/tools/` honestly. No storage; matches the claim.
- **Trust pages are real:** `/editorial/` (method, must/we recommend/you can, independence, corrections, privacy, accessibility), `/corrections/` (20 dated rows), `/updates/` (platform watch with source links), `/community/` (purpose, rules, “public means public”). `/support/` never asks for money — “There is no tip jar open right now.”
- **Separation is explicit where it matters:** `/guides/myclub/` leads with “Separate platform”, guide 1 names Warmtech Ltd as operator and says “This guide treats My.Club as its own platform, not as a Stripchat feature.”
- **No dark patterns:** grep across guides, posts and templates finds no manufactured urgency, no fake scarcity; the journal even teaches against it (“Manufactured urgency. ‘Last chance to help me hit this’ is not a thing.”). No newsletter, no email capture, stated on `/editorial/`.
- **Sources discipline:** 53/53 guides have a `## Sources` section with dated official links; 570 “checked 17 December 2026” source lines.
- **My.Club/Stripchat boundary in UI:** My.Club guides use their own layout and accent (`_layouts/guide-myclub.html`), a “Platform pathway” kicker, and a 15-step sidebar.

---

## 3. Findings

Priority key: **P0** = trust-critical or contradicts the core promise, fix before anything else; **P1** = high-friction or high-trust-impact; **P2** = polish/consistency. Each finding gives evidence (URL; file:line) and a concrete fix. Items marked **[FOUNDER]** cannot be resolved without Stephen’s input — do not invent.

---

### P0 — Trust-critical

#### P0-1 · Thirteen “reader” testimonials with first name, age and city are live; consent and provenance are unverified, and the corrections log contradicts them

**Evidence**
- Data: `_data/testimonials.yml:1-43` — header says “Reader quotes supplied by Stephen, 17 December 2026. Keep the reader’s permission on file.” Entries read like real people: “Clara, 21, Barcelona”, “Nina, 19, Amsterdam”, … “Amelie, 18, Vienna”, “Nora, 23, Oslo”.
- Rendered on **7 live surfaces**: `/` (`_layouts/home.html:474` — live home shows “— Ingrid, 21, Stockholm”), `/about/` (`about/index.md:170` — “— Ingrid, 21, Stockholm”), `/support/` (`support/index.md:63` — “— Helena, 19, Prague”), `/resources/` (`resources/index.html:295` — “— Maja, 20, Warsaw”), `/guides/starter/`, `/guides/intermediate/`, `/guides/advanced/` (`_layouts/level.html:287` — “— Freya, 22, Copenhagen”, “— Iris, 22, Dublin”, “— Sofia, 20, Milan”).
- Random sampling: `_includes/testimonial.html:3` uses `sample`, so the quote is not tied to the page (a StripScore quote sits on `/resources/`; a payouts quote on `/support/`; a quote about “the equipment order” on `/about/`) and changes on every rebuild.
- Contradictions:
  - `/corrections/` `corrections/index.md:74` still says: “Removed the testimonial block sitewide and emptied the data file. No replacement quotes were invented.”
  - `/editorial/` `editorial/index.md:92-93`: “We do not publish invented quotes, ratings or reader counts, or testimonials from people we cannot verify.”
  - `/community/` `community/index.md:66`: “Do not post legal names, addresses, **towns**, workplaces, phone numbers…”.
  - `/updates/` `updates/index.md:45-46` is the only place that says “Real reader quotes supplied on 17 December were added to the home page, About, Support, Resources and the level hubs.”

**Why it matters**
The brand’s whole position is “no hype, no invented numbers … no invented people”. A quote attributed to “Amelie, 18, Vienna” on a site about staying anonymous is a privacy hazard in itself, even if the quote is genuine: first name + exact age + city is a strong identifier, and it is the one fact set the site’s own community rules forbid. All 13 personas are women aged 18–25 in European cities, which also contradicts “every body type has an audience” and the male/couple/trans/older readers the site says it serves. And the public corrections log currently tells readers the testimonials were removed — a reader who checks will conclude the site does not keep its own log straight.

**Fix**
1. **[FOUNDER] Confirm consent.** For each quote: written permission on file, date, and whether the reader agreed to be shown by name/age/city. If consent is not documented, unpublish the block today (set `testimonials.yml` to empty; the include already handles an empty file) until it is.
2. **De-identify the attribution** to match the site’s privacy stance and the community rules. Suggested copy: `— Reader, Starter guides`, `— Reader, two years in`, `— Couple, Intermediate`, `— Reader, My.Club`. No age, no city, no exact first name unless the reader explicitly asked for it in writing. If a name is kept, use first name only and drop age and city.
3. **Label the module.** Add one line under the quote: “Reader quote shared with permission; identifying details left out.” Only if true.
4. **Publish the method** in `/editorial/` (one paragraph: how quotes arrive, who consents, what is removed). This converts the module from “unverifiable social proof” into a trust block.
5. **Fix the log.** Add an entry to `corrections/index.md` (or amend line 74) stating that placeholder quotes were removed on 17 Dec and that 13 reader-supplied quotes were later added with permission, with the consent standard. One row, three columns, same format as the rest.
6. **Pin quotes by context** (add `placement:` or a per-page `testimonial:` lookup key) rather than `sample`, so the quote next to “Ways to help” is about the reader experience on that page, not about equipment.
7. **[FOUNDER] Commission balance.** Ask for quotes from men, couples, trans/non-binary, older and disabled readers before publishing 13 from one demographic — or publish fewer.

---

#### P0-2 · “Stripchat only” is a headline house rule while the site now runs 15 My.Club guides, a My.Club hub and My.Club tools

**Evidence**
- `/` main content, `_layouts/home.html:446-450`: `<h3>Stripchat only</h3><p>No cross-platform filler, no “try this other site” advice. Everything here is about one platform.</p>`
- Same page, hero facts bar, `_layouts/home.html:86-87`: `<dt>Platform</dt><dd>Stripchat + My.Club</dd>` (visible at 1280×900).
- `/about/` meta, `about/index.md:14`: `- "Stripchat only"`; standfirst `about/index.md:19-21`: “it covers **one platform — Stripchat**”; section at `about/index.md:57` headed “Why Stripchat only”.
- Live: 15 My.Club guides (`/guides/myclub/`), `/topics/` rows, `/tools/` hub, `_guides/myclub/*`.

**Why it matters**
This is a factual self-contradiction on the two pages that make the brand promise. A careful reader who notices the My.Club pathway then reads “Everything here is about one platform” and learns the site overstates. It also makes the otherwise excellent separation work on `/guides/myclub/` look like an exception the house rules forgot.

**Fix**
Rewrite the three placements so they describe the rule the site actually follows — *two platforms, never mixed, no third one*:
- Home promise card: **“Two platforms, kept separate”** — “Stripchat first. My.Club explained on its own because it connects to a Stripchat account. No other sites, no ‘try this’ filler.”
- About meta: `Stripchat + My.Club, kept separate`; standfirst: “it covers one platform at a time — Stripchat, plus the My.Club pathway that connects to it”.
- About section: retitle “Why one platform at a time” and keep the existing argument (mixing platforms makes advice subtly wrong) — it already explains the principle; only the absoluteness is wrong.
- **[FOUNDER]** confirm preferred wording. If the intent really is “Stripchat only”, then the My.Club pathway needs its own explicit framing as an exception at `/guides/myclub/` and the home facts bar must change.

---

#### P0-3 · “Checked by working ones” has no evidence on any guide, and no guide names a checker

**Evidence**
- Sitewide hero kicker, `_layouts/home.html:30`: “By a former cam model, checked by working ones”; footer, `_includes/footer.html:108`: “Written by KINKWILDE with working Stripchat models”.
- `/about/` meta “Written with working models” (`about/index.md:13`) and section “A small team of working Stripchat models — people I’ve helped over the years, who now help write and check what appears here. The wider team stays anonymous”.
- `/editorial/` `editorial/index.md:30-32`: “Working Stripchat models also check the guides. … They stay anonymous. We do not publish their names or stage names.”
- Grep across all 53 guides: **0** occurrences of “working model”, “checked by”, or any reviewer line. The guide trust footer (`_includes/guide-updated.html:33-36`) says only “By Stephen ‘KINK’ Wilde, founder”.
- `_data/people.yml` publishes only Stephen; comment at top explains anonymous contributors stay unnamed.
- `/about/` still says “Model forums, creator threads and the team’s own experience fill in the unwritten parts” (`about/index.md` “Then the people doing the work”), which names third-party forums as an input despite the house link rule — a small internal inconsistency with the skill.

**Why it matters**
This is the line that differentiates the site from every AI-written “camming guide”. Right now a sceptical reader can check the byline and the sources, but cannot see any working model behind the claim, and no guide says whether it was checked by one. Anonymous is a legitimate safety choice; unevidenced is not.

**Fix** **[FOUNDER]**
1. Choose the honest path and publish it on `/editorial/` (one short section, “How the model check works”): how many working models check, how often, what they check (dashboard paths, fees, rule changes, “does this match a real room”), how they are asked, and that they are not named or paid for placement. If there are two or three, say “two working models, one since 2020” — numbers only if true.
2. Give guides a visible, checkable signal: either add `reviewed_by: "Working model, 2 years on Stripchat"` to the trust footer for the guides that were actually model-checked, or add one sitewide line under the hero kicker: “Guides are checked against Stripchat’s own documentation and by working models who stay anonymous” with a link to the method.
3. Remove “Model forums, creator threads” from `/about/` (“Then the people doing the work”) or reword to “the team’s own experience”, consistent with the skill’s third-party rule.
4. If the team claim cannot be evidenced (even anonymously), change the hero kicker and footer to what is true — e.g. “By a former cam model, with input from working models” — and delete “checked by working ones”.

---

### P1 — High friction or high trust impact

#### P1-1 · Search still cannot find six reference pages, three tools or four topic hubs — and the page claims it can

**Evidence**
- `_layouts/search.html:366` hardcodes four resources: `/resources/glossary/,/resources/first-week/,/resources/tip-menu-templates/,/resources/faq/`. `:450` hardcodes two hubs: `/guides/,/guidebook/`.
- Built `/search/` has 169 `<li data-type>` entries: 53 guide, 107 post, 3 roundup, **4 resource, 2 hub**. Verified live: searching the page source for `account appeals`, `stream troubleshooting`, `takedown-and-leaks`, `Tax and records`, `token calculator`, `Tip Menu builder` returns **0** matching entries; `revenue-per-hour` appears only inside a journal article body.
- Missing from the index: `/resources/account-appeals/`, `/resources/stream-troubleshooting/`, `/resources/private-shows-and-cam2cam/`, `/resources/recordings-and-consent/`, `/resources/takedown-and-leaks/`, `/resources/tax-and-records/`, all three `/tools/*` pages, `/topics/` and its four hubs.
- Claims: `_layouts/search.html:56` “Search every guide, article, roundup and **resource page**.” `resources/index.html:267` “**Everything on the site**, filtered as you type.”

**Why it matters**
A model whose account was blocked searches “appeals” and finds nothing; a model whose stream is black searches “black screen” and gets journal posts, not the decision tree built for it. This is the exact failure Review 1 rated D+ for, fixed only halfway. The inflated claim makes it worse than a smaller honest one.

**Fix**
- Replace the hardcoded lists with loops: `site.pages | where_exp: "p", "p.url contains '/resources/'"` minus `/resources/`; same for `/tools/` and `/topics/` (plus `/topics/<hub>/`). Add `data-type="tool"` and `data-type="hub"` labels to the filter chips in `_layouts/search.html:52-61`.
- The curated `data-terms` blocks in `search.html:372-449` for the four existing resources are good; extend the same pattern to the six new pages (or better, emit their headings/description automatically).
- Change `_layouts/search.html:56` to the literal truth until then: “Search guides, articles, roundups, resources and tools.” with the tools/topics added.
- Optional but cleaner: generate `/assets/search-index.json` (Liquid `layout: null`) so the index is not shipped as 276 KB of HTML (69 KB gzip on the wire; measured `/tmp/search.html`). Not urgent.

---

#### P1-2 · Six new reference pages and all three tools are linked from zero guides and zero posts

**Evidence**
- Grep across `_guides/**/*.md` (53) and `_posts/*.md` (377): **0** links to `/resources/account-appeals/`, `/resources/stream-troubleshooting/`, `/resources/private-shows-and-cam2cam/`, `/resources/recordings-and-consent/`, `/resources/takedown-and-leaks/`, `/resources/tax-and-records/` or to `/tools/`.
- `_includes/guide-reference-shelf.html:1-7` links only glossary, first-week checklist, Tip Menu templates and FAQ — as one plain paragraph after the related cards.
- `/resources/` index and the header mega “Quick reference” list (`_includes/header.html:182-208`) also omit the six new pages.

**Why it matters**
The resource → guide direction exists (`next_steps` in each page’s front matter), but the guide → resource direction is missing. The pages are visible only from `/resources/` and are not searchable (P1-1). The reader in the moment of need — account blocked, stream black, bank details wanted — never sees them. The tools are the conversion asset of the whole site and no guide mentions them.

**Fix**
- Extend the reference shelf to be **contextual**, driven by front matter, for example:
  `reference: [glossary, tip-menu-builder, tip-menu-templates]` on `tokens-pricing-tip-menu.md`;
  `reference: [stream-troubleshooting, equipment-tech-setup]` on `equipment-tech-setup.md`;
  `reference: [takedown-and-leaks, recordings-and-consent]` on `legal-privacy-safety.md` and `doxxing-harassment-and-leaks.md`;
  `reference: [account-appeals]` on `signup-verification-security.md`;
  `reference: [revenue-per-hour, tax-and-records]` on `money-payouts-burnout.md` and `financial-management.md`.
- Add one inline sentence where the term first appears (“If your account is blocked, the [appeal routes](/resources/account-appeals/) are in one table.”).
- Add the tools to the shelf for any guide with `## Checklist` (it already has a checklist bar; a “Check it with the [token calculator]” line costs nothing).
- Add the six pages to the header mega “Quick reference” list (`header.html:182-208`).

---

#### P1-3 · Home and guides never link to the trust and reference assets in their main content

**Evidence**
- Home main element (`<main>` of `/`) contains **0** links to `/tools/`, `/topics/`, `/resources/`, `/editorial/`, `/corrections/`, `/updates/`, `/community/`, `/search/`; only `/guidebook/` (×2) and the hero CTAs to guide 01 and the 30-day plan.
- All of those pages are reachable only through the header mega menus, the footer, or the mobile drawer.
- Guides' main content links to none of `/editorial/`, `/corrections/` (except the footer’s “Report a correction”), `/community/`, `/topics/`, `/guidebook/`, `/search/`.

**Why it matters**
The site’s trust pitch is “checkable”. A new reader finishes the home page without ever seeing that editorial standards, a corrections log, an updates log or a community page exist. Trust surfaces that only live in the footer are read by the converted, not by the sceptic.

**Fix**
- Add a compact **trust strip** after the home manifesto (`_layouts/home.html:255-265`, “No hype…”): `How this is written · Editorial standards · Corrections log · Updates · Community`, in the same link-arrow style as the chapter asides.
- Add a **“Reference and tools”** chapter (or a small 4-card row at the end of the guidebook fold) to home: Token calculator · Tip Menu builder · First-week checklist · Glossary.
- In the guide trust footer (`_includes/guide-updated.html:33-84`) add “How this guide was written → `/editorial/`” next to the byline and “Public corrections log” next to “Report a correction”.
- On `/about/` (already strong) add a single “Start with these three pages” row to `/editorial/`, `/corrections/`, `/updates/`.

---

#### P1-4 · No canonical “hard week / quiet room” page, and the same reassurance paragraphs are repeated across the library

**Evidence (live)**
- Grep of `_guides`: “not a verdict” appears **28 times in 26 guides**; “Some models get lucky early…” appears in **5 guides** with near-identical wording — `_guides/starter/30-day-launch-plan.md:23`, `_guides/starter/understanding-stripscore.md:125`, `_guides/intermediate/persona-brand-positioning.md:252`, `_guides/advanced/longevity-sustainability.md:25`, `_guides/advanced/business-model-strategy.md:57`; “Every body type has an audience” / “viewers search for every body type” in **5 guides** (`longevity-sustainability.md:29`, `build-your-profile.md:156`, `getting-discovered.md:161`, `first-broadcast.md:62`, `persona-brand-positioning.md:45`); “a quiet room is not a statement about your worth/you” in **5 guides** (`getting-discovered.md:161`, `money-payouts-burnout.md:35`, `longevity-sustainability.md:19`, `chat-moderation.md:28`, `your-first-30-days-on-myclub.md:110`).
- No `/quiet-room/`, `/hard-week/` or equivalent page exists (checked `mandys-house/` top level and sitemap).
- The three journal posts that would carry this (e.g. `_posts/2027-06-08-burnout-warning-signs.md`) are future-dated and not live at the audit date.

**Why it matters**
Review 1 flagged this and it has hardened. The reassurance is written with care, but the eighth time a reader meets “luck is not a measure of beauty or effort” it reads as a disclaimer rather than a belief. Equally, a reader in a bad week has to know which of 53 guides to open.

**Fix**
- Create one canonical page, **`/hard-week/`** (or `/quiet-room/`): “A quiet room is normal” · “The number belongs to the room” · a 20-minute end-of-night reset · money floor · when to pause without losing the account · crisis lines (see P1-5) · links to the three deepest guides (Starter 13, Starter 12, Advanced 08). Add it to the footer “Site” column and to `/topics/privacy-safety/` and `/topics/first-30-days/`.
- Replace the 5 copies of the “lucky early” paragraph with a single home in `understanding-stripscore.md:125` and a one-line link from the other four: “Nothing here is a verdict on your worth. [A quiet room is normal →](/hard-week/)”.
- Keep the strongest full instance in `money-payouts-burnout.md:35` and `longevity-sustainability.md:19`; trim the rest to one sentence + link.
- Add the page to the `/guides/` router’s “Two more starting points” row: “I’m having a hard week”.

---

#### P1-5 · Crisis signposting is generic, and the house outbound-link rule blocks a directory

**Evidence**
- Guides say only “contact your local emergency services or a crisis line now” (`_guides/starter/money-payouts-burnout.md:112`), “contact a local emergency or crisis service now” (`_guides/advanced/longevity-sustainability.md:140`), “Search for the national service in your country” (`_guides/staying-safe/online/doxxing-harassment-and-leaks.md:119`).
- No directory link anywhere in the site. The updated skill forbids it: `.agents/skills/stripchat/SKILL.md:20-27` — “Published guides, resources and journal posts may link out only to official Stripchat pages … or official My.Club pages … Never add a link, domain, brand name … to any other third-party source.”
- `/resources/` and `/topics/` do not carry a crisis route; `/community/` says “They are not a crisis service”.

**Why it matters**
An international audience (the whole point of the plain-English rule) cannot act on “local crisis line” without a way to find it. This is the one place where the otherwise sensible no-third-party-links rule costs reader safety.

**Fix** **[FOUNDER]**
1. Decide an explicit **exception** to the outbound-link rule for crisis/helpline directories only (e.g. one verified global directory plus national emergency numbers), documented in the skill and `/editorial/`. Until then, write the instruction an international reader can act on without a link: “Search for ‘crisis line’ and your country, or call your local emergency number. If you are in immediate danger, call emergency services first.”
2. Add that paragraph, with the scope note “This site is not a crisis service and cannot respond to emergencies”, to `/hard-week/` (P1-4) and to the two guides above.
3. Do not invent country-specific numbers; if a directory is approved, verify the URL at publication and date it like any other source.

---

#### P1-6 · The byline, review date and source count sit at the very end of the guide, not in the hero

**Evidence**
- Guide hero `_layouts/guide.html:74-87` renders title, subtitle, “9 min read · Start here” only. No author, no date, no sources.
- Byline/review/sources live in `_includes/guide-updated.html:33-48`, rendered at `_layouts/guide.html:159-160` — after the whole article and after `## Sources`. Live order: article → Sources → “By Stephen…” → “Reached the end?” → Related → Reference shelf → pager.
- Home’s trust claim and the About page set the expectation before the reader opens the guide; the guide hero does not answer it.

**Why it matters**
Review 1’s R3 wireframe put the trust line in the hero for a reason: a reader deciding whether to spend 9 minutes on a page about payouts needs the provenance before reading, not after 3,000 words. The current placement only reassures people who already finished.

**Fix**
- Add one compact line under the hero meta: `By Stephen “KINK” Wilde · Reviewed 17 December 2026 · 11 sources` with links to `/about/stephen/`, `/editorial/`, and `#sources`.
- Pull the numbers from existing front matter/Liquid (`page.updated | default: page.date`, source count helper in `guide-updated.html:15-24`). Keep the footer block; do not duplicate the full action row twice.
- Add “How this guide was written → `/editorial/`” to the footer actions (P1-3).

---

#### P1-7 · Every guide says “Reviewed 17 December 2026” — 53 identical stamps, no next review

**Evidence**
- All 53 guides carry `date: 2026-12-17` (no guide has `updated:`), so `guide-updated.html:37-48` prints “Reviewed 17 December 2026 · 11 sources, checked 17 December 2026” on every guide.
- 570 “checked 17 December 2026” source lines across `_guides/`.
- `/updates/` `updates/index.md:33-36` explains the bulk re-check honestly; `/editorial/` `editorial/index.md:41-42` says “The full check on 17 December 2026 read 309 Stripchat Help Centre pages and 90 My.Club pages.”
- No `next_review` field, no cadence note on any guide.

**Why it matters**
The bulk check is real and documented, so the date is not a lie — but presenting it as a per-guide “Reviewed” date makes every guide look machine-stamped (the exact tell Review 1 warned about). Volatile guides (payouts, promotion, My.Club fees) will be stale by February and will still say 17 December 2026.

**Fix**
- Add `next_review:` (or compute from a volatility class) and print “Next review: March 2027” on guides with payout/rule content; add a line in `/editorial/`: “Payout and rule pages are re-checked quarterly; concepts annually.”
- Keep “Reviewed 17 December 2026” where true, but for guides that get a real later check add `updated:`. The footer logic already prefers `page.updated`.
- On very volatile guides, add a two-line “What could change this” note near the top (the style used in `/updates/`).

---

#### P1-8 · Identity guidance is good but hidden inside one Intermediate guide; the disabled section reads as a platform-feature list and ends in a dangling sentence

**Evidence**
- All seven identity notes live in `_guides/intermediate/persona-brand-positioning.md` (17 min, Intermediate 01): `Male performers` (`:77`), `Trans and non-binary creators` (`:94`), `Older performers` (`:107`), `Plus-size and body-type positioning` (`:120`), `Disabled and chronically ill creators` (`:131`), `Neurodivergent-friendly pacing` (`:150`), `Non-native English speakers` (`:161`). Anchors are live: `/guides/intermediate/persona-brand-positioning/#male-performers`, `#trans-and-non-binary-creators`, `#older-performers`, `#plus-size-and-body-type-positioning`, `#disabled-and-chronically-ill-creators`, `#neurodivergent-friendly-pacing`, `#non-native-english-speakers`.
- The start router (`guides/index.html:83-162`) offers only “I’ve never broadcast / I just got approved / I’ve streamed a month or more”, plus My.Club and safety. Neither `/guides/`, `/topics/` nor home offers “I’m a man / trans / disabled / older / plus-size / neurodivergent / not a first-language English speaker”.
- The disabled subsection (`:131-146`) lists platform features (Flirting Mode 720p, chat limits, Knights, minimum duration, recording, VTubers), then ends: “Disclosure is your choice. Check the current Community Guidelines and Rules & Penalties before you rely on that, because rules change.” (`:146`) — an orphan sentence with an unnamed “that”, which violates the skill’s plain-English rule on naming “this”/“it”.
- In flight: `_guides/intermediate/male-models-on-stripchat.md`, `disabled-and-chronically-ill-models.md`, `couples-as-a-business.md` were present uncommitted at the audit time (not yet live).

**Why it matters**
The site says it is for “solo performers, couples, trans and non-binary models, and people of every experience level” (`about/index.md:167`); the evidence is a 17-minute Intermediate guide a newcomer will never open and a router that asks about experience only. When the new dedicated guides ship, this can flip from a gap to a strength — if they are wired into the router.

**Fix**
- Add a **“Start where you are”** row to the router on `/guides/` and the 404 (five compact links, anchors above) plus the new dedicated guides when live. No new writing needed.
- Add one line under the home “Start here” ledger: “Not sure you’re in the right place? Notes for men, trans and non-binary, older, plus-size, disabled and non-native-English models → `/guides/intermediate/persona-brand-positioning/#male-performers` …” (or a short `/start/` page once the new guides land).
- Rewrite `:146` to: “Whether you tell viewers about a disability is your choice. No Stripchat rule requires disclosure; check the current Community Guidelines and Rules & Penalties before you rely on that, because rules change.” Add “the dedicated guide” link when live.
- Add `disabled-and-chronically-ill-models`, `male-models-on-stripchat` and `couples-as-a-business` to `/topics/first-30-days/` and `/topics/pricing-money/` where relevant.
- **[FOUNDER]** confirm the new guides’ titles/levels and whether older, neurodivergent and non-native-English readers will get dedicated guides or stay as subsections; do not advertise a path that does not exist.

---

#### P1-9 · Five guides still use “she/her” for the generic model

**Evidence (file:line)**
- `_guides/intermediate/analytics-experimentation.md:71` — “you cannot see **her** hours, regulars or luck.”
- `_guides/intermediate/content-social-funnel.md:23` — “not **her** whole month.”
- `_guides/starter/first-broadcast.md:66` — “a model who scrolls **her** phone looks like **she** is waiting… stares at **her** screen…”
- `_guides/advanced/studio-agency-operations.md:59` — “a paid obligation **she** must meet or break… the list of activities **she** is happy to perform”.
- `_guides/myclub/myclub-digital-twin.md:102` — example script: “I answer in my creator’s style and can show **her** photos.”

**Why it matters**
Review 1 called this out in one guide; it has spread to five. For male, trans and non-binary readers (and couples), “she” is a quiet signal that the site is not for them — on the exact pages that claim to be inclusive.

**Fix**
Replace with “they/their” (or “the model… their”). Examples: “you cannot see **their** hours, regulars or luck”; “not **their** whole month”; “a model who scrolls **their** phone looks like **they** are waiting… stares at **their** screen”; “the model must meet or break… activities **they** are happy to perform”; “my creator’s style and can show **their** photos.” Add a regression grep for `\b(her|she|hers)\b` in guides to the content check.

---

#### P1-10 · The router’s “I just got approved” answer sends the reader to a guide about the step they have just finished

**Evidence**
- `guides/index.html:103-120`: card “I just got approved” → link to `r_approved` = `signup-verification-security` (“Start with guide 02 — Sign-Up, Age Verification & Account Security”, described as “Do this once, carefully.”), then “Then guide 08: Your First Stream”.
- Same mapping on 404: `404.html:15-18`, `:96`.
- Live `/guides/` copy confirms: “I just got approved / START WITH GUIDE 02 / Sign-Up, Age Verification & Account Security / 7 MIN READ · STARTER / Then guide 08…”.

**Why it matters**
A model who was approved today has done sign-up and verification. Sending them to a 7-minute page that says “Do this once, carefully” is the first wrong turn after the site’s best rhetorical question. The assets for this reader are the first-week checklist and guides 06–08.

**Fix**
- Change the card to: **“I just got approved” → “Open the first-week checklist”** (`/resources/first-week/`, 39 tickable items, printable) with “Then: Build a Stripchat profile (13 min)” or **guide 06**; keep guide 08 as the second link. Update `r_approved` in `guides/index.html:11-18` and `404.html:15-18` to `/resources/first-week/` (or the 06 guide) and change the meta line to “Printable checklist · 7 days”.
- If the first-week checklist is the target, label it correctly (it has no `reading_time`; avoid “7 min read”).

---

#### P1-11 · “Topic” means two different things in the navigation

**Evidence**
- Journal topics = categories (`_data/categories.yml`, `/news/categories/`): home section “Pick a **topic**” (`_layouts/home.html:388`) → “All topics” → `/news/categories/` (`home.html:394`); header Journal mega “All topics” → `/news/categories/` (`_includes/header.html:146`); footer “Journal → By topic” → `/news/categories/` (`_includes/footer.html:63`).
- Problem-based hubs = `/topics/`: header Resources mega “Find things → **Topics**” (`_includes/header.html:214`); About mega “Take part → **Topics**” (`:293`); mobile drawer “Elsewhere → Topics” (`:499`); footer “Site → **Topics**” (`:74`).
- Two different pages both called Topics, one of them pointing to journal categories in three places and one to problem hubs in four.

**Why it matters**
A new model told “go to Topics” lands on journal categories; another arrives at `/topics/` (the better entry point for “I’m not getting viewers”) and never sees the journal threads. This is the single clearest wayfinding defect remaining.

**Fix**
- Rename the journal layer: “Journal sections” (or keep “Topics” only for the journal, as it was first). Suggested copy: home “Pick a **section**” / “All sections”; header Journal mega “All sections”; footer “Journal → By section”.
- Keep `/topics/` for the problem hubs and label it **“Start by problem”** or “Guides by problem” everywhere (header, footer, `/topics/` page title “Topics” → “Start by problem”). Either way, make the two labels different words.
- Update `_layouts/news.html:36` “Browse by topic” → “Browse sections”.

---

#### P1-12 · The topic hubs are buried; `/topics/` is not in the main navigation and only appears in mega-menu corners

**Evidence**
- Header top-level: Guides, Journal, Resources, Guidebook, About + “Start here”. No Topics.
- Links to `/topics/`: `_includes/header.html:214` (Resources mega → “Find things”), `:293` (About mega → “Take part”), `:499` (mobile drawer → “Elsewhere”), `_includes/footer.html:74`.
- Home main content: **0** links to `/topics/`; `/news/` main content: **0** links to `/topics/`; guides: **0** links.
- `/topics/` itself is well written: “Four ways into the site, grouped by the problem you have rather than by level.”

**Why it matters**
The hub page is the right answer for “I can’t get viewers” or “I need to set prices” — but it sits under About → Take part. The site’s own description says it is “the shortcut”, and the shortcut needs three clicks through the wrong menus.

**Fix**
- Put **“Start by problem”** where people look: a link in the Guides mega (above the level columns or as a fourth feature card), a line under the home “Start here” ledger (“Know the problem, not the level? [Start by problem →](/topics/)”), and on `/guides/` beside the three-question router.
- On `/news/`, add a small “These four hubs collect the guides and articles for one problem” row.
- Do not add a sixth top-level nav item (Review 1 advice stands); a feature inside Guides + home link is enough.

---

#### P1-13 · The journal has no curated entry point for a newcomer

**Evidence**
- `/news/` main content is the opener plus paginator rows; the meta line reads “Page 1 of 10 · 110 articles · Browse by topic · By date · RSS” and the lead is the newest article.
- `_layouts/news.html` has no “start here” module; H1 is “One article a day” (`:25`), not “The journal”; no link to `/topics/` in main content (0 occurrences).
- Journal topics live: only 4 (Tips & Tricks 31, SEO & Marketing 29, Monetisation 31, Content 16); `/news/categories/` says “4 topics · 107 articles”; other 8 categories say “Opens 2 January 2027”.
- The daily cadence is repeated: home “Today’s notes / One short, practical piece every day” (`home.html:273-277`), home facts “Article a day 1” (`home.html:78-79`), `/news/` H1, `/news/` caption (`_layouts/news.html:58`).

**Why it matters**
Newcomers arriving from a search result see a rolling news stream with no “the durable pieces are here”. The 4 live topics help only if they know to click. Also, a daily cadence promise means a single missed day makes the page false — risky for a trust-first brand.

**Fix**
- Add a **“Start with these three”** row at the top of `/news/` (three evergreen posts or the latest roundup + two guides), and a line linking to `/topics/` (“Looking for a problem, not a day? Start by problem.”).
- Change H1 to **“The journal”**, kicker “One article a day” — the section name is what readers scan for.
- Soften the cadence promise (“A new short piece most days” or keep “one article a day” only if it is guaranteed); if the promise stays, add the date of the last article to the page so a missed day is visible rather than hidden.

---

#### P1-14 · The contact page has no route for the reader who is in trouble, and the reply promise conflicts with the standards pages

**Evidence**
- `contact/index.md:15-16`: “I read everything and I reply to most things, usually within a few days.”
- `editorial/index.md:104-105`: “We cannot promise a reply to every message, but we do log every confirmed error.” `terms/index.md:39`: “I read every message, but I can’t promise a reply to every one.”
- `contact/index.md:63-67` (“What I can’t help with”) covers bans, verification and payment only. No mention of leaks/threats, no “do not send identifying details”, no link to `/resources/takedown-and-leaks/`, no emergency pointer.
- `terms/index.md:29-32` sends corrections to `/contact/`, while every guide footer and `/editorial/` send them to `/corrections/`.

**Why it matters**
The contact page is the moment a model in a leak or stalking situation reaches the site. Telling them “I reply to most things, usually within a few days” without a safety route or a privacy warning is the most likely place for real harm, and the reply promise is already contradicted on two other pages. The site has a `/community/` page that says “do not post a live incident in public. … Email us … first” — and then the email page does not say what happens.

**Fix**
- Add a **box at the top of `/contact/`** (same `.callout` style): “If you are dealing with a leak, a threat or a stalker: do not send identifying details by email. Start with the [takedown and leak response pack](/resources/takedown-and-leaks/). If you are in immediate danger, call your local emergency number.”
- Add one line under the form: “Corrections are read before general email.” and align the reply promise with `/editorial/`: “I read every message. I cannot promise a reply to every one; corrections are logged.”
- Point `terms/index.md:29-32` to `/corrections/#report`.
- **[FOUNDER]** decide whether a more private channel (Signal number or PGP email) is possible for leak reports; do not advertise one until it exists.

---

### P2 — Polish and consistency

#### P2-1 · Two magazine issue numbers: home says Issue 04, the guidebook says Issue 01

- Home masthead `_layouts/home.html:18`: `Issue 04` (hardcoded); live `https://mandys.house/` shows “ISSUE 04 · DECEMBER 2026”.
- Guidebook masthead `_layouts/guidebook.html:80`: `Issue 01`; live `https://mandys.house/guidebook/` shows “Issue 01 · December 2026”.
- **Fix:** stop hardcoding. Either derive the issue from a single `_data/issue.yml` (`number`, `month`) used by both templates, or drop the number from the guidebook and call it “The guidebook · December 2026”. Also either generate monthly or remove the word “Issue” so it cannot go stale.

#### P2-2 · “Fresh off the press” is pinned to Guide 01, not to anything fresh

- `_layouts/home.html:203-218`: section “Fresh off the press” with `<p class="pin">Guide 01 · start here</p>` and `lead` = first starter guide (`home.html:8`). Guide 01 is the permanent entry point, not new.
- **Fix:** rename the chapter to **“Start with the guidebook”** (or “The guidebook · start here”) and keep the CTA; or drive it from the most recently updated guide (`site.guides | sort: 'updated' | last`) if “fresh” is the intent. Rename the `fresh-title` heading too.

#### P2-3 · “Report a correction” lands at the top of the corrections log, not the reporting form

- `_includes/guide-updated.html:50`: `<a href="{{ '/corrections/' … }}">Report a correction</a>`. The instructions are at `/corrections/#report` (`corrections/index.md:28`, anchor `id="report"` confirmed live).
- **Fix:** link to `/corrections/#report`; prefill the mailto body as well as the subject (`&body=Page%3A%20…%0AWhat%20is%20wrong%3A%20…`) so a reader on a phone can send in two taps.

#### P2-4 · On desktop the level switcher is the loudest thing in the guide sidebar

- `_layouts/guide.html:110-122` renders three full-width stacked buttons (`Starter / Intermediate / Advanced`) above the 14-guide list; on mobile they are a compact row (good).
- **Fix:** on ≥64rem, reduce to a single-line segmented control or a small “Level: Starter ▾” summary; give the extra height to the “All 14 starter guides” list. (The sidebar’s job is the 14-guide sequence.)

#### P2-5 · Related guides drop up to two of four and show only a title and minutes

- `_includes/related-guides.html:19-27` skips prev/next; `:36-41` renders `title` + `reading_time` only. Live guide 01 shows 3 of 4 (`Cam Setup`, `Tokens…`, `Your First Stream`).
- **Fix:** keep the skip logic but show `subtitle` (already in front matter) and the level/track chip; consider 3 cards with a one-line relation note, or show all four and let prev/next be visually distinct.

#### P2-6 · The accessibility statement still refers to tip links “while the site is being finished”

- `accessibility/index.md:82`: “**Tip links are placeholders** while the site is being finished.” `/support/` says there is no tip jar open; `/editorial/` says the site is a publication. `accessibility/index.md:90` says “prepared on 4 December 2026 and last reviewed on 15 December 2026” — before the 17 Dec reader layer and search changes.
- **Fix:** delete the tip-links line (or replace with “No payment links are published at present”); update the prepared/reviewed dates after a real re-test of search, checklists and progress; add “reader-layer controls (mark as read, checklist, print)” to the testing section.

#### P2-7 · The header “Start here” button always goes to guide 01

- `_includes/header.html:325-333`: href `/guides/starter/how-stripchat-works/`. It is shown on every page, including My.Club guides, the first-week checklist and the Staying safe hub.
- **Fix:** either point it at `/guides/` (the three-question router) with the label “Start here”, or vary it: “Start here” → `/guides/`; guides keep it but a reader two levels deep is sent to the router, not back to guide 01. If the one-click guide-01 path is preferred (it is a strong funnel), change the label to “Start guide 01” so it does not promise a personal start.

#### P2-8 · Home has no router; “Start at the level that describes you” assumes the reader knows the levels

- `_layouts/home.html:146-199`: “Start here” ledger with three level cards; no three-question router (which exists on `/guides/`).
- **Fix:** add one line under the ledger: “Not sure which level? **Answer three questions →** `/guides/#router-title`” and one link “Start by problem → `/topics/`”. Do not duplicate the whole router on home.

#### P2-9 · The guide end order puts the celebratory next step after the administrative block

- `_layouts/guide.html:159-188`: `guide-updated.html` (byline, reviewed, report correction, email, print, share, Telegram, RSS) → `.reader-finish` (“Reached the end? Mark as read and continue”) → related → reference shelf → pager.
- **Fix:** move `.reader-finish` directly after the article (or after `## Checklist`/`## Sources`) and keep the trust footer after it, or fold the byline into the hero (P1-6) and let the finish block be first at the end. Right now the reader who finished the guide meets eight administrative links before the next step.

#### P2-10 · `sample` makes the testimonial change per build and mis-match the page

- `_includes/testimonial.html:3` — `{%- assign t = testimonials | sample -%}`. Because the include is on home, About, Support, Resources and 3 hubs, each page shows a different random quote; a rebuild can change the quote on the same page.
- **Fix:** if testimonials survive P0-1, add a `placement` key and match by page context (e.g. `/support/` gets a quote about the site helping, `/guides/intermediate/` gets one about pricing); keep random rotation optional.
- Also add an accessible label: `<figure class="testimonial" aria-label="Reader quote">` or a small “Reader quote” kicker.

#### P2-11 · Glossary terms are not linked from first mention anywhere in the guides

- `resources/glossary/index.md` has 35 `<dt id>` anchors and a working filter (verified live: 35 anchors, A–Z chips, search box). No guide contains a `.term`/`data-term` link and `assets/js/main.js` has no glossary enhancement (`grep "data-term" assets/js/main.js` = 0).
- **Fix (minimum):** link the first mention of `geoblock` in `legal-privacy-safety.md` to `/resources/glossary/#geoblock`, `StripScore` in `understanding-stripscore.md` to `#stripscore`, `chargeback` in `money-payouts-burnout.md` to `#chargeback` — three links, proves the pattern, no JS required.
- **Fix (better):** follow Review 1 R6 with `_data/glossary.yml` and first-mention links (no popovers needed for v1).

#### P2-12 · “Cookies or ads: 0” is a defensive stat on the hero facts bar

- `_layouts/home.html:82-84`: `<dt>Cookies or ads</dt><dd>0</dd>`; adjacent to “In-depth guides 53”, “Article a day 1”, “Platform Stripchat + My.Club”.
- **Fix:** replace with a trust stat that proves provenance: `Last guide review · 17 December 2026` or `Sources checked · 570` (the number is real; 570 dated source lines in `_guides/`). Keep “no ads, no sponsors, no cookies” in the footer, where it already is (`_includes/footer.html:39`).

#### P2-13 · `/search/` ships its whole index in the HTML (276 KB raw / 69 KB gzip)

- Measured live: `https://mandys.house/search/` = 276,526 bytes, 68,217 gzip. 169 `<li>` items with `data-terms`, `data-headings`, `data-body` inline.
- **Fix:** optional. Move the entries to `/assets/search-index.json` (built from Liquid with `layout: null`) and fetch on `/search/`; keep the no-JS fallback list of all pages (already in the page: `_layouts/search.html` renders the list for no-JS). If the HTML stays, at least skip the index on `/search/` for print/reader mode.

#### P2-14 · The “Reference shelf” is an afterthought sentence and does not appear on resource pages

- `_includes/guide-reference-shelf.html:1-7` is a single `<p class="callout">` after related guides; on `/resources/*` pages the equivalent is `next_steps` (good). On guides the shelf is visually quieter than the pager and omits tools and the six new references.
- **Fix:** fold into P1-2: a compact 2–3 column “Reference and tools” card at the end of a guide, including contextual items; do not rely on one sentence.

#### P2-15 · Live `/guides/` lede says “32 Stripchat guides” (plus 6 safety, 15 My.Club) while home says 53 guides

- Live at the audit date: `https://mandys.house/guides/` — “32 Stripchat guides, plus a separate safety track and a My.Club pathway.” The meta line counts 32 Stripchat guides · 6 safety · 15 My.Club; home says “53 guides” (`_layouts/home.html:75`). The arithmetic is right (32 + 6 + 15 = 53) but the `/guides/` hero never states the total, so a reader comparing pages sees “53” then “32”. *(The working tree's `guides/index.html` lede has since been rewritten by another agent; verify the total is stated after deploy.)*
- **Fix:** state the total in the `/guides/` lede or meta line: “32 Stripchat guides · 6 safety guides · 15 My.Club guides — 53 in total”.

---

## 4. Cross-cutting checks

### 4.1 My.Club / Stripchat separation — strong, with one brand-level exception

| Surfaces | State |
|---|---|
| `/guides/myclub/` hub | “Separate platform”, “My.Club is a separate platform from Stripchat. It runs its own verification, rules and payouts.” |
| Guide 1 (`/guides/myclub/what-is-myclub-for-stripchat-models/`) | Names operator Warmtech Ltd (Cyprus, HE 418620), “This guide treats My.Club as its own platform, not as a Stripchat feature.” |
| My.Club guide layout | Separate layout and accent; “My.Club platform” kicker; sidebar “My.Club · 15 guides”. |
| Home / About / facts bar | Contradiction: “Stripchat only” vs “Stripchat + My.Club” (P0-2). |
| Tools | Token calculator and revenue calculator label Stripchat token value; Tip Menu builder cites Stripchat Community Guidelines; `/tools/` says token value is Stripchat’s published model value. No My.Club tool — clear. |
| Search | My.Club guides included; My.Club hub is a guide list, not a top-level index — fine. |

Conclusion: the *content* separation is world-class; only the *house rule wording* contradicts it. Fix P0-2.

### 4.2 Inclusivity matrix

| Group | Coverage live | Where | Findable in 30 s? |
|---|---|---|---|
| Men | Subsection in persona guide | `persona-brand-positioning.md:77` | No — router never mentions men; new dedicated guide in flight (uncommitted) |
| Trans / non-binary | Subsection | `:94` | No |
| Couples | Starter guide 03, My.Club guides, journal | `/guides/starter/streaming-with-other-people/` | Yes (Starter 03) |
| Disabled / chronically ill | Subsection + in-flight guide | `:131` | No |
| Older | Subsection | `:107` | No |
| Plus-size / body types | Subsection | `:120` | No |
| Neurodivergent | Subsection | `:150` | No |
| Non-native English | Subsection + sitewide plain-English rule | `:161` | No (sitewide writing helps every page) |
| Non-binary in copy | Mentioned in About only | `about/index.md` | No |

Also: 13/13 testimonials are women aged 18–25 in European cities; 5/5 model photographs are thin young women; 5 guides use “she/her” for the generic model (P1-9). Fix P1-8, P1-9, P0-1, P1-14.

### 4.3 Dark patterns and pressure review

- No pop-ups, no exit intent, no email capture, no countdowns, no “only X left”, no fake testimonials count, no “trusted by N models”, no newsletter nag. Verified by grep across `_guides`, `_posts`, `_layouts`, `_includes` and by reading `/`, `/support/`, `/tools/`, `/editorial/`.
- The prompt “Mark as read and continue” is voluntary and non-shameful; progress is local-only and resettable; checklist “Reset ticks” uses confirm (`assets/js/reader.js:494-505`); progress reset uses confirm (`:528-535`).
- The Tip Menu builder puts the platform rule in the first card and blocks copy until the “happy to perform” box is ticked (`/tools/tip-menu-builder/`, live).
- The “Start here” header button is a strong accent CTA but sends to free content; not a dark pattern.
- Only mild pressure point: the daily cadence promise (“one article a day”) is an editorial promise, not a reader pressure. See P1-13.

### 4.4 Visual hierarchy and editorial design

Strengths (live at 1440/1280/390): consistent publication masthead; Literata display + Atkinson body; square-corner cards, fields and buttons; three-colour level ledger (pink/lilac/butter) works as an at-a-glance curriculum; dark “field” fold for the guidebook; guide hero large but the TOC band folds so prose is in the first viewport; tools use a two-column “do it / understand it” layout; search results, resource pages and topic hubs share the `.opener` pattern. Nothing looks generic SEO or temp.

Defects: issue number mismatch (P2-1), stock photos labelled “Illustration” (P1-14), desktop level switcher weight (P2-4), “Fresh off the press” semantics (P2-2), `Cookies or ads: 0` as a stat (P2-12). No typography or spacing regressions were found on the pages inspected.

### 4.5 Imagery honesty and representation **\[FOUNDER\]**

- 7 home images, the About portrait, the journal lead and 3 people-gallery items all start with `alt="Illustration: …"` while they are stock photographs (e.g. `_layouts/home.html:64` “Illustration: a pair of red high-heeled shoes…”, `about/index.md:10` “Illustration: a model in a lilac suit…”, `_layouts/news.html:54`, `_data/levels.yml` `image_alt`, `_data/people.yml` `portrait_alt`).
- `/about/` caption `about/index.md:46`: “Illustrative photography: the house style.” — a label, not a credit or a licence.
- No photographer credit, no licence line, no “stock” note anywhere on `/about/`, `/`, or `/editorial/`.
- The five “model” images show thin, young, conventionally attractive women (`model-pink`, `model-bw`, `model-red`, `model-studio`, `model-sparkle`); the remaining images are shoes, accessories, coffee, a desk.
- **Fix:** (a) change alt text to accurate descriptions with “Photograph:” not “Illustration:”; (b) add a colophon line in `/about/` (“Photography: licensed stock, credits in `_data/images.yml`” or “Commissioned illustration: [name]”) — only if true; (c) commission or licence a representative set (men, couples, trans/non-binary, older, disabled, varied body types) before launch of the identity guides; (d) do not use AI-generated faces. Needs Stephen’s licences and budget.

---

## 5. Needs founder input (do not invent)

1. **Testimonial consent and provenance (P0-1):** for each of the 13 quotes — written permission on file, date, what the reader agreed to (name/age/city?), and whether the reader may be identified. Without it, unpublish. Which attribution form is acceptable (first name only / no age / no city)? Are there quotes from men, couples, trans/non-binary, older or disabled readers to balance the set?
2. **“Stripchat only” positioning (P0-2):** is the rule now “Stripchat + My.Club, kept separate, no other platforms” (recommended), or is My.Club a stated exception?
3. **Working-model evidence (P0-3):** how many working models check the guides, how often, what they check, and whether any will consent to a pseudonym/tenure line in the trust footer. If none can be evidenced, which wording replaces “checked by working ones”?
4. **Review dates and cadence (P1-7):** who last checked each guide, when (not a bulk 17 Dec 2026), and the next-review policy (payout/rules quarterly, concepts annually?).
5. **Crisis directory exception (P1-5):** whether the house outbound-link rule may be relaxed for one verified global helpline directory, or whether the site keeps plain-text instructions only. Which directory (verify current URL at publication)?
6. **Contact safety channel (P1-14):** whether a Signal number or PGP email is possible for leak/stalking reports, who monitors the inbox, and the realistic response time.
7. **Imagery (P1-14/§4.5):** licences and credits for the current nine lifestyle photographs; whether to replace/commission; whether a photograph of Stephen is permitted.
8. **Identity guide plan (P1-8):** confirm the in-flight guides (male, disabled, couples) and whether older, neurodivergent and non-native-English readers will get dedicated guides or stay as subsections; titles/levels for the router.
9. **Daily cadence (P1-13):** can “one article a day” be guaranteed? If not, approve “most days” copy and a last-article date.
10. **Corrections-log wording (P0-1):** confirm the entry describing the testimonial replacement so the log is accurate.
11. **Accessibility statement (P2-6):** confirm a real re-test date for the 17 Dec reader-layer changes and whether the AAA/AA claim wording stays.
12. **Journal “By topic” vs “Start by problem” naming (P1-11):** approve the final labels; they touch home, header mega, footer, mobile drawer and `/news/`.

---

## 6. Suggested fix order

| Wave | Items | Why |
|---|---|---|
| **Before anything else** | P0-1 (confirm/unpublish testimonials + fix corrections row), P0-2 (fix “Stripchat only” in 3 places), P0-3 (evidence or reword “checked by working ones”) | These are the three places where the site’s own words contradict the site. All three are copy/config edits once the founder answers. |
| **This week (small, high value)** | P1-10 (router answer), P1-11 + P1-12 (topic naming and placement), P2-1 (issue number), P2-3 (#report link), P2-6 (a11y stale line), P2-2 (“Fresh off the press”), P2-9 (guide end order), P2-12 (cookies stat), P1-9 (she/her fixes) | Template/copy edits, no new content. |
| **Next sprint** | P1-1 (search index coverage), P1-2 (contextual reference shelf + tools links), P1-3 (home trust/reference strip), P1-6 (hero trust line), P1-13 (journal entry point), P1-14 (contact safety box), P2-4, P2-5, P2-7, P2-8, P2-10, P2-15 | Fixes the two “leaks” (resource/tool discoverability, journal firehose) and the guide-level trust block. |
| **Content work** | P1-4 + P1-5 (canonical `/hard-week/`, de-duplicated reassurance, crisis route), P1-8 (identity paths), P1-14/§4.5 (imagery), P2-11 (glossary first mentions) | Needs writing and founder decisions; the `hard-week` page and identity links are the two things that would most change how supported a new model feels. |
| **Later** | P2-13 (search index JSON) | Performance only. |

---

## 7. Evidence appendix (measured live, 17 Dec 2026)

- `https://mandys.house/` — title “Honest guides for new Stripchat models | Mandy’s House”; `<main>` link counts: `/guidebook/` 2, all other reference/trust paths 0; testimonial present (“— Ingrid, 21, Stockholm”); issue “Issue 04”.
- `https://mandys.house/guides/` — router “Find your starting point” with 3 cards + 2 extra starts; counts 14/10/8 + 6 safety + 15 My.Club.
- `https://mandys.house/guides/starter/` — “about 2 h 9 min of reading”, “Start guide 01…”, testimonial “— Freya, 22, Copenhagen”.
- `https://mandys.house/guides/intermediate/persona-brand-positioning/` — 7 identity `<h3 id>` anchors; 17 min; L146 orphan sentence.
- `https://mandys.house/guides/starter/how-stripchat-works/` — first paragraph top 681 px @1280×900 and 753 px @390×844; hero bottom 558/489; 8 task boxes; trust footer “11 sources”.
- `https://mandys.house/guidebook/` — “Issue 01”, “53 guides, about 8 h 14 min”, per-level totals.
- `https://mandys.house/search/` — 169 `<li data-type>` entries (53 guide, 107 post, 3 roundup, 4 resource, 2 hub); 276,526 bytes / 68,217 gzip; resource_urls hardcoded at `_layouts/search.html:366`, hub_urls at `:450`.
- `https://mandys.house/resources/first-week/` — 39 checkbox inputs, 0 disabled, `.checklist-bar` “0 of 39 done”.
- `https://mandys.house/resources/glossary/` — 35 `dt[id]`, A–Z chips, search field.
- `https://mandys.house/tools/`, `/tools/token-calculator/`, `/tools/tip-menu-builder/` — no localStorage writes (grep `assets/js/*.js`); tool copy says “nothing is saved” (true).
- `https://mandys.house/corrections/` — `id="report"` present; row about testimonial removal at `corrections/index.md:74`.
- `https://mandys.house/updates/` — 17 Dec entry, platform watch items with official sources.
- `https://mandys.house/editorial/` — method, must/we recommend/you can, independence (no newsletter), corrections, privacy, accessibility.
- `https://mandys.house/community/` — rules incl. “Do not post … towns”; no crisis service note.
- `https://mandys.house/contact/` — reply promise; no safety box; no priority note.
- Local greps: `_guides/**` 53 files, all with `## Sources` and `## Checklist`; `date: 2026-12-17` ×53; 570 “checked 17 December 2026” lines; “not a verdict” 28 hits in 26 guides; “Some models get lucky early” 5 guides; “every body type has an audience” 5 guides; `she/her` 5 guides (8 hits); links to `/tools/`, `/topics/`, `/resources/glossary/`, `/resources/first-week/`, `/resources/faq/`, `/guidebook/`, `/search/`, `/editorial/`, `/corrections/`, `/updates/`, `/community/` in guides and posts: **0** (the four-core reference shelf is an include, not in guide source).
- Screenshots (scratch, not committed): desktop home, `/guides/`, search, token calculator, glossary, first-week checklist, tip-menu builder; mobile 390×844 home and guide 01.
- Harness caveat: `Emulation.setDeviceMetricsOverride` + smooth-scroll induced timeouts in the browser-control harness on some calls; layout measurements were taken after forcing `scroll-behavior: auto` and are reported only where reproduced directly (hero/prose positions above). Headless Chrome CLI screenshots at `--window-size=390` laid out at a wider window and were discarded; the 390 measurement and screenshot in §1 come from CDP device metrics.

*Read-only audit. No site or source file was modified.*

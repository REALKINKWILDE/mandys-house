# Mandy's House — world-class benchmark and gap strategy

**Subject:** https://mandys.house (repo `/Users/stephenbull/Desktop/mhc`)
**Date of research:** 17 December 2026
**Scope:** read-only audit. No repo files were modified. Competitive evidence gathered from live web sources on the date above.
**Baseline measured for this report:** 48 guides (~85k words in the published set; 94.7k including front matter and plan files), 110 live journal posts (~84.9k words, ~770 words average), 12 monthly roundups, 5 resource pages (FAQ, first-week checklist, glossary, tip-menu templates, content-ideas microsite), the guidebook, RSS, Telegram broadcast, one language, zero interactive tools, zero email list, zero owned community, zero video or audio.

---

## 1. Verdict

Mandy's House is already the best-*written* Stripchat guide site in English. It has the strongest editorial discipline in the niche — a sequenced curriculum, dated "checked" claims, explicit uncertainty where the platform doesn't publish a rule, and a voice that doesn't sell anything. On prose, accuracy and trust, nothing else in the space comes close.

It is not yet the *definitive* resource, and the gap is not more words. The gap is in five places the best competitors own:

1. **Utility** — every serious rival has calculators, builders or checklists that do something. Mandy's House has reading.
2. **People** — the site claims a team ("checked by working ones") but names one person and quotes anonymous models. Rivals have named coaches, named creators, 100-episode podcasts.
3. **Data** — nobody owns Stripchat-specific model data. Mandy's House has none and therefore cannot answer the single most-searched question honestly ("what do models actually earn?").
4. **A room to stand in** — no email list, no community, no video, no audio. Distribution is SEO + RSS + Telegram only.
5. **Reach** — the site's own broadcast schedule targets Bogotá, Riga and Moscow, but the content exists only in English.

**Score: 7.2/10.** Best-in-class substance; mid-table infrastructure. The ten moves in section 6 close the infrastructure gap without diluting the thing that already wins: not being like everyone else.

---

## 2. Method and evidence base

- Read the live site (home, guides index, a starter guide, resources, guidebook, about, journal), the repo README, `todo.md`, guide sources and the editorial/design system files.
- Captured the live design at two breakpoints (home, guide page) to score design and check page-level trust signals.
- Benchmarked against 16 sources across five tiers: platform-official, community/forum, creator media, tool/blog competitors, and research/data. All URLs in section 9.
- Scored the site on ten dimensions with reasons grounded in specific observations, not impressions.

**Key facts about the current build that shape the recommendations (read from the repo):**

| Constraint | Detail | Consequence for the roadmap |
|---|---|---|
| Static Jekyll on GitHub Pages | No backend, no database | Every tool must be client-side JS. This is a feature: privacy-first tools with no storage. |
| CSP in `_includes/head.html` | Same-origin scripts/styles/fonts/images only; **frames blocked**; Web3Forms + Umami allowlisted | YouTube embeds are impossible without a CSP change. Video must be self-hosted or linked out; audio (small MP3 on same origin) is fine. |
| "No email capture" promise on the home page | Part of the trust position | Any email move requires rewording the promise honestly (opt-in, one field, no tracking, no upsell) rather than quietly breaking it. |
| "No third-party links in guides" | Guides cite only Stripchat/My.Club documentation | Good for trust, weak for evidence. Keep the rule for *commercial* links but allow *primary* sources (statutes, academic studies, EFF, tax authorities) in a Sources block. |
| "Site notice: this website is still under construction" on every page | Present in the global footer/notice | Undercuts authority on every visit. Remove it. A site with 48 guides and 110 articles is not under construction. |
| Publishing engine | Daily article at 06:17 UTC + 12:17 retry; Telegram at 15:07/19:07 UTC | The cadence is an asset. It needs a second act (see Move 2) so freshness compounds instead of scattering. |

---

## 3. The competitive map

### 3.1 Official platform sources (the baseline Mandy's House must always beat)

| Source | What it has | What it does better | What it can't do |
|---|---|---|---|
| **Stripchat Help Centre / Academy** | Article library, video lessons (profile, OBS, StripScore, payouts, promo period) | Canonical truth; the only place a rule is ultimately decided | No comparison, no scepticism, no "what the docs don't say", no continuity between articles; can't admit the platform's own docs disagree |
| **Stripchat blog (`stripchat.living`)** | Patch notes dated by period ("May to August 2026"), model stories, top-earner interviews, Nikki Night columns | News velocity, named people, announcements of feature changes driven by Discord feedback | Promotional by design; every article ends in a sign-up |
| **Stripchat Discord + Telegram** | ~22,200 members; model-only; "Tips from Nikki Night" education channel with live sessions (Nikki Night: since 2013, 8,500–9,000+ creators coached) | Real-time peer answers, direct access to staff, live workshops | Ephemeral, unsearchable, not an archive; hard to verify claims |
| **Stripchat tools** | Freemium Show Rates Calculator, Cam Model Earnings Estimator (launched with the education programme) | Utility before prose | Platform-favourable assumptions; not independent |
| **My.Club blog + help centre** | Long-running creator blog (tip menus, posting cadence, bio ideas, Digital Twin), creator interviews | Depth on My.Club features | Vendor content; no Stripchat bridge |

**Read:** the official side has moved from "documentation" to "education program with a coach, a Discord and calculators". An independent guide site now competes with the platform's own academy for the reader's trust. Mandy's House wins only where independence is visible — and loses wherever it is merely a slower, better-written copy of the help centre.

### 3.2 Community and forums (where readers actually ask)

| Source | Scale | What it does better | Weakness |
|---|---|---|---|
| **WeCamgirls** | 37,780+ members, 14 years, 351 articles, 6,417+ reviews, verified-model-only boards, tools (earnings tracker, site compare, stage-name check), "AI Q&A" built from forum threads | Verified identity, peer trust, reviews of platforms/studios/payment providers, continuity since 2012 | Forum UI, dated threads, articles are shallower than Mandy's guides; answers are scattered and unverified |
| **AmberCutie's Forum (ACF)** | 78,501 members; ~50k threads, ~1.2m posts (end 2025) | The deepest archive of practitioner experience anywhere; a "Models Only" area | Not indexed, not organised, hostile to newcomers, hours of reading to find one answer |
| **r/CamGirlProblems** | Large, active; pinned wiki widely recommended | Instant answers, raw honesty, anonymity | "The wiki is outdated but most of it still applies" (a top-voted beginner compilation, 2024); repetitive newbie threads; misinformation and promoter spam |
| **Stripchat Discord** | ~22k | Direct line to the platform | Not a reference |

**Read:** the demand is not for more information — it is for **a definitive answer that ends the thread**. Everything the forums do well (real voices, speed, "am I alone in this") is what a static site lacks; everything a static site does well (order, accuracy, permanence) is what forums lack. Whoever bridges the two owns the niche.

### 3.3 Creator-led media (where attention goes)

| Source | Format | What it does better |
|---|---|---|
| **Cam Girl Diaries** (+ Cam Girls After Dark) | 98+ podcast episodes, YouTube clips, memberships, Discord, Patreon | Personality, parasocial trust, guests with real numbers, Google surfaces it as "the best podcast to learn how to be a cam girl" |
| **Gothbabiii Cams** | Stripchat-only YouTube channel, chaptered videos | Video search demand; face-to-camera credibility; beginner setup walkthroughs |
| **Wet Ink Magazine** (Stripchat) | Creator magazine: top-earner interviews, "work/life balance" pieces by named models | Named humans, aspirational proof, Nikki Night's practical checklists |
| **LittleRedBunny Academy** | Paid 1:1 mentoring, "Camology", live observations and feedback, studio visits; first global webcam-model survey (2019) | Expert authority, certification-style credibility, personal proof |
| **YNOT Cam / XBIZ / AVN** | Trade news, creator interviews, surveys | Industry legitimacy, press reach, data coverage |

**Read:** in this niche, authority is *biographical*. All of the above are personas. Mandy's House is a publication — which is its edge — but it has almost no human surface: one named author, anonymous contributors, anonymous pull-quotes. Readers can't follow, thank, or argue with a masthead.

### 3.4 Tool and SEO competitors (the new wave, 2025–26)

| Source | What it has | Lesson |
|---|---|---|
| **BaileyBae** | 10 live tools: earnings calculator, cam-site finder quiz, name generator, head-to-head compare, **best time to stream (from four weeks of tracked tips)**, privacy checklist, tip-menu builder, token calculator, who's-live-now | Tools are the new "pillar content". Each one is a landing page, a share, and a reason to return. Privacy stance ("nothing you type is stored") is the same trust position Mandy's House holds — proof it can be a feature, not a conflict. |
| **Camologie** | Earnings calculator down to studio share and tax; platform reviews and comparisons; EN/FR | A calculator done properly (defaults, assumptions, projections table) is a better link magnet than any article |
| **CamHustle** | Stripchat cluster with "last updated" dates; calculator with a *sanity check* (1–6 tokens per viewer per hour is the plausible band) | Naming the plausible range is honest *and* more useful — exactly Mandy's House's voice applied to numbers |
| **stchatmodels (Cam Model Atlas)**, **The Chatters**, **EWO Hub**, **webcamreviewhub** | Independent, "checked November 2026", help-centre-sourced, some with partner links | Freshness dates are table stakes; several are affiliate-backed, which is precisely the opening for an unaffiliated site |
| **CamGirlGang** | 0% commission collective, Telegram promo, 3-volume marketing playbook, **6-guide Safety Centre free with no sign-up and no email** | The closest positioning rival: "free, no sign-up, no email, stay unfindable". Its safety track is 6 pages against Mandy's 6 guides + 4 starter safety guides — Mandy's is deeper, but the rival is louder and has a list |
| **EROVYN / SWR Data / academic** | 96 cited figures with CSV downloads and charts; "State of Cams"; "State of the Creator"; Szczuka et al. (2026) survey of 331 models | The data layer exists but nobody has done it **for Stripchat specifically**. That is the single biggest open goal. |

### 3.5 What readers say they want (from Reddit/forum threads read for this audit)

- "Is there a way to message members who haven't visited my room…?" — a question about a feature that doesn't exist. Readers need a definitive "no, and here's what to do instead".
- "After three days of streaming, I'm starting to feel discouraged… 900 to 1,500 models tagged NEW MODEL." — the emotional reality of week one is the #1 reader need; reassurance with structure beats reassurance alone.
- "I initially utilized ChatGPT to help me create my menu…" — readers are now prompting AI for this advice. Being the source an answer engine quotes is a distribution channel, and it rewards dated, structured, verifiable claims.
- "The wiki is outdated but most of it still applies." — readers accept age in exchange for completeness, but they *notice* it.
- The most-upvoted beginner advice is about boundaries and people-pleasing, not gear: "you NEED to know your limits… otherwise you're gonna burn out". Mandy's House already writes this; it should be a *product*, not a paragraph.

---

## 4. What Mandy's House already does better

These are real, defensible advantages. Do not trade them away for growth tactics.

1. **A curriculum, not a content pile.** 48 guides in four tracks with numbering, "guide 13 of 14", a 30-day plan and forward/back links. WeCamgirls has 351 articles; none of them tell you the order to read them in.
2. **The My.Club pathway.** Ten sequenced guides on verification, content import, earning features, payouts, the Digital Twin and studio accounts. No English competitor documents the Stripchat→My.Club bridge at this depth. My.Club's own blog is older and shallower on the *bridge*.
3. **Checkable claims.** "Checked 17 December 2026", "Stripchat publishes no exact formula", "the article also explains the share changes with the size of the token package". This is the only site in the niche that tells you what it doesn't know — and that is the rarest asset in a niche full of confident nonsense.
4. **The anti-hype voice.** "No hype, no invented numbers." Competitors open with "$3K+ a week" or "top earners tell all"; the trust gap Mandy's House occupies is real and growing as AI-generated SEO pages multiply.
5. **Editorial design.** Atkinson Hyperlegible, magazine plates, numbered covers, dual themes, PWA offline reading, no ads, no cookie banner, CSP-locked. It looks like a publication and loads like a document. Nothing in the niche is close.
6. **Journalistic cadence.** One article a day, dated, categorised, with monthly roundups. No competitor publishes daily at this quality; most update monthly.
7. **Safety as a track, not a tag.** Six safety guides in two pathways (online, in-person), integrated with the starter track. CamGirlGang's Safety Centre is the only comparable artefact and it is a third the length.
8. **No commercial incentive.** No affiliate links, no studio referrals, no upsell, no ads. Every competitor either takes a rev share, sells a course, or runs partner links. This is the single strongest sentence on the site and it should be on every page.

---

## 5. Candid scorecard

| # | Dimension | Score /10 | Reason |
|---|---|---:|---|
| 1 | **Content depth** | 8.5 | 48 sequenced guides and ~85k words across starter→advanced, safety and My.Club; the only complete English curriculum for one platform. Loses marks for no first-person case studies, no video, no tooling, and no "honest numbers" page. |
| 2 | **Accuracy** | 9.0 | Claims traced to official docs, dated in-text and at page level, with explicit uncertainty and no fabricated earnings. Loses a mark for single-source reliance on the platform's own self-reported figures and no primary research or legal citations. |
| 3 | **Readability** | 9.0 | Plain, calm, short sentences, consistent British voice, headings that answer, no hype. Slightly list-heavy in places; a few guides carry more structure than the reader needs. |
| 4 | **Usefulness** | 8.0 | Strong actionability: 30-day plan, checklists, scripts, tip-menu templates, glossary. Zero interactive tools, no calculator, no workbook, no diagnostic — the reader still has to do the arithmetic. |
| 5 | **Design** | 9.0 | Genuinely distinctive: hyperlegible type, editorial plates, numbered covers, dual themes, PWA offline, accessible baseline, no ads. The "under construction" notice on every page is the one thing that reads amateur. |
| 6 | **Authority** | 6.5 | Strongest sourcing discipline in the niche, but only one named human, an anonymous team, anonymous pull-quotes, no named reviewers, no interviews, no external citations, no data, no press. "Checked by working ones" is currently unverifiable. |
| 7 | **Community** | 2.0 | No comments, no forum, no Q&A, no email list, no Discord, no Telegram discussion (broadcast only). Readers can't ask a question or meet each other. Rivals have 22k–78k-member rooms. |
| 8 | **Freshness** | 8.5 | A daily journal, 12 monthly roundups and dated "checked" claims put it at the top of the niche for editorial freshness. But there is no consolidated record of what the *platform* changed, and no alerting. |
| 9 | **Distribution** | 4.0 | Solid technical SEO, sitemaps, RSS, PWA, Telegram push. No email list, no video/YouTube, no social presence, no newsletter, no PR hook, no data to earn links, and an "under construction" label on every page. |
| 10 | **Emotional support** | 8.0 | Unusually good: "a quiet room is not a statement about your body", burnout and slow-month sections, boundary scripts, no hustle-bro framing. Loses marks for no peer support, no reader stories, no signposted real-world support services, and no crisis/safety resources. |
| | **Overall** | **7.2** | Best-written guide site in the niche. Not yet the definitive resource, because six of ten dimensions are "excellent prose" and four are "missing infrastructure". |

**One-line diagnosis:** the site is a superb book. The competition is a book + a coach + a calculator + a room. Turn the book into a platform without turning it into a funnel.

---

## 6. The ten moves

Each move is chosen because a named competitor already proves the demand, and because Mandy's House can do it in a way competitors legally and temperamentally cannot (no affiliate incentive, no hype, privacy-first).

---

### Move 1 — A free, privacy-first toolkit (calculators, builders, self-checks)

**Why it wins.** A tool answers a question in ten seconds and gets bookmarked; an article gets read once. Tools are also the best possible answer-engine citation and the cheapest way to convert "I read it" into "I use it".

**Proof it matters.** BaileyBae ships 10 tools (earnings calculator, tip-menu builder, privacy checklist, best-time-to-stream from four weeks of tracked tips). Camologie's calculator goes down to studio share and tax with a projection table. CamHustle's calculator names a plausible band (1–6 tokens per viewer per hour). CamCash has a token converter and tracker. Stripchat itself launched a Show Rates Calculator and an Earnings Estimator with its education programme. Every serious player has one; Mandy's House has none.

**What it costs.** 8–12 developer days for v1–v3, $0 cash, ~1 day a quarter to maintain. Runs client-side; nothing stored; fits the existing CSP and the site's privacy promise exactly.

**Smallest first version.** *The Stripchat Real-Net Calculator* on `/tools/real-net/`: tokens → USD at $0.05 → minus optional studio share → minus a tax-reserve percentage the reader chooses → a monthly range from two inputs (hours/week, tokens/hour) → a plain-English "where these numbers come from" block with the checked date and a link to the help-centre page. No email gate, no storage, visible assumptions, and a printed line: "This is arithmetic on your numbers, not a prediction." Then: a tip-menu builder wired to the four existing templates, then a 30-day planner that saves to `localStorage`.

**Success metric.** 1,500 tool sessions/month within six months; 25% of tool users click through to a guide; the calculator is the page most often cited by external sites.

---

### Move 2 — The Stripchat changelog (a dated, sourced record of what changed)

**Why it wins.** Freshness today is a stream of articles; freshness that compounds is a *record*. A single canonical page listing every platform change — feature, rule, payout, fee, algorithm — with the date, the source and the practical consequence, is the page every reader, every competitor and every AI answer engine has to consult. It also turns the daily journal into an index instead of a feed. It is the only content type a platform cannot copy-paste, because the platform will never document its own reversals.

**Proof it matters.** Stripchat's own blog publishes "Patch Notes" bunched by period ("May to August 2026") and says many changes were "driven by feedback shared on our Discord" — i.e. the changes are real, frequent and currently only discoverable by scrolling a feed. Competitor sites advertise "last updated November 2026" as their main trust signal. Nobody maintains an independent Stripchat changelog, and nobody covers My.Club changes at all.

**What it costs.** 2 days to build the page and schema; 1–2 hours a week to maintain (reuse the journal's Industry Updates posts); $0.

**Smallest first version.** `/changelog/` — one table, reverse-chronological: date | what changed | where it applies (Stripchat / My.Club) | what it means for you | source link + "checked" date. Seed with 20 entries from the existing Industry Updates articles and the official patch notes. Add an anchor and a filter. Cross-link from the affected guides ("this rule changed on 12 October 2026"). Later: an RSS feed of changes only, and a monthly "what changed" email.

**Success metric.** 20+ entries at launch; the page becomes a top-5 landing page within 90 days; 3+ external citations in year one.

---

### Move 3 — Reader survey → *The State of Stripchat Models* (annual report + honest numbers page)

**Why it wins.** It is the one thing nobody else has, it answers the most-searched question in the niche, and it is the only reliable way to earn links, press and AI citations without buying them. It also upgrades every guide: numbers stop being "models commonly report" and become "in our 2026 survey of 412 models, the median was…".

**Proof it matters.** LittleRedBunny ran "the industry's first global Comprehensive Webcam survey" in 2019 and it is still cited. EROVYN maintains a camming-statistics report with 96 primary-source citations, CSV downloads and charts. SWR Data's "State of Cams" gets trade press. The academic survey (Szczuka et al., Feb 2026, *n* = 331, LiveJasmin) found 23.2% netting $250–500/month, 3.4% over $10,000, and 33% of respondents in Colombia. All of it is general or platform-adjacent — **none of it is Stripchat-specific**, and none of it is written for a reader deciding whether to start.

**What it costs.** 6–8 days (design, fielding, analysis, writing, charts), $150–400 in incentives, 6 weeks of fielding, then 5–8 days a year to repeat. Ethics: anonymous, aggregate-only, no free text published unedited, no PII, an explicit "we don't ask for your username or earnings screenshots" line, and a methodology page.

**Smallest first version.** 12 forced-choice questions (hours/week, months active, studio/independent, platform mix, first-month token band, current monthly band, payment method, what surprised you most, where you get advice, biggest safety worry, would-you-recommend). Fielded through Telegram, Reddit (subject to each sub's rules), the email list, and friendly creators. Publish at 100 responses as "Pilot findings", 500 as the full report. Include n, dates, method, limitations and a CSV download. Then a permanent `/resources/what-models-earn/` page that reports ranges with n and dates instead of guesses.

**Success metric.** 300+ responses in the first wave; 15+ referring domains within 60 days of publication; the earnings page ranks top 5 for "how much do Stripchat models make".

---

### Move 4 — Named creator interviews and live profile audits (with verified numbers)

**Why it wins.** Authority in this niche is biographical. A single named model saying "here is my first-month token total and what I'd do differently" is worth more than ten anonymous pull-quotes. Interviews and audits also create the raw material for every other channel (audio, video, social, email, journal).

**Proof it matters.** Cam Girl Diaries has 98+ episodes, a companion show, memberships and a Discord. Stripchat's Wet Ink Magazine runs top-earner interviews and named columns. YNOT and XBIZ do creator interviews. LittleRedBunny's paid offering includes "live observations and feedback". The Reddit beginner threads are full of people asking for exactly this: someone who has done it, looking at *their* room.

**What it costs.** ~2 days per piece; $100–250 honorarium per contributor; a consent template and a fact-check checklist. Budget 6 pieces a year (12 days, ~$1,200).

**Smallest first version.** A six-part series, *"The first 90 days"*: one model per piece, stage name only, same ten questions, numbers verified by screenshot and published as ranges with consent, one lesson they'd tell their day-one self, one thing they'd never do again, one photo of their actual setup (no explicit imagery). Publish as journal pieces with a dedicated `/stories/` hub. Next step: a monthly consented **live audit** — a model submits her room and profile, Mandy's House scores it against a published rubric (profile completeness, tip menu, thumbnail, tags, room topic, goals, boundary scripting), and the before/after is published with the rubric as a free checklist.

**Success metric.** 6 published in year one; each story used in 3 channels; "stories" becomes the second most-read section; at least one contributor becomes a recurring reviewer for Move 7.

---

### Move 5 — Audio and short video, made by repurposing the guides

**Why it wins.** YouTube is the second search engine and the first place new models look for "how to". Audio adds presence and trust, and it is the cheapest way to reach the reader who is getting ready for a stream rather than reading a blog. Both are pure repurposing: the scripts already exist.

**Proof it matters.** Gothbabiii Cams has built a Stripchat-only YouTube channel on exactly this content. Cam Girl Diaries is surfaced by Google as "the best podcast to learn how to be a cam girl". Top earners in Wet Ink interviews name Stripchat's YouTube channel as something that "was honestly so helpful". Stripchat itself runs video lessons and live Discord sessions. Mandy's House has none of it.

**What it costs.** Audio: 3–4 hours per 15-minute episode (write, record, edit, show notes); $0–40/month for a privacy-friendly podcast host; small MP3s can also be served from the same origin. Video: 2–3 hours per 60–90 second vertical, no face required (screen capture + captions + text), uploaded to YouTube — **note the CSP blocks frames, so embed nothing; link out from a `/watch/` page instead**, or revisit the CSP deliberately.

**Smallest first version.** *"Mandy's House, five minutes"* — a biweekly audio companion, one guide per episode, read as a tight script with the adds and caveats the text can't carry, published to a podcast feed and as an on-page audio player. Then: five 60-second verticals per guide, cut from the checklist sections, captioned, no explicit content, no faces required. Start with the six highest-intent guides (sign-up, first broadcast, tip menu, StripScore, payouts, safety).

**Success metric.** 10 audio episodes and 30 shorts in the first six months; 40% of podcast listeners reach the end; 5% click through to the guide; YouTube becomes a top-5 referral source.

---

### Move 6 — A five-email "first week" course (opt-in, one field, no tracking)

**Why it wins.** SEO is rented; a list is owned. The first week is the moment of highest anxiety and highest intent, the site already has the perfect asset (the first-week checklist), and an email sequence delivers the right page on the right day — which no static site can do. It also gives every future move an audience.

**Proof it matters.** CamGirlGang uses a three-volume free playbook as its lead magnet. BaileyBae uses tools. Essentially every competitor has a capture mechanism; Mandy's House is the only one that prides itself on not having one — which is a position, not a strategy, if it means the reader who wants a reminder cannot get one. Newsletter practice for free courses is consistent: 5–7 short emails, one action each, and the highest open rates of any email you will ever send.

**What it costs.** 3 days to write and build (all five emails can be assembled from existing guides and the checklist); $0–9/month for a privacy-respecting provider (e.g. Buttondown); one day of form/CSP work. **This move requires honestly amending the home-page promise** from "no email capture" to "no selling, no funnels, no upsell: one optional email, one field, no tracking, unsubscribe in one click". That is a defensible, even stronger, position.

**Smallest first version.** Five emails over seven days, triggered by one field: Day 0 the checklist (PDF), Day 1 "your first stream, hour by hour", Day 2 "your tip menu and what to charge", Day 3 "why nobody came in (and what to do tonight)", Day 4 "the money: payouts, records, tax reserve", Day 5 "week two and the 30-day plan". Plain text, one link per email, no pixel, no tracking, no product. Then a weekly "what changed" digest built from the changelog (Move 2).

**Success metric.** 1,000 subscribers in year one; 45% open rate; 60% completion of all five emails; 30% of subscribers click into a guide.

---

### Move 7 — An independent review panel with a public review log

**Why it wins.** The site already claims "checked by working ones"; making that verifiable converts a claim into an asset. It also fixes the biggest authority weakness (one named human, anonymous team) at low cost, and it creates a reason for working models to be associated with the site.

**Proof it matters.** WeCamgirls' entire moat is verified-model identity and 6,417+ reviews. LittleRedBunny monetises the same idea through an academy. Stripchat itself appointed a named coach (Nikki Night, 9,000+ creators) as the face of its education programme. Readers in this niche trust people with a track record and a name far more than an institution.

**What it costs.** 5–6 days to recruit, brief and build the page; $50–100 per guide reviewed (a 3-reviewer panel over the top 20 guides ≈ $2,000–4,000 a year, or honoraria plus a free site credit if budget is tight); a simple review form and a review-log table.

**Smallest first version.** Three to five reviewers, stage names and tenure shown, each with a one-line scope ("safety and opsec", "pricing and tip menus", "My.Club setup", "couples and guests"). Every guide carries a "Reviewed by" line with a date, linked to a `/about/reviewers/` page and a `/about/review-log/` table (guide, reviewer, date, what changed). Publish the disagreements — "one reviewer wanted this stronger" — because that is the credibility signal the niche lacks.

**Success metric.** 100% of starter and My.Club guides carry a named reviewer within six months; 3+ reviewers active; a visible public change log with at least 20 entries.

---

### Move 8 — A printable workbook: *The First 30 Days*

**Why it wins.** Reading is passive; a workbook gets filled in. It is the most direct answer to "I'm overwhelmed" (the dominant emotion in newbie threads), it makes the site's existing plan tangible, and print/PDF is the one format that survives a bad internet connection and a locked phone. It also pairs naturally with Move 6 and needs no paywall to be valuable.

**Proof it matters.** The site's own first-week checklist already promises "printable" and is one of five resources. Nikki Night's columns are built around checklists ("quick checklist for your next show"). Competitors ship checklists as lead magnets (BaileyBae's privacy checklist, CamGirlHustle's setup checklist, CamGirlGang's playbook). Nobody in the niche has a *workbook* that a model can actually fill in across a month.

**What it costs.** 5–7 days (layout in HTML print CSS, PDF build in CI, cover design using the existing plate system); $0–100; a maintenance pass once a year.

**Smallest first version.** 16 pages built from assets that already exist: the 30-day plan as a tick-sheet, the first-week day-by-day, a tip-menu worksheet, a payout/token ledger (7 weeks of rows), a boundary script page with fill-in-the-blank lines, a "what I will not do" page, a weekly-review page, and a one-page glossary tear-out. Letter and A4. Print stylesheet, a PDF generated at build time, no email required. Then a second edition that folds in survey data (Move 3).

**Success metric.** 1,000 downloads in six months; 20% of downloads also join the email course; the workbook is cited in at least three external beginner-resource lists.

---

### Move 9 — A monthly open room: live Q&A with a public answer archive

**Why it wins.** The site has no community at all — the single lowest score on the scorecard. But building a forum is a losing game against 78,500 members and 37,780 members. What a small site *can* own is a **calendar**: one hour a month, a named host, questions collected in advance, answers archived. This is community value without moderation liability, and it generates the exact questions readers are actually asking — which is the best content brief in the world.

**Proof it matters.** Stripchat moved its education programme into a Discord channel with live sessions and put a named coach in front of it. Cam Girl Diaries runs live shows and a Discord; CamGirlGang runs a Telegram channel and a "buddy system". r/CamGirlProblems has hundreds of near-identical newbie questions with no canonical answer — proof of unmet demand for *a scheduled place to ask*.

**What it costs.** 3 hours a month plus 1 hour of transcription/editing; $0 infrastructure (Telegram voice chat or a Discord stage); a written moderation and safety rulebook; two moderators. Safety: models only, verified on entry, no viewers, no recording without consent, stage names only.

**Smallest first version.** One 45-minute session a month on Telegram voice chat (the site already has a Telegram workflow). Five pre-submitted questions, three live. Publish an anonymised transcript as a journal post tagged "Open room", then a `/open-room/` archive and a "ask a question" form. No new forum, no comments, no moderation queue.

**Success metric.** 25+ attendees per session by month six; 12 archived transcripts in year one; 10% of journal topics sourced from reader questions.

---

### Move 10 — A Spanish edition of the starter track (then Portuguese, then Russian)

**Why it wins.** The audience already tells you where it is: the site's own Telegram schedule is set for Bogotá, Riga and Moscow. Spanish is the largest untapped search market in this niche, and LatAm is one of the largest supply regions for cam models — the 2026 survey found 33% of respondents in Colombia. A translated starter track is not "localisation polish"; it is a new market with the same editorial asset.

**Proof it matters.** ModelajeWebcam runs a bilingual blog. WeCamgirls operates across languages and 100+ countries. EROVYN's data shows how concentrated the model population is in Colombia, Romania and Russia. Stripchat itself runs regional channels. Nobody offers a *sequenced, sourced, safety-first* Stripchat curriculum in Spanish.

**What it costs.** 14 starter guides × ~1,200 words ≈ 17k words: $1,500–3,000 for professional translation plus a native working-model review (or an honorarium/revenue-share partnership with a bilingual model); 4–6 weeks; `hreflang` tags and an `/es/` tree in Jekyll; a Spanish-speaking reviewer to keep the voice from reading translated.

**Smallest first version.** Not the whole site: the **four highest-intent starter guides** (sign-up and verification, first broadcast, tip menu and pricing, safety and privacy) plus the glossary and the first-week checklist, with `hreflang`, a visible "reviewed by" native reader, and a link back to the English master for anything not yet translated. Ship, measure, then extend to the full starter track and Portuguese/Russian.

**Success metric.** 4 guides live in 90 days, 14 in six months; Spanish pages take 15% of organic sessions by month twelve; at least one Spanish-language referring site.

---

## 7. What not to do (guardrails)

- **No affiliate links, no studio referrals, no sponsorships, no ads.** This is the moat. Every competitor has one; the moment Mandy's House takes a cut, it becomes another SEO site and the "no hype" promise is dead.
- **Don't build a forum.** Competing with 78,000-member ACF or 37,780-member WeCamgirls on threading is unwinnable and unbudgetable. Own a *schedule* (Move 9) instead.
- **Don't chase volume.** The daily article is enough. At ~770 words a post, 110 posts is close to the limit before quality drops — better to promote the best 20 journal pieces into guides or stories than to publish 300.
- **Don't break the sourcing rule for commercial links.** Keep guides free of third-party commercial links. *Do* relax it for primary, non-commercial sources: statutes, tax authorities, academic studies, EFF, platform terms. Add a Sources block with dates.
- **Don't publish earnings as promises.** Every number gets an n, a date, a range, and a "this is arithmetic, not a forecast" line — the way the best calculators already phrase it.
- **Don't put an email gate on anything that helps someone stay safe.** Checklists, calculators and the workbook stay free and ungated. Email is an offer, never a toll.
- **Remove the "under construction" notice.** It contradicts everything else about the site.

---

## 8. Twelve-month roadmap

Sequenced so each quarter produces something publishable and each move feeds the next (survey feeds workbook v2 and the annual report; interviews feed the review panel; changelog feeds the email digest and the annual report).

### Q1 — January to March: utility and list

| Month | Work | Moves | Effort |
|---|---|---|---|
| 1 | Remove the "under construction" notice; add `Article`/`FAQPage` schema and "checked" dates to guide templates; ship `/changelog/` with 20 seeded entries; publish the real-net calculator v1 | 2, 1 | 6 days |
| 2 | Write and ship the five-email first-week course; amend the home-page promise; ship the *First 30 Days* workbook (PDF) | 6, 8 | 8 days |
| 3 | Recruit 3–5 reviewers; build `/about/reviewers/` and the review log; design and launch the reader survey | 7, 3 | 10 days |

**Q1 output:** changelog live, calculator live, email list open, workbook live, review panel announced, survey fielding.

### Q2 — April to June: data and voices

| Month | Work | Moves | Effort |
|---|---|---|---|
| 4 | Survey closes at 300+; analyse; pilot audio episodes (4); first two "first 90 days" stories | 3, 5, 4 | 12 days |
| 5 | Publish *The State of Stripchat Models 2026* + `/resources/what-models-earn/`; press/outreach to trade press and communities; launch Spanish starter track (4 guides) | 3, 10 | 10 days |
| 6 | Audio to biweekly; 5 vertical shorts; workbook v2 with survey data; changelog at 50 entries | 5, 8, 2 | 10 days |

**Q2 output:** original data published, first citations and links earned, Spanish live, audio in market.

### Q3 — July to September: room and rubric

| Month | Work | Moves | Effort |
|---|---|---|---|
| 7 | First live "Open Room" Q&A; transcript archive page; tip-menu builder v2 | 9, 1 | 8 days |
| 8 | Monthly story cadence; first live profile audit published with rubric | 4 | 8 days |
| 9 | Spanish starter track complete (14 guides); scope Portuguese; review panel first full pass over starter + My.Club | 10, 7 | 10 days |

**Q3 output:** community rhythm, audit format proven, Spanish track complete, all starter guides reviewed.

### Q4 — October to December: authority and annual

| Month | Work | Moves | Effort |
|---|---|---|---|
| 10 | 30-day planner v3; audit series to video (link-out, CSP-safe); changelog 100 entries | 1, 4, 2 | 8 days |
| 11 | Second survey wave (same questions, panel design) + benchmark report #1 ("what changed in 2026") | 3 | 8 days |
| 12 | *The State of Stripchat Models 2027* annual report: survey + changelog digest + year in review; submit a talk to one industry event (XBIZ / Bucharest Summit / YNOT); publish year-2 plan | 3, 2 | 10 days |

**Q4 output:** an annual report worth citing, a second data point (trend, not snapshot), an events presence, and 100+ changelog entries.

### Resource summary (year one)

| Item | Estimate |
|---|---|
| Effort | ~105 person-days (~2 days/week average) |
| Cash: translation + native review (Spanish) | $1,500–3,000 |
| Cash: contributor and reviewer honoraria | $1,500–4,000 |
| Cash: survey incentives | $150–400 |
| Cash: email + podcast hosting | $0–600/year |
| **Total cash** | **~$3,200–8,000** |
| Tools to build | calculator, tip-menu builder, 30-day planner, workbook PDF, changelog page, `/tools/`, `/stories/`, `/open-room/`, `/about/reviewers/` |

Dependencies: the email course needs the promise rewording and one CSP/form change; the podcast and audio need a hosting decision (same-origin MP3 is cheapest, a host gives analytics); video must link out unless the CSP is amended; the survey needs one trusted distribution partner and a written privacy note before launch.

---

## 9. Measurement plan

Track these twelve, monthly, in Umami or a spreadsheet:

1. Indexable pages (currently ~48 guides + 110 journal + 15 static + 3 hub pages).
2. Organic sessions and top-20 keyword count.
3. Referring domains (the only honest measure of authority earned).
4. Tool sessions and tool→guide click-through.
5. Email subscribers, open rate, five-email completion.
6. Survey responses and report downloads.
7. Podcast listens, completion rate, click-through.
8. Open Room attendance and archived transcripts.
9. Guides carrying a named reviewer (target 100% of starter + My.Club).
10. Changelog entries and "last checked" coverage (target 100% of guides within 6 months).
11. Spanish share of organic sessions.
12. External citations of the site's data (press, forums, AI answers).

**Year-one targets (illustrative, not measured):** 50k monthly sessions, 1,500 email subscribers, 500 survey responses, 25 referring domains, 3 podcast episodes/month, 100 changelog entries, 12 stories, 12 Open Rooms, 1 annual report, 1 conference submission.

---

## 10. Sources consulted

**Official:** mandys.house (home, `/guides/`, `/guidebook/`, `/about/`, `/news/`, guide pages, resources); Stripchat Help Centre and Academy (model onboarding, StripScore, payouts, promo period); stripchat.living/blog (10-year post; Patch Notes October 2026; Nikki Night columns; top-earner interviews); t.me/s/stripchatnews ("The New Era of Model Education"; Discord/Discord channel announcements); my.club/blog (6 steps to get started; first posts; tip menu ideas; cam model tips); my.club/import/100.

**Community:** wecamgirls.com (home, forum, reviews, resources, FAQ — 37,780 members, 351 articles, 6,417 reviews); ambercutie.com/forums (forum list, statistics, member counts); r/CamGirlProblems threads (new-model help, first 10 days, new models beware, beginner compilations); camgirlgang.com and /safety (Safety Centre, playbook, FAQ); circle.bar ACF profile; unita.co WeCamgirls profile.

**Media and creator-led:** Cam Girl Diaries / Cam Girls After Dark (Spotify, Apple, iHeart, Amazon listings — 98+ episodes); Gothbabiii Cams (YouTube Stripchat setup, motivation, beginner strategy); Holly Randall Unfiltered (top advice for new cam models); wetinkmag.com (top earners, Nikki Night, work/life balance); ynotcam.com (Scarlett interview; "Deeper than the Tip"); LittleRedBunny Academy and littleredbunny.cam; Wikipedia entry for LittleRedBunny (first global webcam survey, 2019).

**Tools and SEO competitors:** baileybae.com/tools (10 tools, best-time-to-stream); camologie.com/en/tools (earnings calculator, platform comparisons); camhustle.com (Stripchat guides, calculator with per-viewer sanity check); camcashgrl.com (token calculator); thecammingwiki.com; playgfs.com/tools; stchatmodels.com (Cam Model Atlas); thechatterss.com; ewohub.com/resources; webcamreviewhub.com; modelajewebcam.com; ratemycams.com (education programme coverage; platform news); divatraffic.com statistics; aurumaagency.com earnings breakdown.

**Research and data:** EROVYN "Camming Statistics 2026" (96 citations, CSV, charts); SWR Data "State of Cams" via XBIZ (Apr 2025) and "The Case for Camming" (May 2026); Szczuka, Santaguida & Ebner, "Who are the People Behind the Webcam?" (*Sexuality & Culture*, Feb 2026); Jokubauskaitė & Peeters, "Visibility in the shadows" (*New Media & Society*, 2025); Jones (2020) survey of 105 performers; *Beyond the Gaze* (2017); Gesselman et al. (2026) review; Milrod & Monto; FangSpicy privacy piece (unverified "55% doxxed across 27 countries" claim, flagged as secondary).

**Repo (read-only):** `README.md`, `todo.md`, `mandys-house/README.md`, `_config.yml`, `_includes/head.html`, `_includes/guide-updated.html`, `cam-guides/` (48 guides), `cam-news/` (tracker, calendar, articles), `mandys-house/_posts/`, sitemaps, `package.json`.

---

*Prepared as a read-only benchmark audit. No competitor copy was reproduced; all recommendations are behavioural (what to build and why), not content to copy.*

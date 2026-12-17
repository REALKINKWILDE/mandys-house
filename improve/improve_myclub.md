# Making the My.Club pathway the definitive English My.Club creator guide

Audit date: 17 December 2026. Read-only audit: no repo files were edited.
Live hub checked: https://mandys.house/guides/myclub/ (browser, rendered page + built `_site` HTML).
Sources read: all 10 `cam-guides/myclub/*.md`, `cam-guides/myclub/CONTENT-PLAN.md`, `cam-guides/myclub/README.md`, `myclub/GUIDE-PLAN.md`, the live hub and two live guide pages, the fresh help-centre snapshot `myclub_help_2026-12-17.md` (94 articles), and official My.Club pages/blog (my.club, my.club/guide, my.club/terms, my.club/ai, my.club/studio, my.club/myclub post, my.club/blog/*). Third-party review/forum material was used only to identify common creator questions; nothing from it is cited or proposed for citation.

---

## 1. Verdict

The pathway is a strong, careful **setup-and-compliance reference** and already better sourced than most affiliate content: 22,010 words across 10 guides, 136 external citations to official My.Club pages only (117 help.my.club, 18 my.club, 1 support.stripchat.com), 77 internal links (all resolve), 115 checkboxes, a sources block in every guide, and low verbatim duplication between guides (highest 7-word-shingle overlap 4.3%, i.e. repetition of ideas, not copy-paste).

It is **not yet the definitive My.Club creator guide**, because it is organised as a setup sequence and stops where the actual creator questions start: how to run a first month, how to price and test, how to keep members, how to use messaging, video calls and the Digital Twin as playbooks, and how to use My.Club's AI tools. It also has five factual gaps against My.Club's own material, one of which (posting frequency) currently states something the platform's own blog contradicts.

| Dimension | Score | Note |
|---|---|---|
| Depth (setup/verification/payouts/rules) | 8/10 | Precise, current, sourced, cautious where sources are silent |
| Depth (earning playbooks, retention, pricing) | 4/10 | Features are described, not operated |
| Accuracy vs official sources | 6.5/10 | 5 items need correcting (Section 4) |
| Usefulness to a working creator | 6/10 | No 30-day plan, scripts, templates, worksheets or examples beyond 2–3 one-liners |
| SEO | 6/10 | Titles/descriptions clean but miss major query clusters (comparison, "how to make money", "first 30 days", "digital twin worth it"); no hub FAQ/schema; no journal coverage |
| Internal linking | 6.5/10 | Dense within pathway; only 3 Stripchat guides link in; 4 sibling guides never linked (e.g. Fan Club guide) |
| Compliance | 9/10 | No income promises, no third-party citations, one-account/consent/privacy handled well |

---

## 2. What to keep (do not lose these)

- "Separate platform" framing, Warmtech Ltd/Cyprus operator, and the distinction between the Stripchat *connection* and a *Social Links* entry.
- Checked-date source blocks; the pattern "My.Club's Help Centre does not describe X" is exactly right and should be reused for every gap found below.
- "No income guarantee / slow start is normal / you are allowed to be new" tone in guides 1, 5, 7, 8. It is a real differentiator.
- The 80% caveat (only membership, tips and message sales have a published share).
- The payout table with minimums/fees and the "public Monetization Guide is advertising text" note.
- The studio contract questions and red flags in guide 10; the consent/2257/DMCA section in guide 9.

---

## 3. Coverage map against the brief

| Requested topic | Where it lives today | Gap |
|---|---|---|
| First 30 days | 4 bullets in g1 ("A simple first month"); 6-day list in g3 | No day-by-day plan, no weekly scoreboard, no "what week 1 usually looks like" |
| Promotion funnels | g8 is a list of 12 tools + a weekly routine | No named funnel, no source-by-source tracking, no measurement loop, no platform matrix |
| Pricing / membership experiments | g3 (plans), g5 (price method in 3 sentences) | No method, no test protocol, no bundle maths, no trial→paid reading, no official price anchors |
| Fan retention / messaging | g5 (messaging), g8 (followers) | No welcome messages, no scripts, no list strategy, no win-backs, no cadence |
| Video calls | 15 lines in g5 | No pricing maths, pack logic, schedule, call prep, no-show handling or scripts |
| Digital Twin playbooks/examples | g7 (best guide, setup + checks) | No folder taxonomy, no Mind template, no experiment, no AI-tools/Creators Lab coverage |
| Campaigns / competitions | 20 lines in g8 | Thin: channels, how to enter, permission toggle, prize process, no-fee caution |
| Content planning | g5 (Content Planner), g3 (first week) | No calendar template, no batching/repurposing from Stripchat, no cadence benchmarks |
| Studio / agency | g10 (strong) | Creator-side view missing: what the studio sees, leaving, synced-studio risk |
| Tax / legal | g6 final section (10 lines) | No records worksheet, no annual summary, no "what My.Club will/won't give you" |
| Comparing with Stripchat | g1 section | No explicit comparison page, mapping table or shared glossary |
| Profile / bio / cover | scattered | No profile-conversion section (official blog has specific advice: SFW avatar, video cover, bio with cadence) |
| No-face / anonymity | g9 privacy only | No no-face pathway despite official blog guide; Twin needs portrait photos |
| AI tools / Creators Lab | Twin troubleshooting only | No coverage of AI photo tools, outfit/anime editors, AI image rules |

---

## 4. Factual and policy risk register (fix before adding anything)

| # | Severity | Where | Current text | Official source says | Action |
|---|---|---|---|---|---|
| R1 | **High** | g1 "Common myths": "My.Club help publishes no daily posting rule"; g5: "Daily posting is not a requirement"; g8 routine implies low cadence | My.Club's own blog *Making your first posts on My.Club* recommends ≥1 teaser/day, 2–3 paid+free posts/day for the Hashtags page, 1–3 stories/day; "2–4 posts/week" only for hard-to-copy work | No rule exists, but "My.Club publishes no daily posting rule" is false if the blog counts. Rewrite as "no rule, but My.Club's own advice is X; our lower pace is a test floor" (draft in `new_content[0]`) |
| R2 | **High** | g3, g9 | Verification = Documents upload only | Blog *How creator's verification works* describes a second, in-session photo check + profile badge; unverified cannot chat; disabling it removes posts/selling/Request Menu from the account and hides it from Discover and search | Add "two checks" section and verify current behaviour in-account (`new_content[1]`) |
| R3 | **High** | g1, g9 | No availability/geo statement | Blog *Important Notice for Users in the United Kingdom* (25 Jul 2025): My.Club access no longer available to users in the UK | Add availability note distinct from Banned Countries (`new_content[2]`). Re-check before publishing |
| R4 | **High** | g1, g5, g7 | "8 income sources… other 5 have no published rate" | "How can I monetize" lists 9 levers including *"set the price for your fans to send you a photo"*. Message packs (blog) and tips during calls (blog) are additional, undocumented in Help Centre | Correct count to 9, add paid fan photos row, flag blog-only features (`new_content[3]`) |
| R5 | **Medium** | g8 | Personal Page publish = domain approval only | 2023 blog says the promo page is for creators "who have already cashed out at once" (first payout) | Add eligibility caveat: "My.Club's blog says first payout; the 2026 Help Centre article does not mention it — check your account" |
| R6 | **Medium** | g8 | X announcement: "one toggle… describes no choice for each post, so enable only if you want every post announced" | Blog says "whenever you post something new, you can choose to share it on Twitter too… pick from pre-made messages or create your own" | Soften: "Help Centre describes an account-wide toggle; the blog describes a per-post choice. Test with one post before enabling" |
| R7 | **Medium** | g9 | "The terms page shows an effective date of 15 December 2026" | The live terms page renders **today's date** as "Effective date" (observed 1 Dec, 15 Dec, 17 Dec 2026 across checks); only "Last modified: May 21, 2025" is static | Delete the effective-date claim; cite "checked 17 December 2026" only. Same risk on my.club/parental-guide |
| R8 | **Medium** | g1, g4 | "The my.club import page may also list AVN Stars" | my.club/guide, my.club/import/101 and the 6-steps blog all name AVN Stars; Help Centre does not | State it plainly: "My.Club's site and blog name AVN Stars; the Help Centre covers Stripchat, OnlyFans and Fansly" |
| R9 | **Medium** | g5 | Dream goals: "Help Centre articles… do not give the setup steps" | Rules allow Dream Goal for goals like a car/house/trip and ban asking users to cover bills; that distinction is the only official guidance | Add the rules distinction (allowed for named goals; banned for expenses) and keep the "setup steps not documented" note |
| R10 | **Medium** | g9 prohibited-list summary | Summarises minors, animals, violence, drugs, weapons, escort, off-site payment, other subscription sites, spam | Also: branded clothing promoting subscription sites; arranging personal meetings; requesting personal information; username/content referencing other websites; expense-begging (except Dream Goal) | Add these four to the plain-language list; they are the ones models trip over |
| R11 | **Low** | g8 | Competitions: "The Help Centre article describes no entry fee" | Absence of a fee statement is not a no-fee policy | Rephrase: "The article does not mention a fee. If anyone asks for money or a password to enter, treat it as a scam and report it" |
| R12 | **Low** | g6 | Monetization Guide "including checks" | /guide lists Paxum, Crypto, Cosmo, ACH/Direct, **Checks**, EUR SEPA, **Directa24**, **ePayService**, International Wire | Name the extra three for readers comparing pages |
| R13 | **Low** | g7 / AI | No AI-image disclosure position | Terms: AI images "are purely for illustrative purposes and do not represent real individuals"; no Help Centre rule on labelling AI images | Add a conservative rule (label AI images, never present them as a real photo, never use them for verification, avoid minor-like results) and flag as our recommendation, not My.Club policy |
| R14 | **Low** | g4 | "Official help does not list which file types each route carries" | Still true; fine | Keep |

**Policy risk to watch:** the pathway must stay a *guide*, not a *review*. Never add "we tested", income figures, star ratings or "best platform" claims. My.Club's own marketing figures (50,000+ creators; 10% referral "forever") are marketing claims and should stay attributed.

---

## 5. The 15 improvements

Each: priority, files, why, target queries, outline/edits. P0 = accuracy, do first. P1 = closing the biggest content gaps. P2 = polish, linking, distribution.

### 1. P0 — Reconcile posting cadence with My.Club's own advice
**Files:** `01-...md` ("Common myths"), `05-...md` ("Content Planner", "Common mistakes"), `08-...md` ("A simple weekly routine").
**Why:** R1. The current position asks readers to ignore the platform's own explicit advice, and one sentence is literally inaccurate. Replace with the drafted box in `new_content[0]`: "no rule, but here is what My.Club itself recommends", then keep the lower pace framed as a *test floor*, not a contradiction. Add the New/Top tab mechanics (New updates in real time, Top daily) from the same blog.
**Target queries:** my.club posting schedule, how often should I post on my.club, my.club teaser post daily.

### 2. P0 — Add the second verification layer ("No Fake Creators")
**Files:** `03-...md` (new section after "Verify your identity"), `09-...md` (rules), cross-ref from `07-...md` (Twin).
**Why:** R2. Readers who upload documents and stop may be unable to chat or appear in Discover. Also relevant to studios: impersonation protection is the platform's answer to the "one verified person" rule. Draft in `new_content[1]`.
**Target queries:** my.club verification, my.club verification photo, my.club badge, my.club can't chat.

### 3. P0 — Add "Where My.Club is available"
**Files:** `01-...md` ("What to check before you start"), `09-...md` ("Banned Countries").
**Why:** R3. A large share of the English-language audience is in the UK. Also separates *platform availability* from *creator geoblocking*, which the guides currently blur. Draft in `new_content[2]`.
**Target queries:** my.club UK, is my.club available in the UK, my.club banned countries.

### 4. P0 — Complete the earnings inventory
**Files:** `05-...md` (table + "What My.Club says you keep"), `01-...md` ("Where the money comes from"), `07-...md` (share paragraph).
**Why:** R4. Today the pathway under-counts the levers and omits a real one (paid fan photos) plus two officially-described ones (message packs, tips during calls). Add a 9-row table with "share published?" column and a clear "blog-only, verify in account" tag. Draft in `new_content[3]`.
**Target queries:** how to make money on my.club, my.club 80 percent, my.club message packs, my.club paid photos.

### 5. P0 — Personal Page eligibility caveat
**Files:** `08-...md` ("Build a Personal Page").
**Why:** R5. If the first-payout gate still exists, a new creator will chase a feature they cannot use yet. One sentence plus "check the current wording in your account" removes the risk.
**Target queries:** my.club personal page, my.club promo page, my.club custom domain.

### 6. P1 — New guide 11: "Your First 30 Days on My.Club"
**Why:** The single most requested "what do I actually do now" question; the site already has `starter/14-30-day-launch-plan` for Stripchat, so the pathway is asymmetric. It also gives every other guide a spine and a natural place to link worksheets.
**Target queries:** my.club first month, how to start on my.club, my.club new creator, my.club launch, my.club first payout.
**Exact outline:**
- Before day 1 (once): hours you can hold (3–5/week), separate email + password manager, ID in your name, 10–20 owned files, payout method + minimum, read rules, write your limits and prices down.
- Days 1–3 (before approval): submit documents; use the 5 allowed posts (1 teaser, 3 membership, 1 secret); write bio; SFW avatar/cover; check review status.
- Days 4–7: set monthly price → Save & Activate; pin teaser; create trial link (10 people, 7 days, expiry); install web app + notifications; follow the official club.
- Week 2: 2–3 membership posts; stories at your pace; first free mass message to followers; reply in set hours; open Statistics (Overview, Engagement, Paying Users).
- Week 3: 3 Request Menu items; 1 secret post; 1 paid mass message to members; optional first video-call slot; check Request completion rate.
- Week 4: six-number review; change one thing; confirm payout method/minimum/fee; first ledger row; plan next month in Content Planner; decide on a 3-month plan.
- What normal looks like: no income promise, approval time unknown, first payout can be later than week 4 because of the USD 50 minimum.
- Scoreboard table (inputs not outcomes): posts, stories, mass messages, trial claims, replies sent, members, gross, fees — "your week 1 number is your baseline".
- Checklist.
Full draft plan in `new_content[4]`.

### 7. P1 — New guide 12: "My.Club Fan Retention and Messaging"
**Why:** My.Club's own blog spends three posts on engagement; the pathway has no retention guide, and its earning guide treats messages as a feature rather than a channel. Biggest content gap for "members renew" questions.
**Target queries:** my.club welcome message, my.club mass message ideas, my.club followers to members, my.club ex-members, my.club message pack.
**Exact outline:**
- Five audiences and what each can receive: guest, follower, paying non-member, member, ex-member (source: Help Centre member/follower article + Lists).
- Welcome messages: set for paid members, free members and followers (blog); attach media; ask one question. Scripts in `new_content[5]`.
- Message types: personal vs mass; free vs paid; up to 15 attachments; one price for all recipients; message packs ($0.25–$5/message, 20–400 packs, 0–50% discount — blog only, verify in account).
- Lists: smart lists (All fans, Followers, Ex-members) are fixed; build 3 custom lists (VIP, lapsed 30 days, trial users).
- Cadence: 1 free value message + 1 paid offer a week to members; never daily paid; track read/bought in Mass Messages tab.
- Six scripts (new member, new follower, trial ending, new post, lapsed win-back, request prompt).
- Reading the numbers: sent / read / bought / revenue; decision rules for low read vs low buy.
- Boundaries: no unsolicited DMs, no off-platform payment, never repost a member's photo or message, respect restrict/block.
- Checklist + worksheet.

### 8. P1 — New guide 13: "My.Club Pricing: Membership, Bundles and Tests"
**Why:** Pricing answers are currently three sentences and no method. My.Club's public surfaces give legitimate anchors (public "Join from" prices, Special Requests page, homepage Request Menu examples USD 19 / 69 / 99 / 199) that the pathway never uses.
**Target queries:** my.club pricing, how much to charge on my.club, my.club subscription price, my.club mass message price, my.club secret post price.
**Exact outline:**
- What you are pricing: access (1/3/6/12 months), not items; renewal expectations.
- Set a monthly price: what you will post in a quiet week; market check on public "Join from" prices and the Special Requests page; write the number and the reason.
- Plan ladder: when to add 3/6/12 months; each plan needs Save & Activate; a longer plan is a longer promise.
- Bundles: secret post = one clear item; mass message = up to 15 items at one price; Request Menu = up to 10 items, scope + delivery + auto-refund.
- Official Request Menu anchors: story mention USD 19, 10–15 photo set USD 69, custom video USD 99, top-tier USD 199 (my.club homepage; label as examples, not benchmarks).
- Trials: 7-day cap, user cap, expiry; how to read trial → paid without fooling yourself.
- Experiment protocol: one change per 2 billing cycles; hypothesis written first; don't change price + content + cadence together; check what happens to renewing members before raising.
- Three worked examples (illustrative, no income claims).
- Common mistakes + worksheet table (price, what's included, delivery, date, result).

### 9. P1 — New guide 14: "My.Club Video Calls: Price, Packs, Schedule and Scripts"
**Why:** Video calls are the highest-trust, highest-boundary-risk feature and get 15 lines. Blog adds facts the Help Centre omits (5/10/15/20/30-minute packs, tips during calls, "Call Me" landing page).
**Target queries:** my.club video calls, my.club video call price, how much to charge for video call, my.club minute packs.
**Exact outline:**
- What fans see: buy minutes first; call from profile, Request Menu or chat; minutes spend across calls; if you set no schedule they can call any time; offline calls may not reach you (Help Centre).
- Enable: per-minute price → packs + discounts → notifications → Save & Activate; add schedule; Share → "Make Video Calls with You".
- Pricing worksheet: target amount per call, prep time, pack size vs commitment, discount check (a big pack is a long promise).
- Prep checklist: quiet room, background, camera, water, timer, payment already handled by platform.
- Boundary script + refusal script.
- No-shows, late calls and refunds: Help Centre does not document; ask help@my.club; don't promise what you can't control.
- Privacy: no recording by you, ask fans not to record; no identifying background; don't share contact details.
- Share caveat: 80% is published for membership, tips and message sales only; video-call share is not published — check terms before planning.
- Pause: clear schedule; turn feature off.
- Draft worksheet and script in `new_content[7]`.

### 10. P1 — Expand guide 7 (Digital Twin) into a playbook and add AI tools
**Why:** Guide 7 is the best in the pathway but stops at setup + review. Missing: how to organise sale folders by buyer language, a Mind template, how to test, how to measure, and any coverage of My.Club's AI photo tools (AI Photo button in Media Storage; Creators Lab announcement: AI image generator, anime and outfit editors, Digital Twin, Content Planner, "free for a limited time").
**Target queries:** my.club digital twin, digital twin not selling, my.club digital twin prompts, my.club AI photo, my.club creators lab.
**Add sections:**
- Folder taxonomy (10 named folders, 10+ items each) + naming rules; draft in `new_content[8]`.
- Mind copy-paste template (identity, tone, limits, do-not list, greeting).
- Welcome-message bank (5 variants).
- "Is the Twin earning?" — what Statistics does and does not separate; ask help@my.club if Twin sales are not broken out; 2-week change rule.
- AI images: what is documented (AI Photo in Media Storage; Regenerate; thumb-down; tattoos not supported), what is not (disclosure), and our conservative rule.
- Creators Lab: announced on the official club page; no Help Centre article; treat as experimental; permissions and export questions to support.
- Keep pause/disable/evidence sections.

### 11. P1 — Rebuild guide 8 from a tool list into funnels with a scoreboard
**Why:** Twelve tools with no order or measurement is the gap between "promotion" and "getting members". The official blog also gives ranking factors, hashtag rules and extra promotion channels the guide omits.
**Target queries:** how to promote my.club, my.club promotion, my.club hashtags, my.club discover, my.club top clubs, my.club trial link.
**Exact outline:**
- The 4-step path every fan walks: teaser → club page → membership → first post/message.
- Funnel A (teaser → profile → trial → paid), Funnel B (stream clip → link-in-bio → club), Funnel C (collab/tag swap), Funnel D (Twin as always-on). One sentence each on who it suits and how to know it worked.
- Measurement: Personal Page Statistics (views, clicks), trial link claims, Statistics Overview/Engagement, Mass Messages read/bought; a 6-number weekly scoreboard.
- Discover/Top Clubs: official blog says placement is "highly influenced by the club's overall revenue, the number of subscribers, and their activity"; New updates in real time, Top daily; hashtag rules (3–5, mix niche and popular, no spaces/punctuation) and teaser SFW filter.
- Campaigns and competitions: allow-content-for-promotional-campaigns toggle (Account Settings; blog only), @mydotclub on Instagram/X, social@my.club for TikTok/Instagram submissions (SFW, no watermarks, 10–15s), public accounts, prize claim via help@my.club, 30 days to balance, no fee mentioned — treat any request for money/password as a scam.
- Fix X-toggle wording (R6); Personal Page gate (R5); follow the official club for announcements.
- "When nobody clicks" + 4-week test (keep).
- Replacement drafts: `new_content[12]` (funnel paths + weekly scoreboard additions).

### 12. P1 — New comparison page: "My.Club vs Stripchat: Two Platforms, One Connection"
**Why:** The brief asks to compare without confusing them, and "my.club vs stripchat" is a real query cluster. Today a reader has to infer the mapping from guide 1. A separate page keeps guide 1 clean and stops the pathway being read as "Stripchat's subscription tier".
**Target queries:** my.club vs stripchat, stripchat my.club connection, my.club or stripchat, is my.club part of stripchat.
**Exact outline:**
- One-paragraph answer: separate platforms, separate accounts, documented connection in Stripchat Settings and Privacy; operator Warmtech Ltd (Cyprus); no audience transfer.
- Side-by-side table (what it is, how fans pay, what you publish, who sees what, verification, payouts, rules to remember, what connects, what never transfers). Draft in `new_content[9]`.
- Shared vocabulary: member vs follower vs guest; membership/secret/teaser post; Story vs Stories; Fan Club vs club; tokens vs membership.
- What actually syncs: documents + content if chosen (2 items); login, followers, balance, social links do not.
- Rules on each side: My.Club public surfaces SFW; Stripchat lets you share socials/link-in-bio but not subscription sites; the connection flow is not a licence to link.
- "Should you run both?" — 5 honest yes/no conditions (has library, can answer messages, wants recurring, has outside traffic, can hold hours) and 3 reasons to wait.
- What to do if you run both: one handle, one link-in-bio hub, separate records.
- Links: hub, guide 1, guide 2, `starter/01-how-stripchat-works`, `starter/13-money-payouts-burnout`, `intermediate/08-fanclub-recurring-revenue`.

### 13. P2 — Studio/agency: add the creator-side view
**Files:** `10-...md`; short cross-ref in `09-...md`.
**Why:** Guide 10 explains the studio's tools well. Add: what a studio sees while signed in (treat posts, messages, settings and Statistics as visible); the synced-Stripchat route can attach an existing account, so check you are still independent after any studio sync; leaving a studio is not documented — ask help@my.club, get removal (not deletion) in writing; keep your email, documents, statements; 2FA and shared-access hygiene; monthly statement fields to demand.
**Target queries:** my.club studio, my.club studio account, how to leave my.club studio, my.club agency.

### 14. P2 — Records, tax and legal: turn the closing section of guide 6 into a usable section
**Files:** `06-...md` (expand "Records to keep" and "Local rules"), optional new short guide if it grows.
**Why:** "my.club tax" questions are common; the current 10 lines say "ask an accountant" without giving the artefact. Keep it general, never advice.
**Add:** the 7-field ledger (draft in `new_content[11]`); monthly close routine (15 min); annual summary = sum of gross, fees, net; what My.Club does provide (Statistics → Payouts records), what it does not document (tax forms/statements), ask help@my.club what documentation exists; operator in Cyprus → foreign income questions; keep releases/ID records and payout statements as long as local rules require; studio case → studio statement is the record; links to `advanced/07-legal-tax-compliance`, `intermediate/10-financial-management`.
**Target queries:** my.club tax, my.club payout statement, my.club record keeping, do I pay tax on my.club.

### 15. P2 — Hub, resources, journal and cross-pathway linking
**Files:** `guides/myclub/index.html`, `_layouts/myclub-hub.html`, `_data/myclub.yml`, `_includes/seo.html`, `resources/`, `_posts/`, Stripchat guides.
**Why:** The hub is a clean index but not a destination: no definition paragraph, no FAQ, no "start here" split, no last-checked date, no ItemList schema (level hubs have one, myclub hub does not), and `/resources` has zero My.Club assets. The journal has 377 posts and zero My.Club posts.
**Do:**
- Hub: H1/title that front-loads the head term (e.g. title "My.Club guides for creators: setup, earning, payouts and the Digital Twin"; H1 "My.Club guides for creators"); definition paragraph; three "start here" paths (new to My.Club / already on Stripchat / studio); FAQ block (draft in `new_content[10]`) with FAQPage schema (the include already supports it); "Facts checked 17 December 2026"; link to official Help Centre; link to comparison page and resources.
- Add ItemList schema for the myclub hub in `_includes/seo.html` (mirror the `level` branch).
- Resources kit: `/resources/myclub-first-30-days/`, `/resources/myclub-message-scripts/`, `/resources/myclub-request-menu/` (or one `/resources/myclub-kit/`); add cards to `/resources/` and link from hub, guides 5, 7, 8, 11–14.
- Journal: 2 posts, not reviews — "My.Club for Stripchat models: what the connection does and does not do" and "My.Club pricing: what you are actually selling" — each linking to the pathway and citing official My.Club only.
- Cross-links into the pathway from Stripchat: `starter/01` (already), `starter/13` (already), `intermediate/06` (already), plus `starter/14-30-day-launch-plan` (→ new guide 11), `intermediate/08-fanclub-recurring-revenue` (→ guide 5 and 13), `intermediate/02-offer-architecture` (→ guide 5 offer ladder), `starter/10-getting-discovered` (→ guide 8), `intermediate/07-analytics-experimentation` (→ guide 8 scoreboard), `advanced/03-retention-engineering` (→ guide 12).
- Update every "10 guides" string if guides are added: `mandys-house/README.md`, `guides/myclub/index.html`, `guidebook/index.md`, `_data/myclub.yml` ("ten-guide"), `cam-guides/README.md`, `cam-guides/CONTENT-PLAN.md`, `cam-guides/myclub/README.md`, `cam-guides/myclub/CONTENT-PLAN.md`, `todo.md`, `myclub/GUIDE-PLAN.md`. Also bump `_data/myclub.yml` `updated`.

---

## 6. SEO: titles, descriptions, structure

Current titles are clean and descriptions are 122–148 chars (inside the 110–165 build rule). Weaknesses are keyword targeting, not mechanics.

| Guide | Current title | Suggested title | Why |
|---|---|---|---|
| 1 | What Is My.Club for Stripchat Models? | What Is My.Club? A Guide for Creators and Stripchat Models | Front-loads "what is My.Club" |
| 2 | Connect My.Club to Stripchat: Creator or Studio | Connect My.Club to Stripchat: Creator and Studio Steps | Keep; add "steps" |
| 3 | Verify Your Identity and Set Up My.Club | My.Club Verification: Documents, Pricing and First Posts | "my.club verification" query; currently no "verification" in title |
| 4 | Importing Content to My.Club | Import Content to My.Club from Stripchat, OnlyFans or Fansly | Platforms are the query; title omits them |
| 5 | Ways to Earn on My.Club | How to Make Money on My.Club: Every Earning Feature | Matches "how to make money on my.club" |
| 6 | My.Club Payouts, Fees and Records | My.Club Payouts: Methods, Minimums and Fees | "payout methods/minimum" queries |
| 7 | Digital Twin and AI Tools on My.Club | My.Club Digital Twin: Setup, Limits and AI Tools | Front-loads "My.Club Digital Twin" |
| 8 | Promoting Your My.Club: Links and Referrals | How to Promote My.Club: Funnels, Trial Links and Referrals | "how to promote my.club" |
| 9 | My.Club Rules, Consent and Privacy | My.Club Rules for Creators: Consent, Privacy and Safety | "my.club rules" |
| 10 | My.Club Studio Account: Control and Payouts | My.Club Studio Account: Who Controls the Money | Keep control angle; add query clarity |

- **Guide 3 description** currently promises trial links and country blocks, which are guide 8's and guide 9's jobs — move trial-link depth out of guide 3 (keep one-line pointer) to stop internal competition for "my.club trial link".
- **Hub title** "My.Club pathway for Stripchat models" is brand-first, not query-first; "My.Club guides for creators…" reads better for the head term while the H1 can keep the "beside your Stripchat work" voice.
- **Hub schema:** add `ItemList` (the `level` branch already emits one); add `FAQPage` if the FAQ block ships.
- **Date display:** pages do show "Last updated" (confirmed live with cache-bust), good; add "Facts checked" on the hub.
- **Journal:** zero My.Club posts in 377 — the top-of-funnel "is my.club worth it / how does it work" queries are unserved.

---

## 7. Internal links, duplication and cross-pathway linking

- **All 77 internal links and all `related` slugs resolve.** No broken targets.
- **Low verbatim duplication** (max 4.3% 7-gram overlap, g1↔g3). Conceptual repetition exists (trial link steps in g3 and g8; connection flow in g2, g4, g10; 80% in g1, g5, g7; studio payouts in g6, g10). Only the trial-link duplication is worth cutting in g3 (see SEO table).
- **Thin outbound internal linking:** g6 has 4 internal links, g4 has 5; both are long enough to carry 3–4 more contextual links (g6 → `intermediate/10-financial-management`, `advanced/07-legal-tax-compliance`, `starter/13`; g4 → g5, g9, g8).
- **Unused natural siblings:** guide 5 never links `intermediate/08-fanclub-recurring-revenue` (Fan Club = the same recurring-access problem), guide 1 never links `starter/14-30-day-launch-plan`, guide 9 never links `starter/12-retention-community`. These are the most valuable missing cross-links in the whole site.
- **Inbound from Stripchat is the weakest axis:** only 3 of 42 Stripchat guides mention My.Club (`starter/01`, `starter/13`, `intermediate/06`), each once. Add the six links listed in improvement 15; they cost one sentence each and give the pathway the internal authority it currently lacks.
- **Hub has no path back to Stripchat beyond one callout**; add a "running both" pointer to the comparison page and to `starter/14` once it exists.

---

## 8. Missing worksheets, examples and scripts (current state)

The pathway has checkboxes but almost no artefacts a reader can copy or print. Missing, in order of value:

1. First-30-days calendar (guide 11 / `/resources`).
2. Six messaging scripts + welcome-message bank (guide 12).
3. Request Menu item templates with scope/delivery/price + decline script (guide 5/13).
4. Video-call pricing worksheet + boundary script (guide 14).
5. Digital Twin folder taxonomy + Mind template (guide 7).
6. Payout ledger table (guide 6) — the 7 fields are described in prose, never shown.
7. Studio question sheet (guide 10 has the questions in a bullet list; a printable version would be stronger).
8. Personal Page / link-in-bio checklist (guide 8).
9. "Message pack" price table (guide 5/12) — mark as blog-only.
10. Weekly scoreboard (guide 8/11).

Drafts for items 1–8 and 10 are in `new_content`; item 9's pack table is flagged blog-only inside `new_content[3]`.

---

## 9. Recommended order of work

1. **Sprint 1 (accuracy, 1 day):** R1–R5 fixes; remove dynamic effective date; correct earnings count; add availability + verification-layer sections. Nothing new published until these land.
2. **Sprint 2 (playbooks):** guides 11, 12, 13, 14; update hub counts and CONTENT-PLAN; add resources kit.
3. **Sprint 3 (SEO/structure):** comparison page; guide 7 AI/Creators Lab expansion; guide 8 funnel restructure; hub FAQ + schema; title changes.
4. **Sprint 4 (distribution):** journal posts; inbound links from Stripchat; studio/tax additions; resources index.

Re-verify before each sprint: payout table (help article updated 2026-11-04), Digital Twin language (2026-11-02), trial-link limits (2026-12-06), rules (2026-12-16), Terms (dynamic), and the UK notice.

---

## 10. Official sources used for this audit

Help Centre (all checked 17 Dec 2026 unless noted): What is My.Club; How do I start my own club; How to submit documents; How to set a monthly membership fee; How do I get new members; How can I monetize my content; How much of the money do I get to keep; When and how can I get payouts; How to get payouts (studio); What is a Studio; How to add creators; How to sync my Stripchat studio; How to remove/delete creators; How to sign in as my creator; How to create free trial links; What are video calls; Can I (video) call creators; What are mass messages; What are lists; What is Content Planner; What is Media Storage; What are Teaser Posts; What are stories; How to schedule posts/stories/mass messages; What is a personal page; How can I block users by certain countries; Content featuring other people; How to block someone rude; How do I manage comments; How do I manage notifications; Does My.Club have an app; How to get push notifications; My.Club rules; Community Guidelines; Terms and conditions; Why was my content rejected; Why is my account blocked.

Site pages: my.club (home), my.club/guide, my.club/terms, my.club/ai, my.club/studio, my.club/import/100, my.club/import/101.

Blog (official): "How creator's verification works on My.Club" (2023); "Making your first posts on My.Club"; "6 steps to get started on My.Club"; "Important Notice for Users in the United Kingdom" (25 Jul 2025); "Monetize chats… message packs and paid posts" (2023); "How to keep your audience engaged and make more money" (2023); "How do I set up and use custom requests" (2023); "How to drive and analyze traffic via My.Club dashboard" (2023); "How to attract internal traffic on My.Club and use trial links" (2023); "Ways to be promoted on My.Club socials" (2023); "How to unleash your earning potential with video calls" (2023); "Unlock the power of mass messages" (2023); "How to get fans on My.Club: 8 ways" (2023); "How to make your My.Club profile attractive and ready to convert users"; "Powerful content management tools" (2023); "No-Face Creators" (2023); "Unveiling the Future… Digital Twin" (2024).
Official club post: "Creators Lab is Now Live" — my.club/myclub/post/1240495.

Stripchat side (for the cross-platform claim in guide 8): Stripchat Community Guidelines (advertising section), as stored at `stripchat-academy/support-center/4410728017553-stripchat-community-guidelines.md`.

Research-only (not cited, not to be cited in content): public creator forums and review sites surfaced recurring questions on payout arrival after "paid" status, verification/document approval, Digital Twin results, promotion, studio control and UK access. These shaped the target queries above; no third-party text, data or links belong in the guides.

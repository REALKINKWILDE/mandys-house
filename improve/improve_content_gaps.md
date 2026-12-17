# Content gaps and authority audit — mandys.house

**Date:** 17 December 2026
**Scope:** read-only audit of `/Users/stephenbull/Desktop/mhc` and the live site at https://mandys.house. No repository file was changed.
**Basis:** all 48 master guides in `cam-guides/`, `cam-guides/CONTENT-PLAN.md`, `cam-guides/README.md`, `.agents/skills/stripchat/SKILL.md`, the official snapshots `stripchat_help_2026-12-17.md` (309 Stripchat Help Centre articles) and `myclub_help_2026-12-17.md` (90 My.Club Help Centre articles), and ten batches of web searches run on 17 December 2026 (Appendix A).

**Item references.** Opportunities are numbered 01–29 in section 4 and referred to as "item NN" elsewhere.

**Shorthand used in source lines.** Every `support.stripchat.com` source is `https://support.stripchat.com/hc/en-us/articles/<id>`; every My.Club source is `https://help.my.club/hc/en-us/articles/<id>`. I give the article title and the id so the drafter can open the exact page. Names in the snapshots dated 17 December 2026, and feature values move — every table still needs its own checked date at draft time.

---

## 1. Method

The site has 48 guides (14 starter, 10 intermediate, 8 advanced, 10 My.Club, 6 safety), about 84,700 words of prose; the master files total 90,494 words including front matter, tables and captions. It has five `resources/` pages (glossary, first-week, FAQ, tip-menu templates, content ideas) and no interactive tool of any kind.

To test coverage rather than assume it, I ran three passes.

1. **Exact-name test.** For each model-facing feature the Stripchat Help Centre names, I searched all 48 bodies for that name. If the name never appears, a reader cannot learn the feature here. If it appears once or twice, the reader gets a sentence, not an explanation.
2. **Section test.** I read every H2 in every guide, and the paragraphs around every hit, to separate "mentioned" from "taught".
3. **Demand test.** For each candidate gap I searched the phrase a creator would type and recorded what ranks. I did not rank on volume; I ranked on the *shape* of the results: who already occupies the query, whether the answer needs official facts, and whether a guide site can beat them on accuracy and structure.

Limits: no signed-in dashboard, no Search Console or analytics data, so demand evidence is directional. Where a platform rule matters, I quote only the 17 December 2026 snapshot and say what still needs checking before publication.

---

## 2. Headline findings

1. **The curriculum is strong on strategy and nearly silent on features.** The 48 guides teach positioning, pricing, retention and business design well. But a creator who opens the site asking "how does Spy mode work" or "why does my Lovense keep disconnecting" finds nothing that answers it. The strategy layer assumes the feature layer exists. It does not.
2. **Fourteen exact feature names appear in zero of the 48 guides:** Lovense, Kiiroo, Wheel of Fortune, Battleship, Welcome Bot, Announcement Bot, Record Show, Flirting Mode, BDSM (category), VTuber, Halloween/Easter/Christmas/Valentine's (seasonal categories), King of the room, Who can chat, Message Translation. A further five appear once or twice with no explanation: Stream Specifics (1), Custom Tags (1), Knights (1 file, 4 uses), Spy mode (2), Personal Offers (3, never explained).
3. **Nothing on the site is a tool.** No calculator, no CSV, no downloadable worksheet. The biggest commercial-intent phrases in this niche are calculator-shaped: "how much do Stripchat models make", "how much is a Stripchat token", "how much do cam models make per hour". The guides include transparent formulas (`tokens × $0.05`) but never let the reader compute with them.
4. **Identity is covered as a marketing choice, not as a circumstance.** "male", "plus-size", "disabled" and "gender" never appear in any guide. The nearest thing is `starter/03-streaming-with-other-people`, which is about account mechanics for couples and guests, not about camming as a couple. Meanwhile the platform runs separate contests for Guys and for Trans, has a named route for the Trans category and a documented requirement for VTubers. A man, a trans woman, a wheelchair user or a 50-year-old has no page here that speaks to them directly.
5. **A competitor has built the exact layer this site lacks.** `flashmodelpay.com/help-centre/platforms/stripchat/` runs a cluster of feature explainers: spy mode, ticket shows, flirting mode, new model promotion, special categories, BDSM category, VTubers category, translate messages, goals and epic goals, categories, appeal. Several of those articles describe themselves as drawn from the Stripchat help centre. They are first on these queries because nobody editorially better has published them. This site already has the standards, the sources and the internal links to take that layer.
6. **Four guides are doing two or three jobs.** `myclub/05-myclub-earning-features` is 2,549 words covering eleven features. `myclub/08-myclub-promotion-referrals` is 2,864 words covering promotion, links, a personal page, campaigns, referrals and other creators. `starter/13-money-payouts-burnout` carries money, payouts, tax, disputes, burnout, boundaries and growth. `safety/online/02-doxxing-harassment-and-leaks` carries both harassment response and takedown. The skill's own rule is one job per page.
7. **Two pairs of guides teach the same ground.** `starter/05-equipment-tech-setup` and `intermediate/04-stream-production` both run camera → audio → light → OBS → phone → troubleshoot. `starter/07`, `intermediate/02` and `intermediate/03` all teach menu building and price setting. This is not fatal, but it dilutes the internal-link value of both pages and creates two places to update when a platform setting changes.
8. **The two highest-anxiety events have no home.** A blocked account and a leak or recording decision. The safety track handles leakage well (`safety/online/02`), but the mechanism that decides whether viewers can record at all — the Record Show switch, its price per minute, its 720p ceiling, the 40-minute daily cap on recording your own shows — is never named. The appeal route (email link for blocks, content rejections and category removals; Contact Support for warnings and document rejections) is never explained.
9. **The My.Club pathway is accurate but thin on craft.** Ten guides cover what My.Club is, connection, verification, importing, features, payouts, the Twin, promotion, rules and studios. Nothing covers what to post, in what order, at what cadence, with which post type — and My.Club's own post types have hard limits (a regular post takes up to 10 photos or videos; an album takes unlimited photos and no video; a teaser is public; a caption can be kept visible on a paid post). Lists, Media Storage folders marked "Media to Sell", and the Content Planner workflow appear only in passing.
10. **The site is well placed to win, and the gap is closing.** `camhustle.com/stripchat-guides/` runs a Stripchat directory with private shows, Lovense, ticket shows, rules and burnout pages. `safecamguide.com` has a private-shows page. `stchatmodels.com` covers the model side. `pseudoface.com` and `guidecamgirl.com` own the faceless vertical outright. None of them cite Stripchat's Help Centre with a checked date, none separates platform rule from recommendation, and none writes at A2–B1. That is the opening.

---

## 3. Coverage map

"Uses" counts the 48 guide bodies where the term appears; the verdict comes from the exact-name test run on 17 December 2026.

| Feature (official article) | Uses | Verdict |
| --- | ---: | --- |
| Tip Menu `4410727800977` | 21 | Taught well (starter 07, intermediate 02) |
| Private show `4410740312721` | 20 | Mentioned, never explained as a format |
| Exclusive Private `4410740151057` | 4 | Named only |
| Spy mode `4410734311441`, Spy show `4410740305809` | 2 | Named only; price band, 15-second rule, 7-day block all absent |
| Cam2Cam `4410727983121` | 2 | Named only; 8–250 tokens/min absent |
| Group show `4410740201745` | 8 | One-line mentions |
| Ticket show `4410727725457` | 5 | One-line mentions; 8–1,000 token range absent |
| Fan Club `4410727892625` | 18 | Taught (intermediate 08) |
| Goals / Topic | 20 | Taught (starter 07, intermediate 03); Epic Goal 6 uses, no section |
| Personal Offers `32545004774289` | 3 | Named only; purpose never explained |
| Wheel of Fortune `4410727882897` | 0 | Absent |
| Polls, Reactions, Battleship | 0 (Battleship) | Absent |
| Extensions: Welcome Bot, Tip Reaction Bot, Announcement Bot | 0 | Absent |
| Lovense `4410734259089`, `4410727711761`, `11335225813521`, `8969489884561` | 0 | Absent |
| Kiiroo `4410734300177` | 0 | Absent |
| Record Show (viewer recording) `4410740160785` | 0 | Absent; recording discussed only as a risk |
| Model recording `33839519850385` | 0 | Absent |
| Knights `4410727867537` | 1 file | Mentioned in advanced 03 only |
| King of the room `4410734421393` | 0 | Absent |
| Who can chat / hide grey / silence guests | 0 | Absent; blocked words covered (intermediate 05) |
| Stream Specifics `4410734287889` | 1 | Named only; 30-second video requirement absent |
| Flirting Mode `8290754598673` | 0 | Absent |
| BDSM category `17584544189969` | 0 | Absent |
| VTubers category `40462076360081` | 0 | Absent |
| Seasonal categories (Halloween, Easter, Christmas, Valentine's, Independence Day, Oktoberfest, World Tournament) | 0 | Absent |
| Message Translation `6709088572177` | 0 | Absent |
| Custom Tags `48255893485457` | 1 | Named only |
| Interests (profile tags) | 1 | Named as a profile field; searching by interest never explained |
| Gender change `53145958257937`, Trans listing `50620417187473` | 0 | Absent |
| Appeal `15413983450769` | 3 files | Named only; routes never explained |
| Delete model account `4410740242065` | 0 for the route | Absent as a task |
| DMCA Protection `15413653350417` | 3 | Well covered (safety online 02, starter 04, advanced 07) |
| Payout methods `4410727897873` | 1 file | Taught for My.Club (06); Stripchat methods live only in starter 13 prose |
| Chargebacks `4410727783569`, refunds `12809525558417` | 1 | Named only |
| Contests | 6 | Passing; 3-Hour and Monthly mechanics absent |
| New Model Promotion `39752852575121` | 4 | Taught (starter 06, 09, 10) |
| OBS `4410727731729`, Plasma `37851042194833`, mobile `33602991770129` | OBS 7 in 2 files; Plasma 0 | OBS partial; Plasma absent |
| Troubleshooting `33833133754385` | 0 | Absent as a diagnosis |

That table is the report's first conclusion. Of the 38 rows, 6 are taught (Tip Menu, Fan Club, goals and Topic, DMCA Protection, the new-model promotion, and My.Club payouts), 15 are named or touched in passing, and 17 are absent. The absent rows are not fringe: they include the four formats that produce most of the money (Spy, Cam2Cam, Group, Ticket), the recording switch (Record Show), the non-nude mode (Flirting Mode) and every special category.

---

## 4. Twenty-nine opportunities

Tier legend: **P0** = must-build, in the top ten (section 5). **P1** = build in the next wave. **P2** = backlog with a clear case. Effort: **S** = under half a day, 700–1,200 words or one template; **M** = 1–2 days, 1,400–2,000 words, or a small tool; **L** = 2–3 days, 2,200+ words or a tool with logic.

### A. The feature layer

#### 01 · Private, Exclusive Private, Spy and Cam2Cam: how the paid shows work
- **Type / format:** new guide, starter (belongs before the first broadcast). Concept, three reference tables, one decision table. Only the Spy-mode switch gets numbered steps.
- **Wins because:** "stripchat private show" and "stripchat spy mode" are the site's most commercial queries. Results today: `safecamguide.com/going-further/stripchat-private-show/`, `camhustle.com/how-to-do-private-shows-on-stripchat/`, `stchatmodels.com/stripchat-private-shows`, a WeCamgirls guide, and a Reddit thread. This site discusses private shows 20 times and explains the mechanics never. Official values the page can publish: Private 8–150 tokens per minute; Exclusive Private 8–150; Cam2Cam 8–250; Spy 4–60; spies watch 15 seconds free then pay; spies cannot chat; no spying on Cam2Cam or Exclusive Private; minimum duration protects the model's time; Private show rating becomes visible after 10 ratings from people who stayed at least 2 minutes, and 4–5 puts you in Best for Privates on a 6-month window; refunds run to 48 hours and a Private over 5 minutes is not fully refundable.
- **Target queries:** stripchat private show; stripchat exclusive private; stripchat spy mode; stripchat cam2cam; stripchat private show price per minute; stripchat private show rating; stripchat minimum duration.
- **Official sources:** What is Stripchat Private show? `4410740312721`; What is an Exclusive Private show? `4410740151057`; What is Stripchat c2c (Cam2Cam) show? `4410727983121`; What is Stripchat Spy mode and how to use it? `4410734311441`; What is the Spy show? `4410740305809`; What is minimum duration? `4410734303377`; What's Private show rating and how to get it? `5790081409681`; Tokens Refund Policy `12809525558417`.
- **Internal links:** `tokens-pricing-tip-menu`, `converting-viewers`, `advanced-pricing`, `offer-architecture`, `understanding-stripscore`, `lifecycle-conversion`.
- **Effort / impact / tier:** M / High / **P0**.

#### 02 · Group and Ticket shows: the paid room
- **Type / format:** new guide, starter or intermediate. How-to (3–7 steps) plus a worked comparison and a short risk section.
- **Wins because:** Group is pay-per-minute-per-viewer at a lower rate; Ticket is a fixed price from 8 to 1,000 tokens for the whole show; both can start instantly or after 5, 10 or 15 minutes, and the description and the number of ticket holders are visible. `camhustle.com/how-to-run-a-ticket-show-on-stripchat/`, `thecamcompass.com/stripchat-group-ticket-shows/` and a `stripchat.living` comparison all rank; the site has one line in three guides. A worked example the site can show honestly: 20 tickets at 60 tokens is 1,200 tokens, or USD 60 at the published model token value. Pair it with the group arithmetic so the reader can choose.
- **Target queries:** stripchat ticket show; stripchat group show; group vs ticket show; how much to charge for a ticket show.
- **Official sources:** How to start a Ticket show? `4410727725457`; How to start a Group Show `4410740201745`; What is the Tip Menu? `4410727800977` (for the expectation that accepted requests are performed).
- **Internal links:** `offer-architecture`, `advanced-pricing`, `first-broadcast`, item 01, `fanclub-recurring-revenue`.
- **Effort / impact / tier:** M / Medium-High / P1.

#### 03 · Flirting Mode: earning without nudity
- **Type / format:** new guide, starter. Concept, a rules table, a short "what changes in your room" list, one worked example.
- **Wins because:** Flirting Mode is Stripchat's own non-nude public mode: nudity and sexual activity are allowed only in Private, Group, Ticket and Spying shows, private messages, and profile, feed and custom-panel content; enable it at My Profile > Flirting Mode; broadcast quality must be at least 720p; interactive toys are allowed only if they are off camera and no sexual action is shown; the room appears in a Flirting category. That is a ready-made path for creators who do not want to be nude in public, and for anyone who wants to keep a civilian job. Demand evidence: `pseudoface.com` and `guidecamgirl.com` run faceless/non-nude verticals, `flashmodelpay.com` has a Flirting Mode page, and BCAMS covered the launch. This page also becomes the hub for the faceless and VTuber guides.
- **Target queries:** stripchat flirting mode; stripchat non nude; stripchat no nudity rules; stripchat faceless.
- **Official sources:** Flirting Mode Rules `8290754598673`; Background content guidelines `4410734150417`; What are Stream Specifics? `4410734287889`.
- **Internal links:** item 16 (faceless), item 24 (VTuber), `getting-discovered`, `persona-brand-positioning`, `offer-architecture`, `legal-privacy-safety`.
- **Effort / impact / tier:** M / High / P1.

#### 04 · The extension library: bots, wheels, polls, reactions and games
- **Type / format:** new guide, intermediate. Reference page: one short section and one table per extension, install steps only where the official article gives them.
- **Wins because:** the feature names are searched and nobody documents them editorially. Official: the Extensions tab of the broadcasting page holds the Welcome Bot (up to 6 custom messages, one per user type), the Tip Reaction Bot (a thank-you to tippers and to each new King), the Announcement Bot (scheduled reminders for the Tip Menu, toy, Private and Exclusive Private), the Wheel of Fortune (up to 3 wheels, 4–20 activities, a price per spin), Polls (optional price and duration), Reactions, and the Battleship game. Site coverage: zero. The page also earns internal links from every pricing and retention guide, because these are the tools that make a room feel alive on a quiet night.
- **Target queries:** stripchat wheel of fortune; stripchat announcement bot; stripchat extensions; stripchat polls; stripchat bots for models.
- **Official sources:** Basic Tour for Models `15436960188817` (Extensions section); Wheel of Fortune for models `4410727882897`; Reactions extension for models `4410734137873`.
- **Internal links:** `chat-moderation`, `converting-viewers`, `retention-community`, `advanced-pricing`, `tokens-pricing-tip-menu`.
- **Effort / impact / tier:** M / High / P1.

#### 05 · Personal Offers, Goals and Epic Goal: the three conversion features
- **Type / format:** new guide, intermediate, or a long section added to `starter/07`. Concept with three worked examples.
- **Wins because:** Personal Offers is the platform's own conversion tool: it targets grey viewers and offers a personalised discount on a first Private show. Goals can be queued up to five, and Epic Goal stays available offline, pays immediately, and counts only tokens sent from the Epic Goal panel. The site names Personal Offers eleven times across three guides and never explains what it does. `flashmodelpay.com` covers goals and Epic Goal; Personal Offers has no editorial coverage at all, which makes it a small uncontested win.
- **Target queries:** stripchat personal offers; stripchat epic goal; stripchat goal not working; how to set a goal on stripchat.
- **Official sources:** How to use Personal Offers `32545004774289`; What is Epic goal? `4410734429073`; What are Goal and Topic and how to set them up? `4410734367889`.
- **Internal links:** `tokens-pricing-tip-menu`, `offer-architecture`, `converting-viewers`, `lifecycle-conversion`, `advanced-pricing`.
- **Effort / impact / tier:** M / Medium / P2.

#### 06 · Contests: the 3-Hour Contest and the Monthly Contest
- **Type / format:** new guide, short. Reference plus a short "should you chase it" section.
- **Wins because:** the official article is precise and the site never states any of it: the 3-Hour Contest runs every three hours and ranks models on unique paying users and tokens earned in that window; offline tips and earnings from sold content do not count; it runs as three separate rankings — Girls and Couples, Guys, and Trans; the Monthly Contest is scored on StripPoints and pays up to USD 1,000; Stripchat says it gives away more than USD 76,000 a month. The separate Guys and Trans rankings are the fact a male or trans reader needs, which makes this page a natural link target from the identity guides. The site's journal already has two articles on contests, so this is consolidation, not duplication.
- **Target queries:** stripchat contest; stripchat 3 hour contest; stripchat monthly contest; how to win stripchat contest.
- **Official sources:** Model Contests (snapshot 17 December 2026); Wheel of Fortune for models `4410727882897` (to separate a paid wheel from a contest).
- **Internal links:** `understanding-stripscore`, `getting-discovered`, `money-payouts-burnout`, `data-experimentation-scale`, item 19, item 20.
- **Effort / impact / tier:** S / Medium / P2.

#### 07 · Recordings: when viewers record, and when you do
- **Type / format:** new guide, safety or starter. Decision table at the top ("do you want Record Show on?"), then the mechanics, then a privacy section.
- **Wins because:** this is the most-asked privacy question and the site answers it by accident. Official mechanics, none of which appear in any guide: Record Show is a switch in My Show Controls with a price per minute; recordings are capped at 720p; a camera icon marks users who are recording; the recording stops for everyone the moment a Private starts; neither you nor the viewer can download the file; on your side you can record public, Group, Ticket and Spy shows, 40 minutes per day in total, with a 24-hour countdown that starts at the first saved recording and 5.5 hours to decide whether to keep it; saved recordings can be trimmed, renamed, given a cover, sold, or uploaded to the Fan Club; a Private or Exclusive Private can be recorded only if you enable the option. `webcamschats.com/stripchat-recordings/` ranks by conflating the two very different things called "recordings". A page that separates them cleanly wins that query and supports the leak guide.
- **Target queries:** stripchat recordings; can viewers record on stripchat; stripchat record show; stripchat recording private shows; why can people record my stripchat.
- **Official sources:** How to allow users to record your public shows? `4410740160785`; How to record your public shows and edit recordings? `33839519850385`; How to take down my content that is used on other sites? `15413653350417`; Background content guidelines `4410734150417`.
- **Internal links:** `legal-privacy-safety`, `doxxing-harassment-and-leaks`, `fanclub-recurring-revenue`, `offer-architecture`, item 17 (takedown pack), item 01.
- **Effort / impact / tier:** M / High / **P0**.

#### 08 · Room controls: Knights, Kings, chat settings and words you never want typed
- **Type / format:** new short reference guide (or a resource page beside the glossary). Switch-by-switch table, then 3 scripts.
- **Wins because:** it is the page a creator needs at the moment something upsetting happens, and the site has nothing to send them to. Official: Knights are Ultimate subscribers the model chooses, able to mute for 24 hours; the King is the highest tipper in 12 hours, with a setting from 0 to 500 tokens that can be changed only while offline; chat can be limited to registered users with a verified email, users who have bought tokens, or everyone; grey users' messages can be hidden; guests can be silenced; Blocked Words & Phrases takes up to 300 words or phrases in any language and hides a message from everyone except its sender; mute and ban can be undone. `intermediate/05-chat-moderation` teaches hosting and covers the word filter, but never names Knights, the King setting, who can chat, hiding grey users or silencing guests.
- **Target queries:** stripchat knights; stripchat king of the room; stripchat hide grey users; stripchat block words; stripchat chat settings.
- **Official sources:** Knights `4410727867537`; Kings and top tippers in your room `4410734421393`; How to filter words and phrases in your chat `4410727680657`; Hiding Grey users' messages (snapshot); Silencing Guests (snapshot); How to ban or mute users (snapshot).
- **Internal links:** `chat-moderation`, `retention-community`, `legal-privacy-safety`, item 04.
- **Effort / impact / tier:** S / Medium-High / P1.

### B. Tech and operations

#### 09 · Troubleshooting decision tree: no picture, no sound, blurry, dropping
- **Type / format:** new guide, starter/intermediate. Symptom → 3 checks → fix tables; a five-minute pre-stream test; a "stop, do not keep restarting" rule.
- **Wins because:** the queries are high-volume and written in panic: "stripchat camera not working", "stripchat sound not working", "stripchat keeps disconnecting". `flashmodelpay.com/help-centre/platforms/stripchat/camera-microphone-not-working` is the kind of page that wins them, and it is a symptom list. The site's `intermediate/04` ends with "Quick fixes" but has no diagnosis; `starter/05` has "Quick troubleshooting". Official material exists for every branch: camera access denied; sound issues; webcam issues; fix common streaming problems; speedtest; low latency; broadcast resolution options; clearing browser cache and cookies; OBS stream key. A decision tree with named outcomes is a genuine improvement on every competitor page.
- **Target queries:** stripchat camera not working; stripchat sound not working; stripchat stream keeps buffering; stripchat low latency; stripchat pixelated stream.
- **Official sources:** Camera access denied error; How can I fix sound issues?; How to fix webcam issues; How to fix common streaming problems `33833133754385`; Stripchat speedtest: fix streaming issues; How to view a stream in low latency?; Broadcast Resolution options; Clear your browser of cache and cookies.
- **Internal links:** `equipment-tech-setup`, `stream-production`, item 10, `first-broadcast`.
- **Effort / impact / tier:** M / High / P1 (the strongest candidate to swap into the top ten if space appears).

#### 10 · Choose your encoder: OBS, Plasma or phone only
- **Type / format:** new guide, intermediate. Three routes compared in one table, then settings that are stated requirements rather than invented "best settings", then a migration section.
- **Wins because:** `stripchat obs settings` is crowded with pages that prescribe 1080p at 30 fps as if it were a rule; the site's own guidance is careful to separate requirement from recommendation, which is the differentiator. Official: OBS is free and cross-platform and the stream key guide covers download, setup and switching to external software; Plasma is Stripchat's own mobile app for 480–1080p at up to 60 fps, with background streaming and a built-in browser, needing iOS 18 and iPhone 12 or newer, or Android 10+; mobile broadcasting works in the browser over WebRTC with no app, the screen cannot be rotated once started, and Honor, ZTE and Huawei phones are unsupported. Mobile only and Plasma are absent from the site entirely.
- **Target queries:** stripchat obs settings; stripchat stream key; stripchat plasma streaming; stripchat mobile broadcast; stream from phone stripchat.
- **Official sources:** Stripchat OBS setup: stream key guide `4410727731729`; How to set up Plasma Streaming `37851042194833`; How to properly set up your mobile broadcasting `33602991770129`; Can I use my mobile device to broadcast? (snapshot).
- **Internal links:** `equipment-tech-setup`, `stream-production`, item 09, `first-broadcast`.
- **Effort / impact / tier:** M / Medium-High / P1.

### C. Money

#### 11 · The earnings calculator and rate worksheet (tool)
- **Type / format:** new tool page under `/resources/` or `/tools/`, plus a link block in five guides. One small script with a no-JS fallback (a rendered table of common values), because the site supports no-JS reading and dual themes.
- **Wins because:** there is no tool on the site, and the query shape is a tool: "how much is a stripchat token", "how much do stripchat models make", "cam model earnings calculator". Four or more competitors target the "how much" question with prose and no arithmetic (`cammodelplaybook.com/how-much-do-cam-models-make/`, `joincamora.com`, `camcashdaily.com`, `adultseo.company`). Inputs to offer: tokens to USD at the published 0.05 model value; a per-minute rate to an hourly figure; a goal total from a three-tier menu; a month from hours and average hourly; the inverse ("what has to sell for USD 500 this week"). Every output labelled illustrative, with the token value named as Stripchat's published figure, not a take-home amount or a forecast. Second deliverable: a one-page rate worksheet that walks through minimum duration — what a 10-minute minimum at 12 tokens per minute guarantees — because that is the one pricing decision with a hard number behind it.
- **Target queries:** stripchat token calculator; how much is a stripchat token; how much do stripchat models make; cam model earnings calculator; stripchat tokens to usd.
- **Official sources:** How much is a Stripchat token price: value and cost for models `4410734353553`; How much do Stripchat models make: earnings per hour `5790317503889`; How much does Stripchat pay: payout percentage explained `4410727786769`; What is minimum duration? `4410734303377`.
- **Internal links:** `tokens-pricing-tip-menu`, `advanced-pricing`, `money-payouts-burnout`, `financial-management`, `data-experimentation-scale`; link the tool back from `understanding-stripscore`.
- **Effort / impact / tier:** M / High / **P0**.

#### 12 · Payout methods: the field-by-field reference
- **Type / format:** new reference guide (or a resource page). One table with a checked date, one section per method for the fields, one "missing payment" decision list.
- **Wins because:** the numbers are what people search and argue about, and the site's stripchat payout detail lives only in prose in `starter/13` and in the My.Club guide. Official as at 17 December 2026: payouts every Tuesday, except International Wire which is every other Tuesday; minimums Yoursafe none, Paxum USD 5, Local Wires/PandaBlue USD 5, Cosmo Payment USD 20, crypto USD 50, EUR Wire (SEPA) USD 50, Visa card USD 50, ACH/Direct Payments USD 100, International Wire USD 500; delivery instant for Paxum, Cosmo and Yoursafe, hours for crypto, 2–10 business days for SEPA, ACH and local wires; a change made on Monday or Tuesday cancels that week's payout. Then the field guides (ACH, SEPA, international wire, local wires), what appears on a bank statement, and reissuing. Framed as volatile, with a checked date and a link to the live article — the same treatment My.Club 06 already gives My.Club.
- **Target queries:** stripchat payout methods; stripchat minimum payout; stripchat payout not received; stripchat paxum setup; stripchat ach payment; stripchat payout schedule.
- **Official sources:** Stripchat payment methods and options `4410727897873`; How to fill in fields for ACH/Direct Payments, EUR Wire Transfer (SEPA), International Wire Transfer, Local Wires/PandaBlue (snapshot); Setting up Paxum as your payout method; Payout timing by providers; Common payout & withdrawal issues; What will appear on my bank/credit card statement?; How to download your payout report.
- **Internal links:** `money-payouts-burnout`, `financial-management`, `legal-tax-compliance`, `myclub-payouts-fees`.
- **Effort / impact / tier:** M / High / P1.

#### 13 · Chargebacks, refunds and the show that goes wrong
- **Type / format:** new short guide. Rules table, then what a model can do inside a show, then the evidence habit.
- **Wins because:** the official position is clearer than most people think and unknown to most readers: Stripchat says a model is 100% protected from chargebacks, and reserves the right to deduct tokens in two cases only — fraudulent activity, and a user complaint about an unsatisfactory show after an investigation. Refunds need a complaint within 48 hours; there is no full refund for a Private or Exclusive Private longer than 5 minutes; spying is not covered by the refund policy; the user's route is to leave and rate low. `velvetlive.io/answers/stripchat-chargebacks` exists; the site mentions chargebacks once. Pairs directly with item 01.
- **Target queries:** stripchat chargeback; stripchat refund private show; can stripchat tips be charged back; stripchat unsatisfactory show.
- **Official sources:** Chargeback protection `4410727783569`; Tokens Refund Policy `12809525558417`; I had an unsatisfactory Private or Exclusive private show (snapshot); Refunding tokens to viewers (snapshot).
- **Internal links:** `money-payouts-burnout`, `converting-viewers`, item 01, `understanding-stripscore`.
- **Effort / impact / tier:** S / Medium / P2.

#### 14 · The record-keeping pack: two CSV templates
- **Type / format:** two downloadable CSVs under `/resources/` — a weekly scoreboard (date, hours, tokens, show types, new payers, Fan Club count, notes) and an annual income and expense sheet (payouts by date and method, fees, equipment, software, subscriptions, mileage). Both with a plain-English "how to use this" page.
- **Wins because:** `intermediate/07` says "build one spreadsheet" and `intermediate/10` says "keep records an accountant can read", and the site never gives the reader either. A schema the reader can open in any spreadsheet app costs almost nothing, has no third-party links, and turns two of the site's best guides into something usable. Tax queries are a large cluster owned by generalists (`camcashgrl.com/blog/cam-model-taxes`, `wecamgirls.com/articles/us-tax-guide-for-cam-models`, `workmade.com`) with no platform-specific record structure; this does not compete with them on tax advice, it feeds them.
- **Target queries:** cam model income tracker; cam model spreadsheet; what records should a cam model keep; stripchat earnings report.
- **Official sources:** Earning statistics page; How to download your payout report; Filing tax returns; How much do Stripchat models make: earnings per hour.
- **Internal links:** `analytics-experimentation`, `financial-management`, `money-payouts-burnout`, `legal-tax-compliance`, item 11.
- **Effort / impact / tier:** S / Medium / P2.

### D. Safety and legal

#### 15 · Blocked, rejected or warned: what to do
- **Type / format:** new guide, safety/online (stage 2) or starter. Symptom → first hour → evidence → appeal → while you wait → prevention. Short, with a checklist the reader can follow while upset.
- **Wins because:** the demand is real and distressed: `flashmodelpay.com/help-centre/platforms/stripchat/submit-an-appeal`, `stchatindia.com/stripchat-account-suspended`, `outseeker.net/blog/stripchat-unban-guide`, plus recurring Reddit suspension threads. Official: an email notification with a link to appeal arrives for temporary or permanent blocks, content rejections, removal from categories such as BDSM or Flirting mode, and failed reports; warnings and document rejections go through Contact Support instead; manual document review is within 24 hours; a model cannot hold an independent and a studio account at once, and verifying a new account automatically rejects the previous active one — which is the mistake most likely to turn a temporary block into a permanent one. The site mentions "appeal" in three files and explains nothing.
- **Target queries:** stripchat account blocked; stripchat appeal; stripchat suspended model account; stripchat documents rejected; how to get unbanned on stripchat.
- **Official sources:** How to submit an appeal `15413983450769`; What to do in case of rejected documents; Why is my model account blocked?; Why is a model's account disabled?; Working in a studio and as an individual model at the same time; How to delete my model account? `4410740242065`.
- **Internal links:** `signup-verification-security`, `legal-privacy-safety`, item 18, `legal-tax-compliance`.
- **Effort / impact / tier:** M / High / **P0**.

#### 16 · Streaming without showing your face
- **Type / format:** new guide, safety. Concept and options table (mask or crop, avatar, non-nude mode), then the identifying details people forget, then limits.
- **Wins because:** faceless is a whole competitor vertical (`pseudoface.com`, `guidecamgirl.com/en/guides/camgirl-without-showing-your-face/`) and a repeated question in creator forums. The official anchors exist: the VTubers category requires an animated 2D or 3D avatar with facial and motion tracking, a stream-specific video that shows you before and after switching the avatar on, and facial verification on request; Flirting Mode sets a 720p floor and keeps nudity out of public; the country flag comes from the identity document and can be hidden but not changed; Banned Countries can block regions, though a VPN defeats it; DMCA Protection handles content on other sites. Two rules for the drafter: verify the current wording of Rules for Models on what must be visible before saying any framing is allowed, and state plainly that no setting guarantees anonymity — the skill forbids implying otherwise.
- **Target queries:** stripchat without showing face; stripchat faceless; stripchat mask; stripchat vtuber; cam model hide identity.
- **Official sources:** VTubers Category Streaming Rules `40462076360081`; Flirting Mode Rules `8290754598673`; Country display `4410734363153`; GEO blocking `4410734359953`; How to take down my content that is used on other sites? `15413653350417`; How to auto-translate messages in public and private chats? `6709088572177`.
- **Internal links:** `legal-privacy-safety`, `accounts-devices-trail`, item 23, item 03, item 24, `opsec-as-a-system`.
- **Effort / impact / tier:** M / High / **P0**.

#### 17 · Someone is using your content: the takedown pack (template)
- **Type / format:** a template pack under `/resources/` beside the tip-menu templates: a takedown request with the fields a host or platform will ask for, an evidence log, the DMCA Protection checklist, and a short message for regulars if a show has leaked. Linked from the guide that owns the task, not a new guide.
- **Wins because:** `safety/online/02-doxxing-harassment-and-leaks` already covers the first 48 hours well and names the DMCA Protection field; what it lacks is something to send. Official: DMCA Protection is a field at the bottom of Settings and Privacy where the model files a request listing the infringed URLs. Constraint to design around: the official article also links Google's copyright removal form, which is a third-party link and banned from our content — so the pack describes the option in words and points at the official article rather than reproducing the link.
- **Target queries:** stripchat dmca; remove my cam content; leaked cam show what to do; stripchat content stolen.
- **Official sources:** How to take down my content that is used on other sites? `15413653350417`; Someone is harassing me, what should I do?; Reporting and Internal Complaint-Handling System.
- **Internal links:** `doxxing-harassment-and-leaks`, `legal-privacy-safety`, `opsec-as-a-system`, item 07.
- **Effort / impact / tier:** S / Medium / P1.

#### 18 · Deleting, pausing or leaving
- **Type / format:** new guide, short, with a checklist that runs in a safe order.
- **Wins because:** the queries are consumer-size and the results are written for viewers, not performers: `webcamschats.com/stripchat-support/`, `datesheriff.com/guides/cancel-stripchat/`, `yourdigitalrights.org/d/stripchat.com`, and Reddit threads about deleted accounts. Official: delete from Settings and Privacy > Delete My Account and the account goes immediately; an account attached to a studio must be deleted by the studio, and support cannot delete a studio account; payout settings, reports and documents sit elsewhere; My.Club has its own deletion route. The performer's version of this page is a trust asset: get the payout report, take the records, request takedowns, tell regulars if you want to, and know what stays online. The site's `advanced/08` has "Plan for transitions" as a paragraph and no procedure.
- **Target queries:** how to delete stripchat account; delete stripchat model account; stripchat account deactivation; leaving camming; pause stripchat account.
- **Official sources:** How to delete my model account? `4410740242065`; How to delete my studio account?; How to detach my model account from a Studio?; Deleting Non-Account Holder documents on Model accounts; How to download your payout report; How to delete my account? (My.Club `16988422684049`).
- **Internal links:** `money-payouts-burnout`, `longevity-sustainability`, `studio-agency-operations`, `myclub-studio-agency`, `myclub-rules-privacy`.
- **Effort / impact / tier:** S / Medium-High / P1.

### E. Identity and access

#### 19 · Male performers on Stripchat
- **Type / format:** new guide, intermediate. Positioning and expectations first, then pricing and menu shape, then the category and contest mechanics, then privacy and safety, then a month-one plan. No stereotypes, no invented income figures.
- **Wins because:** "male" appears in zero of the 48 guides, while "Guys" is a top-level section of the platform, a separate contest ranking and a separate filter. Official facts that matter to a man: gender on the account decides the section, and only Support can change it, with a certificate required only to move between Girls and Guys; the 3-Hour Contest ranks Guys separately; tags and custom tags carry the fetish and audience signals; the same new-model promotion applies (up to 30 days or 80 streaming hours, ending at whichever comes first). Demand evidence is real but thinner than the women's market, which is exactly why the page can own it: `cam101.com` sells a paid course on it, `online-webcam.net` has a general guide, and there is no free, sourced, well-structured page. This is the most valuable identity page on the list.
- **Target queries:** male cam model tips; how to start camming as a man; stripchat guys category; gay cam model advice; male webcam model earnings.
- **Official sources:** How can I change my gender? `53145958257937`; Model Contests (snapshot); What is a promo period for new models? `39752852575121`; Categories and how to appear in them `5757641018513`; Custom Tags: How to Use Them `48255893485457`; How to get more traffic and become a successful Model.
- **Internal links:** `persona-brand-positioning`, `getting-discovered`, `tokens-pricing-tip-menu`, `build-your-profile`, item 06, item 23, item 16.
- **Effort / impact / tier:** M / High / **P0**.

#### 20 · Trans performers: the category, the documents and changing your listing
- **Type / format:** new guide, short, low on words and high on certainty. A table of "what you selected → what happens → what to ask for".
- **Wins because:** the official answer is simple and the community is afraid of it. Selecting Trans during verification lists the profile in the Trans category automatically; if another gender was selected at registration, Support changes it; only Support can change gender; a gender change certificate is requested only to move between Girls and Guys, and moving to Trans needs no extra documents. Reddit threads show both the fear ("categorised me as male") and the worry about not having legally transitioned. Trans also has its own contest ranking, which nobody tells them. No guide on the site mentions gender at all.
- **Target queries:** stripchat trans category; stripchat trans model; how to change gender on stripchat; stripchat trans category how to get listed.
- **Official sources:** How do I get listed in the Trans category? `50620417187473`; How can I change my gender? `53145958257937`; Model Contests (snapshot); Categories and how to appear in them `5757641018513`.
- **Internal links:** `signup-verification-security`, `persona-brand-positioning`, `getting-discovered`, item 06, item 19.
- **Effort / impact / tier:** S / Medium-High / P1.

#### 21 · Camming as a couple: the show, the money, the boundaries
- **Type / format:** new guide, intermediate, after `starter/03` is trimmed to account mechanics. Concept plus a money-split worksheet section and a pre-agreement checklist.
- **Wins because:** the site has the mechanics of a couple account (up to six registered people, whom to add, Current Show Persons before every stream, the Account Holder cannot be swapped) and nothing about the work. The platform treats couples as a first-class group: Girls and Couples is its own 3-Hour Contest ranking. Competitor coverage is lifestyle journalism (`cosmopolitan.com/uk/love-sex/...`, `them.us`), not practical guidance, so a page on pricing as a pair, who gets paid and how a split is agreed, what happens when one person is tired, and what happens to the account when the relationship changes would be unique. Money-split guidance must be general information only, with a pointer to local advice.
- **Target queries:** camming as a couple; couple cam show tips; stripchat couples category; cam couple earnings split.
- **Official sources:** What is a Studio account? `4410728040337` (account holder principle); Basic Tour for Models `15436960188817` (up to 6 people, add another person); How to add a second Model to the account; Model Contests (Girls and Couples ranking); Current Show Persons (Basic Tour).
- **Internal links:** `streaming-with-other-people`, `collaborations-cross-promo`, `offer-architecture`, `retention-community`, `collaborating-in-person`.
- **Effort / impact / tier:** M / Medium-High / P1.

#### 22 · Disabled performers
- **Type / format:** new guide, intermediate. Setup and pacing first, then boundaries and scripts, then which platform routes help. Prose, no medical claims, no inspiration framing.
- **Wins because:** nothing credible exists — a podcast episode, one magazine profile, one forum thread from a Deaf model asking how to grow a room. The site can be the first plain, practical page, and its privacy-first positioning makes it a natural home. The official sources are the enabling features rather than disability-specific: Flirting Mode, the VTubers category, interactive toys, recording, chat settings, transcription isn't a platform feature so do not imply it is. What the page can legitimately give: camera and seating setups that work from a chair, hands-free toy options and what each needs, typed-and-narrated patterns for people who speak slowly or not at all, and scripts for the personal questions viewers ask. Any general safety or access help must be marked as our advice, not platform policy.
- **Target queries:** disabled cam model; camming with a disability; wheelchair cam model; deaf cam model tips; cam model chronic illness.
- **Official sources:** Flirting Mode Rules `8290754598673`; VTubers Category Streaming Rules `40462076360081`; How to set up Lovense on mobile `4410727711761`; What is the Broadcast Schedule?; Knights `4410727867537`.
- **Internal links:** `equipment-tech-setup`, `stream-production`, `chat-moderation`, item 03, item 24, `longevity-sustainability`.
- **Effort / impact / tier:** M / Medium / P2.

#### 23 · Age, body type and the filters viewers actually use
- **Type / format:** new short guide, intermediate. Table of "field → who sets it → can you change it", then how to use the parts you control.
- **Wins because:** the platform's discovery surface is a set of fixed fields and a set of free ones, and the site never separates them. Official: fixed categories come from identity documents (country, and language such as "English Speaking"); the country flag can be hidden but not changed; body type is a profile field; gender decides the main section and changes only through Support; viewers can search by interest; Custom Tags are entered before going live and describe the show's theme; tags can be edited before the stream. Meanwhile "plus size cam model" pulls Reddit threads and an OTR Models guide, and "older cam model" has almost nothing but generalist listicles. This is where older and plus-size performers get practical, unsentimental positioning advice without being told to compete on the default.
- **Target queries:** plus size cam model tips; older cam model; mature cam model advice; stripchat body type; stripchat tags for models; stripchat interests.
- **Official sources:** Categories and how to appear in them `5757641018513`; Country display `4410734363153`; Adding your interests to your profile (snapshot); Custom Tags: How to Use Them `48255893485457`; How do I get listed in the Trans category? `50620417187473`.
- **Internal links:** `build-your-profile`, `getting-discovered`, `persona-brand-positioning`, item 19, item 20.
- **Effort / impact / tier:** S / Medium / P2.

#### 24 · VTubers: streaming with an avatar
- **Type / format:** new guide, intermediate. Requirements, then how the show differs, then a small setup ladder (what you need on day one), then what gets a submission rejected.
- **Wins because:** the category is defined in detail and nothing on the site mentions it. Official: a 2D or 3D animated avatar; facial and motion tracking; a distinct personality, voice or story; a themed background; and a short stream-specific video that shows you without the character and then turns it on — still images and static overlays are rejected; the avatar must be active; streaming without the character in this category is prohibited; facial verification can be requested at any time; Community Guidelines apply. `flashmodelpay.com/help-centre/platforms/stripchat/vtubers-category` is the only editorial page on it. It also gives the faceless guide a legitimate answer for readers who want no face at all.
- **Target queries:** stripchat vtuber; vtuber category stripchat; how to stream as a vtuber on stripchat; vtuber cam site.
- **Official sources:** VTubers Category Streaming Rules `40462076360081`; What are Stream Specifics? `4410734287889`; Background content guidelines `4410734150417`.
- **Internal links:** item 16, item 03, item 27, `persona-brand-positioning`, `stream-production`.
- **Effort / impact / tier:** S / Medium / P2.

#### 25 · The BDSM category and its four qualifying routes
- **Type / format:** new short guide. The four routes as a table, the application steps, common rejection reasons.
- **Wins because:** the rule is exact and unforgiving: qualify by dungeon setup (equipment visible and central, dark lighting), BDSM outfit (latex, leather, PVC, dominant costume), at least two clearly visible BDSM items worn or in use, or a BDSM-themed room with at least two elements and red or violet lighting; apply through Stream Specifics with a 30-second sample video. Site coverage: zero. It also belongs with the seasonal categories page as the family of "special categories you apply for".
- **Target queries:** stripchat bdsm category; stripchat bdsm rules; stripchat special categories; how to get in bdsm category stripchat.
- **Official sources:** BDSM category streaming rules `17584544189969`; What are Stream Specifics? `4410734287889`; Removal from categories appeal route `15413983450769`.
- **Internal links:** item 27, item 03, item 16, `persona-brand-positioning`, `legal-privacy-safety`.
- **Effort / impact / tier:** S / Medium / P2.

### F. International reach

#### 26 · Viewers who speak another language
- **Type / format:** new guide, starter. Settings steps, then what the feature cannot do, then a phrase pack (10 scripts in short English), then a profile-writing section that survives machine translation.
- **Wins because:** this is the one gap that matches the site's own reason for existing. The feature exists and is unknown: Settings and Privacy > Message Translation, pick the language, then tap the symbol beside a message; the translation works one way — you can translate what viewers write, they cannot translate what you write. Language is also a fixed category taken from documents, so a Spanish-speaking model is filed as "Spanish Speaking" whether she likes it or not. Site coverage: zero; a single competitor page exists (`flashmodelpay.com/help-centre/platforms/stripchat/translate-messages`). No competitor writes a guide for the reader whose first language is not English. The scripts should stay inside the site's A2–B1 voice and model the same rules: say which obligation is a platform rule, keep sentences to 12–15 words, name the thing instead of saying "it".
- **Target queries:** stripchat translate chat; stripchat auto translate; cam model english not first language; stripchat language category; how to talk to viewers in their language.
- **Official sources:** How to auto-translate messages in public and private chats? `6709088572177`; How to change the language on Stripchat?; Categories and how to appear in them `5757641018513`; Country display `4410734363153`.
- **Internal links:** `chat-moderation`, `getting-discovered`, `build-your-profile`, `legal-privacy-safety`, `first-broadcast`.
- **Effort / impact / tier:** S–M / High / **P0**.

### G. Discovery and calendar

#### 27 · Special and seasonal categories: the calendar
- **Type / format:** new guide, intermediate, with a 12-month table and application steps. Designed to be re-checked every quarter, with a visible checked date.
- **Wins because:** this is the one reliable, repeatable traffic event on the platform and the site has nothing. Official: seasonal categories (Halloween, Easter Celebration, Valentine's Day, Christmas, Independence Day, Oktoberfest, World Tournament, and others as announced) get main-page placement under "Specials" and a special promotion; entry is through Broadcast page > My Details > Stream Specifics; the sample video must be MP4, MOV or MPEG, H.264, with sound, at least 30 seconds, 1.5–2 GB maximum, and it must show how the themed show will look; approval arrives by private message. Stream Specifics is named once on the whole site. A page with a month-by-month table ("event → what to prepare → when to apply → what appears on the main page") is the kind of asset that gets bookmarked and re-shared every season. Pair it with a short section on how to run the themed night itself, and an honest note that the calendar is set by Stripchat and changes.
- **Target queries:** stripchat halloween category; stripchat christmas category; stripchat special categories; stripchat stream specifics; how to get on stripchat main page.
- **Official sources:** What are Stream Specifics? `4410734287889`; Halloween category `15028068465809`; Easter Celebration Category `44355635437457`; Valentine's Day category; Christmas category; Independence Day category; Oktoberfest Party category; World Tournament Category (all in the 17 December snapshot).
- **Internal links:** `getting-discovered`, `understanding-stripscore`, `content-social-funnel`, `brand-content-scale`, item 03, item 24, item 25.
- **Effort / impact / tier:** M / High / **P0**.

### H. My.Club

#### 28 · The My.Club posting playbook, with a 30-day calendar
- **Type / format:** new guide, My.Club pathway, plus a calendar template under `/resources/`. Post-type table, weekly rhythm, pricing logic, then the calendar.
- **Wins because:** My.Club is half the site's mission and the pathway has no craft page. Official post mechanics that a playbook can build on: a regular post takes up to 10 photos and/or videos, an album post takes unlimited photos and no videos; teaser posts are visible to anyone including people who are not registered, which makes them the conversion surface; a paid post can keep its caption visible to everyone; posts, stories and mass messages can all be scheduled and seen together in Content Planner; Lists hold smart segments (All fans, Followers, Ex-members) and custom ones, which is how a mass message gets targeted; Media Storage folders can be labelled "Media to Sell" for the Twin; before documents are approved a club can create only 5 posts, visible only to the creator. Competitors publish listicles (`my.club/blog/how-to-get-fans-on-my-club-5-ways-to-promote-your-my-club-account/`) and a link hub (`my.club/guide`); nobody publishes a cadence with a calendar.
- **Target queries:** my.club posting schedule; what to post on my.club; my.club tips for creators; my.club teaser post; my.club content planner.
- **Official sources:** How to create a post? `4405384603537`; What is the difference between a regular post and an album post? `4405384753553`; What are Teaser Posts and why do I need them? `16984587015185`; How do I schedule my posts? `16985023542545`; How to schedule stories? `15028722465425`; How to schedule a mass message? `15029518989201`; What is Content Planner and how to use it? `16992446409873`; What are lists and how do they work? `10655731348625`; What is Media Storage and how to use it? `16992135458321`; I can't make any more posts. Why? `4405384659473`; How do I keep a post's caption always visible? `10879201028369`.
- **Internal links:** `myclub-earning-features`, `myclub-promotion-referrals`, `myclub-import-content`, `myclub-verification-setup`, `myclub-digital-twin`, item 29.
- **Effort / impact / tier:** M / High / **P0**.

#### 29 · My.Club creator-to-creator: calls, sharing, tagging and referrals
- **Type / format:** a section-set added when `myclub/08` is split (see section 6), not a new guide at first. Promote to a guide only if it grows past 1,200 words.
- **Wins because:** My.Club has a creator layer the pathway only grazes: you can video call another creator with minute packs if they enable it; you can send photos to another creator, only photos, and only if they have switched the feature on; tagging and mentioning other creators is a discovery route; the Referral Program is its own programme; competitions and campaigns run inside the platform. Site coverage today is four mentions of "Personal Page" and three of "hashtag" in `myclub/08`, and "Lists" twice in `myclub/05`. Official sources: Can I (video) call creators? `18986464529809`; How do I share my photos / videos with a creator? `4405385173009`; How can I promote my account by mentioning/tagging other creators?; Is there a Referral Program?; How do I claim my prize if I win a competition?
- **Target queries:** my.club collaborations; my.club referral program; my.club creator features; my.club mentions.
- **Official sources:** as above.
- **Internal links:** `myclub-promotion-referrals`, `myclub-earning-features`, `myclub-rules-privacy`, `collaborations-cross-promo`.
- **Effort / impact / tier:** S / Medium / P2.

---

## 5. The top ten must-build

| Rank | Item | Why first |
| --- | --- | --- |
| 1 | 01 Private, Exclusive Private, Spy, Cam2Cam | The platform's money page, four competitor pages deep, zero explanation on this site |
| 2 | 07 Recordings: viewer recording and your own | The privacy decision every creator faces; the settings are official, specific and unpublished here |
| 3 | 15 Blocked, rejected or warned | Distress demand, clear official routes, and the one mistake (a second account) that makes it permanent |
| 4 | 16 Streaming without showing your face | A rival vertical with two dedicated sites; official anchors already exist |
| 5 | 19 Male performers | Zero coverage of half the platform's performers; separate category and contest |
| 6 | 26 Viewers who speak another language | The site's founding reason; the feature is one setting and nobody explains it |
| 7 | 27 Special and seasonal categories | A repeatable annual traffic event with a documented application nobody documents |
| 8 | 11 The earnings calculator | No tools exist; the biggest queries are calculator-shaped |
| 9 | 28 My.Club posting playbook + calendar | The My.Club pathway's missing craft page, built on exact official post mechanics |
| 10 | 09 Troubleshooting decision tree | High-volume panic queries; a diagnosis beats a fix list |

Next five, in order: 02 Group and Ticket shows; 12 Payout methods reference; 08 Room controls; 04 Extension library; 03 Flirting Mode. If the parent wants the extension page in the ten instead of troubleshooting, that is a defensible swap: 04 is the more original page, 09 is the more searched one. My recommendation is to keep 09 in the ten and publish 04 in the same two weeks, because the extension page is the cheapest M on the list.

---

## 6. Changes to existing guides

### Split

| Guide | Problem | Split into |
| --- | --- | --- |
| `myclub/05-myclub-earning-features` (2,549 w, 11 features, 18 H2s) | Eleven features in one page: memberships, prices, bundles, posts, tips, Request Menu, messages, mass messages, Dream goals, video calls, stories, Content Planner | (a) "What members pay for: memberships, bundles and posts"; (b) "Tips, requests, messages, calls and goals". Digital Twin already has its own guide and should leave both |
| `myclub/08-myclub-promotion-referrals` (2,864 w, longest in the set) | Promotion, links, trial links, teasers, Discover, X, personal page, campaigns, referrals, other creators, expectations, weekly routine | (a) "Promoting your club: links, teasers and Discover"; (b) "Referrals, mentions and other creators" — which is where item 29 lives |
| `starter/13-money-payouts-burnout` (1,609 w, 13 H2s) | Money, payouts, tax, disputes, burnout, boundaries and growth on one page | (a) money, payouts and tax, pointing to the new payout reference and record pack; (b) burnout, which merges into `advanced/08-longevity-sustainability` |
| `safety/online/02-doxxing-harassment-and-leaks` | Carries both the first 48 hours and the takedown mechanics | Keep as is, but hand the mechanics to the takedown pack (item 17) and link, so there is one canonical takedown process |

### Merge or de-duplicate

- **`starter/05` and `intermediate/04`.** Both run camera, audio, light, OBS, phone and quick fixes. Cut: starter becomes "what you need and the minimum that works" (buy, borrow, or use a phone), intermediate becomes craft (framing, tone, colour, reliability). Move the resolution-and-bitrate table into the new encoder guide (item 10) and link from both. This removes a duplicated table and gives one owner to every volatile technical number.
- **`starter/07`, `intermediate/02`, `intermediate/03`.** Starter 07 currently carries H2s for "Private, group, and ticket shows" and "Fan Club" that duplicate the dedicated guides. Replace both with one-line links. The new paid-shows guide (item 01) then owns the format mechanics; 02 and 03 own the ladder and the tests.
- **`starter/04` and the safety track.** Starter 04 repeats material owned by `safety/online/01`, `02`, `03` and `in-person/01`. Recast starter 04 as a six-point orientation with a "go deeper" table into the safety track, and move the recording paragraph into item 07.
- **`intermediate/09` and `safety/in-person/02`.** Both carry verification-before-you-meet material. Give verification to the safety guide (it is a safety job) and keep promotion and measurement in intermediate 09.

### Retire

Nothing needs to be retired outright — the set has no dead weight and every guide is cited somewhere. Two sections should be deleted rather than kept: "Private, group, and ticket shows" in `starter/07` and "Quick fixes" in `intermediate/04`, once items 01 and 09 exist. Deleting them is the point: the site's weakness is not thin coverage of a topic, it is three shallow mentions instead of one good page.

### Rewrite (by priority)

1. `starter/03-streaming-with-other-people` → retitle to the account mechanics only ("Couples and guests: who can appear, and how accounts work"), remove performance advice, point to item 21.
2. `starter/06-build-your-profile` → add one section covering Interests, Custom Tags and Stream Specifics, with links; these are the three discovery switches it does not mention.
3. `starter/10-getting-discovered` → replace the passing Stream Specifics mention with a pointer to item 27, and expand the "Choose tags and categories honestly" section with the fixed-versus-free distinction from item 23.
4. `intermediate/05-chat-moderation` → add a two-paragraph pointer to room controls (item 08) and keep the scripts where they are.
5. `advanced/08-longevity-sustainability` → absorb the burnout half of starter 13, then delete the money paragraphs that `intermediate/10` owns.
6. `myclub/06-myclub-payouts-fees` → add a cross-link to item 12 that states clearly that the two platforms' minimums, methods and schedules are separate, because readers will assume they match.

### Implementation notes (verified in the build)

- **New guides must go in one of the five existing directories.** `migrate.py` accepts `cam-guides/<level>/NN-slug.md`, `cam-guides/safety/<online|in-person>/NN-slug.md` and `cam-guides/myclub/NN-slug.md`; anything else is rejected by `npm run content:check`. There is no "features" bucket, so feature guides belong in starter or intermediate. A third safety pathway (for identity or legal guides) would need a validator and layout change, which is why items 16, 17 and 18 are mapped to `safety/online`.
- **Inserting a guide means renumbering, and renumbering is safe.** The slug is the filename minus its numeric prefix (`migrate.py` lines 223, 252, 350, 414) and the permalink is built from the slug, so `08-first-broadcast.md` becomes `09-first-broadcast.md` without changing `/guides/starter/first-broadcast/`. Keep the descriptive part of every filename and the URLs survive. Order numbers must stay contiguous from 1 within each level.
- **Each new guide needs** `title`, a 110–165 character `description`, a non-empty `related:` list of existing slugs, and a `date:`; the body starts with one H1; no unknown front-matter keys.
- **New tools and templates** belong under `mandys-house/resources/<slug>/` with `permalink: /resources/<slug>/`, and need a card on the resources index to be discoverable. The tip-menu template page is the model to copy, including its "Check that figure before you publish anything" line.
- **No third-party links.** This bites in four of the recommended pages and needs to be designed in from the brief, not fixed at review: Lovense and Kiiroo (device-maker sites and app stores — name the product, describe the official steps, link the Stripchat article that links out); OBS and Plasma (obsproject.com and the app stores); the Google copyright removal form that the DMCA article points to (describe it, point to the article). The skill's rule about not presenting brand recommendations as necessary also applies to the Lovense guide.

---

## 7. Sequence

**Weeks 1–2 (P0, money and fear).** Items 01 and 07. Insert both into starter (01 as the guide before first broadcast), renumber, add `related` links from `tokens-pricing-tip-menu` and `legal-privacy-safety`. Add the "Record Show" decision table as the page's top block so it can be answered in ten seconds.

**Weeks 3–4 (P0, access).** Items 15 and 16. Both sit in `safety/online`; both need one hard editorial check before drafting — the exact current wording of Rules for Models for what must be visible, and the appeal email's exact list of eligible actions.

**Weeks 5–6 (P0, who the site is for).** Items 19, 20, 26. Three identity or access pages; 20 and 26 are short and can ship in the same week as 19. Add them to the guide index copy so they are not orphans.

**Weeks 7–8 (P0, calendar and tool).** Items 27 and 11, with the tool's page and its five inbound links. Publish 27 with the next seasonal category (Valentine's Day) in mind rather than in October.

**Weeks 9–10 (P0, the two remainder).** Items 28 and 09, plus the `myclub/05` and `myclub/08` splits, which are the same week's work because the new posting playbook needs somewhere to link.

**Weeks 11–16 (P1).** 02, 04, 03, 12, 08, 13, 17, 18, 21, 10, 05. Two guides a week is realistic at 1,500–2,000 words each with a sourcing pass.

**Backlog (P2).** 06, 14, 22, 23, 24, 25, 29.

**Measurement.** Per new page: the query cluster it is meant to own (Search Console impressions and position, not traffic alone); clicks from it into `related` guides; and whether it becomes the entry page for its cluster within eight weeks. Site-level: internal links from 327 upward, with every new page reachable from at least three existing bodies; tools measured by return visits and by whether the calculator page appears for the token-value queries. No page on this list should be judged on time-on-page.

---

## 8. Constraints to hold while drafting

1. **Only official pages are cited.** Stripchat Help Centre, Model Agreement, Community Guidelines, Rules for Models; My.Club Help Centre, Terms, Privacy, DMCA. The 17 December 2026 snapshots are the working set.
2. **Volatile values need a checked date.** Every price band, minimum, fee, delivery window, daily cap and contest figure above is as at 17 December 2026 and must be re-checked at draft time, with the article linked and a "checked 17 December 2026" line. Where a table is long (payouts, price bands) say that the list can change.
3. **No forecasts, ever.** The calculator and every worked example label the token value as Stripchat's published USD 0.05, illustration only, before tax, not take-home and not expected income. Do not let an example become a claim about typical earnings.
4. **Rules before strategy.** For every "you should" there is a "Stripchat requires" nearby, and the two are labelled differently (must / we recommend / you can).
5. **British English and A2–B1.** The technical guides will strain this: audio, bitrate, encoder, latency all need plain definitions at first use, and sentences of 12–15 words on average. Run `npm run lint:prose`.
6. **Anonymity is never promised.** Items 16 and 18 must say plainly that geo-blocking is defeated by a VPN, that a hidden country flag is not anonymity, and that screenshots and recordings exist.
7. **Consent and boundaries are not framed as lost revenue.** Items 01, 02, 03 and 08 all touch refusals; the script advice stays "you can decline, mute, block, end the show".
8. **No medical, legal or tax advice.** Items 18, 21 and 22 point to local help; item 13 states platform refund rules, not consumer rights.

---

## Appendix A — demand evidence

Searches run 17 December 2026. "Ranks" means a dedicated page occupied the query; "thin" means only general or forum results.

| Query shape | What ranks today | What it tells us |
| --- | --- | --- |
| stripchat private show | safecamguide, camhustle, stchatmodels, WeCamgirls, Reddit | Commercial intent, four editorial pages, all partial |
| stripchat lovense / lovense keeps disconnecting | camhustle, showcams.live, cam101 forum, webcamschats | Setup-plus-fixes pages rank; a forum thread is answering the disconnect question |
| stripchat obs settings | tipdeck, stream-split, streamrepeater, obsproject services list | Crowded and contradictory (one prescribes 1080p30) — requirement-based page can win |
| stripchat ticket show / group show | camhustle, thecamcompass, stripchat.living, WeCamgirls | Three dedicated pages for a format the site names once |
| stripchat spy mode | flashmodelpay, stchatmodels | One explainer, one directory |
| stripchat flirting mode | flashmodelpay, BCAMS, AmberCutie forum | Official rules exist; almost no editorial coverage |
| stripchat account blocked / appeal | flashmodelpay, stchatindia, outseeker, Reddit | Distress demand, three pages, one forum thread |
| how to delete stripchat account | webcamschats, datesheriff, yourdigitalrights, camselectguide | Consumer pages dominate; none covers the model's side |
| stripchat recordings / allow recording | webcamschats (conflates the two meanings) | One page, and it is confusing — a clear one wins |
| stripchat vtuber category | flashmodelpay, stchatmodels | One editorial page for a documented category |
| stripchat seasonal categories | flashmodelpay, BCAMS event coverage, Stripchat news channel | Events get news coverage, not evergreen guides |
| stripchat trans category / change gender | Reddit (two threads), transcamguide, stchatmodels | Real anxiety, no sourced answer |
| male cam model tips | cam101 (paid course), online-webcam.net, Reddit | Thin free coverage for a whole section of the platform |
| faceless / without showing face | pseudoface, guidecamgirl | A dedicated vertical this site does not enter |
| cam model burnout | cammodelshop, cammodeltraining, ratemycams, camhustle | Saturated; do not lead the next wave with it |
| how much do cam models make | cammodelplaybook, joincamora, camcashdaily, adultseo | Calculator-shaped demand, served by prose |
| cam model taxes | camcashgrl, WeCamgirls, workmade, XBIZ | Saturated by generalists; feed them from the record pack instead |
| cam model studio contract | crewvale, playgfs, bigragency, fonceagency | Covered by the advanced guide; no action needed |
| my.club creator tips / promotion | my.club blog, my.club/guide, help centre | The platform's own listicles; nobody publishes cadence or calendar |
| stripchat translate messages | flashmodelpay | One page for a feature every non-native reader needs |
| leaving camming / quitting | ynotcam, adultperformercareers, adultmodelmentors | Emotion covered, procedure not |

---

## Appendix B — word counts and shape of the current set

| Level | Guides | Words | Notes |
| --- | ---: | ---: | --- |
| Starter | 14 | 25,288 | Range 1,496–2,412; smallest the 30-day plan, largest getting-discovered |
| Intermediate | 10 | 17,176 | Even, 1,585–1,843 |
| Advanced | 8 | 13,582 | Range 1,458–2,084; largest studio-agency |
| My.Club | 10 | 22,409 | Two outliers: earning-features 2,549, promotion-referrals 2,864 |
| Safety | 6 | 12,039 | Even, 1,953–2,087 |
| **Total** | **48** | **90,494** | Includes front matter, tables and captions; body prose is about 84,700 |

The shape tells part of the story: the two longest pages in the set are both in the My.Club pathway and both are feature catalogues. That is the symptom the posting playbook and the two splits in section 6 address.

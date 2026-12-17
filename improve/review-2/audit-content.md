# Review 2 — Content, editorial and information architecture audit

**Site:** https://mandys.house
**Date:** 17 December 2026 (UTC)
**Scope:** content errors, spelling, wording and grammar, factual inconsistencies and contradictions, content gaps, duplicate content, orphan pages, weak introductions or conclusions, and IA/structure.
**Mode:** read-only. No site or source file was edited by this audit. Report written to `improve/review-2/audit-content.md`.
**Standard:** `.agents/skills/stripchat/SKILL.md` and all five references (`plain-english.md`, `deslop.md`, `guide-structure.md`, `editorial-workflow.md`, `platform-basics.md`); Review 1 audits in `improve/review-1/`.

**Snapshot caveat.** Other agents were editing `cam-guides/`, `cam-news/` and `mandys-house/` during this audit. Counts and line numbers below are the state at about 13:50 UTC on 17 December 2026: **61 master guides** (14 starter, 18 intermediate, 8 advanced, 15 My.Club, 6 safety), **365 journal articles**, **12 roundups**, **11 reference pages**, **3 tools**. The working tree had uncommitted edits; re-check line numbers before patching. The content findings below are stable across those edits because they concern published copy and source files, not the generated `_guides/` output.

**Related audits.** `improve/review-2/audit-ux-trust.md` covers reader experience, trust, inclusivity and navigation. `improve/review-2/audit-seo-ia.md` covers SEO and the site-wide IA map. Three findings here intentionally overlap the UX/trust report (testimonials, “Stripchat only”, “checked by working ones”) because they are also content contradictions; where a finding is already detailed there, the entry below points to it rather than repeating the argument. P1-3, P1-4, P1-7 and IA sections 5.1, 5.3 and 5.7 also appear in the SEO/IA report from a linking or schema angle; the value here is the content-specific evidence and fixes.

---

## 1. Headline findings

1. **The house rule “Stripchat only” is still published on the home page, the About page and the FAQ while the site runs a 15-guide My.Club pathway.** The home facts bar on the same screen says “Platform: Stripchat + My.Club”. This is the most visible contradiction on the site.
2. **The home page states two wrong facts about a featured guide:** it calls `equipment-tech-setup` “Starter · guide 04” and gives it “3 min read”. It is guide 05 and the generated reading time is 8 minutes.
3. **A third-party song lyric and attribution sit on the founder profile** (`_data/people.yml:83-84`). The skill bans any attribution to a third-party source in prose. This is a compliance fix, not a style preference.
4. **The Tip Menu item limit is split across the site.** Starter 07, intermediate 02, Tip Menu templates, `/updates/` and `/editorial/` correctly disclose the 50-versus-30 conflict in the official articles. Four guides and five journal articles still state “up to 50” as settled fact. `/editorial/` promises “When official pages disagree, we give both.”
5. **Six new reference packs and all three tools are orphaned in the content graph.** They have zero inbound links from any guide, no place in the guide Reference shelf, and no place in any topic hub. They are reachable only from `/resources/`.
6. **Two adjacent Goal guides (I17 and I18) repeat the same rule section, the same reward test and the same Epic Goal section.** I17 and I18 also duplicate the new `/resources/goal-progression-templates/` ladder. Starter 03 still repeats the whole business side of intermediate 15.
7. **The glossary calls itself “Every term on this site” but is missing about 20 terms the new guides rely on** (Flirting Mode, Stream Specifics, Record Show, Personal Offers, Cam2Cam, Exclusive Private, minimum duration, Knights, King, Digital Twin, Request Menu, Dream Goal and others).
8. **The journal carries a rule contradiction.** `day-008` tells readers to “Update the description as the reward gets closer”; the Community Guidelines and the site’s own guides treat editing a Goal right before completion as misleading behaviour.

---

## 2. What is strong and should be protected

- **Sources discipline is real:** all 61 guides have a `## Sources` section; all 571 source lines carry “checked 17 December 2026”; 61/61 guides have a Checklist.
- **Metadata is clean:** `_build/check_prose.py` reports 0 descriptions outside 110–165 characters (453 files checked), 0 banned phrases, 0 run-ons, and all 61 guide descriptions are unique.
- **The Tip Menu performance rule is now consistent** in 87 places: paid item must be performed, list only what you can deliver on a bad day, 20-minute refund route. This is the strongest editorial thread on the site.
- **My.Club separation is scrupulous** inside the pathway: separate operator named (Warmtech Ltd), separate payouts, separate rules, UK availability caveats, and “Request Menu is not a Tip Menu” in three places.
- **No third-party source links or names** appear in guides, journal or resources. Domain scan returns only `support.stripchat.com`, `help.my.club`, `my.club`, site socials and `ideas.mandys.house`. The one exception is the lyric attribution in P0-3.
- **Journal metadata is clean:** all 365 articles have unique titles and descriptions, descriptions all inside 110–165 characters, days 1–365 complete with no date gaps, 12 categories, 27 series entries, and roundup declared counts sum to 365.
- **Intro quality is high.** A check of the opening paragraph of all 61 guides found only a handful led by a definition; the rest open with a concrete situation, number or instruction. Definition-led concept openers (for example the Goal guide and the My.Club 01 opener) are acceptable for concept pages under the skill’s page-shape rules.
- **Related-guide graph is valid:** every `related` slug resolves to an existing guide; no broken or duplicate targets.

---

## 3. Findings

Priority key: **P0** = must fix now, visible contradiction or compliance breach. **P1** = high value, factual inconsistency, orphan or missing job. **P2** = polish, consistency and maintainability. Every entry gives the exact file and line at the snapshot above.

### P0 — must fix now

#### P0-1 · “Stripchat only” contradicts the 15-guide My.Club pathway
- **Where:** `mandys-house/_layouts/home.html:446-450` (“Stripchat only … Everything here is about one platform”); `mandys-house/_layouts/home.html:86-88` (“Platform: Stripchat + My.Club”); `mandys-house/about/index.md:14` (“Stripchat only”), `:17-20` (“covers one platform — Stripchat”), `:57-65` (“Why Stripchat only”); `mandys-house/resources/faq/index.md:219-222` (“everything on this site assumes Stripchat only”).
- **What is wrong:** the site publishes 15 My.Club guides, a My.Club hub, a My.Club guide sequence and My.Club payout rules. Two screens on the home page disagree with each other. The About page explains why the site is one-platform-only, immediately before a pathway that is not Stripchat.
- **Fix:** change the positioning to “Stripchat live, plus My.Club as a separate subscription platform”. Home: rename the promise card to “Stripchat first” and rewrite the body (“One live platform, plus My.Club as a clearly separate subscription platform. No other camsite filler.”). About: meta “Stripchat + My.Club”, change the section title to “Why Stripchat first, and My.Club kept separate”, add two lines stating My.Club is a separate platform with its own operator, rules and payouts. FAQ: replace “everything on this site assumes Stripchat only” with “the guides treat Stripchat as the live platform and My.Club as a separate subscription platform; no other camsite is covered”. Keep the “no cross-platform filler” meaning; it is still true.

#### P0-2 · Homepage feature card gives the wrong guide number and reading time
- **Where:** `mandys-house/_layouts/home.html:365-367` (“Starter · guide 04”, “3 min read”) and the card link at `:371` to `/guides/starter/equipment-tech-setup/`.
- **What is wrong:** `equipment-tech-setup` is order 5 and has `reading_time: 8` (`mandys-house/_guides/starter/equipment-tech-setup.md:4,7`). The card is visible on the home page and can be checked in one click.
- **Fix:** resolve the guide in Liquid (`assign setup = site.guides | where: 'url', '/guides/starter/equipment-tech-setup/' | first`) and print `setup.order` and `setup.reading_time`; or correct to “guide 05” and “8 min read”. Search for other hardcoded guide numbers/time labels in templates (`grep -rn "guide 0[0-9]\|min read" mandys-house/_layouts mandys-house/_includes`).

#### P0-3 · Third-party song lyric and attribution on the founder profile
- **Where:** `mandys-house/_data/people.yml:83-84`, rendered on `/about/stephen/`:
  `> “The question ain’t who’s going to let me, it’s who’s gonna stop me? ... Who?”` / `> — MK1 feat. MC DT, “Footprints”`.
- **What is wrong:** the skill’s source-link rule says never add “a link, domain, brand name, forum name or attribution to any other third-party source in Sources, prose, tables, captions or inline citations.” This is a named third-party attribution in prose, and a quoted lyric is also a copyright risk. It is the only third-party attribution found in a domain scan.
- **Fix:** delete both lines, or replace with an original sentence in the founder’s voice. If a quote is wanted, write it and sign it “Stephen ‘KINK’ Wilde” rather than attributing it to anyone else.

#### P0-4 · Corrections log says the testimonials were removed; 13 are live
- **Where:** `mandys-house/corrections/index.md:74` (“Removed the testimonial block sitewide and emptied the data file. No replacement quotes were invented.”) versus `mandys-house/_data/testimonials.yml:1-43` (13 quotes, “Reader quotes supplied by Stephen, 17 December 2026”) and `mandys-house/updates/index.md:42-46` (“Real reader quotes supplied on 17 December were added to the home page, About, Support, Resources and the level hubs.”). Rendered through `_includes/testimonial.html` on home, About, Support, Resources and the three level hubs.
- **What is wrong:** the public corrections log describes a state that no longer exists and directly contradicts the updates log and the live site. A reader who checks the audit trail finds two versions of the same event. See `audit-ux-trust.md` P0-1 for the consent/provenance question.
- **Fix:** rewrite the row to match reality and to name the provenance: “Placeholder quotes removed. 13 reader quotes supplied on 17 December 2026 added to home, About, Support, Resources and the level hubs; permission held on file.” If permission is not documented, remove the quotes instead and keep the original row. Add the separate privacy issue from P1-12.

---

### P1 — high value

#### P1-1 · Tip Menu 50-versus-30 conflict is only disclosed in some places
- **Where it is done right:** `cam-guides/starter/07-tokens-pricing-tip-menu.md:68`, `cam-guides/intermediate/02-offer-architecture.md:42`, `mandys-house/resources/tip-menu-templates/index.md:278-280`, `mandys-house/updates/index.md:85-91`, `mandys-house/editorial/index.md:52-57`.
- **Where it is stated as settled fact (only “50”):** `cam-guides/advanced/02-lifecycle-conversion.md:63`; `cam-guides/intermediate/01-persona-brand-positioning.md:88`; `cam-guides/intermediate/14-male-models-on-stripchat.md:62`; `cam-guides/starter/03-streaming-with-other-people.md:96`. Journal: `cam-news/articles/day-045-the-teaser-to-profile-funnel.md:61`, `day-061-pricing-psychology-part-1-anchoring-your-menu.md:27`, `day-067-the-3-tier-menu-that-fits-any-niche.md:19`, `day-084-the-menu-audit-cutting-dead-items.md:31`, `day-248-stripscore-part-3-profile-completeness-points.md:39`.
- **What is wrong:** `/editorial/` promises “When official pages disagree, we give both. One example is the Tip Menu limit.” Four guides and five journal pieces break that promise. A reader who starts at guide 14 or 01, or at one of those five articles, builds a menu believing 50 items fit and may find the counter stops at 30.
- **Fix:** use one standard sentence everywhere the limit is stated: “The Tip Menu article says up to 50 custom activities. The Broadcasting overview says the counter shows up to 30. Check the counter in My Show Controls before you build a longer list.” Link it to `/guides/starter/tokens-pricing-tip-menu/` or `/guides/intermediate/offer-architecture/`. Add a grep check to CI for “up to 50 activities” without “30” in the same paragraph, or simply make the caveat part of every mention.

#### P1-2 · Journal advice to update a Goal as it gets closer contradicts the rules
- **Where:** `cam-news/articles/day-008-setting-your-first-goal-and-a-realistic-amount.md:67`: “Update the description as the reward gets closer, without changing the promise.”
- **What is wrong:** the Community Guidelines (snapshot line 413) list “Not performing a completed goal, or updating your goals right before completion on purpose” as a violation. The same article earlier says changing a Goal just before it completes is a violation (`:58-60`), and `cam-guides/intermediate/17-goal-progression.md:26` and `:133` and `cam-guides/intermediate/18-goal-rewards-and-scripts.md:22` tell readers not to do it. The bullet invites the exact behaviour the site warns against.
- **Fix:** replace the bullet with: “Write the Goal text before you go live, and do not edit it while the Goal is live. Change the next queued Goal instead.” Cross-check for other Goal-editing advice (`grep -rniE "update (the|your) goal|change (the|your) goal"` returned no other hits).

#### P1-3 · Six new reference packs are orphan pages
- **Where:** zero inbound links from any guide, topic hub or include for:
  `/resources/private-shows-and-cam2cam/`, `/resources/recordings-and-consent/`, `/resources/account-appeals/`, `/resources/stream-troubleshooting/`, `/resources/takedown-and-leaks/`, `/resources/tax-and-records/`.
  They appear only inside `/resources/`: the index cards (`mandys-house/resources/index.html:115-221`) and two cross-links between the private-shows, recordings and takedown pages. The guide Reference shelf (`mandys-house/_includes/guide-reference-shelf.html:1-7`) lists only glossary, first-week, Tip Menu templates and FAQ.
- **What is wrong:** a reader who is on the guide that owns the task (e.g. `staying-safe/online/02-doxxing-harassment-and-leaks` for a leak) has no route to the matching pack. The pages are good and invisible.
- **Fix (specific links):**
  - `private-shows-and-cam2cam` → starter/07 (Limits section), starter/08 (Private shows), intermediate/02, intermediate/03, intermediate/15.
  - `recordings-and-consent` → starter/04, starter/08 (Recordings and consent), intermediate/13, safety/online/02, advanced/07.
  - `account-appeals` → starter/02 (Troubleshooting sign-up), starter/04, safety/online/01, myclub/02 (deletion).
  - `stream-troubleshooting` → starter/05 (Quick troubleshooting), intermediate/04 (Troubleshooting decision tree).
  - `takedown-and-leaks` → safety/online/02, starter/04, advanced/07.
  - `tax-and-records` → starter/13, intermediate/10, advanced/07.
  Add all six to the Reference shelf include and to the Privacy and safety / Pricing and money topic hubs.

#### P1-4 · All three tools have zero inbound links from guides
- **Where:** `grep -rl "tools/token-calculator\|tools/revenue-per-hour\|tools/tip-menu-builder" cam-guides` returns no files. They appear only on `/tools/`, `/resources/` (`resources/index.html:222-239`) and the `/resources/faq/` and `/resources/tip-menu-templates/` pages that mention them, in the tools’ own cross-links, and in the pricing-money and first-30-days topic hubs. No guide links to them.
- **What is wrong:** the token calculator answers the exact arithmetic `starter/07` teaches; the Tip Menu builder is the natural next step from `starter/07` and `resources/tip-menu-templates`; revenue-per-hour is the worked example for `intermediate/10`. They are two clicks away from the guides that need them, and one click from nowhere.
- **Fix:** add inline links: token calculator from starter/01 (token value), starter/07 (worked example), starter/13, intermediate/03, intermediate/10; revenue-per-hour from intermediate/10 and intermediate/07; Tip Menu builder from starter/07, intermediate/02, `resources/tip-menu-templates` (already mentions it), and the new I17/I18 Goal guides. Add a Tools link to the header Resources menu and the Reference shelf.

#### P1-5 · Glossary claims “Every term on this site” but is missing about 20 core terms
- **Where:** `mandys-house/resources/glossary/index.md:4` (“Every term on this site, in plain English”); entries are `Token, StripScore, StripPoints, Revenue per hour, Payout threshold, Chargeback, Offline tips, Referral, Tip Menu, Goal, Epic goal, Private show, Spy show, Group show, Ticket show, Fan Club, Content album, Upsell ladder, Topic, Tag, New Model window, Contest, Lurker, Regular, Age verification, KYC, Geoblock, Doxxing, DMCA, Model release, Bitrate, Upload bandwidth, OBS, Stream key, Latency` (35 terms).
- **Missing terms used in the new guides:** Exclusive Private, Cam2Cam, minimum duration, Private show rating, Flirting Mode, Stream Specifics, Custom Tags, Interests, Personal Offers, Boost Time, Record Show, Knights, King (top tipper), Extensions, Digital Twin, Request Menu, Dream Goal, Membership/club, Studio account, Current Show Persons, Account Holder, Blocked Words and Phrases, Tip Menu preset.
- **What is wrong:** `plain-english.md` rule 4 names the glossary as the authority for one-word-per-concept, and `/editorial/` says “The site glossary is the authority.” A reader who looks up Flirting Mode or Record Show finds nothing. The subtitle overstates the page.
- **Fix:** add the missing terms (one short definition and one link each), starting with the terms used by guides 11–18 and the My.Club pathway. Add a release check: every bold or quoted platform term introduced in a new guide must have a glossary anchor. Change the subtitle to “The platform terms used on this site” until coverage is complete.

#### P1-6 · I17 and I18 repeat the same Goal guide twice
- **Where:** `cam-guides/intermediate/17-goal-progression.md` and `cam-guides/intermediate/18-goal-rewards-and-scripts.md`.
  Shared content: opening rule statement (`17:15-17` vs `18:15`), the rule list (17:24-27 vs 18:17-34), “choose a reward you can deliver” (17:34-45 vs 18:47-73), “write the Goal text” (17:65-74 vs 18:74-85), Epic Goal (17:103-110 vs 18:124-134), the same 5-Goal queue rule, and the same Sources article IDs. The new `/resources/goal-progression-templates/` repeats the non-nude and nude ladders for a third time.
- **What is wrong:** two adjacent 2,000-word guides in the same level teach the same job with slightly different wording. A reader who follows one may never open the other, and the site now has to maintain three copies of the Goal rules.
- **Fix:** keep one canonical goal-rules section (at the top of I17 or a shared resource) and cut it from I18 to a one-line link. Give I17 the ladder, the reward test and the Epic Goal placement; give I18 the scripts, the 5-Goal queue in practice and troubleshooting. Keep the printable resource as the worksheet version, explicitly labelled “printable version of I17’s ladders”. Merge or retire any section that has no unique content.

#### P1-7 · Starter 03 repeats the whole business side of intermediate 15
- **Where:** `cam-guides/starter/03-streaming-with-other-people.md:84-130` (“Couples as a business”: price the pair, split the money, if the relationship ends) versus `cam-guides/intermediate/15-couples-as-a-business.md:28-112` (price the pair as one show, money arrives once, if the relationship ends). The starter section even ends by pointing to the guide that says the same thing.
- **What is wrong:** this is the split Review 1 recommended; the duplication remains and starter 03 is still 2,972 words, unusually long for a starter page. Two places now need to change when a payout or Group/Ticket rule changes.
- **Fix:** cut the three `###` subsections in starter 03 to one short paragraph plus the existing link to `intermediate/15`. Keep account mechanics (who may appear, adding a model, Account Holder, Current Show Persons), which is the starter job.

#### P1-8 · Accessibility statement contains stale and contradictory claims
- **Where:** `mandys-house/accessibility/index.md:76-77` (“Guides cite Stripchat’s own help centre and other external sources.”), `:82` (“Tip links are placeholders while the site is being finished.”), `:90-91` (“prepared on 4 December 2026 and last reviewed on 15 December 2026”).
- **What is wrong:** (a) guides now cite only official Stripchat and My.Club pages; “other external sources” contradicts the source rule and the site’s own editorial page; (b) there are no tip links or placeholders published — the support page says there is no tip jar open and `support.yml` is a placeholder flag; (c) the corrections log records accessibility corrections on 17 December 2026, so “last reviewed on 15 December 2026” is no longer accurate.
- **Fix:** rewrite (a) to “Guides link only to official Stripchat and My.Club pages.” Remove (b). Update the review date to 17 December 2026 only if the page was actually re-checked then; otherwise say “last reviewed 15 December 2026; corrections applied 17 December 2026”. Review the surrounding “Content outside my control” list for any other removed features.

#### P1-9 · FAQ contradicts the guides on payouts and overstates the ranking input
- **Where:** `mandys-house/resources/faq/index.md:61-63` (“describes payouts as typically weekly, usually sent on Tuesdays, with some methods paid every other week”), `:109` (“Because revenue per hour drives your ranking”), `:119-120` (“revenue (roughly 50–80% on its page) plus profile and broadcast quality”).
- **What is wrong:** the guides and `/updates/` state a fixed cycle: payouts every Tuesday, International Wire Transfer every other Tuesday. The FAQ hedges that into “typically … usually … some methods” and points at a forum post as the alternative. Line 109 states “revenue per hour drives your ranking” as a universal cause; the site’s own line 119 and guide 03 say revenue is a 50–80% share, not the whole score.
- **Fix:** align the payout answer with the guides (every Tuesday; International Wire every other Tuesday; payment settings change on Monday or Tuesday cancels that week) and link `/updates/`. Change line 109 to “revenue is the largest StripScore input (roughly 50–80% on Stripchat’s page)”. Keep the day-off statement accurate.

#### P1-10 · Roundups hub gives the wrong publishing cadence and schedule
- **Where:** `mandys-house/roundups/index.html:28` (“Twelve articles a week is a lot to keep up with.”) and `:35` (“A new one on the first of each month”).
- **What is wrong:** the journal publishes one article a day (`_layouts/home.html:78`, `_layouts/news.html:25,58`) — 7 a week, not 12. The 12 roundups are dated 2026-10-02, 2026-10-31, 2026-12-01, 2027-01-01, 2027-02-01, 2027-03-03, 2027-04-03, 2027-05-04, 2027-06-03, 2027-07-04, 2027-08-03 and 2027-09-01; only 4 fall on the 1st.
- **Fix:** “Seven articles a week is a lot to keep up with.” and “A new one at the start of each month” (or compute the month from the first roundup). If the date logic in `cam-news/generate_roundups.py` is meant to produce the 1st, fix the generator rather than the copy.

#### P1-11 · Two journal articles on hiring an editor
- **Where:** `cam-news/articles/day-120-when-to-hire-an-editor.md` and `cam-news/articles/day-307-when-to-hire-your-first-editor.md`.
- **What is wrong:** both cover the same decision (hire an editor when editing is the bottleneck), the same “bottleneck test”, the same “what to delegate” section and the same “do not hire yet” cautions. Titles are near-identical (“When to hire an editor” vs “When to hire your first editor”). This is keyword cannibalisation and duplicate content in a 365-article set that otherwise avoids duplicates.
- **Fix:** keep the stronger one (day-120 has the clearer “does editing take more hours than it earns?” test), rewrite the other to a different job (e.g. “How to write an editor brief” or “Editor rates and trial tasks”), or merge and redirect the older URL with `redirect_from`.

#### P1-12 · Testimonial bylines conflict with the site’s privacy advice
- **Where:** `mandys-house/_data/testimonials.yml:7-43` — 13 quotes attributed as “Clara, 21, Barcelona”, “Nina, 19, Amsterdam”, … “Nora, 23, Oslo”; rendered on seven surfaces.
- **What is wrong:** the site tells readers never to post a town or anything linking a stage name to a real person (`community/index.md:66-69`); the FAQ promises privacy; the About page says the team stays anonymous. First name plus exact age plus city is a strong identifier, and the uniform pattern (all women aged 18–25 in European capitals) reads as invented even if the quotes are real. `corrections/index.md:74` says the block was removed; `editorial/index.md:92-93` says the site does not publish testimonials from people it cannot verify.
- **Fix:** remove age and city; use a neutral attribution (“Reader, 2 years on Stripchat”) or no attribution. If consent is documented, say how on `/editorial/` (“quotes are published with written permission; we remove the age and city”). If it is not, remove the block. See `audit-ux-trust.md` P0-1.

#### P1-13 · “Checked by working ones” remains unevidenced on the page
- **Where:** `mandys-house/_layouts/home.html:30`, `mandys-house/_includes/footer.html:108`, `mandys-house/about/index.md:5,13,76-83`, `mandys-house/editorial/index.md:30-32`.
- **What is wrong:** the site’s central trust claim appears on every page, but no guide, hub or footer names a checker, a date, a number or a process. `/editorial/` explains anonymous checking, which is reasonable, but the only checkable fact is still “the founder read it”. Review 1 called this out and it is unchanged.
- **Fix:** add one concrete sentence to `/editorial/`: how many working models review, how often, what they check (dashboard paths, fees, rules, realistic room behaviour) and how they report a change. If the number cannot be given, soften the claim to “reviewed against current Stripchat and My.Club documentation and reader feedback” and add the last date the review group last met. Add the same line to the guide trust footer or About.

#### P1-14 · No guide for streaming without showing your face
- **Where:** no guide or resource teaches a face-concealment method: “faceless” and “without showing your face” return 0 files; the only “face”/“crop” hits are about reflections (`safety/online/01:75`), thumbnail crops (`advanced/05:88`) and verification photos (`starter/02:51`). The non-nude guide `intermediate/13` covers nudity and VTuber, not facial privacy. The FAQ answer to “Do I have to show my face?” (`resources/faq/index.md:204-212`) only says “That’s your call” and links to the profile guide.
- **What is wrong:** this was Review 1’s P0 item 16 (a whole competitor vertical: pseudoface, guidecamgirl). It is still missing, and it is the one privacy question the site cannot answer with a page. One seventh of the library now covers who performers are (male, couples, disabled); the largest access route — not showing your face — remains absent.
- **Fix:** add a guide in `cam-guides/safety/online/` or `intermediate/` (e.g. `04-streaming-without-your-face.md`): options (framing, mask, avatar via VTubers, non-nude Flirting Mode), what the platform requires of the face in the VTuber sample video, what a country flag and background still reveal, and the hard limits (no setting guarantees anonymity). Link from starter/04, intermediate/13, FAQ and the safety hub.

#### P1-15 · No guide for deleting, pausing or leaving Stripchat
- **Where:** no guide covers Stripchat account deletion. `cam-guides/advanced/08-longevity-sustainability.md:150-157` has four bullet points (“Plan for transitions”) with no procedure. My.Club deletion is covered (`myclub/02:104`, `myclub/09:120`); Stripchat is not.
- **What is wrong:** Review 1 item 18 was P1. The site now covers leaving a studio and leaving My.Club, but not leaving the live platform: Settings and Privacy > Delete My Account, what happens to the studio-held account, payout reports, takedowns and what stays online. The journal has “leaving camming” coverage, but no procedure.
- **Fix:** add a short guide (`starter/15` or `safety/online/04`) with the official deletion route, the studio-account exception, how to download payment history and keep records, how to request takedowns, and what to tell regulars. Link from advanced/08, starter/13 and myclub/02.

#### P1-16 · No Stripchat payout-methods reference, while My.Club has one
- **Where:** `cam-guides/myclub/06-myclub-payouts-fees.md:36-50` has the full method/minimum/fee/delivery table. The Stripchat side is prose only: `starter/13-money-payouts-burnout.md:42-46` and `intermediate/10-financial-management.md:35-36` tell the reader to check the article.
- **What is wrong:** Review 1 item 12 recommended a field-by-field Stripchat reference because payouts are the most searched and most volatile numbers on the site. The My.Club pathway now has a better payout reference than the main Stripchat curriculum. A reader comparing the two platforms gets a table for one and a sentence for the other.
- **Fix:** add a `/resources/stripchat-payout-methods/` reference (or a section in starter/13) with the methods, minimums, fees, delivery windows and the Tuesday/alternate-Tuesday cycle, clearly marked “checked 17 December 2026, check Payment Settings”. Link from starter/13, intermediate/10, advanced/07 and myclub/06 (“these two platforms do not share rules”) and the Pricing and money topic hub.

#### P1-17 · My.Club-vs-Stripchat comparison guide has no inbound link from another guide
- **Where:** `cam-guides/myclub/15-myclub-vs-stripchat.md`; `grep -rl "myclub-vs-stripchat" cam-guides` returns only `cam-guides/myclub/README.md` (not published). Its own `related` list points out; no other guide points in.
- **What is wrong:** it is the bridge page that answers “are these the same company / do the rules match?” for every reader who arrives from a My.Club guide; it is reachable only through the My.Club hub list, not from `myclub/01`, `myclub/06`, `starter/01` or `starter/13`, which all discuss the boundary.
- **Fix:** add it to the `related` lists of `myclub/01`, `myclub/06`, `starter/01` and `starter/13`; add one inline link from the My.Club section of starter/01 and the payout comparison in myclub/06.

---

### P2 — polish and consistency

#### P2-1 · Internal guide codes in reader-facing prose
- **Where:** 17 occurrences of `(I1)`, `(I10)`, `(A3)`, `(A7)` etc. in `cam-guides/advanced/01-business-model-strategy.md:23,130,138,140,150,151`; `advanced/04-data-experimentation-scale.md:31-32`; `advanced/05-brand-content-scale.md:48`; `advanced/06-studio-agency-operations.md:98,140`; `advanced/07-legal-tax-compliance.md:52,70-71`; `advanced/08-longevity-sustainability.md:95,146,155`.
- **What is wrong:** the codes only make sense in the internal curriculum plan. The H1 codes (`# A1.`, `# I10.`) are stripped at build, so readers never see the mapping; `(I10)` is a dead reference.
- **Fix:** replace each with the guide title or a link: e.g. “(I10)” → “[Cam Income: Bank Account, Records, Tax Reserve]({{ '/guides/intermediate/financial-management/' | relative_url }})”. This is also better for SEO and translation.

#### P2-2 · Stream troubleshooting says “three more things” and lists four
- **Where:** `mandys-house/resources/stream-troubleshooting/index.md:72-80`: “Then confirm three more things from the common streaming problems article:” followed by four bullets (microphone connected, not muted, browser permission and correct microphone, drivers up to date).
- **Fix:** change to “four more things” or merge two bullets. Check other numbered lists in the page for count words.

#### P2-3 · Stream troubleshooting overstates the 4 Mbps figure and leaves one official disagreement unflagged
- **Where:** `mandys-house/resources/stream-troubleshooting/index.md:131-133` (“The platform’s minimum for a broadcast is **4 Mbps upload**”); `:111-113` (Widescreen 864×480) versus `:163` (854×480 in the OBS table).
- **What is wrong:** Stripchat’s Basic Tour says “at least 4 Mbps upload” and the longer guide says broadcasting “will work with slower upload speeds, but the quality … would not be optimal”. Calling it “the platform’s minimum” is stronger than the source. The page correctly flags two official disagreements (`:168-176`) but misses that the browser article says 864×480 while the OBS article says 854×480 for the same preset.
- **Fix:** “Stripchat recommends at least 4 Mbps upload; slower connections work at lower quality.” Add the 864/854 point to the “Two places where the official articles disagree” box, or say “the browser and OBS articles use slightly different widths for the same 480p preset”.

#### P2-4 · Money and range formatting is inconsistent across resources and journal
- **Where:** `mandys-house/resources/tip-menu-templates/index.md` uses `$` 70 times and hyphen/en-dash ranges (`5–500`, `$0.25–$25` at `:55-60`, `:101-117`); `resources/glossary/index.md:66,104` uses `$0.05`/`$200`; `resources/private-shows-and-cam2cam/index.md` uses `8–150`; the journal has 129 `$` amounts against 35 `USD` amounts. The guides use `USD` consistently (212 occurrences).
- **What is wrong:** `plain-english.md` rule 11 says “Money: USD 50, GBP 20 — the code beside the number, not a symbol alone” and “Ranges: 3 to 5 days, not 3-5”. A translator or a reader in another currency sees two conventions on adjacent pages.
- **Fix:** convert the template tables and glossary to `USD 0.25`, `USD 5.00` and “5 to 500”; add a lint check for `$` followed by a digit in content files (excluding code examples). If the journal’s `$` is accepted legacy style, say so in the style guide and stop mixing it in new articles.

#### P2-5 · Prose metrics drift below the plain-English target
- **Where:** `_build/check_prose.py --all` reports mean sentence 9.8 words against the 12–15 target (0 files over 25 mean, so no blocker). `mandys-house/about/index.md:25-27` contains a 49-word sentence (“I spent two years in the cam industry …”).
- **What is wrong:** the house rule is average 12–15 words and a 25-word maximum. The site now averages below the floor, which reads choppy and makes paragraphs feel like bullet lists; the About page contains the longest sentence in the library.
- **Fix:** split the About sentence into three (“I spent two years in the cam industry, mostly solo. I learned most of what matters the hard way. A room exposes more of your life than you expect, and a boundary gets tested quickly.”). When rewriting new guides, merge some adjacent short sentences rather than adding more full stops; run `python3 _build/check_prose.py --all` after edits.

#### P2-6 · Grammar and sentence-structure slips
- **Where:** `mandys-house/privacy/index.md:87-90`: “Because I hold no personal data unless you email me or use the contact form, and the analytics I see are aggregate: there is nothing to export…” — a subordinate clause with no main clause. `mandys-house/editorial/index.md:27`: “Stephen is the founder, a former cam model of two years, and from England.” — the list is not parallel. `mandys-house/about/index.md:159`: “There are no images or clips here.” — the page contains photographs; the intended meaning is no explicit imagery.
- **Fix:** Privacy: “I hold no personal data unless you email me or use the contact form, and the analytics I see are aggregate. There is nothing to export…” Editorial: “…a former cam model of two years, and a writer from England” or “…and he is from England.” About: “There is no explicit imagery or video here.”

#### P2-7 · Contractions in safety and instructional answers
- **Where:** `mandys-house/resources/faq/index.md:119` (“It’s your ongoing ranking score”), `:131` (“less long than it feels”), `:148` (“It’s possible, and no setting guarantees otherwise”), `:172` (“Not my thing — here’s what I do instead”), and similar in templates. `check_prose.py` reports 59 contractions across 453 files (down from 90 earlier in the day).
- **What is wrong:** `plain-english.md` says avoid contractions in instructions and safety rules; the FAQ is the first safety answer for many readers and uses them in every answer. The skill permits conversational asides, so this is a polish issue, not a blocker.
- **Fix:** write out contractions in the FAQ safety answers (“It is possible”; “Here is what I do instead”) and leave them in the warmer money/mindset answers if wanted. Do not change quoted scripts — those are meant to sound spoken.

#### P2-8 · Roundup highlight describes the old payout answer
- **Where:** `cam-news/roundups/month-01-foundations-quick-wins.md:22`: “Reading your earnings page for the first time — Convert tokens, find your hourly figure, and stop memorising payout dates that vary by provider.”
- **What is wrong:** `day-017` now says payouts are every Tuesday and International Wire every other Tuesday (`day-017:43-49`). The roundup highlight is stale after the fact-check rewrite.
- **Fix:** “…and check the published payout cycle instead of memorising dates.” Scan other roundup highlights against their rewritten articles; this was the only “vary by provider” hit.

#### P2-9 · Meta checklist and “237 words” in the StripScore series opener
- **Where:** `cam-news/articles/day-246-stripscore-part-1-the-official-factors.md:85` (“The article is 237 words long.”), `:96` (“Article read in full, not summarised.”), `:102` (“The forum-advice trap avoided.”).
- **What is wrong:** “the article” most naturally reads as the article the reader is on (about 1,000 words); it means the Stripchat Help Centre article, which is not named in the sentence. The checklist includes meta actions about reading the article and avoiding a forum trap, not reader tests; a checklist should be things the reader can tick about their own account.
- **Fix:** “Stripchat’s Help Centre article is short — about 240 words — and lists eight factors.” Replace the checklist items with “Eight factors checked against my account”, “One factor to fix this week chosen”, “Revenue share treated as a range, not a formula”.

#### P2-10 · 42 journal articles have a body H1 that differs from the published title
- **Where:** 42 of 365 files, e.g. `cam-news/articles/day-042-seo-marketing-part-11-avoiding-shadowban-and-spam-traps.md:6` title “SEO & Marketing 11: shadowbans” versus `:11` H1 “SEO & Marketing Part 11: Avoiding shadowban and spam traps”; `day-001` title “The 7 profile fields that move StripScore most” versus H1 identical; `day-032` title “SEO & Marketing 1: how discovery works” versus H1 “SEO & Marketing Part 1: How discovery works on Stripchat”; `day-002`, `day-003`, `day-004`, `day-013`, `day-014`, `day-015`, `day-024`, `day-030`, `day-031` and the Pricing Psychology series likewise.
- **What is wrong:** the H1 is stripped at build (`_build/migrate.py:491`), so no reader sees the difference, but editors, translators and anyone copying a body heading get a different title from the page title. It also makes the series naming inconsistent (`SEO & Marketing 11:` vs `Part 11:`).
- **Fix:** decide one convention (front-matter title wins; body H1 should be removed from source or made identical). Normalise the 42 files in a mechanical pass; do not hand-edit generated `_posts/`.

#### P2-11 · Stale hub and resources descriptions
- **Where:** `mandys-house/resources/index.html:4` description lists “glossary, first-week checklist, FAQ, tip-menu templates, calculators and content ideas” but omits the seven new reference packs (private shows, recordings, appeals, takedown, tax, Goal templates, troubleshooting). `mandys-house/guides/intermediate/index.html:4` description lists “positioning, offer design, pricing, production, moderation and analytics” but omits the eight new guides (toys, seasonal, non-nude, male, couples, disabled, goals).
- **Fix:** rewrite both descriptions to name the current page job and the new material, within 110–165 characters. Example resources: “Stripchat reference for models: glossary, FAQ, checklists, Tip Menu and Goal templates, private-show, recording, payout, appeal, takedown and troubleshooting packs.” Intermediate: “Intermediate Stripchat guides: positioning, offers, pricing, production, moderation, toys, seasonal and special categories, non-nude, male, couples, disability and Goals.”

#### P2-12 · Counts are hardcoded in four places and have already drifted twice today
- **Where:** `mandys-house/README.md:7` (61, now correct), `mandys-house/guidebook/index.md:4` (61), `mandys-house/topics/index.html:31` (61), `mandys-house/updates/index.md:17` (61), `mandys-house/_data/levels.yml:21` (18), `mandys-house/updates/index.md:33` (“The 48 guides then published…”) and `mandys-house/_includes/header.html:66,74` (“Fifteen guides”, “Six guides”). The working tree shows the count moved 53 → 59 → 61 during this audit.
- **What is wrong:** every count has to be edited by hand in six files and has been wrong at least twice during the day. The header and guidebook count their own lists dynamically elsewhere, so the hardcoded copy is the only source of drift.
- **Fix:** use Liquid for any count that can move (`{{ site.guides.size }}`, `{{ site.guides | where: 'level', 'intermediate' | size }}`), or fail a CI check that compares the copy with the collection size. Leave “The 48 guides then published” as history only if the date context is explicit.

#### P2-13 · Tip Menu builder softens the rule once
- **Where:** `mandys-house/tools/tip-menu-builder/index.html:114`: “Once a viewer pays for a menu item, Stripchat expects you to perform it.” The same page at `:37-41` says “Every item you list, you must perform when paid … Not performing an item … is a violation.”
- **What is wrong:** “expects” is weaker than the `must` required by `plain-english.md` rule 9 and by the page’s own warning. A reader who only reads the second box may think a non-performance is a preference, not a rule.
- **Fix:** change to “Stripchat requires you to perform it when paid” or delete the second box and point to the first.

#### P2-14 · Glossary has two hype lines and inconsistent term casing
- **Where:** `mandys-house/resources/glossary/index.md:220` (“this is the rule that ends careers when it’s ignored” about model releases); `:84` (“a shorter, better hour usually beats a long, empty one”); `:127-128` (“Epic goal” heading while the rest of the site writes “Epic Goal” 41 times and “Epic goal” 9); `:171` “New Model window”.
- **What is wrong:** “ends careers” is an unsourced escalation, against the skill’s “no hype” voice; the sentence at :84 is a broad claim presented as fact without “we recommend”. The glossary is the terminology authority, so its casing is the one other pages should follow.
- **Fix:** rewrite :220 as “Ignoring it can break the platform rules and your own consent records”; rewrite :84 as “We recommend measuring revenue per hour, because it is the StripScore input you can change.” Pick one casing per term (`Epic Goal`, `New Model Promotion`) and align the glossary and guides.

#### P2-15 · Non-nude guide calls 720p a “requirement” and cites two different minimum-duration articles
- **Where:** `cam-guides/intermediate/13-non-nude-and-flirting-mode.md:3` description, `:17`, `:32` heading “The 720p requirement”; official wording is “Your stream quality **should** be at least 720p” (Flirting Mode Rules, snapshot line 25). `:158` cites `4410727966353-What-is-minimum-duration-in-a-show` while every other guide cites `4410734303377-What-is-minimum-duration`.
- **What is wrong:** “requirement” reads as mandatory; the platform says “should”. Two different article IDs are used for the same rule; `4410727966353` does not exist in the local 17 December snapshot (170 articles; only `4410734303377` is present). If the former is live, fine; if it is a stale ID, that Sources link is a dead end.
- **Fix:** use “720p floor” or “720p guideline” in the heading and description; say “Stripchat says stream quality should be at least 720p”. Verify both URLs; keep the one that resolves and matches the claim.

#### P2-16 · Disability guide checklist assumes disclosure, but the section says it is optional
- **Where:** `cam-guides/intermediate/16-disabled-and-chronically-ill-models.md:81-93` (“Disclosure is your choice … You decide whether viewers learn”) versus `:121` checklist “Disclosure line chosen and written in a custom panel.”
- **What is wrong:** the checklist turns an optional privacy decision into a requirement. A reader who chooses not to disclose is told by the checklist that they are not finished.
- **Fix:** make the item conditional: “If I choose to disclose, a short line is ready (optional).” Or move it under a separate “Optional” heading.

#### P2-17 · The “309 Stripchat Help Centre pages” claim is not reproducible from the repository
- **Where:** `mandys-house/editorial/index.md:41`, `mandys-house/corrections/index.md:46`, `mandys-house/updates/index.md:34` all say 309 Stripchat Help Centre pages were read on 17 December 2026. The committed archive is `stripchat-academy/support-center/` with 170 articles and a retrieval date of 3 December 2026 (`stripchat-academy/support-center/README.md:3-5`); `myclub/help-center/` has 90 articles. No 17 December snapshot file exists in the repo.
- **What is wrong:** the number may be true from an uncommitted scrape, but a reader cannot check it and the only local artefact supports 170. For a site whose standards page says the method is checkable, this is a weak point.
- **Fix:** commit the 17 December snapshot (or an index with its URL and retrieval time) and point the three pages at it; or say “our 17 December check covered the full model Help Centre collection (309 articles); the local archive in the repository is the 3 December snapshot of 170” so the difference is explained.

#### P2-18 · Four guides are still doing two jobs or running very long
- **Where:** `cam-guides/intermediate/01-persona-brand-positioning.md` (3,780 words, 14 H2s, a 100-line “Positioning for your own situation” section at :73-175 containing gender, Trans category, body type, age and disability); `cam-guides/myclub/05-myclub-earning-features.md` (3,200 words, 19 H2s); `cam-guides/myclub/08-myclub-promotion-referrals.md` (3,109 words, 20 H2s); `cam-guides/starter/03-streaming-with-other-people.md` (2,972 words). Review 1 recommended splits for myclub/05 and myclub/08 and a trim for starter/03; only starter/03’s duplicate section is addressed in P1-7.
- **What is wrong:** I1 is now the longest guide in the library and mixes brand positioning with platform identity fields; the two My.Club guides remain feature catalogues. A reader on a phone gets a very long contents list, and editors must update the same claim in several sections.
- **Fix:** split I1 at “Positioning for your own situation”: keep persona/niche/hooks/positioning in I1 and move the identity-field material (gender, Trans category, body type, age, interests, Custom Tags) into a new short guide or the identity hub (see IA section). Split myclub/05 into “membership, bundles and posts” and “tips, requests, messages, calls and goals”, or fold the new guides 11–14 in and cut the repeated feature list. Split myclub/08 into promotion and referrals/creators.

#### P2-19 · About page has three smaller content problems
- **Where:** `mandys-house/about/index.md:117-119` (“Model forums, creator threads and the team’s own experience fill in the unwritten parts”) versus `editorial/index.md:43-47` (working models and the founder’s own two years; no forums); `:159` “There are no images or clips here” (the page has fashion photographs); `:166-168` (“solo performers, couples, trans and non-binary models”) omits men, despite the new guide I14.
- **What is wrong:** the two standards pages describe different research methods; the image sentence is literally false; the audience list excludes the group the newest guide addresses.
- **Fix:** align the research sentence with `/editorial/` (or add “and public creator discussion, used as research only”); change :159 to “There is no explicit imagery or video here”; add “men” to the audience list.

#### P2-20 · Article-to-guide sidebar mapping predates the eight new guides
- **Where:** `mandys-house/_data/article_guides.yml` maps each of 12 journal categories to three guides each (36 links). None of the new guides (`interactive-toys-and-extensions`, `seasonal-and-special-categories`, `non-nude-and-flirting-mode`, `male-models-on-stripchat`, `couples-as-a-business`, `disabled-and-chronically-ill-models`, `goal-progression`, `goal-rewards-and-scripts`) or the new reference packs appear.
- **What is wrong:** every article about Goals still suggests `advanced-pricing`, `offer-architecture` and `fanclub-recurring-revenue`; every article about toys suggests none; the new material gets no sidebar traffic from the journal’s 365 articles.
- **Fix:** add the new guides to the relevant categories (e.g. Goal guides under monetisation and review-and-planning; toys/Flirting Mode under tech-and-production and tips-and-tricks; male/couples/disabled under content and mindset-and-health), or make the mapping derive from guide tags. Link `goal-progression-templates` from the monetisation set.

#### P2-21 · Account appeals page reads as a count contradiction
- **Where:** `mandys-house/resources/account-appeals/index.md:33-35`: “Stripchat’s Rules and Penalties article describes three levels of penalty, then lists four actions: warning, mute, temporary suspension and permanent ban.”
- **What is wrong:** “three levels … then lists four actions” is confusing without explaining the mapping; a reader cannot tell whether there are three or four, or which is the “level”.
- **Fix:** either state the official structure in one sentence (“The article names four actions — warning, mute, temporary suspension, permanent ban — and groups them into escalating levels”) or quote the three levels and list the four actions in a table with the relationship. Verify against the current Rules & Penalties article.

#### P2-22 · OBS numbers differ across three pages and only one flags it
- **Where:** `cam-guides/starter/05-equipment-tech-setup.md:91-97` (table: 96 kbps audio; then “Stripchat also lists … 128 kbps”), `cam-guides/intermediate/04-stream-production.md:153-158` (table: 128 kbps, “Bitrate: Up to 4 Mbps”), `mandys-house/resources/stream-troubleshooting/index.md:168-176` (correctly flags the 96/128 and 2–5 s / 4 Mbps conflicts).
- **What is wrong:** the starter and intermediate guides present different values from the same official articles without saying they disagree; a reader who reads both gets two answers. The troubleshooting page is the only place that explains why.
- **Fix:** have both guides link to the troubleshooting resource for the full bitrate/keyframe table and state one sentence: “The official articles disagree on some numbers; see the troubleshooting page before copying a setting.” Remove the duplicated OBS table from one guide.

---

## 4. Review-1 content gaps: what is still open

| Review-1 item | Status at this snapshot | Evidence / next step |
| --- | --- | --- |
| 01 Private, Exclusive Private, Spy, Cam2Cam | Done as a reference page | `resources/private-shows-and-cam2cam/`; but orphaned (P1-3) |
| 02 Group and Ticket shows | Partial | Covered in I13, I14, I15 and offer architecture; no dedicated job page |
| 03 Flirting Mode | Done | `intermediate/13-non-nude-and-flirting-mode.md` |
| 04 Extension library | Done | `intermediate/11-interactive-toys-and-extensions.md` |
| 05 Personal Offers, Goals, Epic Goal | Done | `advanced/02`, `intermediate/17`, `intermediate/18` |
| 06 Contests | Partial | `intermediate/14:31-41` + `day-026`; no standalone guide |
| 07 Recordings | Done | `resources/recordings-and-consent/`; orphaned |
| 08 Room controls (Knights, chat limits) | Partial | `intermediate/16:25-31`, `intermediate/05`; no dedicated page |
| 09 Troubleshooting decision tree | Done | `resources/stream-troubleshooting/`; orphaned |
| 10 Encoder / Plasma | Partial | `starter/05:108-110`, `intermediate/04`; no dedicated comparison |
| 11 Earnings calculator | Done | `/tools/token-calculator/`, `/tools/revenue-per-hour/`; no guide links (P1-4) |
| 12 Payout methods reference | **Open** | No Stripchat table (P1-16) |
| 13 Chargebacks, refunds | Partial | `advanced/07:62`, `intermediate/18:35-45`, journal `day-023` |
| 14 Record-keeping pack | Done | `resources/tax-and-records/`; orphaned |
| 15 Blocked/rejected/warned | Done | `resources/account-appeals/`; orphaned |
| 16 Streaming without showing your face | **Open** | 0 files (P1-14) |
| 17 Takedown pack | Done | `resources/takedown-and-leaks/`; orphaned |
| 18 Deleting, pausing or leaving | **Open** | No Stripchat route (P1-15) |
| 19 Male performers | Done | `intermediate/14-male-models-on-stripchat.md` |
| 20 Trans performers | Partial | Section in `intermediate/01:96-102`; no dedicated page or hub |
| 21 Couples | Done | `intermediate/15-couples-as-a-business.md` |
| 22 Disabled performers | Done | `intermediate/16-disabled-and-chronically-ill-models.md` |
| 23 Age/body type/filters | Partial | Spread across `intermediate/01`, `06`, `14` |
| 24 VTubers | Partial | `intermediate/13:105-115`; no dedicated page |
| 25 BDSM category | Partial | `intermediate/12` plus `resources/account-appeals` |
| 26 Viewers who speak another language | Partial | `resources/stream-troubleshooting`/`intermediate/16` mention Message Translation; no guide or phrase pack |
| 27 Seasonal categories | Done | `intermediate/12-seasonal-and-special-categories.md` |
| 28 My.Club posting playbook | Done | `myclub/11`, `myclub/12`, `myclub/13` |
| 29 Creator-to-creator | Partial | `myclub/14` (calls), `myclub/12` (messaging) |

The two page-shaped gaps to fix first are **16 (no-face)** and **18 (leaving)**: both are complete absences, not “thin” coverage. The payout table (12) is the highest-value reference gap.

---

## 5. Proposed IA and structure rework

These are structural proposals, ordered by reader impact. They are separate from the UX/navigation rework in `audit-ux-trust.md`; where they overlap I note it.

### 5.1 Resolve “topic” meaning two different things
- **Problem:** `/topics/` is a four-hub problem router (“Getting seen”, “Pricing and money”, “Privacy and safety”, “Your first 30 days”), but the home page’s “Pick a topic” section links to `/news/categories/` (12 journal categories), and the footer’s “Journal > By topic” also means the 12 categories. The word “topic” now names two taxonomies on the same site.
- **Proposal:** keep `/news/categories/` as **Topics** (the journal’s 12 running themes). Rename `/topics/` to **“Start by problem”** (URL can stay `/topics/` for now, with the H1 and nav label changed), or rename the journal categories to **Subjects**. Whichever route is chosen, make the labels different in the header, footer, home section and page titles. Update `_layouts/home.html:388-399`, `_includes/header.html:214,293`, `_includes/footer.html:63,74`, `topics/index.html:19-24` and `news/categories` title.
- **Why:** the current overlap costs a reader a click and makes search results and breadcrumbs ambiguous.

### 5.2 Give the reference layer one front door
- **Problem:** 11 reference pages, three tools and four “problem” hubs are spread across `/resources/`, `/tools/`, `/topics/` and the Reference shelf. Six reference pages and all three tools have no inbound guide links.
- **Proposal:** make `/resources/` a three-part page: **Reference** (glossary, FAQ, checklists, the six packs), **Templates** (Tip Menu, Goal ladder), **Tools** (three calculators). Then add a single `reference-shelf` include at the top of every guide with all six packs + tools, and add the same cards to the relevant topic hubs. The Reference shelf currently lists 4 items (`_includes/guide-reference-shelf.html`); expand to 9 and keep the line short.
- **Why:** a guide reader should never have to leave the guide, go to `/resources/`, and hunt for the pack that answers their question.

### 5.3 Rebalance the Intermediate level (18 guides, hidden behind a 6-item menu)
- **Problem:** Intermediate is now 18 guides. The header mega menu only lists the first 6 (`_includes/header.html:41`), so toys, seasonal, non-nude, male, couples, disability and both Goal guides are invisible in the main navigation. The level hub description still names only the first 10 topics (P2-11). The guidebook and hub lists are ordered by number, which puts identity and specialist guides after ten strategy guides.
- **Proposal:** split Intermediate into two visible groups in the hub, the guidebook and the mega menu: **Core systems** (01–10: positioning through financial management) and **Modes and audiences** (11–18: toys/extensions, seasonal categories, non-nude, male, couples, disability, Goals). The grouping can be presentational only (a subheading in the hub, not a new folder) or a second `track` value; do not create a fourth level unless the generator and schema are updated. Add an **Identity and access** topic hub (or a section of `/topics/`) for I13–I16 plus the missing no-face and trans material.
- **Why:** the site’s new inclusive material is otherwise buried after ten general guides, and the mega menu cannot show it.

### 5.4 Consolidate three duplicate clusters before adding more
- **Goal cluster:** merge I17 and I18 into one clear pair — I17 = ladder and rules, I18 = scripts/troubleshooting — and cut the shared rule/Epic sections from I18. Keep the printable `/resources/goal-progression-templates/` as the worksheet and point both guides to it. Remove the duplicate ladders from I17 or the resource, not both.
- **Couples cluster:** cut `starter/03:84-130` to a two-sentence summary and link to I15. Keep starter/03 as the account-mechanics page.
- **Tip Menu cluster:** cut the “Private, group, and ticket shows”, “Limits for Private, Exclusive Private, Spy and Cam2Cam” and “Fan Club” sections from `starter/07` (`:113-143`) to links to `resources/private-shows-and-cam2cam`, `intermediate/08` and `intermediate/02`. The starter guide should teach the menu and its rule, not repeat the paid-show reference.
- **Also:** myclub/05 and myclub/08 each still exceed 3,100 words and 19 H2s; either split as Review 1 proposed or cut the repeated feature lists now covered by myclub/11–14.
- **Why:** duplicate teaching is where factual drift starts. The Tip Menu 50/30 inconsistency (P1-1) exists partly because the same limit is restated in seven places.

### 5.5 Make the counts and descriptions generated, not typed
- **Problem:** guide counts are typed in six files and moved 53 → 59 → 61 during one day. Six descriptions still list only the old 10-guide Intermediate or the old resource set.
- **Proposal:** use Liquid for counts in `topics/index.html`, `guidebook/index.md` (front matter can use a Liquid capture? if not, compute in the layout), `updates/index.md` (or date the historical “48 then” sentence explicitly), `README.md` (a maintenance file, can be stale but should be checked by `content:check`) and `_includes/header.html` feature cards. Add a small `scripts/check-counts` step that fails if a hardcoded “N guides” in a page description differs from `site.guides.size`. Do the same for “six-guide safety track” and “fifteen-guide My.Club pathway”.
- **Why:** the reader sees one number and the page shows another; the fix is cheap automation.

### 5.6 Give the journal a front door and a guide bridge
- **Problem:** `/news/` is “One article a day” with no “start here” and no link to the 12 topics; the article→guide sidebar map predates the new guides. The journal is 365 articles, 12 categories, 12 roundups, 27 series entries. The top five article categories and the 61-guide library are not connected by anything except the sidebar.
- **Proposal:** add a “Start here” block to `/news/` (three pieces + link to `/topics/` and `/news/categories/`), add a “By subject” link to the category page, and update `_data/article_guides.yml` to include the new guides. Rename “By topic” in the footer to “By subject” if 5.1 keeps “Topics” for the problem router. Add a “From the journal” link block on the relevant guide hubs.
- **Why:** the journal carries most of the site’s long-tail content; without a curated entry it is a chronological feed only.

### 5.7 Separate the three full indexes
- **Problem:** `/guides/`, `/guidebook/` and `/sitemap/` all list every guide at full length, with different framings and different counts. The guidebook is a designed cover-to-cover map; `/guides/` is a reading-order hub with a router; `/sitemap/` is an index. They overlap by design, but they disagree in small ways (e.g. the guidebook cover reads “Issue 01” while the home masthead says “Issue 04”; see `audit-ux-trust.md` P2-1).
- **Proposal:** keep all three but assign explicit jobs: **`/guides/` = I don’t know where to start** (router + short level cards + problem hubs), **`/guidebook/` = the visual map of the whole curriculum** (no router, no duplicate snippets), **`/sitemap/` = exhaustive A–Z** (no marketing prose). Remove the repeated full guide lists from `/guides/` and link to the guidebook and sitemap; align the issue number or remove it.

### 5.8 Add a real home for identity and access
- **Problem:** male, couples, disabled, non-nude and trans material arrives as separate Intermediate guides; the trans material is a section inside I1; the long-promised no-face guide does not exist. A reader who arrives by identity has to know the guide number or search.
- **Proposal:** add a `/topics/identity/` hub (or a fifth topic card on `/topics/`) covering: I14 male, I15 couples, I16 disabled and chronically ill, I13 non-nude/Flirting Mode, the trans section from I1, and the new no-face guide. Add “I’m a man / I’m a couple / I’m disabled / I don’t show my face / I’m trans” to the `/guides/` router as additional starting points. Do not create a parallel “level”; keep the pathway structure.
- **Why:** it is the clearest way to make the new inclusive content findable without a full navigation rebuild.

---

## 6. Evidence and checks run

- **Guide inventory:** 61 master guides in `cam-guides/` (starter 14, intermediate 18, advanced 8, myclub 15, safety 6), matching generated `_guides/` at the snapshot. The live site may lag until the next deploy; the working tree moved from 53 to 61 during the audit.
- **Prose lint:** `python3 _build/check_prose.py --all` → 453 content files, 0 banned phrases, 0 run-ons, 0 descriptions outside 110–165, 0 files with mean > 25 words; mean sentence 9.8, reading ease 69, grade 6.1; 59 contractions; 15 Latin abbreviations.
- **Content drift:** `python3 _build/migrate.py --check` → at one point 14 changed and 8 added guides; by 13:50 only 7 changed posts and 0 added guides (the new guides had been generated). The remaining drift is journal copy edits in progress.
- **Link checks:** every `related` slug resolves to an existing guide; every `topics/*/json` guide/journal/resource URL resolves; `_data/article_guides.yml` 36 guide URLs all resolve against the master guide slugs (checked by script; no broken targets in the scan).
- **Third-party domain scan:** all content and data files resolve to support.stripchat.com (2,030), help.my.club (186), my.club (52), site socials (t.me, reddit), ideas.mandys.house and the site’s own schema.org. The one exception is the lyric attribution in `people.yml:83-84`.
- **Manual reads:** full reads of `starter/01`, `starter/07`; `intermediate/11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`; `myclub/01`, `06`, `15`; `resources/{faq,glossary,first-week,tip-menu-templates,private-shows-and-cam2cam,account-appeals,stream-troubleshooting,tax-and-records,takedown-and-leaks,recordings-and-consent}`; authority pages `about`, `about/stephen`, `editorial`, `corrections`, `updates`, `community`, `support`, `privacy`, `terms`, `accessibility`, `contact`; `_layouts/home.html`; `_includes/header.html`, `footer.html`, `guide-reference-shelf.html`; `_data/{levels,myclub,people,testimonials,article_guides,contact,support}.yml`. Journal sample read in full or in substantial part: `day-001`, `007`, `008`, `017`, `029`, `042`, `054`, `063`, `077`, `120`, `144`, `210`, `246`, `307`, `365`, plus a full metadata scan of all 365 (titles, descriptions, dates, categories, series, day numbering) and full-text searches for rule and figure conflicts.
- **What was not checked:** no signed-in Stripchat or My.Club dashboard; no live re-scrape of the Help Centre (403 from the support site); no screen-reader or sighted-reader testing beyond reading. The 17 December “309 pages” claim was not reproduced (P2-17).

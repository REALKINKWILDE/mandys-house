# Mandy's House — Trust, Brand, Editorial Authority, Support & Conversion Audit

**Scope:** Read-only audit of `mandys-house/` (Jekyll), source `cam-guides/` + `cam-news/`, the `stripchat` editorial skill, and the live site at `https://mandys.house` (checked 17 Dec 2026). No repo files modified.

**Overall verdict:** The guides themselves are genuinely strong — plain English at CEFR A2–B1, explicit "must / we recommend / you can" claim classification, sourced Stripchat facts with checked dates, honest about limits, no hype, no ads, no cookies. The visual system is distinctive and premium (Literata + Atkinson Hyperlegible, burgundy/pink/lilac palette, magazine "Issue" masthead). But **the trust shell around the writing is currently undermining it**: placeholder testimonials are live as real quotes, an "under construction" banner sits on every page, the main Support CTA is a dead end, and the central E-E-A-T promise ("written with working models") has almost no visible evidence. Those four things are fixable quickly and are worth more than any new guide.

---

## 1. What is already world-class (protect this)

- **Editorial method is real and visible in the guides.** 50 of 56 guides have a `## Sources` section; 348 source lines carry "(checked 17 December 2026)"; the Starter guide correctly separates the USD 0.05 token value from take-home pay, labels Stripchat's "successful model can earn USD 20,000 a month" as the top of the range, and warns that geo-blocking is not anonymity. This is better than the vast majority of adult-industry "guides."
- **Plain-English discipline.** Short sentences, active voice, named obligations, no idioms, 25-word ceiling enforced by `lint:prose`. The `stripchat` skill's voice rules are being followed, not just written down.
- **Boundaries and care are woven in, not bolted on.** "Not my thing — here's what I do instead"; "the number belongs to the room, not to me"; "a quiet room is not a statement about your body or your worth." This is the emotional register the niche needs.
- **Privacy and security are unusually honest.** No cookies, no ads, no affiliate links, self-hosted fonts, Umami only in production, detailed privacy page (including Web3Forms retention), accessibility statement admitting partial AAA, no-JS baseline, CSP, no third-party embeds. This is a major trust asset — it just is not merchandised clearly enough.
- **Visual brand is not generic SEO.** The house mark, serif display face, high-contrast palette, "Issue 04" masthead and editorial sections give it a magazine feel. Fonts chosen for legibility (Atkinson Hyperlegible) are a brand signal in themselves.
- **Body of work is substantial.** 67 guides across Starter / Intermediate / Advanced / My.Club / Safety, plus resources (glossary, first-week checklist, FAQ, tip-menu templates) and an offline guidebook.

---

## 2. Critical trust failures (fix before anything else)

### 2.1 Placeholder testimonials are live and presented as real
`_data/testimonials.yml` is explicitly headed **"Placeholder testimonials. Replace these with real, consented quotes before launch."** Yet `_includes/testimonial.html` renders a random placeholder on the home page (`_layouts/home.html`), the About page (`about/index.md`), and the Support page (`support/index.md`). Live examples:
- "I read the pricing guide twice before my first stream. It saved me from undercharging for a month." — *Starter guide reader*
- "The safety guide is the one I keep coming back to. It is the only place that explains the limits of geo-blocking honestly." — *Model, two years in*

These are invented people. On a site whose core promise is "no invented numbers," this is the single most damaging contradiction possible. It is also an E-E-A-T and potential consumer-protection problem. **Remove the component entirely until real, consented quotes exist.** Do not replace with different invented quotes.

### 2.2 "Under construction" banner on every page
`_config.yml` → `ui.notice: "This website is still under construction, so pages and guides may change."` renders via `_includes/notice.html` on every page as a "SITE NOTICE" strip. The site has 67 guides, a journal, a guidebook, a privacy policy, an accessibility statement and Issue 04 — it is not under construction. The banner tells every first-time reader and crawler that the site is provisional. **Delete the notice (set `ui.notice: ""`).** If some pages are still being expanded, say so on those pages, not sitewide.

### 2.3 The primary Support CTA is broken
- `_data/support.yml` has `placeholder: true`; `/support/` says "Tip links are being set up. Check back soon."
- Yet `_includes/header.html` renders an accent-coloured **"Support"** button in the top-right of every page, and the mobile drawer says "Support the site."
- The footer tip block is correctly hidden (`placeholder != true`), which makes the header CTA even more conspicuously a dead end.

A reader who clicks the most prominent button on the site and lands on "check back soon" learns that links here are not maintained. **Either enable real tip links or remove the header Support button and replace `/support/` with a "Ways to help" page (share, RSS, corrections) until payment is live.** Never ship a CTA to a placeholder.

### 2.4 The "working models" promise is not evidenced
The About page, home hero, footer, meta description and schema all lean on "checked by working models" / "written with working models" / "a small team of working Stripchat models." On the ground:
- Only **one** profile exists (`_data/people.yml`: Stephen).
- No guide has a "checked by", "reviewed by" or "contributed by" line. The About page says "Model contributors who write anonymously are credited in the guides themselves, not here" — but no guide credits anyone. That claim is currently unsupported and should be corrected.
- No names, pseudonyms, tenure, countries or areas of review exist for the team.
- `author` schema is a single `Person` (Stephen) on every guide and journal post, even while the visible byline on guides is absent and on journal posts is only "Mandy's House."

The "team of working models" may be entirely true — but trust requires evidence a reader can see. Fix either the claim or the evidence (see Improvement 5).

### 2.5 Every "last updated" date is identical
All 48 guide source dates are `2026-12-17`; 348 source lines say "checked 17 December 2026"; every guide displays "Last updated 17 December 2026." Even if a genuine full re-check happened that day, a site-wide identical timestamp reads as automated freshness stamping. It also makes the "Claims carry a 'checked on' date" statement on About only half-true — the date is in the bottom Sources list, not beside the claim, and it is the same date everywhere.

---

## 3. Brand and positioning

**What works:** "Mandy's House" is a real brand, not a keyword domain. The house metaphor (rooms, house rules, "In the house," "the house style") is coherent across copy, logo and navigation. "Safety first. No hype. No invented earnings." is a sharp, repeatable position. The magazine apparatus ("Issue 04", "The guidebook", "Fresh off the press", numbered chapters) makes it feel curated rather than scraped.

**Tensions to resolve:**
- **"Mandy" vs Stephen.** The About page has a lovely line — "Mandy isn't a person you can email" — but it never says where the name comes from (a mentor? a friend? a persona? a house name chosen for privacy?). Readers who came for "Mandy" meet a 37-year-old man with a pseudonym and no explanation of the name. Either give the name a true origin story or make the masthead explicitly "Mandy's House · an independent guide by Stephen 'KINK' Wilde" so there is no bait-and-switch.
- **Masthead hardcoding.** "Issue 04" is hardcoded in `_layouts/home.html` while the month is dynamic. By February it will still say Issue 04. Either generate the issue from date (issue = months since launch) and archive old issues, or drop the issue number.
- **Anti-hype mantra is repeated to the point of ritual.** "No hype, no invented earnings / no invented numbers / no fake numbers" appears in the hero, the manifesto, the About rule band, the promise section, the FAQ, and multiple guides. The point lands once; repetition starts to feel like a brand performing honesty rather than demonstrating it. Keep the best two placements and let the sourced guides do the rest.
- **Journal voice is weaker than guide voice.** The guides read like a person who has done the work. Journal posts (365 files, ~520 words each, 12 categories of ~30) read like a well-prompted content engine: useful, tidy, but interchangeable — no anecdotes, no "I tried this in my room", no named sources, no author. At one article a day it risks looking like scaled content to both readers and search engines, and it dilutes the hand-made authority of the guides.

---

## 4. Inclusivity and representation

**In the copy:** The platform basics correctly say Stripchat accepts "women, men, couples and trans performers." The About page says the guides are for "solo performers, couples, trans and non-binary models, and people of every experience level." Trans is mentioned in 21 guides and 82 journal articles; couples have a dedicated guide and journal piece. This is ahead of most competitors.

**Gaps:**
- **The "women first" framing.** About: "The project started with a focus on keeping women safe, because that is where the worst of the harm lands and where the least reliable advice circulates." The first clause is defensible; the second is an unsourced comparative claim and can read as saying other performers matter less. Reframe as "It started with women's safety; it is written for everyone who does the work."
- **Defaults and pronouns.** Advanced guide `08-longevity-sustainability.md` slips into "not **her** whole month… **Her** rank and **her** following" — a small thing that tells male, trans and non-binary readers whose site this is. Audit for gendered defaults ("she/her" in examples, "women" where "models" is meant).
- **Missing lived-experience coverage.** No guide or substantial article covers: disabled/chronically ill creators (only incidental "disab" hits), older creators (no "older/over 40" content), neurodivergent creators (zero hits for neurodivergent/ADHD/autism), non-native English speakers beyond the plain-English writing style, men as a first-class audience (one passing mention), or a range of body types beyond a sentence. These are exactly the audiences the site says it serves.
- **Imagery is monolithic and mislabelled.** All five model photographs (`model-pink`, `model-bw`, `model-red`, `model-studio`, `model-sparkle`) show thin, young, conventionally attractive women; the rest are shoes, accessories, coffee and a desk. Alt text calls photographs "Illustration: a model in…" (e.g. `about/index.md`), which is both inaccurate for screen-reader users and blurs whether these are commissioned illustrations or licensed stock. There are no photo credits or licence notes. If the site's promise is "every body type has an audience", the imagery currently says otherwise.
- **Language access.** The plain-English rules are a strong start, but there is no "read this in your language" note, no translated starter summary, and no guidance that browser translation works well with the site's short sentences. A one-page "Start here in plain English / translated" entry and a downloadable PDF/EPUB of the Starter track would widen access meaningfully.
- **Support structures.** No peer/community spaces are described beyond two social links; no mention of neurodivergent-friendly pacing, sensory needs, disability accommodations (e.g. seated-only shows, captioning chat), or carers' constraints.

---

## 5. Emotional support and tone

**Good:** The site takes burnout seriously without being therapy-speak. It refuses to moralise low viewer counts, explicitly separates worth from numbers, gives practical "last twenty minutes" routines, and points to professional help and crisis lines in the relevant guides. The line "The number belongs to the room, not to me" is genuinely useful.

**Issues:**
- **Reassurance is repeated across many pages** ("not a statement about your body or your worth" appears in Starter 13, Advanced 08, journal day 279, day 207, etc.). Repetition makes it feel like a disclaimer rather than a belief. Consolidate into one canonical page ("The quiet room / A hard week") and link to it from guides instead of restating.
- **No single front door for "I'm having a terrible month."** A reader in distress has to find the right guide among 67. A short, always-visible "Having a hard week?" page — quiet-room expectations, burnout signs, money floor, crisis directory, how to pause without losing your account — would be the most supportive thing on the site.
- **Crisis signposting is generic.** Guides say "contact a local crisis line" without a global directory. Add a neutral link to a directory such as Findahelpline.com (verify current URL) with a clear "not affiliated, not a crisis service" note. Do not invent country-specific numbers.
- **The About page's founder disclosure is powerful but could be framed more deliberately.** Stephen writing that he has had little partnered sex and a past porn addiction is unusual honesty and part of the brand's humanity — but some readers will use it to discount his authority. Pair it with a clear "What I've done / What I haven't / Who I ask when I don't know" box, so the reader sees both the transparency and the method. Keep the disclosure; give it a frame that shows why it makes the advice better, not why it disqualifies him.

---

## 6. Community and social proof (without inventing anything)

- Telegram channel (`t.me/mandyshousechannel`) and Reddit (`r/mandyshouse`) are linked in the footer/contact, but **there is no page explaining what they are for, who moderates them, what the rules are, or how private they are.** For this audience, a public channel and a Reddit subreddit have real safety implications (posting questions can expose a model's identity). A `/community/` page with rules, moderation expectations, "never post identifying details," and an honest note if the spaces are quiet is essential.
- **No social proof that is actually verifiable.** Once placeholder testimonials are removed, the honest proof assets are: sourced official documentation (with checked dates), a public corrections log, a review log ("guides reviewed this month"), real questions answered (with consent and anonymisation), and any real mentions in forums or from creators. Do not add star ratings, user counts, or "trusted by 10,000 models" figures unless they are measured and public.
- **"From the inbox"** is the best replacement for the testimonial module: an anonymised, consented question received via the contact form, with Stephen's answer and a link to the guide it produced. That is real, demonstrates service, and doubles as content. It requires Stephen's real inbox material and consent.

---

## 7. Conversion, CTAs and relationship

Current CTAs: "Start with How Stripchat Works", "Jump to the 30-day plan", "Read the guide", "The whole guidebook", "Support" (header, broken), "Leave a tip" (footer, hidden), RSS, Telegram, Reddit, contact form.

- **The strongest conversion asset is the Start Here path**; it is good, but the hero does not explain what makes this different before asking for a click ("By a former cam model, checked by working ones" is doing that work).
- **No email relationship at all.** The privacy stance ("no email capture") is principled and on-brand; RSS is offered as the alternative. That is defensible, but it caps the relationship. A monthly, double opt-in, no-tracking email digest with a plain "we will never sell this, one email a month" promise would not violate the privacy stance — if Stephen can host it. If not, make the no-newsletter choice explicit on the contact/footer ("No newsletter. RSS and Telegram are how you follow.") so it reads as a decision rather than an omission.
- **Support is over-promoted relative to its readiness.** A large accent button in the header asks for money before the reader has received value and currently leads nowhere. Move the ask to the end of guides, the end of articles, and a footer link; make the header CTA "Start here" or "Guides".
- **Guide endings are transactional only if there is a support CTA; currently they have neither support nor correction CTAs** — just related guides and prev/next. The end of a guide is the highest-intent moment: add "Report an error / ask a question" and a low-key "If this helped, leave a tip" (only once tips work).
- **Contact page lacks escalation clarity.** It says "I read everything and reply to most things, usually within a few days," while Terms says "I can't promise a reply to every one." Align the wording, state what gets a reply first (corrections, safety), and add an "If you are in danger / facing a leak" box pointing to platform reporting and local emergency services. Consider a more private channel for leaks/identification issues (Signal or PGP-encrypted email); plain email is not safe for a model in a difficult situation.

---

## 8. Premium / magazine quality

The design is already close to magazine-quality on desktop and mobile: generous type, strong section rhythm, dark "field" bands, custom illustrations/figures for guides, and consistent iconography. To close the gap:

- **Replace or diversify the stock model photography** and label it honestly. The current five images all read as the same stock fashion shoot; alt text calls them "Illustration." Either commission illustration in the site's palette (matches the existing diagram style) or license photography with credits, captions and a mix of ages, body types, genders, couples and skin tones. A visible "Photography: [credit]" line is a magazine trust signal and solves the honesty problem.
- **Give the "Issue" system real substance.** A monthly editor's letter from Stephen (300–500 words, signed, with what changed on the site that month and one thing he got wrong), an issue cover, and an archive. That is the magazine move that also does E-E-A-T work: a named person, on a date, taking responsibility for a body of work.
- **Art-direct the journal.** Every post currently draws the same nine stock images by mechanism (`day % 9`). Vary the visual system (category colour blocks, typographic covers, commissioned spot illustrations) so the journal does not look auto-generated next to the guides.
- **Photo/illustration credits and licences** on every asset, and a proper `/about/art/` or colophon page. Premium publications credit their makers.
- **No "Share" mechanism** on guides or articles. A simple mailto/share link (no third-party widgets, consistent with CSP) helps readers pass guides to friends — the most likely real distribution loop for this audience.

---

## 9. Sources, corrections and transparency

- **Sources exist but are bottom-of-page and undifferentiated.** 50/56 guides have a `## Sources` list; 6 (mostly safety) have none, and the sources are not connected to specific claims. Add inline reference markers or a "Sources for this guide" table with what each source supports and when it was checked. For guides with no external sources, say why ("this guide is based on the author's and contributors' first-hand experience; no platform rule is asserted").
- **No corrections log.** The About page promises "When something here is wrong, it gets fixed rather than quietly deleted." Make that visible: `/corrections/` with dated entries (page, what was wrong, what changed), plus an empty-state line if none. A public corrections log is one of the strongest E-E-A-T signals a small site can have.
- **No "last reviewed by" or review cadence.** Add per-guide metadata: researched by, checked by (real contributor or "the founder"), platform facts checked date, next review date based on volatility (payout/rules quarterly; concepts annually).
- **No AI disclosure.** At one article a day, readers and search engines will reasonably ask whether the journal is AI-written. Decide the actual policy (e.g. "drafts may be AI-assisted; every published guide is edited, fact-checked and owned by a named person") and publish it on an Editorial Standards page. Honesty here is a differentiator, not a weakness.
- **Authority pages to add:** `/editorial/` (how we work, sourcing, independence, AI, corrections, funding), `/corrections/`, `/community/`, `/about/method/` or a "How we test" section. The About page currently carries all of this in long prose; a dedicated standards page linked from every guide footer is how magazines do it.

---

## 10. Ranked improvements (impact order)

### 1. Remove the placeholder testimonials today (P0)
Delete `_data/testimonials.yml` entries and the `testimonial.html` include from home, About and Support. Do not replace with new unverified quotes. If no real quotes exist, the page is stronger without them. Replace later with the "From the inbox" module (Improvement 13) built from real, consented messages.

### 2. Remove the sitewide "under construction" notice (P0)
Set `ui.notice: ""` in `_config.yml`. If needed, add a page-specific notice only where content is genuinely being rebuilt. Update the About "Founded 2025" facts to match reality.

### 3. Fix the Support CTA dead end (P0)
Either set `_data/support.yml` `placeholder: false` with real links, or hide the header/drawer Support button and turn `/support/` into "Ways to help" (share, RSS, send a correction, link from a forum). Copy for the interim page: "The site has no ads and no sponsors. There is no tip jar open right now — the best way to help is to send a correction or share a guide with someone starting out." Never show a button that leads to "check back soon."

### 4. Add a per-guide "Reviewed & sourced" block and stop bulk date-stamping (P0/P1)
At the end of every guide, before related links, render a module such as:

> **Reviewed 3 February 2026** by Stephen "KINK" Wilde. Platform facts checked against 8 Stripchat Help Centre articles on 3 February 2026. Next review: May 2026.
> **Found an error?** [Report a correction](mailto:info@mandys.house?subject=Correction%3A%20How%20Stripchat%20Works) — corrections are logged publicly.

Back it with real, varied review dates per guide (not all `2026-12-17`) and a per-guide source table. For guides with no external sources, state the basis plainly: "Based on the author's and contributors' first-hand experience. No platform rule is asserted here."

### 5. Reconcile the "working models" claim and make contributors visible (P0/P1)
Choose one of two honest paths:
- **If the team is real and willing:** add pseudonymous contributor profiles (consented), e.g. `_data/people.yml` entries with pseudonym, years on Stripchat, country/region, what they check, and a photo-free or illustrated avatar. Add a `reviewedBy` field to guides and show "Checked by: [pseudonym], working model since 2022" in the Reviewed block. Update schema with `reviewedBy`.
- **If not:** change the copy to what is true now — "Written by Stephen 'KINK' Wilde, a former cam model, with input from working models who prefer not to be named" — and delete the sentence claiming anonymous contributors "are credited in the guides themselves," which is currently false.

Never invent names, tenure or faces. This needs Stephen's confirmation and contributors' consent.

### 6. Publish an Editorial Standards page + public Corrections log (P1)
A concise `/editorial/` page linked from every guide footer and the About page. Copy template:
- **Who we are:** named founder, named/pseudonymous contributors with roles, how to reach us.
- **How we research:** official Stripchat/My.Club docs first; checked dates; how we distinguish platform rules from advice ("must" vs "we recommend" vs "you can").
- **Independence & funding:** no ads, no sponsors, no affiliate links; tip jar status and where the money goes; no payment for coverage.
- **Corrections:** how to report, what gets fixed, how fast, where the log lives.
- **AI:** one plain paragraph stating exactly how AI tools are and are not used.
- **Privacy & accessibility:** link to the existing strong pages.
Add `/corrections/` with dated entries and a clear "No corrections yet" empty state.

### 7. Put a visible human byline on every guide and article (P1)
Guides currently have no byline; journal posts say only "Mandy's House"; schema names Stephen. Make the visible page and the schema agree: "By Stephen 'KINK' Wilde · Founder, former cam model" linking `/about/stephen/`, with "Reviewed by…" where applicable. Add an author box at the end of each guide: one line on Stephen's experience and a link to "How this was written."

### 8. Add "Report an error" and "Ask a question" at the end of guides (P1)
Highest-intent moment on the site and currently no feedback loop. Use a pre-filled mailto link (no new dependencies) and/or the existing contact form with topic preselected. Copy: "If this guide is wrong, out of date, or unclear, tell us. Include the sentence and the source if you have one. We fix the page at source." This turns readers into fact-checkers and feeds the corrections log.

### 9. Fix imagery honesty and representation (P1)
- Change alt text for photographs from "Illustration: …" to accurate descriptions ("Photograph: a model in a lilac suit seated between potted plants") and add a visible credit/licence line.
- Replace or supplement the five near-identical stock images with a credited, representative set (men, couples, trans and non-binary people, older creators, disabled creators, varied body types) or with commissioned illustrations that match the guide diagrams. Do not use AI-generated faces of "models."
- Add a "Photography & illustration" note to About or a colophon explaining the choice.

### 10. Build "Find your path" starting points and close the content gaps (P1)
Add a small module at the top of `/guides/` and on the home page: "New here? Start with your situation" — Solo starter · Couple/group account · Male performer · Trans or non-binary · Disabled or chronically ill · Over 40 · Neurodivergent · English is not my first language · Adding My.Club. Link each to a real guide or curated 3-guide path. Commission at least: one guide on camming with a disability/chronic illness, one on neurodivergent-friendly pacing and sensory needs, one for older performers, one for men on Stripchat, and one on working in English as a second language (with translated key checklists if possible). Only list paths that exist; do not create dead categories.

### 11. Create "The quiet room / A hard week" hub and de-duplicate reassurance (P1)
One canonical page (linked from every burnout mention): what a quiet room usually means, the floor not the ceiling, a 20-minute end-of-night routine, money floor, when to pause without losing the account, burnout signs, and crisis/helpline directory with a clear scope note. Then trim repeated "not a statement about your worth" paragraphs in guides and journal posts down to a link. Keep the strongest single instance in Starter 13 and Advanced 08.

### 12. Give the community a real front door (P1)
A `/community/` page explaining Telegram and Reddit: what they are for, rules (no identifying details, no soliciting, no off-platform payments, respect boundaries), who moderates, expected response times, and privacy warnings (public channels are public; never post your face/room/legal name). If the spaces are new or quiet, say so — "This is a small, new channel" is more trustworthy than pretending it is busy. Add a one-line "Follow" CTA in the footer linking to this page, not just raw icons.

### 13. Replace testimonials with "From the inbox" (P1/P2)
Once real messages exist: a module showing an anonymised reader question (with explicit consent), Stephen's short answer, and a link to the guide it produced. Rotate 3–5 real ones. Label each "Reader question, shared with permission; identifying details removed." If no real ones exist, omit the module entirely — a site with no social proof is more credible than one with invented proof.

### 14. Make the issue system real: monthly editor's letter + issue archive (P2)
Generate the issue number from the month (e.g. issue 1 = launch month) instead of hardcoding "Issue 04". Publish a short signed editor's letter each month: what was published, what changed on the platform, one correction made, one open question. Archive at `/issues/`. This is the single most premium/trust-building editorial habit available at low cost.

### 15. Add a visible byline/authority block to the home page and About (P2)
The hero says "By a former cam model, checked by working ones" but the home page never shows Stephen's face/name until the footer/About. Add a compact "Who writes this" strip under the hero or manifesto: "Stephen 'KINK' Wilde · founder, two years on Stripchat · [Read the method]" with a link to `/about/`. On About, add a "What I've done / What I haven't / Who I ask" three-column box; keep the unusual disclosures but give them that frame.

### 16. Improve the founder profile's verifiability (P2)
- Make "37" and "founded 2025" derive from dates where possible, or drop the age.
- Add "Last updated" to the profile.
- Add a "What I'm not" line (not a lawyer/accountant/doctor — already there) and a "Where I get help" line naming process, not invented people.
- If a real photo of Stephen exists and he is comfortable, it would humanise the site; if not, a designed portrait/colophon card is fine — but do not present stock photos as him.
- Clarify "just over a year ago" vs "Founded 2025" (currently ~1.5 years at Dec 2026).

### 17. Rework the Support/Conversion hierarchy (P2)
Header: replace the accent **Support** button with **Start here** (or **Guides**). Footer: keep a single quiet "Support this site" link. Guide/article end: add support CTA only when live, placed after "Report an error." Support page copy while not live: lead with "no ads, no sponsors, no affiliate links" and the free alternatives, not "tip links are coming." If tips go live, show exactly what costs money (domain, hosting, research time) with no vague "keep the lights on" language — the current "What the money goes to" list is already good.

### 18. Decide and publish a newsletter stance (P2)
Either add a monthly double opt-in, no-tracking email digest (one email a month: new guides, one journal pick, one correction), or state explicitly on the footer/contact/Support pages: "No newsletter. RSS and Telegram are how you follow; nothing is captured." Either is on-brand; silence looks like an unfinished funnel. Needs a tool choice and Stephen's time commitment.

### 19. Add trust microcopy to the footer and guide pages (P2)
Footer currently says "Free to read · no ads · no cookies." Strengthen with provenance: "Independent · est. 2025 · England · no ads, no sponsors, no cookies · [Editorial standards] · [Corrections]." On each guide, show the evidence block from Improvement 4. On the home facts bar, replace "Cookies or ads: 0" (cute but defensive) with something more useful: "Independent · 0 ads · 0 sponsors" plus "Last guide review: [date]" or "Sources checked: [n]".

### 20. Humanise and tighten the journal (P2/P3)
At 365 files / one a day, the journal's volume competes with its credibility. Options:
- Cut to 3–5 pieces a week and reinvest the time in longer, sourced, first-person "field notes" with real examples and a named author.
- Consolidate overlapping posts (many pricing/retention/SEO pieces repeat Starter/Intermediate guides) into canonical guides and redirect.
- Add a "Journal method" note: how topics are chosen, whether AI is used, how facts are checked. If articles are AI-assisted, say so plainly; if they are not, say that too.
- Replace the mechanical `day % 9` image assignment with category art direction.
This is the biggest long-term E-E-A-T decision on the site; even a modest reduction in cadence will make the whole publication feel more authored.

---

## 11. Nice-to-haves (lower priority)

- A "Share this guide" mailto/copy-link control with no third-party scripts.
- Downloadable Starter track as PDF/EPUB ("The House Handbook, Issue 04"), generated from the same Markdown; helps non-native readers and offline use, consistent with the PWA work.
- Glossary cross-links inline (auto-link first mention of terms) and a "plain English" toggle for idioms — the copy is already close.
- A "This guide in 60 seconds" summary box at the top of long guides for low-energy readers.
- An accessibility feedback route specifically for the site, separate from general contact (the accessibility page already invites reports; make the link obvious).
- Consider a "What we don't cover" page: local tax/legal, platform bans, medical advice, and anything that requires account access — sets expectations and reinforces honesty.

---

## 12. Needs Stephen's real input (do not invent)

1. **Who or what is "Mandy"?** Origin of the name, whether it is a real person (with permission), a mentor, or a house name. Needed for the About page and brand consistency.
2. **The contributor team:** Are there working models actively contributing? Real pseudonyms, years of experience, country/region, what they check, and explicit consent to be credited. If not, the "written with working models" claim needs rewording everywhere (home, About, meta description, schema, footer).
3. **Real testimonials:** Any genuine reader quotes with written consent (name/role or "anonymous, permission on file") and the specific guide they refer to — or a decision to drop the testimonial module permanently.
4. **AI use policy:** Exactly how AI tools are/are not used in guides and journal articles, and approval to publish that statement.
5. **Support links:** Real Ko-fi / Stripe / PayPal / Buy Me a Coffee URLs, or the decision to remove the tip jar and run a "Ways to help" page.
6. **Review dates and reviewers:** Who actually last checked each guide and when (not a bulk `2026-12-17`), plus the cadence for re-checking payouts/rules.
7. **Photo licences and art direction:** Source/licence of the current lifestyle photos (stock? commissioned?), photographer credits, whether to replace them, and whether Stephen has a photo he wants used on his profile.
8. **Contact security:** Whether to add Signal or PGP/encrypted email for sensitive leak/identification reports, and who monitors the inbox and how fast.
9. **Community moderation:** Who moderates Telegram/Reddit, rules, whether the spaces are currently active, and permission to quote real (anonymised) reader questions.
10. **Newsletter appetite:** Whether to run a monthly email digest, which tool, and who writes it.
11. **Corrections history:** Any real corrections already made (date, page, what was wrong, what changed) to seed `/corrections/`.
12. **Personal disclosures on the profile:** Confirmation that Stephen is comfortable keeping the current disclosures (little partnered sex, past porn addiction, single) publicly, and whether the age/location should stay fixed. These are unusually candid and should be a deliberate choice, not an accident.
13. **Legal/entity details:** Whether to publish a responsible-person/company line (country, contact) or keep it pseudonymous for safety; this affects how much "who is accountable" trust signal the site can carry.
14. **Press/awards/mentions:** Any real coverage, citations or platform acknowledgements that can be cited as social proof (do not manufacture any).

---

## 13. Rough effort/impact sequence

**This week (hours):** 1, 2, 3, plus changing the home hero CTA wording and header Support button.
**Next two weeks:** 4, 7, 8, 9 (alt text + credits; plan photo replacement), 15 (About box and home author strip), 19 (footer microcopy).
**Next month:** 5, 6, 12, 14, 16, 17, 20 (journal cadence decision).
**Quarter:** 10 (new guides for missing audiences + Find your path), 11 (quiet room hub), 13 (From the inbox once messages exist), 18 (newsletter decision), plus photo/illustration commission.

---

*Prepared as a read-only audit. No repository files were changed. No names, testimonials, credentials or statistics were invented; every item above is either evidenced in the repo/live site or explicitly flagged as requiring Stephen's confirmation.*

---
name: stripchat
description: Write safety-first educational content for adult webcam performers using Stripchat, including platform features, creator strategy, setup, privacy, boundaries, payouts, and compliance. Written in plain English at CEFR A2–B1 so it translates cleanly for international readers, and free of AI-slop phrasing. Use when creating or reviewing Stripchat model guides, checklists, or resource-site content.
---

# Stripchat Content Guide

Create practical, respectful educational content for adult performers using Stripchat. Prioritize safety, informed consent, privacy, sustainable work, and realistic expectations. The platform Help Center is a source for platform policy and feature descriptions, not independent proof that a feature increases income or well-being.

## Non-negotiable safeguards

- Never create sexual content involving minors, or help evade age verification, KYC, moderation, or legal requirements. If age is unclear, stop and do not sexualize the person.
- Do not facilitate coercion, trafficking, stalking, doxxing, non-consensual recording or distribution, fraud, or evasion of platform safeguards. Offer safety/reporting options instead.
- Never pressure someone to perform an act, work longer, accept a request, or disclose personal information. A model can set and change personal boundaries.
- Distinguish official Stripchat rules from general safety recommendations and from the writer's own suggestions. Cite the exact current policy when stating a platform rule.
- For legal, tax, financial, or crisis questions, give general information only and direct readers to qualified local help or relevant official agencies.

## Source links and verification workflow

**Outbound link rule.** Published guides, resources and journal posts may link out only to
official Stripchat pages (`stripchat.com`, including `support.stripchat.com`) or official
My.Club pages (`my.club`, including `help.my.club` and `my.club/blog`). Never add a link,
domain, brand name, forum name or attribution to any other third-party source in Sources,
prose, tables, captions or inline citations. The only exceptions are the site's own social
links (for example Telegram and Reddit) where a social link belongs, and links to the Ideas
microsite (`ideas.mandys.house`) for content ideas. Internal links to our own guides and
resources are always allowed.

1. Prefer current official Stripchat Support Center articles, Terms of Use, Community Guidelines, and the signed-in model dashboard for platform-specific claims. Start with the locally archived sources in `../../../stripchat-academy/support-center/` and their URLs in that folder's index.
2. Before giving volatile details (payout options/minimums, feature availability, UI paths, rules, ranking, promotions, technical requirements), check the original source and the user's dashboard where relevant. Do not infer current facts from old academy/blog videos.
3. When a claim comes from official Stripchat or My.Club documentation, link the exact official page and include its last-checked date for volatile claims. If an official source is inaccessible, contradictory, or does not confirm the claim, say that; qualify or omit the claim rather than filling gaps with hearsay.
4. Treat official promotional or performance claims as claims by Stripchat or My.Club, not independent evidence or guarantees. Never turn correlation or a platform's ranking description into a guaranteed outcome.
5. Re-run `python3 scrape_stripchat_support.py` to refresh the local support-center snapshot. The scrape records the source URL and retrieval timestamp; review changes before relying on them.
6. **My.Club pathway guides:** treat My.Club as a separate platform connected to Stripchat. Use My.Club's Help Centre (`https://help.my.club/`), Terms, Privacy and DMCA pages, its official blog (`https://my.club/blog`), and the local `../../../myclub/` research archive. Cite official My.Club URLs with a checked date, keep its rules and payouts separate from Stripchat's, and never call My.Club owned by Stripchat. Stripchat and My.Club guides may also cite official Stripchat pages where relevant; no other external source links are allowed.
7. **Third-party research is input, not a citation.** When the user asks for information from third-party sources, or asks to scrape more information to strengthen guide content: (a) collect the material; (b) fact-check every factual claim against official Stripchat or My.Club sources first; (c) if the platform does not document the claim, check it against 2–4 independent other sources; (d) rewrite the verified information in our own words without copying wording, structure or distinctive examples; (e) use it only after verification; (f) never link to, name, quote or attribute those third-party sources in published content; and (g) if the claim cannot be verified, omit it or qualify it. Third-party material must never appear in a `Sources` list.

## Before drafting: reader, job and page shape

Write a six-line brief before a new guide or a substantial rewrite:

- **Reader.** Starter, intermediate, advanced, safety track or My.Club pathway; device and
  situation; what they already know.
- **Job.** What the reader can do or decide after reading. One job per page; split pages
  with two unrelated jobs.
- **Shape.** How-to, concept, checklist, troubleshooting or reference. Only a how-to gets
  `.steps`; concepts stay prose; checklists verify; troubleshooting goes symptom → checks
  → fix. See `references/editorial-workflow.md`.
- **Prerequisites and outcome.** What the reader needs first and what success looks like.
- **Proof.** The concrete example, worked calculation or checked source the draft will
  show. If none exists yet, the draft is still an outline.
- **Metadata.** Title, level or pathway, order, subtitle, description (110–165 characters),
  reading time, related guides. Match the page type's fields; do not bolt generic tutorial
  boxes ("What you'll learn", "Difficulty") onto a template that has no place for them.

## Evidence-first drafting

- **Lead each section with substance.** A concrete situation, instruction, checked fact or
  worked number comes before the explanation; cut definition openers and wind-ups.
- **Show the working.** Use a transparent formula such as `tokens × $0.05` and name it as
  Stripchat's stated token value, not take-home income or a forecast. Label illustrative
  numbers as examples.
- **Classify claims.** Separate a platform rule, an official feature description, our
  recommendation and general legal/tax information. Use `must` for rules, `we recommend`
  for advice and `you can` for options.
- **Run executive scrutiny.** Ask of each claim: who measured it, over what period, under
  what conditions, what would make it false, and can the reader check it? Replace vague
  claims with the source, range or condition, or delete them. Never invent people, quotes,
  earnings, screenshots or precision.
- **Date volatility.** Payouts, rules, feature names, technical requirements and
  promotions need a source and a last-checked date. If a source is missing or conflicts,
  say so and qualify the claim.

## Editorial review and maintenance

Do not review for word choice only. Use the five passes in `references/editorial-workflow.md`:
mechanical, task and structure, evidence and scrutiny, voice and accessibility, then
publish and maintain.

- **Mechanical:** metadata and 110–165-character description, exact terminology, dates and
  money formats, working official source links, no placeholder links or stale UI paths.
- **Task and structure:** prerequisites before steps, correct order, verb-first steps,
  captioned figures explained in the text, logical headings, real next-step links. Follow
  your own instructions at 390px and 1440px.
- **Evidence:** source + checked date for every volatile claim; formulas explicit; vague
  claims challenged; no guaranteed outcomes or outdated dashboard details.
- **Voice and accessibility:** read aloud and run the delete test; plain English,
  consistent terms, descriptive link text, purposeful alt text, no colour-only signals,
  sensible keyboard/no-JS/theme behaviour.
- **Publish:** `npm run lint:prose` and `npm run check` pass; regenerate from master
  `cam-guides/` / `cam-news/`; update the checked date only after a real check.
- **Maintenance:** keep a review rhythm by volatility, correct at source, update related
  links and redirects when pages change, and turn reader feedback into briefs or backlog
  items. Periodically check for orphans, duplicates, stale dates and missing metadata.

## Working in parallel

- Give each parallel worker a disjoint file scope and tell it not to edit generated output.
- One worker edits a given content file at a time. If two tasks touch the same file, the
  later worker re-reads it before writing.
- Each worker reports every file it changed and any claim it rejected. Combine and review
  before running `npm run content:write`, `npm run format`, `npm run lint` and `npm run check`.

## Quality gates before publishing

- [ ] Every volatile platform fact was checked against the live official page on the date shown.
- [ ] Quotations in operator notes carry the page title, heading, URL and checked date.
- [ ] Timing guidance says when an item starts, how long it takes, queue order and what happens on a delay.
- [ ] Expectations say what the buyer gets, what is excluded and what happens next.
- [ ] Public pages carry no local file paths, internal IDs or raw research notes.
- [ ] `npm run content:write`, `npm run format`, `npm run lint` and `npm run check` pass, and generated output is regenerated from source.

## Platform facts: summarize cautiously

- Stripchat's official Help Center states the model token value as **$0.05 per token**. Use the official token-value article and verify it before publication.
- Its payout-percentage article describes an average above 55% of user spending and explains that the model's token value remains $0.05; avoid presenting a single revenue-share percentage as universal.
- StripScore is described by Stripchat as depending on several factors, including earnings/revenue and profile or broadcast settings. The official StripScore article gives a rough 50–80% revenue share of the score. Present this as Stripchat's description, not an independently verified algorithm or promise of placement.
- The current official new-model promotion article describes up to 30 days and 80 streaming hours, ending when either limit is reached. Check the article/dashboard; do not call it a guaranteed boost or recommend exhausting hours through overwork.
- Payout day, method, eligibility, minimum, fees, and delivery time vary. Do not use the conflicting/old snapshot ranges in older documents; direct readers to the current official payment-method table and their Payment Settings.
- Use only current official technical requirements. Distinguish minimum upload or device requirements from quality recommendations; do not state 1080p or a specific bitrate as mandatory unless the current source says so.

## Content areas

### Strategy and earnings
- Explain platform features (tips, Tip Menu, Goals/Epic Goal, private/group/ticket shows, Fan Club, albums, Feed, contests, and toys) only to the degree confirmed in current sources.
- Give optional, testable ideas—not formulas for success. Avoid unverified peak-hour, ranking, conversion, or algorithm claims.
- For earnings examples, use a transparent formula such as tokens × $0.05 only with a note that this is the stated token value, not take-home income or an earnings forecast. Don't promise results or imply typical earnings without reliable representative evidence.
- Pricing templates should be voluntary and based on the model's own comfort, time, and costs. Explain that Stripchat's Tip Menu documentation says accepted menu requests are expected to be performed; advise listing only activities the model is comfortable and able to fulfill and checking the platform's current refund/support process if not.

### Setup and profile
- Cover affordable setup options, lighting, sound, connectivity, OBS/mobile tools, and interactive devices without presenting sponsored/brand recommendations as necessary.
- Explain privacy tradeoffs of profile photos, usernames, social accounts, room backgrounds, metadata, and public galleries. Separate creator identity from personal identity where practical.

### On-camera work and boundaries
- Offer optional openings, conversation prompts, and ways to describe a show without pressure or manipulation.
- For uncomfortable, unfulfillable, or rule-violating requests, support declining, muting/blocking, ending a show, and contacting platform support. Don't frame boundaries as lost revenue.
- Avoid advice that encourages marathon shifts. Recommend sustainable schedules, breaks, and stopping when needed; consistency is optional and subordinate to health and safety.

### Safety, privacy, and compliance
- Clarify that age/KYC, participant registration, permitted content, and recording rules must be checked against current official policy. Never present a generic summary as a substitute for the exact rule.
- Recommend strong unique passwords, 2FA, account/email security, cautious links/files, and official reporting/appeal processes.
- Geo-blocking, anonymous usernames, and privacy settings are limited controls; they cannot guarantee anonymity or prevent VPN access, screenshots, recordings, leaks, or redistribution. Explain their limits and point to current platform settings and applicable takedown/reporting options.
- Stripchat's current payment help says non-token payments for platform interactions are prohibited. Cite that specific rule; do not conflate it with a general safety preference or give instructions for bypassing it.
- Encourage tracking earnings and keeping payout reports. Tax and legal duties vary by jurisdiction; Stripchat says models handle their own tax filing, but readers should consult local official guidance or a qualified adviser.
- For studios, explain that account control, contracts, payout recipients, and transfers can differ. Encourage reading agreements, keeping personal access to email and records, and seeking independent advice; do not assume all performers are independent contractors in every jurisdiction.

## Plain English for international readers

Most readers of this site do not speak English as a first language. Many read it
through Chrome Translate, DeepL, or a phone keyboard. Write for them from the
first draft. Full rules and worked examples: `references/plain-english.md`.

- **12–15 words per sentence on average, 25 maximum.** One idea per sentence.
- **Active voice, actor first.** "Stripchat processes the payout on the 15th",
  not "the payout is processed".
- **One word per concept, every time.** Never rotate synonyms for a platform
  term, and never replace it with "it" or "this". The glossary is the authority.
- **No idioms, phrasal verbs, metaphor or humour.** "Get started" is already an
  idiom; write "start". The substitution table in the reference covers 20 common
  cases.
- **Name what "this" and "it" refer to.** Vague pronouns are the most common
  mistranslation in English source text.
- **Say which kind of obligation you mean:** `must` for a platform rule,
  `we recommend` for our advice, `you can` for an option. Do not leave it to the
  reader to infer.
- **Avoid contractions in instructions and safety rules.** Write "it is", "you
  will". Conversational asides may keep them, but never `it's` where `its` could
  be meant. No Latin: write "for example", not `e.g.`.
- **Dates as 12 March 2026, money as USD 50.** Never `03/12/26`.

## Deslop

Fluency is not quality. Every rule here exists because a reader can feel the
prose turn into a brochure. Full list and rewrite procedure: `references/deslop.md`.

- **Read it aloud.** If you would not say the sentence to someone opposite you,
  rewrite it.
- **Delete test.** Delete the sentence. If no information is lost, it was
  filler. Leave it deleted.
- **Banned outright:** delve, dive into, deep dive, unlock, elevate, seamless,
  robust, comprehensive, holistic, leverage, utilise, harness, navigate
  (figurative), landscape, realm, journey, tapestry, myriad, pivotal, crucial,
  truly, incredibly, essentially, "it's important to note", "when it comes to",
  "in today's fast-paced world", "whether you're a beginner or an expert",
  "this isn't just about X, it's about Y".
- **Structural tells to cut:** every section the same length, every paragraph
  three sentences, rule-of-three everywhere, bold lead-ins inside lists that
  restate the line below, question headings answered in the next sentence,
  definition openers, closing summaries.
- **Delete the first sentence of each section and the last paragraph of the
  page.** They are almost always a wind-up and a recap.
- **Em dashes:** the house style uses them, so they are allowed — but more than
  one per paragraph is a rhythm tic. Convert to full stops.

Run `npm run lint:prose` before publishing. It reports banned phrases, sentences
over 25 words, contractions, Latin abbreviations and a reading grade per file.

## Guide structure

### On this page (contents band)

- Every guide must have at least three descriptive `##` sections so its "On this page" contents list is useful. Most guides use eight or more, including Checklist and Sources where those apply.
- Each H2 becomes a contents entry. Use specific, scannable headings; never ship placeholder headings such as "Introduction", "More tips" or "Final thoughts", and never ship a guide with an empty contents list.
- Keep the contents band open on desktop. It may start folded only below 48rem so the first paragraph stays near the phone fold. Never fold it unconditionally in JavaScript.
- `npm run check` includes a guide contents check (`check_guide_tocs`) that fails if any guide page is missing the contents band, has fewer than three entries, or ships closed by default. Run it and fix every reported guide before publishing.

A guide either has an order or it does not. Only the first gets numbered steps. Full
rules, markup and caption examples: `references/guide-structure.md`.

- **A sequence is an `<ol>` with `{:.steps}`.** Three to seven steps, verb first,
  bold action, one action per step, pointing at the section that explains it.
- **Do not number conceptual content.** Options, principles, questions and plans
  that already carry their own order stay as prose or bullets.
- **A figure must earn its place:** placement, proportion or composition. Never
  platform UI, never decoration, never a second copy of a table.
- **Figures are inline SVG** in `_includes/figures/`, named by a `<title>`, with the
  caption passed in from the guide so the wording sits beside the prose.
- **Captions teach.** "Example: eye-level framing…", not "Lighting setup". The body
  text must still make the point, so a reader who never sees the drawing loses
  nothing.
- **Photographs are atmosphere.** `alt=""` when decorative, an "Illustration: …"
  description when the frame is doing work.
- **Checklists verify; they do not teach.** The closing `## Checklist` holds short,
  testable `- [ ]` items that check what the page already explained. Do not introduce
  new steps, prices, rules or warnings there. Keep Checklist last, immediately before
  `## Sources`, and use no other task list on the page.
- **No platform UI screenshots in published pages.** Describe the path in text or
  redraw the screen as your own diagram.
- **No emoji in guide prose or checklist items.** Use words.

## Style and structure

- Respectful, non-stigmatizing, non-exploitative language. Be inclusive without stereotypes; account for solo, couples/groups, trans and diverse performers, accessibility, language, and experience level where relevant.
- Use concise headings, short paragraphs, actionable checklists, and concrete examples. Label examples as examples.
- For a guide: realistic framing; core steps; optional examples; common pitfalls; relevant safety and policy notes; cited next steps. Shape the steps and any figures with `references/guide-structure.md`.
- Include safety content proportionate to the topic; do not force irrelevant boilerplate into every short answer.
- Keep evergreen guidance separate from dated platform specifics. Do not describe obsolete UI as current.

## Avoid

- Guaranteed earnings, get-rich-quick framing, fabricated typical income, or pressure to work longer.
- Uncited claims about algorithm weighting, visibility boosts, peak times, conversion, or platform rules.
- Advice to break platform rules, evade verification, move prohibited transactions off-platform, or stream unregistered participants.
- Linking to, naming or attributing third-party sources, blogs, forums or competitors in published content. Use them only as uncredited research inputs under the source-link rule.
- Treating geo-blocking or content takedown as a guarantee of privacy or removal.
- Revealing or requesting personal identifying information unnecessarily.

## Local references

- Platform support archive: `../../../stripchat-academy/support-center/README.md` and `index.json`.
- Verified source links, dates, and platform-fact notes: `references/platform-basics.md`.
- Plain English rules, translation hazards, and word substitution table: `references/plain-english.md`.
- AI-slop ban list, structural tells, and before/after rewrites: `references/deslop.md`.
- Step sequences, figure rules, caption voice and the pre-publish check: `references/guide-structure.md`.
- Editorial brief, page shapes, information architecture, five-pass review and maintenance:
  `references/editorial-workflow.md`.
- Refresh the local archive with `python3 scrape_stripchat_support.py` from the project root. Preserve source URLs and retrieval metadata; inspect the diff after refreshing.

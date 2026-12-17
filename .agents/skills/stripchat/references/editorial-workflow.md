# Editorial workflow: brief, architecture, review and maintenance

This reference covers the stages around the sentence: scoping a page, giving it a findable
home, checking its evidence, reviewing it in passes and keeping it true after publication.
Use it with `plain-english.md`, `deslop.md` and `guide-structure.md`.

---

## 1. Write a short brief before drafting

Six lines, beside the draft:

- **Reader.** Where they are: starter, intermediate, advanced, safety track or My.Club
  pathway. What device and situation: phone, late at night, busy, worried about privacy or
  money. What they already know.
- **Job.** One sentence: what the reader can do or decide after reading. If the page has
  two unrelated jobs, split it into two pages.
- **Page shape.** How-to, concept, checklist, troubleshooting or reference. Only a how-to
  gets `.steps`; a concept argues or explains; a checklist verifies; troubleshooting goes
  from symptom to checks to fix.
- **Prerequisites.** What the reader needs before starting: account, documents, budget,
  software, or a decision already made. Leave out anything the reader does not need.
- **Outcome and proof.** What success looks like and the concrete evidence the draft will
  show: a worked calculation, a checked policy quote, a tested sequence or a named example.
  If there is no proof yet, the draft is still an outline.
- **Metadata.** Title, level, order, subtitle, description, reading time and related
  guides. Check the field names against the page type before editing.

Do not force generic tutorial furniture onto the site. Labels such as "What you'll learn",
"Difficulty", "Time: 10 minutes" or "You did it!" belong only if the page layout already
has a place for them. The guide header already supplies title, subtitle, level and reading
time; do not duplicate those in prose.

### Page shapes

| Shape | Use when | Include | Keep out |
| --- | --- | --- | --- |
| How-to / task guide | The reader has actions in a fixed order | Prerequisites, ordered `.steps`, a result check, link to the next task | Definition essays; option lists dressed as steps |
| Concept / explainer | The reader needs to understand how or why something works | A concrete example early, mechanism, trade-offs, what to do with the knowledge | A numbered procedure that does not exist |
| Checklist | The reader verifies or completes a set of items | Real `- [ ]` items, grouped by stage, each testable | Converting checks into `.steps` |
| Troubleshooting | Something is wrong and the reader needs a diagnosis path | Symptom, checks in order, likely cause, fix and when to escalate | Invented error messages; diagnosing the platform beyond the evidence |
| Reference / resource | The reader looks up a fact, term or list | Short definition, table, links, one concept per entry | Narrative filler; stale platform UI described as current |

Only add a figure when a drawing carries placement, proportion or composition better than
the text. Never draw platform interface or menu paths; they change. See
`guide-structure.md` for the figure markup and caption rules.

---

## 2. Put the page in the architecture

- **One page, one job.** Split pages that mix a beginner setup task with advanced strategy.
- **Metadata is part of the writing.**
  - Guide sources in `cam-guides/` require `description` (110–165 chars), `related`
    (existing guide slugs) and `date` (YYYY-MM-DD); `title` is optional. Level/pathway and
    order come from the path/filename (`<level>/NN-slug.md`, `safety/<pathway>/NN-slug.md`
    or `myclub/NN-slug.md`), and the generated copy adds `level` or `track`, `order`,
    `subtitle` and `reading_time`. `npm run content:check` validates these fields before CI.
  - Articles use their day, title, category and description fields.
  - Pages and resources use `title`, `description`, `eyebrow` and `permalink` where that
    layout uses them.
  - Descriptions are **110–165 characters**; state the job of the page, not generic
    marketing.
- **Taxonomy.** Use the existing levels (starter, intermediate, advanced), safety pathways
  (online and in person), the My.Club pathway and journal categories. Do not invent a
  parallel category when an existing one fits; category names must stay consistent across
  content, navigation and data files.
- **Navigation and findability.** A new page should be reachable from its level hub,
  safety pathway, My.Club hub, category listing, guidebook or related links. No orphans. Use the words
  readers use in the title, subtitle, description and headings; keep acronyms and platform
  terms consistent with the glossary.
- **Relationships.** Link forward to the next task, back to the prerequisite, and sideways
  only when a related concept helps. Choose `related` guides because they help the reader,
  not to fill three slots.
- **Do not duplicate.** Prefer a cross-link or an existing include over a second copy of the
  same explanation. Keep one canonical page per topic.
- **Source of truth.** Edit master content in `cam-guides/` or `cam-news/`, then regenerate
  with `npm run content:write`. Never hand-edit generated `_guides/`, `_posts/`,
  `_data/` or category pages.

---

## 3. Evidence-first drafting

- **Start each section with substance.** A concrete situation, instruction, checked fact or
  worked number comes before the explanation. If a section opens with a dictionary
  definition or a wind-up, cut the opening and lead with the useful point.
- **Show the working.** For money examples use a transparent formula such as
  `tokens × $0.05`, and name it as the platform's stated token value, not take-home income
  or a forecast. Show inputs, assumptions and the result.
- **Label examples.** Say "Example: ..." when numbers or scenarios are illustrative. Never
  invent a real person, quote, case study, earnings screenshot or typical outcome.
- **Classify every claim.** Is it a current Stripchat rule, a feature description from
  official documentation, an observation from practice, our recommendation, or general
  legal/tax information? Say which. `must` is for a platform or legal rule; `we recommend`
  is advice; `you can` is an option.
- **Use an executive-scrutiny question set on every claim:** Who measured this? Over what
  period? Under what conditions? What would make it false? Can the reader check it? If the
  answer is vague ("many models", "usually", "boosts visibility"), replace it with the
  source, range, condition or delete it.
- **Date volatility.** Payouts, fees, rules, feature names, technical requirements and
  promotions carry a source link and a last-checked date. Treat platform promotional claims
  as claims by Stripchat, not independent proof.
- **Say when the source is missing.** If an official source is inaccessible, conflicting or does not
  confirm a detail, write that and qualify the claim. Do not fill the gap with hearsay or an
  old video. Third-party research may be used only after the verification steps in the skill's
  source-link rule, and it is never linked or named.
- **Outbound links go only to official platforms.** Published sources may link only to official
  Stripchat or My.Club pages, the site's own social links, or `ideas.mandys.house` for content
  ideas. Third-party research is fact-checked, rewritten and never linked, named or attributed.

---

## 4. Voice fidelity

Read two or three recent guides beside the one you are writing before drafting. Match the
house voice, not generic blog or platform-marketing voice.

- Direct, calm, practical and safety-first. Second person ("you"), plain words, exact
  platform terms, no hype.
- Explain why beside each instruction, then stop. Do not pad with motivational lines.
- Keep the rhythm natural: vary sentence and paragraph length; do not turn every section
  into the same three-sentence shape. See `deslop.md`.
- Use one term per concept, matching `plain-english.md` rule 4 and the site glossary.
- When updating a page, note how the existing page opens, how it handles risk and how it
  closes. Copy those *decisions*, not distinctive phrases.
- Do not import platform marketing tone, invented community quotes or a chatty persona into
  safety steps or legal information.

Context changes density, not standards:

| Context | Adapt by |
| --- | --- |
| Step sequence | Short verb-first actions; no personality detours |
| Safety or legal section | Plain, direct, qualified; no jokes that obscure the risk |
| Concept section | More explanation and examples; still no filler |
| Checklist | Short testable statements; no bold fragments restating the item |

---

## 5. Multi-pass review

Do not edit only for word choice. Review in passes; stop and fix the previous pass if a
later pass exposes a structural problem.

### Pass 1 — mechanical

- [ ] Front matter matches the page type; required metadata present.
- [ ] Description is 110–165 characters and describes the page's job.
- [ ] Title, subtitle, headings and anchors are spelled consistently.
- [ ] Dates use `12 March 2026`; money uses a clear currency and amount.
- [ ] Source links work, point at the exact official Stripchat or My.Club page and carry the checked date where needed.
- [ ] No third-party source links, names or attributions appear in prose or Sources; only official Stripchat/My.Club, site socials or `ideas.mandys.house` are linked out.
- [ ] Markdown renders: list attribute line, links, tables, bullets and checklists.
- [ ] No placeholder links, empty sections, orphaned headings or copied old UI paths.

### Pass 2 — task and structure

- [ ] The brief's reader and job are clear on the first screen.
- [ ] Prerequisites come before the steps; nothing needed is introduced halfway through.
- [ ] The sequence order is correct; each step is one action, verb first, bold action.
- [ ] Test the instructions yourself where you can: follow them on a phone and at desktop.
      If possible, watch someone outside the project try the page; fix where they hesitate.
- [ ] Figures are labelled, captioned and explained in the text; photos are atmosphere.
- [ ] Headings form a logical hierarchy; one main `h1`; sections scan.
- [ ] Related and next-step links point at real pages and help the reader continue.

### Pass 3 — evidence and scrutiny

- [ ] Every platform rule or volatile fact has a source and a checked date.
- [ ] All external source links point only to official Stripchat or My.Club pages; third-party research is unlinked, unnamed and rewritten.
- [ ] `must`, `we recommend` and `you can` are not mixed.
- [ ] Numbers, formulas and assumptions are explicit and consistent with the source.
- [ ] Vague claims have been challenged (executive scrutiny) and either sourced, narrowed
      or deleted.
- [ ] No fabricated examples, quotes, earnings, screenshots or precision.
- [ ] No promised ranking, income or outcome; no outdated dashboard description as current.

### Pass 4 — voice, accessibility and internationalisation

- [ ] Read aloud; cut anything that sounds like a brochure. Run the delete test sentence by
      sentence.
- [ ] Plain English rules hold: average sentence length, active voice, one term per
      concept, no idioms, no vague pronouns, no Latin abbreviations.
- [ ] Link text describes the destination without the surrounding sentence.
- [ ] Images have purposeful alt text or are correctly marked decorative; figures have a
      title and caption.
- [ ] Contrast is not the only signal; themes, zoom, keyboard, reduced motion and no-JS
      behaviour hold on the page template. Target the site's WCAG 2.2 AAA reading and
      interaction baseline: heading order, visible focus, 44px targets, descriptive links.
- [ ] Check the page at 390px and 1440px, light and dark, and read it through translation
      if the topic is dense.

### Pass 5 — publish and verify

- [ ] `npm run lint:prose` and `npm run check` pass.
- [ ] Master content changed in `cam-guides/` / `cam-news/`; generated output refreshed
      with `npm run content:write`; content check passes.
- [ ] Update the checked/reviewed date only after a real check.
- [ ] Confirm the built page, links and metadata after deploy for volatile changes.
- [ ] Record substantive corrections and update related links if a slug changes.
- [ ] Report a check as passed only after running it; include the command or evidence when
      handing the work back.

---

## 6. Maintenance and content lifecycle

Content is a product, not a one-off draft.

- **Ownership and cadence.** Each page has an owner (the house) and a review rhythm based
  on volatility: platform rules, fees, payouts and technical requirements need frequent
  checks; evergreen boundaries and concepts need periodic review.
- **Checked dates.** A `checked` date means someone verified the source for the claim. Do
  not bump a date just because the file was edited.
- **Corrections.** Fix mistakes at the source and update the date. If a correction changes
  advice materially, say so in the page's history or editorial note rather than silently
  replacing it.
- **Retire or redirect.** When a page is replaced, update its related links, navigation
  and sitemap; redirect old URLs rather than leaving dead ends or duplicate pages.
- **Feedback loop.** Contact messages, reader corrections, search queries and guide
  feedback become briefs or backlog items. Do not wait for a full rewrite to fix a wrong
  fact.
- **Inventory and quality gates.** Periodically check for orphan pages, duplicates, stale
  dates, broken tests, platform UI described as current, and pages outside the metadata or
  description rules. CI catches broken links, duplicate IDs, unrendered Liquid and prose
  gate failures; human review catches meaning and voice.

---

## 7. Quick pre-publish card

Copy this into the PR or editorial note:

```text
Reader:
Job (one sentence):
Shape:
Prerequisites:
Outcome/proof:
Sources + checked dates:
Metadata checked (description 110–165):
Tested on 390 / 1440 / dark / light:
Prose + build checks run:
Maintenance/date update:
```

## Guide contents band check

Every guide needs at least three descriptive `##` sections so the "On this page" band is never empty. Keep the band open on desktop; it may fold on narrow phones only. `npm run check` runs `check_guide_tocs` and fails on a missing band, fewer than three entries, or a band closed by default.

# Guides: steps, diagrams, and what to add

An audit of the 37 guides plus the instructional patterns worth adopting. Written for
whoever edits the guides next, not for visitors.

Audited 8 December 2026; measurements refreshed 15 December 2026. Numbers come from `_guides/**/*.md` and the built site.

---

## The short version

The prose is fine. Reading age, sentence length and structure all sit where they should.
What the guides lacked was **shape**: before this pass 21 of 37 had no ordered sequence, and **none of the 37
contained a single image**. Instructions are written as sentences inside sections, which
works when you are reading and fails when you are setting up a ring light with both hands
busy.

Two components fix that without rewriting the guides:

1. **A step sequence** — an `<ol>` with the number in the margin. Ten minutes per guide,
   no new bytes.
2. **A figure** — an inline SVG diagram between two hairlines, with a numbered caption.
   1.3–2.2 KB of markup, no extra request, recolours with the theme, prints.

Both are now in `assets/css/main.css` and used across 21 of the 37 guides.

---

## What is there now

| Measure | Value |
| --- | --- |
| Guides | 37 (13 starter, 10 intermediate, 8 advanced, 6 safety) |
| Total words | 31,846 |
| Mean length | 861 words (range 553–1,490) |
| H2 sections per guide | 7–13 |
| Guides with a `.steps` sequence | 20 |
| Guides with any numbered list | 25 |
| Guides with no numbered sequence | 12 |
| Guides with a table | 15 |
| Guides ending in a checklist | 36 (the launch plan closes with an "After month one" section) |
| **Images in any guide** | **0** |

Two more figures worth knowing:

- The six safety guides run 1,397–1,490 words, roughly one and a half to two and a half
  times a starter guide, and carry the most consequential content on the site.
- `analytics-experimentation` and `studio-agency-operations` already run to ten or more
  numbered items each. The appetite for sequence exists; it just is not standardised.

The site-wide prose stats (`npm run lint:prose`) are healthy: mean sentence 9.4 words,
reading ease 67, grade 6.2. The problem is not the words. It is that a reader with flour
on their hands cannot see where they are in a procedure.

### Where a sequence already exists

`first-broadcast`, `build-your-profile`, `converting-viewers`, `getting-discovered`,
`advanced-pricing`, `analytics-experimentation`, `financial-management`,
`offer-architecture`, `persona-brand-positioning`, `stream-production`,
`accounts-devices-trail`, `opsec-as-a-system`, `brand-content-scale`,
`business-model-strategy`, `data-experimentation-scale`, `studio-agency-operations`.

Most are partial: one numbered list in an otherwise bulleted guide.

### Where it was missing, and is now added

| Guide | Why |
| --- | --- |
| `signup-verification-security` | A literal sequence — account, verification, 2FA — written as prose ("The flow is roughly…") |
| `equipment-tech-setup` | Physical setup order; each step changes what the next one looks like |
| `first-broadcast` | Has steps inside "Going live" but no run-up or shutdown sequence |
| `accounts-devices-trail` | An inventory you build in a fixed order |
| `meeting-someone-for-the-first-time` | Before, at the meeting, after — the order is the safety mechanism |
| `collaborating-in-person` | Same shape, longer |
| `touring-events-and-scale` | Before booking, on the day, after |
| `legal-tax-compliance` | Registration order changes what you can do next |

Each of these eight now carries a sequence.

### Where it would be wrong

`longevity-sustainability`, `retention-engineering`, `chat-moderation`,
`legal-privacy-safety`, `lifecycle-conversion` are conceptual. They argue a position; a
numbered list would imply a procedure that does not exist. Leave them.

---

## What the research actually says

Four sources set the rules below. They agree with each other more than they disagree.

**GOV.UK Design System, step-by-step navigation.** Use the pattern when a journey has a
specific start and end point, needs several pieces of guidance, and is easier when done in
a particular order. Do **not** use it when the reader only needs to read, or when there is
no helpful order. That is exactly the split in the table above.

Two details from their research are worth copying: steps are numbered because users
navigate by number, and any step that is optional or conditional should be a sub-heading
inside a step rather than an extra number in the sequence.

**GOV.UK content design, Images.** Diagrams belong in SVG, because they scale for people
who zoom. Do not use colour alone to carry meaning. Draw with as few shapes as possible,
show where the process starts, and keep it black and white. Above all: *do not use the
image to convey information without also explaining it in the text*. Infographics get a
plain-text version next to them.

**W3C WAI, Complex Images.** A diagram needs two parts: a short description naming it and,
where the drawing carries real information, a longer description in the page. They also
make the point that long descriptions are difficult for people with low vision or limited
subject knowledge, so simplifying the drawing is itself an accessibility fix.

**Google Search Central changelog.** The How-to rich result was removed on 14 September
2023, and the documentation with it. The FAQ rich result followed in May 2026. So:

- Do not add `HowTo` structured data. It buys nothing and will not render.
- A step sequence is for humans. Its value is in the markup (`<ol>` announces "2 of 5")
  and in the reader's eye, not in a search feature.
- The site already carries `WebSite`, `WebPage` and `BlogPosting` JSON-LD; it carries no
  `HowTo` or `FAQPage` markup, and step sequences should not add either.

**One thing the research does not support:** stock photography as instruction. A photo of
a stranger at a desk teaches nothing about *your* desk. On this site, photographs are
atmosphere and diagrams are instruction, and the two should not be swapped.

---

## Pattern 1: the step sequence

### When to use it

- There is an order, and getting it wrong wastes the reader's time.
- Each step is something the reader *does*, not something they *know*.
- The steps are short enough to scan. Three to seven is the useful range.

If the list is a set of equal options, a set of principles, or a checklist to tick off at
the end, keep bullets. The existing `## Checklist` sections stay exactly as they are —
they are a verification list, and converting them to steps would destroy that.

### Markup

Plain Markdown with one attribute line before the list. Kramdown emits the class:

```markdown
{:.steps}
1. **Position the camera** at eye level ([camera](#camera)).
2. **Add the microphone** and record thirty seconds ([audio](#audio)).
3. **Light your face** from the front, then check it on camera ([light](#light)).
```

### Rules

- **Start with a verb.** "Position the camera", not "Camera position".
- **One action per step.** If a step needs "and then", it is two steps.
- **Bold the action, explain in the same line.** The bold phrase is what a scanning reader
  picks up; the rest is why.
- **Link forward, not sideways.** A step should point at the section that explains it in
  detail, so the sequence stays short.
- **Do not repeat the section.** The sequence is a map; the sections are the territory.

### Accessibility

An `<ol>` announces the position ("2 of 5") to a screen reader, which a row of bullets does
not. The numeral is decorative — it comes from a CSS counter with empty alternative text,
not from the text — so it is never read out twice, and it does not end up in a copied
selection.

---

## Pattern 2: the figure

### When to use it

Only when the drawing makes something clearer than a sentence does:

- **Placement** — where objects sit relative to each other (light, camera, background).
- **Sequence over time** — a timeline for a 30-day plan.
- **Proportion** — a cost or volume split the reader should feel rather than read.

Not for decoration, not for a diagram that repeats a table, and not for anything that
depends on knowing which menu item to click: the platform's interface changes and a
drawing of it will be wrong within the year.

### How it is built

The drawing is an **inline SVG** inside `_includes/figures/`. Inline rather than `<img>`
because the strokes use `currentColor` and the label uses `var(--accent)`, so the manual
theme toggle recolours the diagram with the rest of the page. An `<img>` SVG would follow
the operating system instead, which is not the same thing on this site.

A guide includes one with a caption:

```liquid
{% include figures/studio-light.html caption="Side view of a basic setup. The light sits
between you and the camera; move it behind you and you become a silhouette." %}
```

The stylesheet does the rest: hairline rules above and below, the caption numbered
automatically (`Figure 1`, `Figure 2`, per page), and a maximum width of 28rem.

### The sizing rule that matters

Draw on a **420 × 240 canvas with 21px body labels** (the accent labels are 19px). At the
28rem cap the labels render at roughly 20–22px on desktop and 16–18px in a 390px phone
column. Below 375px the stylesheet bumps both to 24 canvas units so they stay above the
16px floor. Scale the canvas up without scaling the type and the labels drop below body
size on a phone, which is the one thing this site does not do.

One idea per drawing. If you need two, use two figures: a reader on a phone sees the
second one straight after the first anyway.

### The accessible name

Each figure carries a `<title>` giving the short description, and `role="img"` so it is
announced as an image rather than read as a pile of geometry. The `<figcaption>` under it
is visible text and does the teaching:

- The `<title>` names it: "Side view of a basic setup…".
- The caption says what it means: "…move it behind you and you become a silhouette."
- The section text says it in words, so a reader who never sees the drawing loses nothing.

### Colour and theme

- Strokes are `currentColor`; one accent label at most.
- Never colour alone: the light is labelled `LIGHT`, not merely tinted.
- No fills except where a shape needs to read as solid. Flat, hairline, square — the same
  language as the rest of the site.

### What not to do

- Do not put the only explanation in the drawing.
- Do not use a photograph where a diagram is needed, or a diagram where a sentence will
  do. A drawing of a ring light is worse than the words "at face height".
- Do not draw platform UI. Screenshots of Stripchat's menus date quickly, and the guides
  already tell readers to check the current Help Centre instead.
- Do not add `HowTo` or `FAQPage` markup to a step sequence.

---

## What was changed

21 of the 37 guides were updated. Three figures were drawn and one is reused.

### Step sequences (20 guides)

| Level | Guides |
| --- | --- |
| Starter | `signup-verification-security`, `equipment-tech-setup`, `build-your-profile`, `first-broadcast`, `getting-discovered`, `converting-viewers` |
| Intermediate | `stream-production`, `content-social-funnel`, `analytics-experimentation`, `fanclub-recurring-revenue`, `financial-management` |
| Advanced | `brand-content-scale`, `data-experimentation-scale`, `legal-tax-compliance`, `studio-agency-operations` |
| Staying safe | `meeting-someone-for-the-first-time`, `collaborating-in-person`, `touring-events-and-scale`, `accounts-devices-trail`, `doxxing-harassment-and-leaks` |

Six of these already had a numbered list — the change was ordering it, tightening the
wording and adding the class. The rest gained a sequence that the sections already implied:
the sign-up flow, the studio set-up, the first broadcast, the meeting, the tour. Every step
now starts with a bold verb phrase, including seven sequences tightened in the final pass.

### Figures (3 drawn, 4 placements)

| Figure | Used in | Shows |
| --- | --- | --- |
| `studio-light` | `equipment-tech-setup`, `stream-production` | Where the light sits relative to camera and background |
| `frame` | `first-broadcast` | Headroom, eye line and shoulders inside the frame |
| `menu-ladder` | `tokens-pricing-tip-menu` | Impulse → mid → anchor, and where the money is |

`studio-light` is reused rather than redrawn: the equipment guide explains the setup, and
the production guide references it from the lighting section.

### Left alone, deliberately (16 guides)

`how-stripchat-works`, `legal-privacy-safety`, `understanding-stripscore`,
`money-payouts-burnout`, `retention-community`, `30-day-launch-plan`, `advanced-pricing`,
`chat-moderation`, `collaborations-cross-promo`, `offer-architecture`,
`persona-brand-positioning`, `business-model-strategy`, `lifecycle-conversion`,
`longevity-sustainability`, `retention-engineering`, `opsec-as-a-system`.

Why, in four groups:

- **Conceptual.** They argue a position — how scoring works, why retention beats reach, what
  the lifecycle looks like. A numbered list would imply a procedure that does not exist.
- **Already ordered.** `30-day-launch-plan` is four weeks with checkboxes; the order is the
  document. Adding a summary sequence would duplicate it.
- **Already a diagram.** `offer-architecture`'s ladder table does the job a drawing would do.
- **Orderless by nature.** `opsec-as-a-system` asks four questions; `chat-moderation` supplies
  scripts to use when needed, not a sequence to follow.

Every `## Checklist` is untouched. They are verification lists, not instructions, and
converting them would destroy the one thing they are good at.

---

## If you add another one

1. Read the guide and ask whether the reader has an *order* to follow, or merely a set of
   things to know. Only the first gets a sequence.
2. Write the steps as one action per line, verb first, bold phrase carrying the action.
3. Point each step at the section that explains it, rather than restating the section.
4. For a figure, start from the canvas size and label size in the section above, then draw
   only what the caption needs to explain.
5. Run `npm run check`, then look at it at 390 and 1440.

---

## Testing

Run before shipping any guide change:

```sh
npm run check          # format, lint, build, links
npm run shots -- guides/starter/equipment-tech-setup/ --width=390
npm run shots -- guides/starter/equipment-tech-setup/ --width=1440
```

Then confirm by eye:

- [x] Steps read as one sentence per number, with the bold phrase carrying the action.
- [x] No step needs a second read to work out the order.
- [x] Figure labels are legible at 390px, light and dark.
- [x] The caption makes sense without the drawing.
- [x] The drawing makes the section clearer, not merely prettier.
- [x] Screen reader announces the sequence position, and the figure by name.
- [x] Print preview keeps numbers and does not split a figure across pages.

Verified 15 December 2026 for the 21 updated guides; re-run these checks before shipping a
new guide change.

Page weight: `menu-ladder` is the lightest figure at 1,356 bytes of markup (654 bytes
gzipped); `studio-light` is the largest at 2,219 bytes (1,041 bytes gzipped). The SVGs live
inside the page rather than beside it, so they add nothing separate to the precache
manifest. That is the main reason not to move diagrams to separate files.

---

## Why not images in the existing `picture.html` style

The site's photograph include renders four variants per image (desktop/mobile ×
light/dark). For a drawing that is four files, four cache entries and a hand-made dark
grade, to show one diagram. For a photograph it is right; for a diagram it is wasteful.

Use `picture.html` for photographs. Use a figure for drawings. Do not mix them.

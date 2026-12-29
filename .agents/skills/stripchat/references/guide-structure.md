# Guide structure: steps, figures, captions

How to shape a guide so a reader can follow it with their hands busy. Use this with
`plain-english.md` (sentence rules) and `deslop.md` (prose rules). This file is about
structure, not wording.

The site's components are `.steps` and `.figure` in `assets/css/main.css`. Use this file
as the reference for when and how to add them.

---

## 1. Decide whether the guide has an order

Ask one question: **does the reader have actions to take in a sequence, or only things to
understand?**

- **A sequence.** They are setting something up, signing up, meeting someone, recovering an
  account. Write steps.
- **Not a sequence.** They are learning how scoring works, why retention matters, what a
  lifecycle looks like. Write prose and bullets. A numbered list here invents a procedure
  that does not exist.

If the order does not change the outcome, it is not a sequence. Bullets are fine.

### When a sequence is wrong

- The items are options, not stages.
- The items are principles or checks.
- The items are a set of questions.
- The guide is a summary you read, not a task you do.
- A four-week plan already carries its own order. Do not summarise it at the top.

---

## 2. Writing the steps

Three to seven steps. Each step is one action.

```markdown
Text explaining what this sequence is for.

{:.steps}

1. **Position the camera** at eye level ([camera](#camera)).
2. **Add the microphone** and record thirty seconds ([audio](#audio)).
3. **Light your face** from the front, then check it on camera ([lighting](#lighting)).
```

Rules:

- **Verb first, bold.** "Position the camera", not "Camera position".
- **One action per step.** If the step needs "and then", it is two steps.
- **Explain in the same line.** The bold phrase is what a scanning reader picks up; the
  rest says why.
- **Link forward, do not restate.** Point at the section that explains it. A sequence is a
  map; the sections are the territory.
- **Keep every claim true without the link.** The step must make sense on its own.
- **No numbers in the text.** The list generates them. Writing "1." inside a step gives the
  reader two numbering systems.
- **Place `{:.steps}` before the list.** A blank line after the attribute line is optional;
  match the surrounding guide file and run `npm run check` after editing.

### Accessibility

`<ol>` announces the position ("2 of 5") to a screen reader; bullets do not. The numeral is
drawn by a CSS counter, so it is not read out twice and does not appear in copied text.

---

## 3. Deciding whether a guide needs a figure

A figure earns its place only when a drawing says something the sentence cannot:

- **Placement** — where objects sit relative to each other.
- **Proportion** — a shape the reader should feel, such as a menu ladder.
- **Composition** — what fits inside a frame.

Do not draw:

- Platform interface or menu paths. They change, and the guides already send readers to the
  current Help Centre. Never paste a screenshot of platform UI into a published page.
- Anything the section already explains well in one sentence.
- Decoration. A drawing of a ring light is worse than the words "at face height".
- A diagram that repeats a table. If the table already shows it, leave it alone.

One idea per figure. Two ideas means two figures.

---

## 4. Drawing it

Figures are **inline SVG**, stored as a partial in `_includes/figures/`, included from the
guide with a caption:

```liquid
{% include figures/studio-light.html caption="Side view of a basic setup. The light sits
between you and the camera; move it behind you and you become a silhouette." %}
```

Setup:

- Canvas **420 × 240**. Labels **21**, accent label **19**. This keeps type readable in the
  narrow column.
- `role="img"`, `aria-labelledby` pointing at a `<title>`. The `<title>` names the drawing;
  the caption explains it.
- Strokes `currentColor`, `fill="none"` unless a shape must read as solid, one accent label
  at most.
- Label anything the reader must notice. Never rely on colour alone.
- Keep shapes to two or three kinds. Show where the sequence starts.

The stylesheet caps the art at 28rem, so do not draw something that only works edge to edge.
Check the rendered width-to-height ratio is roughly 0.5 to 2.5; fold a long vertical chain
into blocks or a numbered ladder rather than a narrow ribbon.

---

## 5. Writing the caption

The caption is part of the teaching, not a credit line.

- **Say what it shows and what it means**, in one or two sentences.
- **Do not repeat the heading.** "Lighting" is not a caption.
- **Do not describe the picture literally.** "A rectangle with a circle in it" is not a
  caption.
- **Start with the teaching frame** where it helps: "Example: …" or "Side view of …".

| Instead of | Write |
| --- | --- |
| Lighting setup | Side view of a basic setup. The light sits between you and the camera; move it behind you and you become a silhouette. |
| Menu tiers | Example: the shape of a menu. The middle tier does most of the selling. |
| Camera framing | Example: eye-level framing. Keep a strip of headroom above the head. |

The body text must still explain the point in words. A reader who never sees the drawing
should lose nothing.

---

## 6. Photographs

Photographs use `_includes/picture.html` (four variants: desktop and mobile, light and
dark). They are atmosphere, not instruction.

- Decorative frames take `alt=""`.
- Illustrative frames take an educational alt beginning "Illustration:" or "Example:" and
  naming the subject and its purpose.
- No stock photograph presents a person as a performer on this site. See the stock imagery
  disclaimer on the terms page.

---

## 7. Checklists and Sources

Checklists verify; they do not teach. Use the closing `## Checklist` section for short,
testable `- [ ]` items that confirm what the page already explained. Do not introduce new
steps, prices, rules or warnings in the checklist.

- Keep the checklist as the last content section, immediately before `## Sources`.
- Use `- [ ]` for every checklist item, and keep each item short enough to test.
- Do not add another task list elsewhere in the page; diagnostic or response lists inside a
  section stay in prose or bullets.
- End the page with `## Sources`; a guide needs at least one official source.

---

## 8. Before publishing

- [ ] The guide has an order, and the steps follow it.
- [ ] Each step is one action, verb first.
- [ ] No step repeats the section below it.
- [ ] Any figure is labelled, captioned, and explained in the text.
- [ ] Caption makes sense without the drawing.
- [ ] Decorative images are `alt=""`; illustrative ones are described.
- [ ] The checklist is the final content section, before Sources, and contains only testable items from material already explained.
- [ ] No emoji or platform UI screenshots appear in the page.
- [ ] `npm run lint:prose` and `npm run check` pass.
- [ ] Page checked at 390px and 1440px.

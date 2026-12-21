# Stripchat Cam Guides — Starter · Intermediate · Advanced, plus staying safe and My.Club

A complete, three-level Stripchat curriculum from never having streamed to running it
like a business, plus a staying-safe track and a dedicated My.Club pathway. All guides are
original syntheses of the research gathered in this project (`../stripscore-guide`,
`../webcam-bio-seo`, `../stripchat-academy`, `../stripchat-bio-themes/reference`, `../ynot`,
`../myclub`).

The three-level curriculum is Stripchat only. The My.Club pathway covers a separate
platform that connects to a Stripchat account; it has its own rules, help centre and
payouts. No reliance on custom profile themes.

## Editing these files

`cam-guides/` (and `cam-news/`) are the master copy. The site's `_guides/` and `_posts/`
are generated from them by `mandys-house/_build/migrate.py`; edits made there are
overwritten on the next regeneration, and CI fails if they drift.

Guide sources take required YAML front matter. Every source guide needs:

```yaml
---
title: "Short display title"          # optional; defaults to the H1, minus its number
description: "Meta description"       # required; 110–165 characters
related:                              # required; non-empty list of existing guide slugs
  - other-guide-slug
date: 2026-12-10                      # required; YYYY-MM-DD last-edited date
---
# Leading H1
```

- The body must start with exactly one H1, after the front matter.
- Level and order come from the path: `cam-guides/<level>/NN-slug.md` for starter,
  intermediate and advanced, `cam-guides/safety/<pathway>/NN-slug.md` for online and
  in-person, or `cam-guides/myclub/NN-slug.md` for the My.Club pathway. Order numbers must
  be unique and contiguous from 1 within each level/pathway; safety orders map to stages 1–3.
- Unknown front-matter keys, missing fields, duplicate slugs/orders, unresolved `related`
  slugs and files outside these directories are rejected before anything is generated.
  `npm run content:check` runs this validation in CI.

After editing a source file, run `npm run content` in `mandys-house/` to see the drift,
then `npm run content:write` to update the generated files.

## How to use it

- **New to camming?** Start at Level 1 and read in order.
- **Streaming already?** Skim Level 1, then work through Level 2.
- **Experienced and optimising?** Go to Level 3.
- Each guide stands alone but assumes the levels before it.

## Levels

### Level 1 — [Starter](starter/)
For someone who has never webcammed. Orientation, setup, first stream, and the
fundamentals of ranking, discovery, conversion and retention.
→ [Index](starter/README.md) · [Plan](starter/CONTENT-PLAN.md) · 14 guides

### Level 2 — [Intermediate](intermediate/)
The "advanced basics" the starter series doesn't cover, in two halves of 18 guides.
**Core systems (01–10):** positioning and brand, offer architecture, advanced pricing and
testing, production craft, chat and moderation, content systems, analytics, Fan Club,
collaborations and financial management. **Special situations (11–18):** toys and
extensions, seasonal categories, non-nude and Flirting Mode, male models, couples,
disability and chronic illness, and the two Goal guides.
→ [Index](intermediate/README.md) · [Plan](intermediate/CONTENT-PLAN.md) · 18 guides

### Level 3 — [Advanced](advanced/)
Operating like a business: strategy and KPIs, lifecycle conversion, retention
engineering, experimentation at scale, brand/content at scale, studio/agency
operations, legal/tax for scale, and long-term sustainability.
→ [Index](advanced/README.md) · [Plan](advanced/CONTENT-PLAN.md) · 8 guides

## Parallel track and dedicated pathway

### Staying safe — [safety](safety/)
A parallel track outside the three levels: sixteen guides in two pathways. **Online (9):**
accounts, devices and your trail; doxxing, harassment and leaks; OpSec as a system;
streaming without showing your face; scams, phishing and fake platforms; private shows
and recording; social media privacy; impersonation and takedowns; and studio or agency
safety. **In person (7):** meeting someone for the first time, collaborating in person,
touring and events, private meets, photoshoots and bookings, crossing borders, and when
something goes wrong.
→ [Index](safety/README.md) · 16 guides

### My.Club — [myclub](myclub/)
A parallel pathway for the My.Club platform, which connects to a Stripchat account.
Fifteen guides cover connecting accounts, verification, importing content, earning features,
payouts, the Digital Twin, promotion, rules and studio accounts, then playbooks for a first
month, retention, pricing, video calls and a comparison with Stripchat.
→ [Index](myclub/README.md) · 15 guides

## Roadmap

See [CONTENT-PLAN.md](CONTENT-PLAN.md) for the full curriculum and dependencies.

## Ground rules across all levels

- The three-level Stripchat curriculum is Stripchat only: no off-platform payments and no
  promoting other adult streaming sites.
- The staying-safe track sits beside the curriculum: it keeps accounts, devices, privacy
  and in-person meetings out of the business, and it does not change the guide order.
- The My.Club pathway is separate: follow My.Club's own rules and the guidance in
  `myclub/`; do not present My.Club as owned by Stripchat.
- 18+, consent, and privacy first.
- No dependence on custom profile themes.

## Note

Educational content, not financial, legal, or tax advice. Platform features, fees and
minimums change — verify current details on Stripchat.

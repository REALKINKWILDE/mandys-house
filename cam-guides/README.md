# Stripchat Cam Guides — Starter · Intermediate · Advanced

A complete, three-level curriculum for building a Stripchat cam career, from never
having streamed to running it like a business. All guides are original syntheses of the
research gathered in this project (`../stripscore-guide`, `../webcam-bio-seo`,
`../stripchat-academy`, `../stripchat-bio-themes/reference`, `../ynot`).

Stripchat only. No reliance on custom profile themes.

## Editing these files

`cam-guides/` (and `cam-news/`) are the master copy. The site's `_guides/` and `_posts/`
are generated from them by `mandys-house/_build/migrate.py`; edits made there are
overwritten on the next regeneration, and CI fails if they drift.

Guide sources take optional YAML front matter. Everything else — body and the leading
H1/subtitle — is used as written:

```yaml
---
title: "Short display title"          # default: the H1, minus its number
description: "Meta description"       # default: first real paragraph
related:                              # optional related-guide slugs
  - other-guide-slug
date: 2026-12-10                      # optional last-edited date
---
```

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
→ [Index](starter/README.md) · [Plan](starter/CONTENT-PLAN.md) · 13 guides

### Level 2 — [Intermediate](intermediate/)
The "advanced basics" the starter series doesn't cover: positioning and brand, offer
architecture, advanced pricing and testing, production craft, chat and moderation,
content systems, analytics, Fan Club, collaborations, and financial management.
→ [Index](intermediate/README.md) · [Plan](intermediate/CONTENT-PLAN.md) · 10 guides

### Level 3 — [Advanced](advanced/)
Operating like a business: strategy and KPIs, lifecycle conversion, retention
engineering, experimentation at scale, brand/content at scale, studio/agency
operations, legal/tax for scale, and long-term sustainability.
→ [Index](advanced/README.md) · [Plan](advanced/CONTENT-PLAN.md) · 8 guides

## Roadmap

See [CONTENT-PLAN.md](CONTENT-PLAN.md) for the full curriculum and dependencies.

## Ground rules across all levels

- Stripchat only; no off-platform payments, no promoting other adult streaming sites.
- 18+, consent, and privacy first.
- No dependence on custom profile themes.

## Note

Educational content, not financial, legal, or tax advice. Platform features, fees and
minimums change — verify current details on Stripchat.

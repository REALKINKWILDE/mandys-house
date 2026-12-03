# Style Guide — Cam News

Consistent, honest, useful articles. This governs every day's piece.

## Audience
A Stripchat cam model, from brand-new to intermediate. Assume intelligence, not prior
knowledge. Explain jargon once, then use it.

## Format (per article)
- **Front matter:** `day`, `date`, `category`, optional `series`, `title`, `status`.
- **Length:** ~600–900 words. News-style: tight, scannable.
- **Structure:**
  1. One-paragraph hook stating the problem/opportunity.
  2. 3–6 short sections with `##` headings.
  3. A "Common mistakes" or "What to avoid" block where relevant.
  4. A **Checklist** (tick boxes).
  5. A `## Sources` section of direct Stripchat Support Center links, each marked
     *(checked 3 December 2026)*.
- **Tone:** direct, practical, no hype, no shame. Second person ("you").

## Uniqueness
- One topic per day; **never repeat a topic**.
- Series (Part 1…N) are the only permitted overlap, and each part must cover a distinct
  angle — not rehash the previous part.
- Before writing, check `tracker.json` and the calendar for near-duplicates; rename the
  angle if needed.

## SEO (light touch)
- Title: specific, benefit-led, ~50–65 characters.
- First paragraph: include the main keyword naturally.
- Use one `#` H1 (the title), `##` for sections.
- Include searchable terms (e.g. "StripScore", "tip menu", "Fan Club") naturally.
- Filenames are slugs generated from the title.

## Accuracy rules
- Prefer current official Stripchat Support Center articles, Terms of Use and Community
  Guidelines. Cite the exact article URL and its checked date.
- Attribute platform descriptions to Stripchat; do not present them as independent proof
  or guaranteed outcomes. Promotions are claims, not promises.
- **Never state:** a guaranteed income or ranking; a fixed payout day as universal;
  invented revenue shares, minimums or provider lists; or guarantees about geo-blocking
  or takedown. Point readers to the live article and their dashboard.
- **Industry updates:** do **not** fabricate events, prices, dates, or policy changes.
  Verify against current sources before publishing; frame uncertain claims as analysis
  and add a "verify current details" note.
- Health, legal and tax pieces are general guidance, not advice; direct readers to local
  professionals and note that rules vary by jurisdiction.

## Compliance
- Stripchat only; no other platforms, no off-platform payments for platform activity,
  no promoting other adult streaming sites.
- 18+, consent, privacy. Geo-blocking and takedown are limited controls, not guarantees.
- Not financial, legal, or tax advice.

## Front matter example
```
---
day: 11
date: "2026-12-14"
category: "Tips & Tricks"
title: "..."
status: "published"
---
```

## Checking your work
- [ ] Unique topic (not in calendar already).
- [ ] 600–900 words.
- [ ] Hook + 3–6 sections + checklist.
- [ ] `## Sources` with direct, dated Stripchat links.
- [ ] No fabricated news/facts, no guarantees, no other platforms.
- [ ] `status: "published"` set, then run `sync_status.py`.

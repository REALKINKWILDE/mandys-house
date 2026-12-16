# Cam News — 365-Day Article System

A year of daily articles (one unique topic per day) for a Stripchat-focused cam
audience. Topics span tips & tricks, SEO & marketing series, monetisation, content,
retention, tech, safety/legal, industry analysis, StripScore, mindset, business, and
year-end planning.

## What's here now

- **`EDITORIAL-CALENDAR.md`** — all **365** days, with dates, category, series label and
  status. No topic is repeated; series are explicitly numbered (e.g. *SEO & Marketing
  Part 1…12*).
- **`articles/`** — **365 day files** (~84,000 words). Each has full front matter
  (`day`, `date`, `title`, `category`, `series`, `status`, `description`), a hook, sections,
  a checklist and a `## Sources` section of dated Stripchat Support Center links (checked
  3 December 2026). All finished drafts currently carry `status: "published"`; that status
  is editorial bookkeeping — the shifted `date` decides when each one goes live, so many
  are still future-dated on the site.
- **`roundups/`** — **12 monthly "best of" posts**, one per month theme, each with a
  short intro, six curated highlights and a full month index (see below).
- **`tracker.json`** — machine-readable status of every day.
- **`STYLE-GUIDE.md`** — how each article is written (format, length, SEO, accuracy,
  and the rule for "industry updates").
- **`generate_calendar.py`** — regenerates the calendar/stubs.
- **`generate_roundups.py`** — builds the 12 monthly roundups from `tracker.json`.
- **`sync_status.py`** — reads article front matter and updates the tracker + calendar.

## Coverage and series

Twelve monthly themes (≈30 topics each). Multi-part series are the only place topics
repeat a theme, and each part is a distinct angle:

- SEO & Marketing — Parts 1–12
- Pricing Psychology — Parts 1–5
- Content Engine — Parts 1–4
- StripScore Deep Dive — Parts 1–5

## Monthly roundups

Twelve "best of the month" posts sit in **`roundups/`**, one per monthly theme. Each
contains a 60–90 word framing of the month, **six curated highlights** (deep-linked to
`../articles/`), a full index table of every article that month, and a "carry it forward"
close that points at the next month. Start at [`roundups/README.md`](roundups/README.md)
for the index, or jump straight to a theme:

| Month | Theme | Month | Theme |
|---|---|---|---|
| 1 | [Foundations & Quick Wins](roundups/month-01-foundations-quick-wins.md) | 7 | [Safety, Privacy & Legal](roundups/month-07-safety-privacy-legal.md) |
| 2 | [SEO & Marketing](roundups/month-02-seo-marketing.md) | 8 | [Industry Trends & Analysis](roundups/month-08-industry-trends-analysis.md) |
| 3 | [Monetisation & Pricing](roundups/month-03-monetisation-pricing.md) | 9 | [StripScore & Discovery](roundups/month-09-stripscore-discovery.md) |
| 4 | [Content & Social](roundups/month-04-content-social.md) | 10 | [Mindset, Health & Sustainability](roundups/month-10-mindset-health-sustainability.md) |
| 5 | [Retention & Community](roundups/month-05-retention-community.md) | 11 | [Scaling & Business](roundups/month-11-scaling-business.md) |
| 6 | [Tech & Production](roundups/month-06-tech-production.md) | 12 | [Year in Review & Planning](roundups/month-12-year-in-review-planning.md) |

## Maintaining the system

1. New articles go in `articles/` with correct front matter. Keep `status: "planned"`
   while drafting and change it to `status: "published"` when the article is finished.
   Update `updated` when the text changes.
2. Run `python3 sync_status.py` to refresh `tracker.json` and `EDITORIAL-CALENDAR.md`
   from the article front matter.
3. Re-run `python3 generate_roundups.py` to rebuild the monthly roundups from the
   tracker — it regenerates all 12 files and the index, so edits flow through.
4. Regenerate the site copy from `mandys-house/` (`npm run content`, then
   `npm run content:write`) and commit the source and generated files together.

`status` is editorial bookkeeping only — what actually decides when an article goes live
is its `date`, shifted back by 93 days by `mandys-house/_build/migrate.py`. A due date
publishes on the next deploy; a future date is held for the daily rebuilds (06:17 UTC,
retried at 12:17 UTC).
Keep draft dates in the future so placeholder files never deploy. The full workflow is in
the repository root `README.md`.

## Important: accuracy for "industry updates"

- Evergreen guides use facts from the research gathered in this repo
  (`../stripscore-guide`, `../webcam-bio-seo`, `../cam-guides`, `../stripchat-academy`).
- **Industry-update days must be fact-checked against current sources before
  publishing.** The system will not invent breaking news, prices, or policies; where a
  claim is time-sensitive, it's framed as analysis and flagged for verification.
- Platform features, fees and minimums change — always verify on Stripchat before
  relying on them.

## Ground rules
- Stripchat only; no off-platform payments, no promoting other adult streaming sites.
- 18+, consent, privacy.
- Educational content, not financial/legal/tax advice.

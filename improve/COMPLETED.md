# Completed improvement log

Completed items are merged to `main` and verified by the build/test workflow.
Dates are UTC. New entries go at the top.

| Date | Completed | What changed | Evidence |
| --- | --- | --- | --- |
| 2026-12-17 | Improvement audits added to the repo | Added the seven read-only audits under `improve/` and the index/status file so the roadmap can be tracked in version control. | PR #33, commit `7f649a3` |
| 2026-12-17 | Trust and accessibility quick wins | Removed placeholder testimonials sitewide. Removed the sitewide “under construction” notice. Replaced the dead Support CTA with a **Ways to help** page and changed the header/mobile CTA to **Start here**. Fixed the nested mobile table scroller. Fixed the `aside` landmark nested inside `<main>` on article and roundup pages. Made table region labels unique. Corrected false claims in the accessibility and privacy pages. Added a **Reference shelf** to every guide linking the glossary, first-week checklist, Tip Menu templates and FAQ. | PR #32, commit `897ad72`; live verified |
| 2026-12-17 | Guide library rewrite, fact-check and cross-link pass | Rewrote and strengthened all 48 guides against the official Stripchat and My.Club snapshots (309 + 90 articles checked 17 December 2026). Strengthened all ten My.Club guides. Removed third-party source links and references; guides now link only to official platform pages. Corrected confirmed factual errors (studio detachment, Tuesday payout cycle, 2FA recovery, new-model 30-day clock, ticket-show pricing, Personal Offers timing, Tip Menu 50/30 conflict, prohibited subscription sites, safety advice, My.Club attribution/URL/claim fixes). Removed major duplication and added the missing contextual cross-links; final graph: 48 guides, 327 in-body links, avg 6.8, no orphans, broken or duplicate targets. Added internal SEO: metadata fixes on hand-authored pages, FAQPage and ItemList schema, category-page related guides, roundup guide links, `articleSection` display names, guide/roundup metadata and sitemaps. | PR #31, commit `e24b7f9`; CI passed; live verified |

## Verified after each completed item

- `npm run content:check` — generated guides and category pages up to date
- `npm run check` — 223 pages checked, 0 broken links, 0 duplicate ids, 0 unrendered Liquid, 0 sitemap problems
- `npm run lint` — JavaScript, CSS, Markdown and prose checks pass
- Published workflow — Build, test and deploy passes and deploys to GitHub Pages

## Not yet completed

Search 2.0, the reader progress/checklist layer, the start-here router and hub upgrades,
the privacy-first calculators/toolkit, glossary/FAQ/resource upgrades, the My.Club factual
gaps and the content-gap guides are tracked in `README.md` and the individual audit files.
They are not marked complete here until merged and verified.

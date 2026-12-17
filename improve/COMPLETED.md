# Completed improvement log

Completed items are merged to `main` and verified by the build/test workflow.
Dates are UTC. New entries go at the top.

| Date | Completed | What changed | Evidence |
| --- | --- | --- | --- |
| 2026-12-17 | Telegram group cross-link | Added a second inline button on automatic Telegram article posts linking to the discussion group @mandyshousegroup; configurable through TELEGRAM_GROUP_URL; documented linking the group as the channel's discussion group for native comment threads. | PR #37 |
| 2026-12-17 | Authority pages, five new My.Club guides, five extra reference guides, topics hubs, feature and identity sections, technical P1s and real testimonials | Added `/editorial/`, `/corrections/`, `/updates/` and `/community/`, with header/footer links and guide correction/share links. Added My.Club guides 11-15 (first 30 days, retention/messaging, pricing/bundles/tests, video calls, My.Club and Stripchat comparison), taking the library to 53 guides / 15 My.Club guides. Added four reference guides (private shows and Cam2Cam, recordings and consent, account appeals, stream troubleshooting). Added topic hubs (`/topics/`, getting seen, pricing and money, privacy and safety, first 30 days) and an in-body post-to-guide block. Added official-source feature sections to seven Stripchat guides and identity/accessibility sections to four. Tech: hardened PWA check against undici flakes, trimmed precache warm-up, skip-link focus, print colour tokens, lightbox currentSrc. Restored 13 real reader quotes on home, level hubs, About, Resources and Support. | PR #36; CI passed |
| 2026-12-17 | Search 2.0, reader layer, start router, tools and My.Club fixes | Implemented Search 2.0 with body/heading excerpts, resource and hub results, level/type filters, highlighted snippets, section deep links and zero-result recovery. Added interactive checklists with local persistence and print, local reading progress and continue card, compact guide contents/mobile controls, byline/reviewed/source count/correction link, and cross-level pager. Added start-here router on /guides/ and 404, level-hub read times and handoffs, and guidebook map totals. Added privacy-first token calculator, revenue-per-hour calculator, interactive Tip Menu builder and /tools/ hub. Added glossary anchors/search, FAQ grouping/search, resource breadcrumbs/TOC/next-step blocks. Applied My.Club P0 factual corrections (posting cadence, second verification, UK availability, 9 income levers, dynamic Terms date, Personal Page caveat, Dream Goal/prohibited lists/AVN Stars attribution). | PR #35; CI passed |
| 2026-12-17 | Improvement audits added to the repo | Added the seven read-only audits under `improve/` and the index/status file so the roadmap can be tracked in version control. | PR #33, commit `7f649a3` |
| 2026-12-17 | Trust and accessibility quick wins | Removed placeholder testimonials sitewide. Removed the sitewide “under construction” notice. Replaced the dead Support CTA with a **Ways to help** page and changed the header/mobile CTA to **Start here**. Fixed the nested mobile table scroller. Fixed the `aside` landmark nested inside `<main>` on article and roundup pages. Made table region labels unique. Corrected false claims in the accessibility and privacy pages. Added a **Reference shelf** to every guide linking the glossary, first-week checklist, Tip Menu templates and FAQ. | PR #32, commit `897ad72`; live verified |
| 2026-12-17 | Guide library rewrite, fact-check and cross-link pass | Rewrote and strengthened all 48 guides against the official Stripchat and My.Club snapshots (309 + 90 articles checked 17 December 2026). Strengthened all ten My.Club guides. Removed third-party source links and references; guides now link only to official platform pages. Corrected confirmed factual errors (studio detachment, Tuesday payout cycle, 2FA recovery, new-model 30-day clock, ticket-show pricing, Personal Offers timing, Tip Menu 50/30 conflict, prohibited subscription sites, safety advice, My.Club attribution/URL/claim fixes). Removed major duplication and added the missing contextual cross-links; final graph: 48 guides, 327 in-body links, avg 6.8, no orphans, broken or duplicate targets. Added internal SEO: metadata fixes on hand-authored pages, FAQPage and ItemList schema, category-page related guides, roundup guide links, `articleSection` display names, guide/roundup metadata and sitemaps. | PR #31, commit `e24b7f9`; CI passed; live verified |

## Verified after each completed item

- `npm run content:check` — generated guides and category pages up to date
- `npm run check` — 245 pages checked, 0 broken links, 0 duplicate ids, 0 unrendered Liquid, 0 sitemap problems
- `npm run lint` — JavaScript, CSS, Markdown and prose checks pass
- Published workflow — Build, test and deploy passes and deploys to GitHub Pages

## Not yet completed

Content-gap and feature guides, editorial standards/corrections/changelog, original data
survey, community/distribution, and the remaining technical P1s are tracked in `README.md`
and the individual audit files. They are not marked complete here until merged and verified.

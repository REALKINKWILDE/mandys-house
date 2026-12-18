# Review 2

Whole-site review of Mandy's House, started and closed 17 December 2026. This folder holds the
second-review audit reports and the fix summary. The first review's audits and completed log
are in [`../review-1/`](../review-1/).

## Reports

- [`audit-content.md`](audit-content.md) — content, editorial consistency and IA (43 findings)
- [`audit-technical.md`](audit-technical.md) — technical, accessibility, performance and resilience (30 findings)
- [`audit-seo-ia.md`](audit-seo-ia.md) — organic SEO, IA and internal linking (30 findings)
- [`audit-ux-trust.md`](audit-ux-trust.md) — reader experience, trust, inclusion and conversion (32 findings)

## Fixes shipped

The P0/P1 findings were fixed in PR #45 (17 December 2026):

- Trust and positioning: Stripchat-first wording with the separate My.Club pathway; home
  feature card now reads the live guide number and reading time; founder lyric and third-party
  attribution removed; testimonial provenance reconciled in the corrections log; unsupported
  “checked by working ones” claim reworded; roundups cadence corrected; glossary expanded by
  23 terms and subtitle corrected.
- Dead links and resilience: all links to the unresolved `ideas.mandys.house` removed and
  `/resources/content-ideas/` turned into a pause notice; offline page no longer links an
  uncached search page; precache trimmed to guides, resources, tools, topics, chrome and 20
  newest posts; remaining local CSS/JS URLs versioned; mega-menu keyboard and touch fallbacks.
- Discovery and IA: BreadcrumbList added where visible crumbs exist; pagination trail fixed;
  Search index now covers all 11 resources, 4 tools and 6 topic hubs; My.Club guides gained the
  reference shelf; topic hubs updated and an Identity & access hub added; three series hubs
  created; journal categories renamed Threads; overlong titles shortened; sitemap includes
  series hubs; 404 router approved path now starts at guide 06.
- Editorial consistency: Tip Menu 50-vs-30 conflict disclosed where used; Goal guides 17/18
  deduplicated; starter couples section trimmed to a baseline with a link; day-008 Goal
  guidance corrected; she/her defaults replaced; orphan sentence fixed; new reference and
  tool links added from relevant guides.
- Journal: all 365 articles rewritten to the updated skill (CEFR A2–B1 British English, short
  sentences, official sources only, checked 17 December 2026), plus the first 48 rewritten in
  PR #42.

### Founder decisions resolved

The open founder items were decided on 18 December 2026 and are recorded in
[`../founder-decisions.md`](../founder-decisions.md): keep the reader quotes; use anonymous,
softer working-model wording; no external crisis-directory exception; run a free newsletter
with paid options later; keep local licensed stock photography; leave community channels as
they are; stay ad-free and affiliate-free with a tip jar later; ignore the survey for now.

P2 polish shipped in PR #49: search-page payload trim, global font preload reduction, image
dimension/lazy-loading audit, sitemap lastmod and richer schema. Conservative CSS
consolidation shipped in PR #51 (main.css source -10.7%, shipped CSS -12.8%; computed-style
equivalence checked across representative pages and themes). Automated image-credit checks
and further payload/P2 trims shipped in the newsletter/technical pass of 18 December 2026.

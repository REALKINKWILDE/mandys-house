# Analytics

What we measure, with what, and what changed before it went live.

**Status: implemented with Umami Cloud (16 December 2026).** Production pages load the
cookieless Umami script (`cloud.umami.is/script.js`, website id
`90799533-6aeb-4262-988f-7703d130096c`), which sends events to `gateway.umami.is`. The
snippet is gated on `jekyll.environment == "production"`, so local builds and previews do
not report. The site privacy policy, about page, homepage facts and footer now say that
cookieless analytics is in use; the privacy policy is dated 16 December 2026. The CSP
allows `https://cloud.umami.is` for scripts and `https://gateway.umami.is` for connections,
and `check_links.py` allowlists `cloud.umami.is` as the only third-party subresource host.
The rest of this document records the decision and the checks behind it.

---

## The constraint that decides almost everything

The site is **static, on GitHub Pages**. That rules out whole categories before
cost or features matter:

- **No access logs.** You cannot analyse server logs, because GitHub does not
  give them to you.
- **No server-side code.** No PHP, no Node, no edge middleware. Anything
  measured has to be measured by a script in the visitor's browser.
- **No cookies worth setting.** You could set them, but see the promise below.
- **Advertising-based tools are out** before we start: they exist to build a
  cross-site profile, which is the exact opposite of what this site promises.

## What GitHub gives you free

Repository → **Insights → Traffic**. Views, unique visitors, referring sites,
clones, and popular paths — for the **repository**, not the published site. It
covers 14 days and cannot be extended or exported.

It is a useful sanity check ("is anyone even finding this?") and nothing more.
It will not tell you which page a visitor read, how long they stayed, or where
they came from beyond a referring URL.

## The promises this had to survive

Before this change, the site stated:

| Page | Former claim |
| --- | --- |
| Home | "**0** trackers or ads" |
| Privacy | "There is no analytics script, no advertising pixel, no social embed" |
| Privacy | "This site sets no cookies" |
| About | "There is no analytics script on this site by default" |

The live pages now say cookieless Umami analytics is in use, and the privacy policy is
dated 16 December 2026. The bar is still set by the site: analytics must be cookieless
and privacy-respecting, and any change must update the pages and date the policy in plain
language.

And it already commits to the future it wants:

> If this policy changes — for example if I ever add a **privacy-respecting,
> cookieless analytics tool** — it will be updated here with a date, and it will
> be described in plain language rather than a paragraph of legalese.

So the bar is set by the site itself: whatever goes in must be cookieless and
privacy-respecting, and adding it means editing all three pages and dating the
privacy update. That is not paperwork — it is the promise.

## The build will refuse it (on purpose)

`_build/check_links.py` fails the build if any page loads a third-party
subresource, and reports `third-party assets 0`. An analytics snippet is exactly
that, so it will fail.

That is the guard working as designed: a third-party dependency should be a
visible, reviewed exception rather than silent drift. Implementation is one small
change to the checker — an explicit allowlist, e.g.

```python
# Hosts that may be loaded as subresources, with the reason.
ANALYTICS_HOSTS = {"plausible.io"}
```

and in `check_external()`, skip a match whose netloc is in that set. The diff is
then the record of the decision.

One honest gap: the checker looks at `<script src>`, `<link>`, `<img>`,
`<iframe>`, `srcset` and CSS `url()`. It does **not** inspect JavaScript network
calls. A beacon sent with `fetch()` or `navigator.sendBeacon()` to a vendor
endpoint would pass the checker silently. If you add analytics, note the
endpoint in the privacy page — the checker will not catch it for you.

---

## Your four requirements

| What you asked for | Reality |
| --- | --- |
| **Visitor locations** | Country level only for cookieless tools. Also skewed — see the VPN caveat below. |
| **Pages visited** | Every option does this well. It is the easy part. |
| **Visit length** | Needs periodic "still here" pings. Only some tools send them. |
| **Time on page** | Same mechanism as visit length. This is the differentiator. |

## The options

Ordered by fit for this project, not by popularity.

| Tool | Cookies | Location | Visit length | Time on page | Cost | Self-host |
| --- | --- | --- | --- | --- | --- | --- |
| **Plausible** | No | Country | Yes | Yes | ~£9/mo (check current) | Yes, free (AGPL) |
| **Umami** | No | Country | Yes | Yes | Free tier, then paid | Yes, free |
| **Fathom** | No | Country | Yes | Yes | ~£12/mo (check current) | No |
| **Cloudflare Web Analytics** | No | Country | Partial | **No** | Free | n/a |
| **GoatCounter** | No | Country | **No** | **No** | Free for personal use | Yes, free |
| **Simple Analytics** | No | Country | Yes | Yes | Paid | No |
| **Matomo** | Optional | Country, region | Yes | Yes | Free self-host | Yes (PHP + MySQL) |

Prices above are indicative and drift; check the vendor's page before deciding.

### Plausible — recommended

Meets all four requirements, cookieless, no personal data, no consent banner in
practice, ~1KB script, one clean dashboard. European hosting. The engagement
pings are what make "visit length" and "time on page" actually work.

Cost is the only downside. Self-hosting is free but needs a server and a
database, which this project otherwise does not have.

### Umami — best free option

Open source, cookieless, similar metrics including average visit time. Hosted
free tier covers a small site; self-hosting is a Docker container. Choose this
over Plausible if the budget is zero and you do not mind a smaller ecosystem.

### Fathom — equivalent to Plausible

Same strengths, slightly different dashboard, slightly higher price. Pick
whichever reads better to you; there is no technical reason to prefer one.

### Cloudflare Web Analytics — free, but drops a requirement

Free, cookieless, no fingerprinting, good country and path reporting, plus Core
Web Vitals. It has **no time on page and no visit duration**, so it fails one of
your four requirements. Worth it only as a zero-cost stopgap, and it works best
with a custom domain in front of Cloudflare.

### GoatCounter — free, drops two requirements

Lovely and minimal, free for personal use, but it reports pageviews, referrers
and countries only. No session duration, no time on page. If you can live
without engagement time, it is the cheapest thing that works.

### Matomo — capable but wrong shape here

Powerful and can be configured cookieless, but self-hosting means PHP and MySQL,
and the default configuration is cookie-based with a consent banner. Far more
operational surface than a static site warrants.

---

## What not to use, and why

**Google Analytics 4.** Cookie-based, so UK PECR/UK GDPR effectively require a
consent banner — a pop-up on a site whose privacy page promises "no pop-ups, no
sign-up walls". It also ships visitor data to Google, and this audience is made
of adult performers for whom that is a safety question, not a preference. It is
a slower script than any option above. And it directly contradicts "0 trackers
or ads". Use the alternatives or freeze the site as static.

**Session recorders — Hotjar, Microsoft Clarity, FullStory.** These record the
DOM and replay the visit. Even with inputs masked, a replay of a page about
doxxing, leaks and safety practices is a liability, and the scripts are heavy.
Not appropriate for this audience at any settings.

**Advertising pixels of any kind.** No exceptions.

---

## Caveats that will make the numbers look wrong

Worth knowing before you interpret a dashboard.

- **VPNs.** A meaningful share of this audience routes through a VPN. Country
  data will be noisy and will over-report a few hosting locations. Treat country
  as a rough signal, never as a claim about who the readers are.
- **Ad blockers.** Cookieless tools appear on some block lists (EasyPrivacy
  blocks several). Expect 20–40% of traffic missing, possibly more here.
- **"Visit duration" is not reading time.** It measures the gap between first and
  last event. A visitor who reads one page and leaves counts as 0s or is dropped
  from the average entirely. Every tool in the table behaves this way.
- **"Unique visitors" is daily.** Cookieless tools hash the visitor with a
  daily-rotating salt, so a monthly unique count is the sum of daily uniques,
  not the number of different people. Expect it to look high.
- **Bots.** Filtered imperfectly everywhere.

---

## Recommendation

1. **Plausible**, if a small monthly fee is acceptable. It is the only option here
   that meets all four requirements with no server to run and no banner to show.
2. **Umami Cloud**, if it must be free. Same shape, weaker polish.
3. **Nothing at all** is also defensible: the current privacy page is a genuine
   differentiator for this audience, and "we do not measure you" is a strong
   statement to be able to make.

If you pick 1 or 2, budget an hour for the changes below — not for the snippet,
which is one line.

---

## Before it went live

The snippet is the easy part. These are the parts that make it honest.

1. **Indexing is already on.** `noindex_site: false` is set in `_config.yml`, so
   search traffic can arrive and dashboards will have data (Lighthouse SEO now
   passes `is-crawlable`). If it is ever flipped back to `true`, search traffic
   drops to zero and every dashboard goes empty.
2. **Update three pages**, with a date on the privacy policy:
   - `privacy/index.md` — which tool, what it collects, that it sets no cookies,
     and where the data is stored.
   - `about/index.md` — "no analytics script" needs a qualifier.
   - `_layouts/home.html` — "0 trackers or ads" needs rewording.
3. **Allowlist the host** in `_build/check_links.py`, so the build passes visibly
   rather than by accident.
4. **Gate the snippet to production**, so local builds and previews do not pollute
   the data:

   ```liquid
   {%- if jekyll.environment == "production" %}
     <script defer data-domain="your-domain" src="https://plausible.io/js/script.js"></script>
   {%- endif -%}
   ```

   `jekyll serve` runs in development, so this keeps your own browsing out of the
   numbers. Confirm the deploy workflow sets `JEKYLL_ENV=production`.
5. **Consider self-hosting the script file** in `assets/js/` and pointing it at the
   vendor's endpoint. It makes the script first-party (fewer ad blockers, and the
   build guard stays clean for the script itself), at the cost of re-downloading
   it when the vendor ships an update. The beacon still leaves to the vendor.
6. **Re-run the checks.** Lighthouse (`performance`, `best-practices`) and
   `npm run perf:frames` — a third-party script is the first thing this site has
   ever loaded from another origin, and it should not be the thing that costs the
   60fps or the 100s.
7. **Search Console and Bing Webmaster Tools are set up.** Both are registered
   with the site, with `https://mandys.house/sitemap.xml` to submit or keep
   submitted. They give queries and impressions, which no analytics tool can.

## Free baseline you can do today

Without changing anything:

- Repository → Insights → Traffic, for a rough view of referrals and clones.
- Google Search Console and Bing Webmaster Tools, already registered for the
  live site, for queries, impressions and indexed pages — the useful baseline
  while no analytics script is installed.
- Nothing else is needed: the site is live and indexable (`noindex_site: false`),
  so leaving analytics unimplemented costs no search visibility.

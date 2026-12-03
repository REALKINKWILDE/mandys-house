#!/usr/bin/env python3
"""
Generate 12 monthly "best of" roundup posts from tracker.json.

Each roundup:
  - front matter
  - written intro (per month)
  - curated highlights with one-line blurbs
  - full index of every article that month (linked)
  - a closing / what to carry forward

Run: python3 generate_roundups.py
"""
import json, os, re, collections

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "roundups")
os.makedirs(OUT, exist_ok=True)

rows = json.load(open(os.path.join(BASE, "tracker.json"), encoding="utf-8"))
by_day = {r["day"]: r for r in rows}

# month theme -> (short title, intro, highlights[(day, blurb)], closing)
CONFIG = {
"Foundations & Quick Wins": (
 "Foundations & Quick Wins",
 "The opening month is about getting set up and going live without wasting your first weeks. "
 "These pieces cover the fundamentals: the profile fields that matter, your first broadcast, "
 "private shows, the New Model window, and an honest look at month-one income.",
 [(1, "The seven profile fields that actually move StripScore — fix these before chasing traffic."),
  (12, "A beginner's guide to private shows: expectations, pricing, and protecting your rating."),
  (16, "How to use the New Model window so the boost lands on a profile that converts."),
  (21, "The three metrics to check after every stream, and how to act on them."),
  (29, "The honest truth about month-one income — why a quiet start isn't failure."),
  (31, "What to change after your first month, based on your own data.")],
 "Carry forward: a complete profile, a schedule you can keep, and the habit of reviewing each stream. "
 "Everything in the next month builds on that base."
),
"SEO & Marketing": (
 "SEO & Marketing",
 "Discovery is the theme this month: where viewers come from, the words they search, and how to "
 "build a funnel that turns social attention into profile clicks. It closes with a 90-day plan you "
 "can run as-is.",
 [(32, "How discovery works on Stripchat — the inside and outside funnels explained."),
  (33, "Choosing keywords viewers actually search, without keyword-stuffing your bio."),
  (34, "Writing a bio that ranks and converts, with a simple structure."),
  (36, "Building a link-in-bio page that turns one link into a stream of profile clicks."),
  (43, "The 90-day SEO action plan: foundations, content engine, then optimisation."),
  (47, "Hashtags: what actually helps on adult-friendly platforms, and what to ignore.")],
 "Carry forward: a keyword-led bio, accurate tags/topic, and one social funnel you can sustain. "
 "Next month turns attention into revenue."
),
"Monetisation & Pricing": (
 "Monetisation & Pricing",
 "This month is about the money mechanics: anchoring, bundles, goal design, private pricing, and "
 "how to raise prices without losing regulars. If revenue per hour drives your rank, these are the "
 "levers that matter most.",
 [(61, "Anchoring your menu so mid-priced offers feel reasonable."),
  (64, "Pricing private shows per minute — and why cheap privates can hurt your rating."),
  (67, "The three-tier menu that fits any niche: impulse, core, premium."),
  (70, "The economics of a 1,000-token goal, in real money."),
  (79, "Building a whale-worthy VIP experience without being manipulative."),
  (83, "Testing one price change at a time so you actually learn something.")],
 "Carry forward: a tiered menu with an anchor, one private offer, and a habit of measuring revenue "
 "per hour. Next month is about feeding that engine with content."
),
"Content & Social": (
 "Content & Social",
 "Consistency is a system, not a personality trait. This month builds a content engine: pillars, "
 "batch shooting, repurposing, a sustainable calendar, and the metrics that tell you what's working.",
 [(92, "Content pillars and idea banks so you never start from a blank page."),
  (93, "Batch shooting a week of content in one focused session."),
  (94, "The repurposing matrix: one shoot, many assets."),
  (96, "The 80/20 rule for promo vs value that keeps your feed worth following."),
  (110, "Turning stream highlights into a steady supply of clips and stills."),
  (116, "Thumbnails that earn the click — clear, legible, on-brand.")],
 "Carry forward: a weekly batch session, a content bank, and a posting rhythm you can keep. "
 "Next month focuses on keeping the people that content brings in."
),
"Retention & Community": (
 "Retention & Community",
 "Acquisition fills the room; retention fills the bank. This month covers the retention maths, "
 "rituals, Fan Club onboarding, churn causes, VIP treatment, and community norms that protect you.",
 [(123, "The retention maths every model should know, and why returning viewers win."),
  (125, "Building rituals that create appointments in your audience's week."),
  (127, "Fan Club onboarding that sticks — welcome, explain, deliver fast."),
  (128, "The top five causes of churn and how to fix the biggest one."),
  (133, "The VIP experience blueprint for your top regulars."),
  (149, "Measuring churn properly so you can actually reduce it.")],
 "Carry forward: a schedule you keep, one ritual, and recognition for regulars. Next month goes "
 "deep on the technical side of the stream."
),
"Tech & Production": (
 "Tech & Production",
 "Good audio and a stable stream are cheap wins that compound. This month covers mics, OBS scenes, "
 "bitrate vs resolution, lighting for different skin tones, echo, backups, and a pre-stream checklist.",
 [(154, "Audio first: the mic upgrade that matters more than your camera."),
  (155, "OBS scenes every model should build — starting, main, BRB, ending."),
  (156, "Bitrate vs resolution: matching settings to your upload."),
  (169, "Reducing echo in a small room with a few cheap fixes."),
  (178, "The 10-point pre-stream tech checklist that prevents most disasters."),
  (181, "When to replace your webcam — and when the camera isn't the problem.")],
 "Carry forward: clean audio, a stable connection, and a two-minute pre-stream test. Next month "
 "covers the safety and legal foundations that protect it all."
),
"Safety, Privacy & Legal": (
 "Safety, Privacy & Legal",
 "This month is the protect-yourself series: privacy setup, region controls, scams, chargebacks, "
 "DMCA, leaks, consent records, identity protection, taxes, and knowing when to get professional help.",
 [(184, "The privacy setup every model needs, from 2FA to clean backgrounds."),
  (188, "Using DMCA takedowns effectively when content leaks."),
  (190, "A calm, step-by-step plan for when content leaks."),
  (192, "Why age verification is non-negotiable for everyone on camera."),
  (203, "Off-platform requests and why accepting them can get you banned."),
  (213, "A personal safety checklist you can run periodically.")],
 "Carry forward: locked-down privacy, on-platform-only payments, and a leak plan you've read once. "
 "Next month steps back to look at the industry."
),
"Industry Trends & Analysis": (
 "Industry Trends & Analysis",
 "A month of reasoned analysis rather than breaking news: how camming is changing, subscription "
 "fatigue, AI companions, payment trends, regulation, platform competition, and a framework for "
 "judging which trends deserve your attention.",
 [(215, "How live camming is changing — and which shifts actually affect you."),
  (217, "Subscription fatigue and what it means for Fan Club retention."),
  (219, "AI companions vs live camming: where live keeps the edge."),
  (224, "The economics of freemium camming in plain terms."),
  (231, "The role of agencies and studios — what to check before signing."),
  (244, "A filter for evaluating trends so you don't chase every one.")],
 "Carry forward: a clear position in the market and a filter for trends. Verify current specifics "
 "before acting on anything time-sensitive. Next month goes deep on ranking."
),
"StripScore & Discovery Deep Dive": (
 "StripScore & Discovery",
 "Everything ranking, in one place: the official stripScore factors, revenue per hour in practice, "
 "profile completeness, consistency and decay, contests, the New Model window, and a 90-day plan.",
 [(246, "StripScore Part 1: the official factors, and the 50–80% / 20–50% split."),
  (247, "Revenue per hour in practice — the dominant lever, explained."),
  (249, "Consistency and decay: what's official, and what's inference."),
  (252, "The New Model window, step by step."),
  (261, "Discovery through show topics, written in viewer language."),
  (272, "A 90-day rank improvement plan focused on the inputs.")],
 "Carry forward: a complete profile, revenue-per-hour focus, and a weekly scoreboard. Next month "
 "is about the person doing the work."
),
"Mindset, Health & Sustainability": (
 "Mindset, Health & Sustainability",
 "A month for the human behind the stream: sleep, self-boundaries, the comparison trap, burnout, "
 "money mindset, confidence, voice and physical health, support, and planning a sustainable career.",
 [(276, "Camming and your sleep — protecting the thing everything else depends on."),
  (280, "Burnout warning signs to catch early."),
  (282, "Money mindset for irregular income: budget on the average, not the peak."),
  (289, "When to take a break, and how to take it well."),
  (296, "Reviewing your values so decisions stay aligned."),
  (306, "A kinder year ahead: realistic expectations and self-respect.")],
 "Carry forward: sustainable hours, real days off, and a support circle. Next month turns the "
 "business side up a level."
),
"Scaling & Business": (
 "Scaling & Business",
 "For when the channel becomes a business: SOPs, a one-page plan, revenue-mix targets, hiring, "
 "contracts, studio vs solo, quality control, compliance, risk, and next year's strategy.",
 [(308, "Writing SOPs so quality survives delegation and absence."),
  (309, "The one-page business plan you'll actually use."),
  (310, "Revenue-mix targets for a resilient income."),
  (314, "Pricing your time and deciding what to delegate or drop."),
  (331, "Hiring for your bottleneck instead of hiring for busywork."),
  (334, "A risk-management checklist for the year.")],
 "Carry forward: systems, a plan, and a risk checklist. The final month is about review and "
 "planning the next year."
),
"Year in Review & Planning": (
 "Year in Review & Planning",
 "The final month closes the loop: lessons from the year, a data review, profile and brand "
 "refreshes, re-pricing, KPIs, content planning, health and financial plans, and a strong start "
 "to the next year.",
 [(337, "The year in camming: turning experience into lessons."),
  (339, "What the data says about your year, and the decisions it suggests."),
  (343, "Re-pricing for the new year with the data in hand."),
  (345, "Setting realistic KPIs you'll actually track."),
  (355, "Your 90-day plan to start the year with focus."),
  (365, "Your first week of the new year, step by step.")],
 "Carry forward: a reviewed year, refreshed profile, realistic KPIs, and a 90-day plan. Then "
 "start again — one consistent week at a time."
),
}

# group consecutive rows by theme
groups = collections.OrderedDict()
for r in rows:
    groups.setdefault(r["theme"], []).append(r)

# map theme -> month number in order
month_no = {theme: i + 1 for i, theme in enumerate(groups.keys())}

index_lines = ["# Monthly Roundups", "", "Twelve monthly \"best of\" posts, one per month.", "",
               "| Month | Theme | Period | Articles | File |", "|---|---|---|---|---|"]

for theme, items in groups.items():
    if theme not in CONFIG:
        continue
    title, intro, highlights, closing = CONFIG[theme]
    m = month_no[theme]
    start, end = items[0]["date"], items[-1]["date"]
    slug = f"month-{m:02d}-{re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')}"
    fname = slug + ".md"

    lines = ["---",
             f'month: {m}',
             f'theme: "{theme}"',
             f'period: "{start} → {end}"',
             f'articles: {len(items)}',
             f'title: "Month {m} Roundup: {title}"',
             'status: "published"',
             "---", "",
             f"# Month {m} Roundup: {title}", "",
             f"*{start} → {end} · {len(items)} articles*", "",
             intro, "",
             "## Highlights", ""]
    for day, blurb in highlights:
        r = by_day.get(day)
        if not r:
            continue
        lines.append(f"- **[{r['title']}](../articles/{r['slug']}.md)** — {blurb}")
    lines += ["", "## Everything from this month", "", "| Day | Date | Title |", "|-----|------|-------|"]
    for r in items:
        t = r["title"].replace("|", "\\|")
        lines.append(f"| {r['day']} | {r['date']} | [{t}](../articles/{r['slug']}.md) |")
    lines += ["", "## Carry it forward", "", closing, ""]

    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    index_lines.append(f"| {m} | {title} | {start} → {end} | {len(items)} | [{fname}]({fname}) |")
    print(f"wrote {fname} ({len(items)} articles)")

with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(index_lines) + "\n")
print("wrote roundups/README.md")

"""Canonical journal category registry.

One source of truth for the twelve journal categories: article front matter in
cam-news/articles/, cam-news/tracker.json and the generated _data/categories.yml
all use these names and slugs. migrate.py validates the sources against this
list and make_pages.py generates the category pages and feeds from it.
"""

# Ordered by first publication month (matches cam-news/generate_calendar.py).
CATEGORIES = [
    (
        "tips-and-tricks",
        "Tips & Tricks",
        "Practical, small wins for Stripchat models: profile tweaks, room habits, better stream routines and quick fixes you can test on your next broadcast.",
    ),
    (
        "seo-and-marketing",
        "SEO & Marketing",
        "How Stripchat models get discovered: search-friendly profiles, tags, content marketing, social promotion and sustainable self-promotion without spam.",
    ),
    (
        "monetisation",
        "Monetisation",
        "Pricing, token tips, tip menus, private shows and goals for Stripchat models: how the maths works and how to price without guessing.",
    ),
    (
        "content",
        "Content",
        "Content ideas and workflow for Stripchat models: photos, video, teasers, promo clips, batching and where each piece belongs.",
    ),
    (
        "retention",
        "Retention",
        "How Stripchat models turn first-time viewers into regulars: chat habits, returning-viewer rituals, community and steady retention.",
    ),
    (
        "tech-and-production",
        "Tech & Production",
        "Cameras, audio, lighting, OBS settings, connections and quick fixes for Stripchat models who want a clean, steady broadcast.",
    ),
    (
        "safety-and-legal",
        "Safety & Legal",
        "Privacy, boundaries, chargebacks, records, consent and platform rules for Stripchat models, explained in plain English for real life.",
    ),
    (
        "industry-updates",
        "Industry Updates",
        "Plain-English analysis of changes and trends in live cam and Stripchat, with caveats and practical implications for working models.",
    ),
    (
        "stripscore-and-discovery",
        "StripScore & Discovery",
        "How Stripchat's StripScore and discovery work, what moves ranking, what does not, and what models can realistically control.",
    ),
    (
        "mindset-and-health",
        "Mindset & Health",
        "Staying rested, grounded and in the game: mindset, boundaries, burnout prevention and sustainable routines for cam models.",
    ),
    (
        "business-and-scaling",
        "Business & Scaling",
        "Systems, numbers, reinvestment and the unglamorous work that helps working Stripchat models build a business that lasts.",
    ),
    (
        "review-and-planning",
        "Review & Planning",
        "Monthly reviews, quarterly resets and simple planning for Stripchat models: what to measure, what to change and what to ignore.",
    ),
]

SUBTITLES = {slug: subtitle for slug, _, subtitle in CATEGORIES}
NAMES = {name: slug for slug, name, _ in CATEGORIES}
BY_SLUG = {slug: name for slug, name, _ in CATEGORIES}

# Display titles for the generated category index pages. These set the page
# <title> (the SEO include appends " | Mandy’s House"), so they carry the
# Stripchat/journal context the bare category name lacks. Keep each title at
# TITLE_MAX characters or fewer so the built title stays within 65 with the
# 16-character brand suffix. `category:` on the page and the visible H1 stay
# the bare name from CATEGORIES.
TITLE_MAX = 49
TITLES = {
    "tips-and-tricks": "Stripchat tips and tricks",
    "seo-and-marketing": "Stripchat SEO and marketing",
    "monetisation": "Stripchat monetisation and tokens",
    "content": "Stripchat content ideas",
    "retention": "Stripchat viewer retention",
    "tech-and-production": "Stripchat tech and production",
    "safety-and-legal": "Stripchat safety and legal",
    "industry-updates": "Stripchat industry updates",
    "stripscore-and-discovery": "Stripchat StripScore and discovery",
    "mindset-and-health": "Stripchat mindset and health",
    "business-and-scaling": "Stripchat business and scaling",
    "review-and-planning": "Stripchat review and planning",
}

# Old category URLs from before the names were normalised. They redirect to
# the canonical category page instead of 404-ing.
ALIASES = {
    "tech-and-production": ["tech"],
    "safety-and-legal": ["safety"],
    "industry-updates": ["industry"],
    "stripscore-and-discovery": ["stripscore"],
    "mindset-and-health": ["wellbeing"],
}

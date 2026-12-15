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
        "Small, practical wins you can try on your next stream.",
    ),
    (
        "seo-and-marketing",
        "SEO & Marketing",
        "Getting found inside Stripchat and out — without spamming.",
    ),
    (
        "monetisation",
        "Monetisation",
        "Pricing, tip menus, goals, privates and the maths behind them.",
    ),
    (
        "content",
        "Content",
        "Photos, video, promo clips and what to post where.",
    ),
    (
        "retention",
        "Retention",
        "Turning first-time viewers into regulars who come back.",
    ),
    (
        "tech-and-production",
        "Tech & Production",
        "Cameras, audio, lighting, OBS, connections and fixing it fast.",
    ),
    (
        "safety-and-legal",
        "Safety & Legal",
        "Privacy, boundaries, chargebacks, records and the rules.",
    ),
    (
        "industry-updates",
        "Industry Updates",
        "Analysis of what's changing in live cam — with the caveats attached.",
    ),
    (
        "stripscore-and-discovery",
        "StripScore & Discovery",
        "How ranking works, what moves it and what doesn't.",
    ),
    (
        "mindset-and-health",
        "Mindset & Health",
        "Staying sane, rested and in the game for years, not months.",
    ),
    (
        "business-and-scaling",
        "Business & Scaling",
        "Systems, numbers and the boring work that compounds.",
    ),
    (
        "review-and-planning",
        "Review & Planning",
        "Monthly reviews, quarterly resets and planning the next move.",
    ),
]

SUBTITLES = {slug: subtitle for slug, _, subtitle in CATEGORIES}
NAMES = {name: slug for slug, name, _ in CATEGORIES}
BY_SLUG = {slug: name for slug, name, _ in CATEGORIES}

# Old category URLs from before the names were normalised. They redirect to
# the canonical category page instead of 404-ing.
ALIASES = {
    "tech-and-production": ["tech"],
    "safety-and-legal": ["safety"],
    "industry-updates": ["industry"],
    "stripscore-and-discovery": ["stripscore"],
    "mindset-and-health": ["wellbeing"],
}

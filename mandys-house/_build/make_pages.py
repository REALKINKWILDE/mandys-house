#!/usr/bin/env python3
"""Generate one category page + one Atom feed per journal topic.

Reads  : _data/categories.yml (written by migrate.py)
Writes : news/category/<slug>/index.html
         news/category/<slug>/feed.xml
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SUBTITLES = {
    "tips-and-tricks": "Small, practical wins you can try on your next stream.",
    "seo-and-marketing": "Getting found inside Stripchat and out — without spamming.",
    "monetisation": "Pricing, tip menus, goals, privates and the maths behind them.",
    "content": "Photos, video, promo clips and what to post where.",
    "retention": "Turning first-time viewers into regulars who come back.",
    "tech-and-production": "Cameras, audio, lighting, OBS, connections and fixing it fast.",
    "safety-and-legal": "Privacy, boundaries, chargebacks, records and the rules.",
    "industry-updates": "Analysis of what's changing in live cam — with the caveats attached.",
    "stripscore-and-discovery": "How ranking works, what moves it and what doesn't.",
    "mindset-and-health": "Staying sane, rested and in the game for years, not months.",
    "business-and-scaling": "Systems, numbers and the boring work that compounds.",
    "review-and-planning": "Monthly reviews, quarterly resets and planning the next move.",
}

PAGE = """---
layout: category
title: {name_yaml}
category: {name_yaml}
category_slug: {slug}
subtitle: {subtitle_yaml}
description: {desc_yaml}
permalink: /news/category/{slug}/
pagination:
  enabled: true
  per_page: 12
  category: {name_yaml}
  sort_field: "date"
  sort_reverse: true
---
"""

FEED = """---
layout: feed
title: {name_yaml}
category: {name_yaml}
category_slug: {slug}
subtitle: {subtitle_yaml}
permalink: /news/category/{slug}/feed.xml
sitemap: false
---
"""


def yaml(s):
    return '"' + s.replace('"', '\\"') + '"'


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate category pages and feeds from _data/categories.yml.")
    parser.add_argument("--check", action="store_true",
                        help="report drift against the committed files and exit non-zero; never writes")
    args = parser.parse_args(argv)

    cats = []
    path = os.path.join(ROOT, "_data", "categories.yml")
    for block in open(path, encoding="utf-8").read().split("- name: ")[1:]:
        name = re.match(r'"([^"]+)"', block).group(1)
        slug = re.search(r"slug:\s*(\S+)", block).group(1)
        cats.append((name, slug))

    drift = []
    for name, slug in cats:
        sub = SUBTITLES.get(slug, "Every article filed under %s." % name)
        out = os.path.join(ROOT, "news", "category", slug)
        files = {
            os.path.join(out, "index.html"): PAGE.format(
                name_yaml=yaml(name), slug=slug, subtitle_yaml=yaml(sub), desc_yaml=yaml(sub)),
            os.path.join(out, "feed.xml"): FEED.format(
                name_yaml=yaml(name), slug=slug, subtitle_yaml=yaml(sub)),
        }
        for dest, text in files.items():
            existing = open(dest, encoding="utf-8").read() if os.path.isfile(dest) else None
            if existing != text:
                drift.append(os.path.relpath(dest, ROOT))
                if not args.check:
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    with open(dest, "w", encoding="utf-8") as fh:
                        fh.write(text)

    if args.check:
        if drift:
            print("category page drift: %d files" % len(drift))
            for rel in drift[:20]:
                print("  changed %s" % rel)
            if len(drift) > 20:
                print("  ... and %d more" % (len(drift) - 20))
            print("category pages are out of date; run `npm run content:write`")
            return 1
        print("category pages are up to date (%d pages + feeds)" % len(cats))
        return 0

    print("wrote %d category pages + feeds" % len(cats))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Generate one category page + one Atom feed per journal topic.

Reads  : _data/categories.yml (written by migrate.py)
         categories.py (canonical names, slugs and subtitles)
Writes : news/category/<slug>/index.html
         news/category/<slug>/feed.xml
Removes: stale news/category/<slug>/ directories from older category sets
"""
import argparse
import datetime as dt
import os
import re
import shutil
import sys

from categories import ALIASES, BY_SLUG, CATEGORIES, SUBTITLES, TITLES, TITLE_MAX

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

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


def page_text(name, slug, subtitle, starts, count):
    title = TITLES.get(slug, name)
    lines = [
        "---",
        "layout: category",
        "title: %s" % yaml(title),
        "category: %s" % yaml(name),
        "category_slug: %s" % slug,
        "subtitle: %s" % yaml(subtitle),
        "description: %s" % yaml(subtitle),
        "starts: %s" % starts,
        "count: %s" % count,
        "permalink: /news/category/%s/" % slug,
    ]
    aliases = ALIASES.get(slug, [])
    if aliases:
        lines.append("redirect_from:")
        for alias in aliases:
            lines.append("  - /news/category/%s/" % alias)
    lines += [
        "pagination:",
        "  enabled: true",
        "  per_page: 12",
        "  category: %s" % yaml(name),
        '  sort_field: "date"',
        "  sort_reverse: true",
        "---",
        "",
    ]
    return "\n".join(lines)


def parse_categories(path):
    text = open(path, encoding="utf-8").read()
    entries = []
    for block in re.split(r"(?m)^- name: ", text)[1:]:
        name = re.match(r'"([^"]+)"', block)

        def field(key):
            m = re.search(r"(?m)^\s+%s:\s*(\S+)\s*$" % key, block)
            return m.group(1) if m else ""

        entries.append(
            {
                "name": name.group(1) if name else "",
                "slug": field("slug"),
                "starts": field("starts"),
                "order": field("order"),
                "count": field("count"),
            }
        )
    return entries


def validate(entries):
    errors = []
    if not entries:
        errors.append("categories.yml has no entries")

    names = [e["name"] for e in entries]
    slugs = [e["slug"] for e in entries]
    if len(set(names)) != len(names):
        errors.append("duplicate category names in categories.yml")
    if len(set(slugs)) != len(slugs):
        errors.append("duplicate category slugs in categories.yml")

    for i, entry in enumerate(entries, 1):
        label = entry["slug"] or entry["name"] or "entry %d" % i
        for key in ("name", "slug", "starts", "order", "count"):
            if not entry[key]:
                errors.append("%s: missing %s in categories.yml" % (label, key))

        slug = entry["slug"]
        if slug:
            if slug not in SUBTITLES:
                errors.append("%s: slug is not in _build/categories.py" % label)
            elif entry["name"] != BY_SLUG[slug]:
                errors.append(
                    "%s: name %r does not match canonical name %r"
                    % (label, entry["name"], BY_SLUG[slug])
                )
            if slug not in TITLES or not TITLES[slug].strip():
                errors.append("%s: no display title in _build/categories.py" % label)
            elif len(TITLES[slug]) > TITLE_MAX:
                errors.append(
                    "%s: display title is %d chars (must be <= %d so the built title fits 65)"
                    % (label, len(TITLES[slug]), TITLE_MAX)
                )

        if entry["starts"]:
            try:
                dt.date.fromisoformat(entry["starts"])
            except ValueError:
                errors.append(
                    "%s: starts is not an ISO date: %r" % (label, entry["starts"])
                )

        if entry["order"]:
            try:
                order = int(entry["order"])
                if order != i:
                    errors.append("%s: order %d should be %d" % (label, order, i))
            except ValueError:
                errors.append(
                    "%s: order is not an integer: %r" % (label, entry["order"])
                )

        if entry["count"]:
            try:
                if int(entry["count"]) <= 0:
                    errors.append("%s: count must be positive" % label)
            except ValueError:
                errors.append(
                    "%s: count is not an integer: %r" % (label, entry["count"])
                )

    missing = sorted(set(SUBTITLES) - set(slugs))
    extra = sorted(set(slugs) - set(SUBTITLES))
    if missing:
        errors.append("missing categories in categories.yml: " + ", ".join(missing))
    if extra:
        errors.append("unknown categories in categories.yml: " + ", ".join(extra))

    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate category pages and feeds from _data/categories.yml."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="report drift against the committed files and exit non-zero; never writes",
    )
    args = parser.parse_args(argv)

    path = os.path.join(ROOT, "_data", "categories.yml")
    cats = parse_categories(path)
    errors = validate(cats)
    if errors:
        print("category validation failed:")
        for error in errors:
            print("  - %s" % error)
        return 1

    drift = []
    for entry in cats:
        name, slug = entry["name"], entry["slug"]
        sub = SUBTITLES[slug]
        out = os.path.join(ROOT, "news", "category", slug)
        files = {
            os.path.join(out, "index.html"): page_text(
                name, slug, sub, entry["starts"], entry["count"]
            ),
            os.path.join(out, "feed.xml"): FEED.format(
                name_yaml=yaml(name), slug=slug, subtitle_yaml=yaml(sub)
            ),
        }
        for dest, text in files.items():
            existing = (
                open(dest, encoding="utf-8").read() if os.path.isfile(dest) else None
            )
            if existing != text:
                drift.append(os.path.relpath(dest, ROOT))
                if not args.check:
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    with open(dest, "w", encoding="utf-8") as fh:
                        fh.write(text)

    cat_root = os.path.join(ROOT, "news", "category")
    expected = {entry["slug"] for entry in cats}
    existing_dirs = (
        {d for d in os.listdir(cat_root) if os.path.isdir(os.path.join(cat_root, d))}
        if os.path.isdir(cat_root)
        else set()
    )
    stale = sorted(existing_dirs - expected)
    if stale and not args.check:
        for slug in stale:
            shutil.rmtree(os.path.join(cat_root, slug))

    if args.check:
        if drift or stale:
            if drift:
                print("category page drift: %d files" % len(drift))
                for rel in drift[:20]:
                    print("  changed %s" % rel)
                if len(drift) > 20:
                    print("  ... and %d more" % (len(drift) - 20))
            if stale:
                print("stale category directories: %s" % ", ".join(stale))
            print("category pages are out of date; run `npm run content:write`")
            return 1
        print("category pages are up to date (%d pages + feeds)" % len(cats))
        return 0

    print("wrote %d category pages + feeds" % len(cats))
    if stale:
        print(
            "removed %d stale category page(s): %s" % (len(stale), ", ".join(stale))
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Migrate the research corpus into Jekyll source files.

Reads  : ../cam-guides/{starter,intermediate,advanced}/*.md
         ../cam-guides/safety/{online,in-person}/*.md
         ../cam-guides/myclub/*.md
         ../cam-news/articles/*.md
         ../cam-news/roundups/month-*.md
Writes : _guides/<level>/<slug>.md
         _guides/staying-safe/<pathway>/<slug>.md
         _guides/myclub/<slug>.md
         _posts/YYYY-MM-DD-<slug>.md
         _data/categories.yml

Rules
- shift every news date by SHIFT days so ~3 months are published and the
  rest is future-dated (Jekyll hides future posts until the daily rebuild)
- strip the body H1 (the layout renders page.title)
- rewrite cross-links and \"Sources:\" refs to live /guides/ URLs
- derive description + reading time
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import sys
import tempfile

from categories import NAMES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # mandys-house
SRC = os.path.dirname(ROOT)  # mhc
OUT = ROOT  # where generated files are staged before the tree is touched

SHIFT = 93  # days. day 1: 2026-12-04 -> 2026-09-02

LEVELS = ["starter", "intermediate", "advanced"]


# ---------------------------------------------------------------- helpers
def slugify(s):
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return re.sub(r"-{2,}", "-", s).strip("-")


def one_line(s):
    return re.sub(r"\s+", " ", s).strip()


def strip_md(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"(\*\*|__|\*|`)", "", s)
    s = re.sub(r"^[#>\-\s]+", "", s)
    return one_line(s)


def description_from(body, limit=190):
    """First real paragraph, trimmed to a sentence boundary."""
    for block in re.split(r"\n\s*\n", body):
        block = block.strip()
        if not block or block.startswith(("#", "|", "-", "*", ">", "!")):
            continue
        text = strip_md(block)
        if len(text) < 40:
            continue
        if len(text) <= limit:
            return text
        cut = text[:limit]
        for sep in (". ", "? ", "! "):
            i = cut.rfind(sep)
            if i > 80:
                return cut[: i + 1].strip()
        return cut.rsplit(" ", 1)[0].strip() + "…"
    return ""


def words_in(s):
    return len(re.findall(r"\b[\w'’-]+\b", s))


def normalise_spacing(body):
    """Insert the blank lines that Markdown structure rules expect around
    headings, lists, tables and fenced blocks. Line-based so it can track
    fence state and never touch code inside a fence.

    Blank lines are only inserted before the first item of a list, never
    between items: a wrapped list item (indented continuation) keeps the
    list open, so it does not trigger a new list.
    """
    lines = body.split("\n")
    out = []
    in_fence = False
    in_list = False
    prev_table = False
    just_closed = False
    just_heading = False

    def blank():
        return not out or out[-1].strip() == ""

    for raw in lines:
        s = raw.strip()

        if s.startswith("```"):
            if not in_fence:
                if s == "```":
                    raw = "```text"
                if not blank():
                    out.append("")
                out.append(raw)
                in_fence = True
            else:
                out.append(raw)
                in_fence = False
                just_closed = True
            in_list = False
            prev_table = False
            continue

        if in_fence:
            out.append(raw)
            continue

        is_table = s.startswith("|")
        is_list_item = bool(re.match(r"^([-*+] |\d+\. )", s))
        is_indented = raw.startswith((" ", "\t"))

        if in_list and (not is_indented and not is_list_item):
            in_list = False
        if not s:
            in_list = False

        if (just_closed or just_heading or (prev_table and not is_table)) and s and not blank():
            out.append("")
        just_closed = False
        just_heading = False

        if re.match(r"^#{2,6} ", s):
            in_list = False
            if not blank():
                out.append("")
            just_heading = True
        elif is_table:
            in_list = False
            if not prev_table and not blank():
                out.append("")
        elif is_list_item:
            if not in_list and not blank():
                p = out[-1].strip() if out else ""
                if p and not re.match(r"^([-*+] |\d+\. |\|)", p) and not p.startswith(">"):
                    out.append("")
            in_list = True

        out.append(raw)
        prev_table = is_table

    body = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", body)



def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def unquote_yaml(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return s[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return s


def parse_scalar(value):
    """Decode a single-line YAML scalar without a YAML library.

    Handles the double-quoted form yaml_str() emits (including escaped quotes
    and backslashes), single-quoted values and plain unquoted strings. The
    whole value is parsed rather than stopping at the first inner quote, so a
    title or series like `"Part 9: of \\"x\\""` survives intact.
    """
    value = value.strip()
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        return re.sub(r'\\(["\\])', r"\1", value[1:-1])
    if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def parse_source(path):
    """Read a cam-guides source file, returning (front_matter, body).

    Front matter is optional: sources without it keep the old behaviour where
    title and subtitle come from the leading H1 and italic line. Supported
    keys are title, description, related (list), date, updated, reviewed and
    next_review. Parsing is kept deliberately small so the build needs no
    third-party YAML package.
    """
    raw = open(path, encoding="utf-8").read()
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
    if not m:
        return meta, raw
    meta_raw, raw = m.group(1), m.group(2)
    key = None
    for line in meta_raw.split("\n"):
        item = re.match(r"^\s+-\s+(.*)$", line)
        if item and key and isinstance(meta.get(key), list):
            meta[key].append(unquote_yaml(item.group(1)))
            continue
        kv = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if not kv:
            continue
        key, value = kv.group(1), kv.group(2).strip()
        if value == "":
            meta[key] = []
        else:
            meta[key] = unquote_yaml(value)
    return meta, raw


# ---------------------------------------------------------------- guides
guide_titles = {}  # (level, slug) -> title


def collect_guide_titles():
    for level in LEVELS:
        for path in glob.glob(os.path.join(SRC, "cam-guides", level, "*.md")):
            base = os.path.basename(path)
            if base in ("README.md", "CONTENT-PLAN.md"):
                continue
            meta, raw = parse_source(path)
            first = raw.split("\n", 1)[0].strip()
            title = meta.get("title") or re.sub(r"^#\s*", "", first)
            title = re.sub(r"^[A-Z]?\d+\.\s*", "", title)
            slug = re.sub(r"^\d+-", "", base[:-3])
            guide_titles[(level, slug)] = one_line(title)


def meta_tail(meta):
    """Optional hand-authored front-matter fields, emitted after reading_time."""
    lines = []
    related = meta.get("related")
    if isinstance(related, list) and related:
        lines.append("related:")
        for slug in related:
            lines.append("  - %s" % slug)
    if meta.get("date"):
        lines.append("date: %s" % meta["date"])
    if meta.get("updated"):
        lines.append("updated: %s" % meta["updated"])
    if meta.get("reviewed"):
        lines.append("reviewed: %s" % meta["reviewed"])
    if meta.get("next_review"):
        lines.append("next_review: %s" % meta["next_review"])
    return lines


def migrate_guides():
    written = []
    for level in LEVELS:
        out_dir = os.path.join(OUT, "_guides", level)
        os.makedirs(out_dir, exist_ok=True)
        for path in sorted(glob.glob(os.path.join(SRC, "cam-guides", level, "*.md"))):
            base = os.path.basename(path)
            if base in ("README.md", "CONTENT-PLAN.md"):
                continue
            num = int(base[:2])
            slug = re.sub(r"^\d+-", "", base[:-3])
            meta, raw = parse_source(path)

            lines = raw.split("\n")
            title = ""

            # strip leading H1 + subtitle line
            while lines and not lines[0].strip():
                lines.pop(0)
            if lines and lines[0].startswith("#"):
                title = re.sub(r"^[A-Z]?\d+\.\s*", "", lines.pop(0).lstrip("# ").strip())
            title = meta.get("title") or title
            while lines and not lines[0].strip():
                lines.pop(0)
            subtitle = ""
            if lines and re.match(r"^\*[^*].*\*$", lines[0].strip()):
                subtitle = lines.pop(0).strip().strip("*")
                subtitle = re.sub(r"^(Phase:\s*[A-Z]+\s*·\s*|Level \d\s*·\s*)", "", subtitle)
            body = "\n".join(lines).strip()

            # cross-links between guides -> live URLs
            def relink(m):
                target = m.group(2)
                if target == "../README.md":
                    return "]({{ site.baseurl }}/guides/%s/)" % level
                mm = re.match(r"^(\d+)-(.+)\.md$", target)
                if mm:
                    return "]({{ site.baseurl }}/guides/%s/%s/)" % (level, mm.group(2))
                return m.group(0)

            body = re.sub(r"\]\(([^)]*/)?([^)/]+\.md)\)", relink, body)

            # drop "Next:" line (layout supplies prev/next)
            body = re.sub(r"^\*\*Next:\*\*.*\n?", "", body, flags=re.M)

            # sources -> related guides (or drop)
            def fix_sources(m):
                refs = re.findall(r"`([^`]+)`", m.group(0))
                links = []
                for ref in refs:
                    mm = re.search(r"cam-guides/(starter|intermediate|advanced)/(\d+)-(.+?)\.md", ref)
                    if mm and (mm.group(1), mm.group(3)) in guide_titles:
                        links.append(
                            "[%s]({{ site.baseurl }}/guides/%s/%s/)"
                            % (guide_titles[(mm.group(1), mm.group(3))], mm.group(1), mm.group(3))
                        )
                if not links:
                    return ""
                seen, uniq = set(), []
                for l in links:
                    if l not in seen:
                        seen.add(l)
                        uniq.append(l)
                return "\n**Related guides:** " + ", ".join(uniq) + "\n"

            body = re.sub(r"^\*\*Sources:\*\*.*$", fix_sources, body, flags=re.M)
            body = normalise_spacing(body)
            body = re.sub(r"\n{3,}", "\n\n", body).strip()
            body = re.sub(r"\n+-{3,}\s*$", "", body).strip() + "\n"

            fm = [
                "---",
                "title: %s" % yaml_str(one_line(title)),
                "level: %s" % level,
                "order: %d" % num,
                "subtitle: %s" % yaml_str(subtitle),
                "description: %s" % yaml_str(meta.get("description") or description_from(body) or subtitle),
                "reading_time: %d" % max(1, round(words_in(body) / 220)),
            ] + meta_tail(meta) + [
                "---",
                "",
            ]
            out = os.path.join(out_dir, slug + ".md")
            with open(out, "w", encoding="utf-8") as fh:
                fh.write("\n".join(fm) + body)
            written.append((level, slug, num, one_line(title), subtitle))
    return written


# ---------------------------------------------------------------- safety
#
# The safety track lives outside LEVELS on purpose: it is a parallel pathway
# with its own two branches, so it must not leak into the three-level
# curriculum views (which filter on `level`).
SAFETY_PATHS = ["online", "in-person"]
SAFETY_STAGES = {
    "online": {
        1: "starter",
        2: "intermediate",
        3: "advanced",
        4: "intermediate",
        5: "intermediate",
        6: "intermediate",
        7: "intermediate",
        8: "advanced",
        9: "advanced",
    },
    "in-person": {
        1: "starter",
        2: "intermediate",
        3: "advanced",
        4: "intermediate",
        5: "intermediate",
        6: "advanced",
        7: "advanced",
    },
}


def migrate_safety():
    """cam-guides/safety/<pathway>/NN-slug.md -> _guides/staying-safe/<pathway>/slug.md"""
    written = []
    for pathway in SAFETY_PATHS:
        src_dir = os.path.join(SRC, "cam-guides", "safety", pathway)
        out_dir = os.path.join(OUT, "_guides", "staying-safe", pathway)
        os.makedirs(out_dir, exist_ok=True)
        for path in sorted(glob.glob(os.path.join(src_dir, "*.md"))):
            base = os.path.basename(path)
            num = int(base[:2])
            slug = re.sub(r"^\d+-", "", base[:-3])
            meta, raw = parse_source(path)

            lines = raw.split("\n")
            title = ""
            while lines and not lines[0].strip():
                lines.pop(0)
            if lines and lines[0].startswith("#"):
                title = re.sub(r"^[A-Z]?\d+\.\s*", "", lines.pop(0).lstrip("# ").strip())
            title = meta.get("title") or title
            while lines and not lines[0].strip():
                lines.pop(0)
            subtitle = ""
            if lines and re.match(r"^\*[^*].*\*$", lines[0].strip()):
                subtitle = lines.pop(0).strip().strip("*")
                subtitle = re.sub(r"^Pathway:\s*[^·]+·\s*", "", subtitle)
            body = "\n".join(lines).strip()

            body = normalise_spacing(body)
            body = re.sub(r"\n{3,}", "\n\n", body).strip()
            body = re.sub(r"\n+-{3,}\s*$", "", body).strip() + "\n"

            fm = [
                "---",
                "title: %s" % yaml_str(one_line(title)),
                "track: safety",
                "pathway: %s" % pathway,
                "stage: %s" % SAFETY_STAGES.get(pathway, {}).get(num, "starter"),
                "order: %d" % num,
                "subtitle: %s" % yaml_str(subtitle),
                "description: %s" % yaml_str(meta.get("description") or description_from(body) or subtitle),
                "reading_time: %d" % max(1, round(words_in(body) / 220)),
                "layout: guide-safety",
            ] + meta_tail(meta) + [
                "---",
                "",
            ]
            out = os.path.join(out_dir, slug + ".md")
            with open(out, "w", encoding="utf-8") as fh:
                fh.write("\n".join(fm) + body)
            written.append((pathway, slug, num, one_line(title), subtitle))
    return written


# ---------------------------------------------------------------- myclub
#
# My.Club is a dedicated parallel pathway, not a fourth curriculum level:
# it covers a separate platform that models connect to their Stripchat
# account. Its guides carry track/pathway 'myclub' so they stay out of the
# three-level curriculum views.
MYCLUB_KEY = "myclub"


def migrate_myclub():
    """cam-guides/myclub/NN-slug.md -> _guides/myclub/slug.md"""
    written = []
    src_dir = os.path.join(SRC, "cam-guides", MYCLUB_KEY)
    out_dir = os.path.join(OUT, "_guides", MYCLUB_KEY)
    os.makedirs(out_dir, exist_ok=True)
    for path in sorted(glob.glob(os.path.join(src_dir, "*.md"))):
        base = os.path.basename(path)
        if base in ("README.md", "CONTENT-PLAN.md"):
            continue
        num = int(base[:2])
        slug = re.sub(r"^\d+-", "", base[:-3])
        meta, raw = parse_source(path)

        lines = raw.split("\n")
        title = ""
        while lines and not lines[0].strip():
            lines.pop(0)
        if lines and lines[0].startswith("#"):
            title = re.sub(r"^[A-Z]?\d+\.\s*", "", lines.pop(0).lstrip("# ").strip())
        title = meta.get("title") or title
        while lines and not lines[0].strip():
            lines.pop(0)
        subtitle = ""
        if lines and re.match(r"^\*[^*].*\*$", lines[0].strip()):
            subtitle = lines.pop(0).strip().strip("*")
            subtitle = re.sub(r"^Pathway:\s*[^·]+·\s*", "", subtitle)
        body = "\n".join(lines).strip()

        # markdown links between myclub sources -> live URLs
        def relink(m):
            target = m.group(2)
            mm = re.match(r"^(\d+)-(.+)\.md$", target)
            if mm:
                return "]({{ site.baseurl }}/guides/myclub/%s/)" % mm.group(2)
            return m.group(0)

        body = re.sub(r"\]\(([^)]*/)?([^)/]+\.md)\)", relink, body)
        body = normalise_spacing(body)
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        body = re.sub(r"\n+-{3,}\s*$", "", body).strip() + "\n"

        fm = [
            "---",
            "title: %s" % yaml_str(one_line(title)),
            "track: myclub",
            "pathway: myclub",
            "order: %d" % num,
            "subtitle: %s" % yaml_str(subtitle),
            "description: %s" % yaml_str(meta.get("description") or description_from(body) or subtitle),
            "reading_time: %d" % max(1, round(words_in(body) / 220)),
            "layout: guide-myclub",
        ] + meta_tail(meta) + [
            "---",
            "",
        ]
        out = os.path.join(out_dir, slug + ".md")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write("\n".join(fm) + body)
        written.append((MYCLUB_KEY, slug, num, one_line(title), subtitle))
    return written


# ---------------------------------------------------------------- posts
def post_optional_meta(meta_raw):
    """Optional per-article front-matter fields that must reach the post.

    `guide` and `series` are the two journal-to-guide links the post layout
    reads (page.guide, page.series). They are optional: a missing or empty
    value emits nothing, and every value is single-line, scalar-parsed and
    re-quoted with yaml_str so odd spacing or embedded quotes cannot produce
    invalid YAML or break the layout's matching.

    A guide value is left as a bare slug (matched against guide slugs), or
    normalised to a site-relative /guides/.../ URL (matched against guide
    URLs) when it is written as a path.
    """
    def scalar(name):
        # [ \t]* rather than \s*: \s would cross the newline into the next
        # key when the value is empty, turning `guide:\nseries: "x"` into a
        # guide named "series: x".
        m = re.search(r"^%s:[ \t]*(.*)$" % re.escape(name), meta_raw, re.M)
        if not m:
            return ""
        return one_line(parse_scalar(m.group(1)))

    def canonical_guide(value):
        """Normalise a path-style guide reference to the site URL shape.

        The layout compares page.guide against both guide slugs and guide
        URLs. Bare slugs are left alone (Jekyll sets `slug` on each guide);
        path-like values get the leading /guides/ and trailing slash that
        generated guide URLs use, so the match cannot silently miss.
        """
        if re.match(r"^[a-z][a-z0-9+.-]*://", value, re.I):
            return value
        rel = value.lstrip("/")
        if rel.startswith("guides/"):
            rel = rel[len("guides/"):]
        if re.match(r"^(starter|intermediate|advanced|myclub|staying-safe)/", rel):
            url = "/guides/" + rel
            return url if url.endswith("/") else url + "/"
        if "/" in value:
            url = "/" + rel
            return url if url.endswith("/") else url + "/"
        return value

    lines = []

    guide = scalar("guide")
    if guide:
        lines.append("guide: %s" % yaml_str(canonical_guide(guide)))

    series = scalar("series")
    if series:
        lines.append("series: %s" % yaml_str(series))

    return lines


def migrate_posts(category_map):
    out_dir = os.path.join(OUT, "_posts")
    os.makedirs(out_dir, exist_ok=True)
    written = []

    for path in sorted(glob.glob(os.path.join(SRC, "cam-news", "articles", "*.md"))):
        raw = open(path, encoding="utf-8").read()
        fmm = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
        meta_raw, body = fmm.group(1), fmm.group(2)

        def field(name):
            m = re.search(r"^%s:\s*\"?([^\"\n]*)\"?\s*$" % name, meta_raw, re.M)
            return m.group(1).strip() if m else ""

        def quoted_field(name):
            # Descriptions are written by yaml_str, so an inner " arrives
            # escaped. Parse the whole quoted value rather than stopping at
            # the first quote.
            m = re.search(r'^%s:\s*"(.*)"\s*$' % name, meta_raw, re.M)
            return m.group(1).replace('\\"', '"') if m else ""

        day = int(field("day"))
        date = field("date")
        updated = field("updated") or date
        title = field("title")
        category = field("category")
        cat_slug = category_map[category]

        body = re.sub(r"^\s*#\s+.*\n+", "", body, count=1)  # drop H1
        body = re.sub(r"^\*\*Sources:\*\*.*$", fixed_sources, body, flags=re.M)
        body = normalise_spacing(body)
        body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"

        new_date = dt.date.fromisoformat(date) - dt.timedelta(days=SHIFT)
        new_updated = dt.date.fromisoformat(updated) - dt.timedelta(days=SHIFT)
        slug = re.sub(r"^day-\d+-", "", os.path.basename(path)[:-3])

        fm = [
            "---",
            "title: %s" % yaml_str(title),
            "date: %s" % new_date.isoformat(),
            "updated: %s" % new_updated.isoformat(),
            "category: %s" % yaml_str(category),
            "category_slug: %s" % cat_slug,
            "day: %d" % day,
        ] + post_optional_meta(meta_raw) + [
            "description: %s" % yaml_str(quoted_field("description") or description_from(body)),
            "reading_time: %d" % max(1, round(words_in(body) / 220)),
            "layout: post",
            "---",
            "",
        ]
        out = os.path.join(out_dir, "%s-%s.md" % (new_date.isoformat(), slug))
        with open(out, "w", encoding="utf-8") as fh:
            fh.write("\n".join(fm) + body)
        written.append(dict(day=day, date=new_date.isoformat(), title=title,
                            category=category, slug=slug, url="/news/%s/" % slug))

    return written


def fixed_sources(m):
    refs = re.findall(r"`([^`]+)`", m.group(0))
    links = []
    for ref in refs:
        mm = re.search(r"cam-guides/(starter|intermediate|advanced)/(\d+)-(.+?)\.md", ref)
        if mm and (mm.group(1), mm.group(3)) in guide_titles:
            links.append(
                "[%s]({{ site.baseurl }}/guides/%s/%s/)"
                % (guide_titles[(mm.group(1), mm.group(3))], mm.group(1), mm.group(3))
            )
    if not links:
        return ""
    seen, uniq = set(), []
    for l in links:
        if l not in seen:
            seen.add(l)
            uniq.append(l)
    return "\n**Related guides:** " + ", ".join(uniq) + "\n"


# ---------------------------------------------------------------- roundups
def migrate_roundups(post_urls):
    out_dir = os.path.join(OUT, "_posts")
    written = []
    for path in sorted(glob.glob(os.path.join(SRC, "cam-news", "roundups", "month-*.md"))):
        raw = open(path, encoding="utf-8").read()
        fmm = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
        meta, body = fmm.group(1), fmm.group(2)

        def field(name):
            m = re.search(r"^%s:\s*\"?([^\"\n]*)\"?\s*$" % name, meta, re.M)
            return m.group(1).strip() if m else ""

        def quoted_field(name):
            m = re.search(r'^%s:\s*"(.*)"\s*$' % name, meta, re.M)
            return m.group(1).replace('\\"', '"') if m else ""

        month = int(field("month"))
        theme = field("theme").replace("&amp;", "&")
        period = field("period")
        count = field("articles")
        end_date = period.split("→")[-1].strip()
        new_date = dt.date.fromisoformat(end_date) - dt.timedelta(days=SHIFT)

        # strip H1 and the *period* line
        body = re.sub(r"^\s*#\s+.*\n+", "", body, count=1)

        # pull the curated highlights into front matter so layouts can use them
        hl = re.findall(r"^-\s+\*\*\[([^\]]+)\]\(\.\./articles/([^)]+)\.md\)\*\*", body, re.M)
        hl_lines = ["highlights:"]
        for title, fname in hl[:6]:
            hl_lines.append("  - title: %s" % yaml_str(title))
            hl_lines.append("    slug: %s" % yaml_str(re.sub(r"^day-\d+-", "", fname)))
        body = re.sub(r"^\*[^*].*→.*\*\s*\n+", "", body, count=1)

        # links back into the archive
        def relink(m):
            slug = re.sub(r"^day-\d+-", "", m.group(1))
            return "]({{ site.baseurl }}/news/%s/)" % slug

        body = re.sub(r"\]\(\.\./articles/([^)]+)\.md\)", relink, body)

        # shift any ISO date left in the body (the month index table)
        def shift_iso(m):
            try:
                return (dt.date.fromisoformat(m.group(0)) - dt.timedelta(days=SHIFT)).isoformat()
            except ValueError:
                return m.group(0)

        body = re.sub(r"\b20\d{2}-\d{2}-\d{2}\b", shift_iso, body)
        body = normalise_spacing(body)
        body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"

        slug = "roundup-" + slugify(theme)
        fm = [
            "---",
            "title: %s" % yaml_str("Month %d roundup: %s" % (month, theme)),
            "date: %s" % new_date.isoformat(),
            "category: Roundup",
            "category_slug: roundups",
            "month: %d" % month,
            "theme: %s" % yaml_str(theme),
            "article_count: %s" % (count or "0"),
        ] + hl_lines + [
            "subtitle: %s" % yaml_str("Month %d in review — %s articles distilled to the ones that matter" % (month, count)),
            "description: %s" % yaml_str(quoted_field("description") or description_from(body)),
            "reading_time: %d" % max(1, round(words_in(body) / 220)),
            "layout: roundup",
            "permalink: /roundups/%s/" % slugify(theme),
            "---",
            "",
        ]
        out = os.path.join(out_dir, "%s-%s.md" % (new_date.isoformat(), slug))
        with open(out, "w", encoding="utf-8") as fh:
            fh.write("\n".join(fm) + body)
        written.append(dict(month=month, theme=theme, date=new_date.isoformat(),
                            url="/roundups/%s/" % slugify(theme)))
    return written


# ---------------------------------------------------------------- main
TRACKED_DIRS = ("_guides", "_posts")
TRACKED_FILES = (os.path.join("_data", "categories.yml"),)


def snapshot(root):
    """Map every generated file under root to its bytes."""
    files = {}
    for d in TRACKED_DIRS:
        base = os.path.join(root, d)
        for path in glob.glob(os.path.join(base, "**", "*"), recursive=True):
            if os.path.isfile(path):
                with open(path, "rb") as fh:
                    files[os.path.relpath(path, root)] = fh.read()
    for rel in TRACKED_FILES:
        path = os.path.join(root, rel)
        if os.path.isfile(path):
            with open(path, "rb") as fh:
                files[rel] = fh.read()
    return files


def compare_outputs(staged, current):
    changed = sorted(k for k in set(staged) & set(current) if staged[k] != current[k])
    added = sorted(set(staged) - set(current))
    removed = sorted(set(current) - set(staged))
    return changed, added, removed


GUIDE_META_KEYS = {"title", "description", "related", "date", "updated", "reviewed", "next_review"}
GUIDE_DESC_MIN = 110
GUIDE_DESC_MAX = 165
GUIDE_FILENAME = re.compile(r"^(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
GUIDE_SKIP_FILES = {"README.md", "CONTENT-PLAN.md"}


def validate_guides():
    """Validate guide source placement, inferred level/order and front matter."""
    errors = []
    related_guides = []
    groups = {}
    seen_slugs = {}

    for dirpath, dirnames, filenames in os.walk(os.path.join(SRC, "cam-guides")):
        dirnames.sort()
        for filename in sorted(filenames):
            if not filename.endswith(".md") or filename in GUIDE_SKIP_FILES:
                continue
            path = os.path.join(dirpath, filename)
            rel = os.path.relpath(path, SRC).replace(os.sep, "/")
            parts = rel.split("/")
            if len(parts) == 3 and parts[1] in LEVELS:
                kind, group = "level", parts[1]
            elif len(parts) == 3 and parts[1] == MYCLUB_KEY:
                kind, group = "myclub", MYCLUB_KEY
            elif len(parts) == 4 and parts[1] == "safety" and parts[2] in SAFETY_PATHS:
                kind, group = "safety", parts[2]
            else:
                errors.append(
                    "%s: orphan guide source (expected cam-guides/<level>/NN-slug.md, "
                    "cam-guides/myclub/NN-slug.md, or cam-guides/safety/<pathway>/NN-slug.md)"
                    % rel
                )
                continue

            match = GUIDE_FILENAME.match(filename)
            if not match:
                errors.append(
                    "%s: filename must be NN-slug.md (two-digit order + lowercase slug)"
                    % rel
                )
                continue
            order = int(match.group(1))
            slug = match.group(2)
            if slug in seen_slugs:
                errors.append(
                    "%s: duplicate guide slug %r (also %s)"
                    % (rel, slug, seen_slugs[slug])
                )
            else:
                seen_slugs[slug] = rel
            if kind == "safety" and order not in SAFETY_STAGES.get(group, {}):
                errors.append(
                    "%s: safety guide order %d has no stage mapping for pathway %s"
                    % (rel, order, group)
                )
            group_dir = "cam-guides/"
            if kind == "level":
                group_dir += parts[1]
            elif kind == "safety":
                group_dir += "safety/" + parts[2]
            else:
                group_dir += MYCLUB_KEY
            groups.setdefault(group_dir, []).append((order, rel))

            raw = open(path, encoding="utf-8").read()
            fmm = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
            if not fmm:
                errors.append("%s: missing YAML front matter" % rel)
                meta, body = {}, raw
            else:
                fm_text, body = fmm.group(1), fmm.group(2)
                meta, _ = parse_source(path)
                keys = set(re.findall(r"^([A-Za-z_-]+):", fm_text, re.M))
                unknown = sorted(keys - GUIDE_META_KEYS)
                if unknown:
                    errors.append(
                        "%s: unknown front-matter key(s): %s"
                        % (rel, ", ".join(unknown))
                    )

            # Exactly one H1, leading the body after the front matter.
            h1s = []
            first_line = None
            in_fence = False
            for line in body.splitlines():
                if line.strip().startswith("```"):
                    in_fence = not in_fence
                if first_line is None and line.strip():
                    first_line = line.strip()
                if not in_fence and line.startswith("# "):
                    h1s.append(line.strip())
            if not h1s:
                errors.append("%s: missing H1 heading" % rel)
            elif len(h1s) > 1:
                errors.append("%s: multiple H1 headings" % rel)
            if first_line is None or not first_line.startswith("# "):
                errors.append("%s: H1 must be the first content line" % rel)

            if "title" in meta and (
                not isinstance(meta["title"], str) or not meta["title"].strip()
            ):
                errors.append("%s: title must be a non-empty string" % rel)

            description = meta.get("description")
            if not isinstance(description, str) or not description.strip():
                errors.append("%s: missing description" % rel)
            elif not (GUIDE_DESC_MIN <= len(description) <= GUIDE_DESC_MAX):
                errors.append(
                    "%s: description is %d chars (must be %d-%d)"
                    % (rel, len(description), GUIDE_DESC_MIN, GUIDE_DESC_MAX)
                )

            date = meta.get("date")
            if not isinstance(date, str) or not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
                errors.append("%s: missing or invalid date (use YYYY-MM-DD)" % rel)
            else:
                try:
                    dt.date.fromisoformat(date)
                except ValueError:
                    errors.append("%s: invalid date %r" % (rel, date))

            updated = meta.get("updated")
            if updated is not None:
                if not isinstance(updated, str) or not re.match(r"^\d{4}-\d{2}-\d{2}$", updated):
                    errors.append("%s: invalid updated date (use YYYY-MM-DD)" % rel)
                else:
                    try:
                        dt.date.fromisoformat(updated)
                    except ValueError:
                        errors.append("%s: invalid updated date %r" % (rel, updated))
                    else:
                        if (
                            isinstance(date, str)
                            and re.match(r"^\d{4}-\d{2}-\d{2}$", date)
                            and updated < date
                        ):
                            errors.append(
                                "%s: updated date %s predates date %s" % (rel, updated, date)
                            )

            # Review cadence. Both dates are optional (not every source carries
            # them yet) but when present they must be ISO and next_review must
            # fall after the date the guide was last checked.
            for key in ("reviewed", "next_review"):
                value = meta.get(key)
                if value is None:
                    continue
                if not isinstance(value, str) or not re.match(r"^\d{4}-\d{2}-\d{2}$", value):
                    errors.append("%s: invalid %s date (use YYYY-MM-DD)" % (rel, key))
                    continue
                try:
                    dt.date.fromisoformat(value)
                except ValueError:
                    errors.append("%s: invalid %s date %r" % (rel, key, value))
                    continue
                if key == "next_review":
                    base = meta.get("reviewed") or updated or date
                    if (
                        isinstance(base, str)
                        and re.match(r"^\d{4}-\d{2}-\d{2}$", base)
                        and value <= base
                    ):
                        errors.append(
                            "%s: next_review %s must fall after the review date %s"
                            % (rel, value, base)
                        )

            related = meta.get("related")
            if not isinstance(related, list) or not related:
                errors.append(
                    "%s: related must be a non-empty list of guide slugs" % rel
                )
            else:
                seen_related = set()
                for target in related:
                    if not isinstance(target, str) or not target.strip():
                        errors.append(
                            "%s: related contains an empty or invalid slug" % rel
                        )
                        continue
                    if target in seen_related:
                        errors.append("%s: duplicate related slug %r" % (rel, target))
                    seen_related.add(target)
                    if target == slug:
                        errors.append("%s: related cannot reference itself" % rel)
                related_guides.append((rel, slug, related))

    for group_dir, entries in sorted(groups.items()):
        orders = [order for order, _ in entries]
        for order in sorted({o for o in orders if orders.count(o) > 1}):
            paths = [rel for o, rel in entries if o == order]
            errors.append(
                "%s: duplicate order %d (%s)"
                % (group_dir, order, ", ".join(paths))
            )
        missing = [n for n in range(1, max(orders) + 1) if n not in orders]
        if missing:
            errors.append(
                "%s: guide order gap; missing %s"
                % (group_dir, ", ".join(str(n) for n in missing))
            )

    for rel, slug, related in related_guides:
        for target in related:
            if (
                isinstance(target, str)
                and target
                and target != slug
                and target not in seen_slugs
            ):
                errors.append(
                    "%s: related guide slug %r does not match any guide source"
                    % (rel, target)
                )

    return errors


def validate_sources():
    """Check guide metadata and article categories before writing anything."""
    errors = []
    tracker_path = os.path.join(SRC, "cam-news", "tracker.json")
    try:
        rows = json.load(open(tracker_path, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return ["cam-news/tracker.json could not be read: %s" % exc]

    tracker = {}
    for row in rows:
        day = row.get("day")
        if day in tracker:
            errors.append("cam-news/tracker.json: duplicate day %r" % day)
        tracker[day] = row

    tracker_cats = {row.get("category") for row in rows}
    for label, cats in (
        ("missing", set(NAMES) - tracker_cats),
        ("unknown", tracker_cats - set(NAMES)),
    ):
        if cats:
            errors.append(
                "cam-news/tracker.json has %s categories: %s"
                % (label, ", ".join(sorted(str(c) for c in cats)))
            )

    article_days = set()
    for path in sorted(glob.glob(os.path.join(SRC, "cam-news", "articles", "*.md"))):
        rel = os.path.relpath(path, SRC)
        raw = open(path, encoding="utf-8").read()
        fmm = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if not fmm:
            errors.append("%s: missing front matter" % rel)
            continue
        fm = fmm.group(1)
        dm = re.search(r"^day:\s*(\d+)", fm, re.M)
        cm = re.search(r'^category:\s*"?([^"\n]+)"?\s*$', fm, re.M)
        if not dm or not cm:
            errors.append("%s: missing day or category" % rel)
            continue
        day = int(dm.group(1))
        cat = cm.group(1).strip()
        article_days.add(day)
        if cat not in NAMES:
            errors.append(
                "%s: unknown category %r (canonical names live in _build/categories.py)"
                % (rel, cat)
            )
        if day not in tracker:
            errors.append("%s: day %d is not in tracker.json" % (rel, day))
        elif tracker[day].get("category") != cat:
            errors.append(
                "%s: category %r does not match tracker.json category %r for day %d"
                % (rel, cat, tracker[day].get("category"), day)
            )

    missing_days = sorted(set(tracker) - article_days)
    if missing_days:
        errors.append(
            "tracker.json days with no article file: %s"
            % ", ".join(str(d) for d in missing_days[:10])
        )
    errors.extend(validate_guides())
    return errors


def generate(out_root):
    """Write every generated file under out_root and return summary stats."""
    global OUT
    OUT = out_root
    os.makedirs(os.path.join(out_root, "_guides"), exist_ok=True)
    os.makedirs(os.path.join(out_root, "_posts"), exist_ok=True)
    os.makedirs(os.path.join(out_root, "_data"), exist_ok=True)

    collect_guide_titles()

    # category registry, ordered by first appearance
    categories, seen = [], set()
    for path in sorted(glob.glob(os.path.join(SRC, "cam-news", "articles", "*.md"))):
        cat = re.search(r'^category: "?([^"\n]+)"?', open(path, encoding="utf-8").read(), re.M).group(1)
        if cat not in seen:
            seen.add(cat)
            categories.append(cat)

    category_map = {c: NAMES[c] for c in categories}
    category_map["Roundup"] = "roundups"

    counts = {}
    for path in glob.glob(os.path.join(SRC, "cam-news", "articles", "*.md")):
        cat = re.search(r'^category: "?([^"\n]+)"?', open(path, encoding="utf-8").read(), re.M).group(1)
        counts[cat] = counts.get(cat, 0) + 1

    guides = migrate_guides()
    safety = migrate_safety()
    myclub = migrate_myclub()
    posts = migrate_posts(category_map)
    roundups = migrate_roundups({p["slug"]: p["url"] for p in posts})

    # earliest shifted post per category, read by the category index page
    starts = {}
    for p in posts:
        if p["category"] not in starts or p["date"] < starts[p["category"]]:
            starts[p["category"]] = p["date"]

    with open(os.path.join(out_root, "_data", "categories.yml"), "w", encoding="utf-8") as fh:
        fh.write("# Auto-generated by _build/migrate.py\n")
        for i, c in enumerate(categories, 1):
            fh.write("- name: %s\n  slug: %s\n  starts: %s\n  order: %d\n  count: %d\n" %
                     (yaml_str(c), category_map[c], starts.get(c, ""), i, counts[c]))

    return dict(guides=guides, safety=safety, myclub=myclub, posts=posts, roundups=roundups)


def install(staged_root):
    """Replace tracked generated output with the staged copy."""
    for d in TRACKED_DIRS:
        dst = os.path.join(ROOT, d)
        src = os.path.join(staged_root, d)
        backup = dst + ".old"
        if os.path.isdir(backup):
            shutil.rmtree(backup)
        if os.path.isdir(dst):
            os.rename(dst, backup)
        shutil.copytree(src, dst)
        if os.path.isdir(backup):
            shutil.rmtree(backup)
    for rel in TRACKED_FILES:
        dst = os.path.join(ROOT, rel)
        src = os.path.join(staged_root, rel)
        tmp = dst + ".tmp"
        shutil.copyfile(src, tmp)
        os.replace(tmp, dst)


def report(stats):
    posts = stats["posts"]
    roundups = stats["roundups"]
    today = dt.date.today().isoformat()
    live = [p for p in posts if p["date"] <= today]
    print("guides : %d" % len(stats["guides"]))
    print("safety : %d" % len(stats["safety"]))
    print("myclub : %d" % len(stats["myclub"]))
    print("posts  : %d (live %d, scheduled %d)" % (len(posts), len(live), len(posts) - len(live)))
    print("roundups: %d (live %d)" % (len(roundups), len([r for r in roundups if r["date"] <= today])))
    print("first/last post: %s .. %s" % (posts[0]["date"], posts[-1]["date"]))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Regenerate Jekyll content from cam-guides/ and cam-news/.")
    parser.add_argument("--check", action="store_true",
                        help="report drift against the committed output and exit non-zero; never writes")
    parser.add_argument("--force", action="store_true",
                        help="replace _guides/, _posts/ and generated _data files even when they differ")
    args = parser.parse_args(argv)

    errors = validate_sources()
    if errors:
        print("source validation failed:")
        for error in errors[:40]:
            print("  - %s" % error)
        if len(errors) > 40:
            print("  ... and %d more" % (len(errors) - 40))
        print("fix the source files above before regenerating")
        return 1

    # Build into a temporary directory first: a crash or a bad source edit must
    # never leave the tracked output half-written.
    with tempfile.TemporaryDirectory(prefix=".content-tmp-", dir=ROOT) as tmp:
        stats = generate(tmp)
        staged = snapshot(tmp)
        current = snapshot(ROOT)
        changed, added, removed = compare_outputs(staged, current)
        diff_count = len(changed) + len(added) + len(removed)

        if not diff_count:
            report(stats)
            print("generated files are up to date")
            return 0

        print("content drift: %d changed, %d added, %d removed" %
              (len(changed), len(added), len(removed)))
        for label, items in (("changed", changed), ("added", added), ("removed", removed)):
            for rel in items[:20]:
                print("  %s %s" % (label, rel))
            if len(items) > 20:
                print("  ... and %d more %s" % (len(items) - 20, label))

        if args.check:
            print("generated files are out of date; run `npm run content:write`")
            return 1
        if not args.force:
            print("refusing to overwrite generated files without --force")
            print("if the source change is intended, run `npm run content:write`")
            return 1

        install(tmp)
        report(stats)
        print("wrote %d changed, %d added, %d removed files" %
              (len(changed), len(added), len(removed)))
        return 0


if __name__ == "__main__":
    sys.exit(main())

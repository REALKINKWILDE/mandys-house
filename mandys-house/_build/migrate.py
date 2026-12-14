#!/usr/bin/env python3
"""Migrate the research corpus into Jekyll source files.

Reads  : ../cam-guides/{starter,intermediate,advanced}/*.md
         ../cam-guides/safety/{online,in-person}/*.md
         ../cam-news/articles/*.md
         ../cam-news/roundups/month-*.md
Writes : _guides/<level>/<slug>.md
         _guides/staying-safe/<pathway>/<slug>.md
         _posts/YYYY-MM-DD-<slug>.md
         _data/categories.yml, _data/manifest.json

Rules
- shift every news date by SHIFT days so ~3 months are published and the
  rest is future-dated (Jekyll hides future posts until the daily rebuild)
- strip the body H1 (the layout renders page.title)
- rewrite cross-links and \"Sources:\" refs to live /guides/ URLs
- derive description + reading time
"""
import datetime as dt
import glob
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # mandys-house
SRC = os.path.dirname(ROOT)  # mhc

SHIFT = 93  # days. day 1: 2026-12-04 -> 2026-09-02 (93 posts live, 272 scheduled)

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
    fence state and never touch code inside a fence."""
    lines = body.split("\n")
    out = []
    in_fence = False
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
            prev_table = False
            continue

        if in_fence:
            out.append(raw)
            continue

        is_table = s.startswith("|")

        if (just_closed or just_heading or (prev_table and not is_table)) and s and not blank():
            out.append("")
        just_closed = False
        just_heading = False

        if re.match(r"^#{2,6} ", s):
            if not blank():
                out.append("")
            just_heading = True
        elif is_table and not prev_table and not blank():
            out.append("")
        elif re.match(r"^([-*+] |\d+\. )", s):
            p = out[-1].strip() if out else ""
            if p and not re.match(r"^([-*+] |\d+\. |\|)", p) and not p.startswith(">"):
                out.append("")

        out.append(raw)
        prev_table = is_table

    body = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", body)



def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


# ---------------------------------------------------------------- guides
guide_titles = {}  # (level, slug) -> title


def collect_guide_titles():
    for level in LEVELS:
        for path in glob.glob(os.path.join(SRC, "cam-guides", level, "*.md")):
            base = os.path.basename(path)
            if base in ("README.md", "CONTENT-PLAN.md"):
                continue
            first = open(path, encoding="utf-8").readline().strip()
            title = re.sub(r"^#\s*", "", first)
            title = re.sub(r"^[A-Z]?\d+\.\s*", "", title)
            slug = re.sub(r"^\d+-", "", base[:-3])
            guide_titles[(level, slug)] = one_line(title)


def migrate_guides():
    written = []
    for level in LEVELS:
        out_dir = os.path.join(ROOT, "_guides", level)
        os.makedirs(out_dir, exist_ok=True)
        for path in sorted(glob.glob(os.path.join(SRC, "cam-guides", level, "*.md"))):
            base = os.path.basename(path)
            if base in ("README.md", "CONTENT-PLAN.md"):
                continue
            num = int(base[:2])
            slug = re.sub(r"^\d+-", "", base[:-3])
            raw = open(path, encoding="utf-8").read()

            lines = raw.split("\n")
            title = ""

            # strip leading H1 + subtitle line
            while lines and not lines[0].strip():
                lines.pop(0)
            if lines and lines[0].startswith("#"):
                title = re.sub(r"^[A-Z]?\d+\.\s*", "", lines.pop(0).lstrip("# ").strip())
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
                "description: %s" % yaml_str(description_from(body) or subtitle),
                "reading_time: %d" % max(1, round(words_in(body) / 220)),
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
SAFETY_STAGES = {1: "starter", 2: "intermediate", 3: "advanced"}


def migrate_safety():
    """cam-guides/safety/<pathway>/NN-slug.md -> _guides/staying-safe/<pathway>/slug.md"""
    written = []
    for pathway in SAFETY_PATHS:
        src_dir = os.path.join(SRC, "cam-guides", "safety", pathway)
        out_dir = os.path.join(ROOT, "_guides", "staying-safe", pathway)
        os.makedirs(out_dir, exist_ok=True)
        for path in sorted(glob.glob(os.path.join(src_dir, "*.md"))):
            base = os.path.basename(path)
            num = int(base[:2])
            slug = re.sub(r"^\d+-", "", base[:-3])
            raw = open(path, encoding="utf-8").read()

            lines = raw.split("\n")
            title = ""
            while lines and not lines[0].strip():
                lines.pop(0)
            if lines and lines[0].startswith("#"):
                title = re.sub(r"^[A-Z]?\d+\.\s*", "", lines.pop(0).lstrip("# ").strip())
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
                "stage: %s" % SAFETY_STAGES.get(num, "starter"),
                "order: %d" % num,
                "subtitle: %s" % yaml_str(subtitle),
                "description: %s" % yaml_str(description_from(body) or subtitle),
                "reading_time: %d" % max(1, round(words_in(body) / 220)),
                "layout: guide-safety",
                "---",
                "",
            ]
            out = os.path.join(out_dir, slug + ".md")
            with open(out, "w", encoding="utf-8") as fh:
                fh.write("\n".join(fm) + body)
            written.append((pathway, slug, num, one_line(title), subtitle))
    return written


# ---------------------------------------------------------------- posts
def migrate_posts(category_map):
    out_dir = os.path.join(ROOT, "_posts")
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
    out_dir = os.path.join(ROOT, "_posts")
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
        # Roundups derive their date from the period rather than a date: field,
        # so updated falls back to the same value unless one is set explicitly.
        updated = field("updated")
        new_updated = (
            dt.date.fromisoformat(updated) - dt.timedelta(days=SHIFT)
            if updated
            else new_date
        )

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
            "updated: %s" % new_updated.isoformat(),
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
def main():
    for d in ("_guides", "_posts"):
        p = os.path.join(ROOT, d)
        if os.path.isdir(p):
            shutil.rmtree(p)
        os.makedirs(p)
    # NOTE: _data holds hand-authored files (levels, support, contact).
    # Only the generated categories.yml is replaced.
    os.makedirs(os.path.join(ROOT, "_data"), exist_ok=True)

    collect_guide_titles()

    # category registry, ordered by first appearance
    categories, seen = [], set()
    for path in sorted(glob.glob(os.path.join(SRC, "cam-news", "articles", "*.md"))):
        cat = re.search(r'^category: "?([^"\n]+)"?', open(path, encoding="utf-8").read(), re.M).group(1)
        if cat not in seen:
            seen.add(cat)
            categories.append(cat)

    category_map = {c: slugify(c) for c in categories}
    category_map["Roundup"] = "roundups"

    counts = {}
    for path in glob.glob(os.path.join(SRC, "cam-news", "articles", "*.md")):
        cat = re.search(r'^category: "?([^"\n]+)"?', open(path, encoding="utf-8").read(), re.M).group(1)
        counts[cat] = counts.get(cat, 0) + 1

    with open(os.path.join(ROOT, "_data", "categories.yml"), "w", encoding="utf-8") as fh:
        fh.write("# Auto-generated by _build/migrate.py\n")
        for i, c in enumerate(categories, 1):
            fh.write("- name: %s\n  slug: %s\n  order: %d\n  count: %d\n" %
                     (yaml_str(c), category_map[c], i, counts[c]))

    guides = migrate_guides()
    safety = migrate_safety()
    posts = migrate_posts(category_map)
    roundups = migrate_roundups({p["slug"]: p["url"] for p in posts})

    # manifest for sanity checks / nav helpers
    manifest = dict(
        shift_days=SHIFT,
        guides=[dict(level=l, slug=s, order=o, title=t, subtitle=st) for l, s, o, t, st in guides],
        posts=sorted(posts, key=lambda p: p["day"]),
        roundups=roundups,
        categories=[dict(name=c, slug=category_map[c], count=counts[c]) for c in categories],
    )
    with open(os.path.join(ROOT, "_data", "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=1)

    today = dt.date.today().isoformat()
    live = [p for p in posts if p["date"] <= today]
    print("guides : %d" % len(guides))
    print("safety : %d" % len(safety))
    print("posts  : %d (live %d, scheduled %d)" % (len(posts), len(live), len(posts) - len(live)))
    print("roundups: %d (live %d)" % (len(roundups), len([r for r in roundups if r["date"] <= today])))
    print("first/last post: %s .. %s" % (posts[0]["date"], posts[-1]["date"]))


if __name__ == "__main__":
    main()

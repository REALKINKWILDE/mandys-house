#!/usr/bin/env python3
"""Static checks on the built site.

Fails (exit 1) on any of:
  • internal links pointing at files that don't exist
  • duplicate id attributes in a page
  • unrendered Liquid ({{ site. / {% ... %})
  • future-dated posts leaking into the output
  • a sitemap index pointing at a missing child, or a <loc> with no file
  • a page loading a font or other subresource from a third-party origin
    (except the allowlisted Umami analytics script)
  • a @font-face pointing at a remote URL or a file that is not shipped

Run after `npm run build`. Exits 0 when clean.
"""
import glob
import html
import os
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "_site")

LINK_RE = re.compile(r'(?:href|src)="([^"]+)"')
ID_RE = re.compile(r'\sid="([^"]+)"')
LIQUID_RE = re.compile(r"\{\{|\{%")
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

# Subresource positions only. `<a href>` is navigation, not a load, so a footer
# link to telegram or stripchat is not a third-party dependency.
EXTERNAL_HTML = [
    (re.compile(r'<link\b[^>]*\bhref="(https?://[^"]+)"', re.I), "link"),
    (re.compile(r'<script\b[^>]*\bsrc="(https?://[^"]+)"', re.I), "script"),
    (re.compile(r'<(?:img|iframe|video|audio)\b[^>]*\bsrc="(https?://[^"]+)"', re.I), "media"),
    (re.compile(r'<(?:source|img)\b[^>]*\bsrcset="((?:[^"]*https?://)[^"]+)"', re.I), "srcset"),
]
# Third-party subresources that were reviewed and allowed. Umami Cloud is the
# Umami analytics script with no cookies, loaded in production only; its event endpoint is
# gateway.umami.is (not a subresource, so the CSP covers it separately).
ALLOWED_EXTERNAL_HOSTS = {"cloud.umami.is"}
EXTERNAL_CSS = [
    (re.compile(r'@import\s+(?:url\()?["\']?(https?://[^"\')]+)', re.I), "import"),
    (re.compile(r'url\(\s*["\']?(https?://[^"\')]+)', re.I), "url"),
]


def target_exists(url):
    path = url.split("#")[0].split("?")[0]
    if not path or path == "/":
        return True
    rel = path.lstrip("/")

    def exists(rel_path):
        fp = os.path.join(SITE, rel_path)
        return os.path.isfile(fp) or os.path.isfile(os.path.join(fp, "index.html"))

    if exists(rel):
        return True
    # Project sites are built with a /repo prefix that doesn't exist locally,
    # so retry without the leading segment before calling it broken.
    first, _, rest = rel.partition("/")
    if not os.path.isdir(os.path.join(SITE, first)):
        return exists(rest)
    return False


def local_file(loc):
    """Map an absolute sitemap URL to a file in _site, tolerating a baseurl."""
    path = urlparse(loc).path
    candidate = os.path.join(SITE, path.lstrip("/"))
    if os.path.isfile(candidate):
        return candidate
    if os.path.isdir(candidate):
        index = os.path.join(candidate, "index.html")
        return index if os.path.isfile(index) else None
    # Project sites are built with a /repo prefix that doesn't exist locally.
    parts = path.lstrip("/").split("/", 1)
    if len(parts) == 2:
        alt = os.path.join(SITE, parts[1])
        if os.path.isfile(alt):
            return alt
        if os.path.isdir(alt):
            index = os.path.join(alt, "index.html")
            return index if os.path.isfile(index) else None
    return None


def check_sitemaps():
    problems, stats = [], []
    index = os.path.join(SITE, "sitemap.xml")
    if not os.path.isfile(index):
        return [("sitemap", "sitemap.xml is missing")], stats

    try:
        root = ET.parse(index).getroot()
    except ET.ParseError as err:
        return [("sitemap", f"sitemap.xml does not parse: {err}")], stats

    for node in root.findall(NS + "sitemap"):
        loc = node.find(NS + "loc").text.strip()
        child = local_file(loc)
        if not child:
            problems.append(("sitemap index", loc))
            continue
        try:
            urls = ET.parse(child).getroot().findall(NS + "url")
        except ET.ParseError as err:
            problems.append((os.path.basename(child), f"parse error: {err}"))
            continue
        for entry in urls:
            uloc = entry.find(NS + "loc").text.strip()
            if not local_file(uloc):
                problems.append((os.path.basename(child), uloc))
        stats.append((os.path.basename(child), len(urls)))

    return problems, stats


def site_host():
    """The project's own origin, so canonical/alternate links are not flagged."""
    try:
        with open(os.path.join(ROOT, "_config.yml"), encoding="utf-8") as handle:
            for line in handle:
                match = re.match(r'^url:\s*["\']?(https?://[^\s"\']+)', line)
                if match:
                    return urlparse(match.group(1)).netloc
    except OSError:
        pass
    return ""


def check_external():
    """Flag third-party subresources and the hints that would accompany them.

    The site is single-origin apart from one reviewed exception: Umami Cloud's
    analytics script, allowlisted below. A `preconnect` to a host we never load
    is dead weight, and pointing one at the social links in the footer would
    open a connection to an adult platform on every page view before the reader
    has clicked anything. Fonts are self-hosted, so a font URL leaving this
    origin is still a failure.
    """
    findings = []
    own = site_host()

    for path in glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True):
        src = open(path, encoding="utf-8", errors="ignore").read()
        for pattern, kind in EXTERNAL_HTML:
            for match in pattern.findall(src):
                host = urlparse(match).netloc
                if own and host == own:
                    continue
                if host in ALLOWED_EXTERNAL_HOSTS:
                    continue
                findings.append((os.path.relpath(path, SITE), kind, match))

    css_dir = os.path.join(SITE, "assets", "css")
    for path in glob.glob(os.path.join(css_dir, "*.css")):
        src = open(path, encoding="utf-8", errors="ignore").read()
        for pattern, kind in EXTERNAL_CSS:
            for match in pattern.findall(src):
                host = urlparse(match).netloc
                if own and host == own:
                    continue
                if host in ALLOWED_EXTERNAL_HOSTS:
                    continue
                findings.append((os.path.relpath(path, SITE), kind, match))

    # Webfonts are allowed only when they are served from this site's own
    # assets/fonts/ directory. The invariant is "no third-party request", not
    # "no webfont": a remote URL here would reintroduce the dependency the rest
    # of this check exists to prevent, and a missing file would mean the
    # stylesheet points at a download that never arrives.
    font_face = re.compile(r"@font-face\s*\{([^}]*)\}", re.S)
    font_url = re.compile(r"url\(\s*[\"']?([^\"')]+)[\"']?\s*\)")
    for path in glob.glob(os.path.join(css_dir, "*.css")):
        src = open(path, encoding="utf-8", errors="ignore").read()
        rel = os.path.relpath(path, SITE)
        for block in font_face.findall(src):
            for ref in font_url.findall(block):
                if re.match(r"(?:https?:)?//", ref):
                    findings.append((rel, "font-face", ref))
                elif not os.path.isfile(os.path.normpath(os.path.join(css_dir, ref))):
                    findings.append((rel, "font-face", "missing " + ref))

    return findings


def check_guide_tocs():
    """Every guide page must have a populated, open-on-desktop On this page band."""
    missing, empty, closed = [], [], []
    for path in glob.glob(os.path.join(SITE, "guides", "**", "index.html"), recursive=True):
        src = open(path, encoding="utf-8", errors="ignore").read()
        if 'class="guide-hero"' not in src:
            continue
        rel = os.path.relpath(path, SITE)
        match = re.search(
            r'<details[^>]*data-toc-band[^>]*>(.*?)</details>', src, re.S
        )
        if not match:
            missing.append(rel)
            continue
        links = re.findall(r'<a[^>]*href="#[^"]+"', match.group(1))
        if len(links) < 3:
            empty.append((rel, len(links)))
        if not re.search(r'<details[^>]*data-toc-band[^>]*\sopen(?:\s|>)', src):
            closed.append(rel)
    return missing, empty, closed


def check_image_credits():
    """Every generated image stem must be credited, licensed and indexed.

    Checks:
      * each lifestyle stem ships all 12 local files (desktop/mobile x
        light/dark x jpg/webp/avif);
      * images.md has a Light and a Dark credit row for every stem, with a
        photographer, source link and licence;
      * every journal photo in _config.yml is credited;
      * the page table in images.md matches the built pages that actually
        render lifestyle imagery, so it cannot drift.
    """
    images_md = os.path.join(os.path.dirname(ROOT), "images.md")
    stem_dir = os.path.join(ROOT, "assets", "images", "lifestyle")
    findings = []
    if not os.path.isfile(images_md):
        return [("images.md is missing", "")]
    md = open(images_md, encoding="utf-8", errors="ignore").read()

    # 1. Expected files.
    expected = set()
    for suffix in ("", "-dark", "-mobile", "-mobile-dark"):
        for ext in (".jpg", ".webp", ".avif"):
            expected.add(suffix + ext)
    stems = set()
    for name in os.listdir(stem_dir):
        ext = os.path.splitext(name)[1]
        if ext not in (".jpg", ".webp", ".avif"):
            continue
        base = name[: -len(ext)]
        for suffix in ("-mobile-dark", "-mobile", "-dark", ""):
            if base.endswith(suffix):
                stem = base[: len(base) - len(suffix)] if suffix else base
                if stem:
                    stems.add(stem)
                    break
    for stem in sorted(stems):
        for tail in expected:
            if not os.path.isfile(os.path.join(stem_dir, stem + tail)):
                findings.append((stem, "missing " + stem + tail))

    # 2. Credit rows.
    rows = {}
    for line in md.splitlines():
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        stem = cells[0].strip("`")
        theme = cells[1].lower()
        if theme not in ("light", "dark"):
            continue
        photographer, source, licence = cells[2], cells[3], cells[4]
        if not photographer or not re.search(r"\]\(https?://", source) or not licence:
            findings.append((stem, f"{theme} credit row is incomplete"))
        rows.setdefault(stem, set()).add(theme)
    for stem in sorted(stems | set(rows)):
        if stem not in rows:
            findings.append((stem, "no credit rows in images.md"))
        else:
            if "light" not in rows[stem]:
                findings.append((stem, "missing Light credit row"))
            if "dark" not in rows[stem]:
                findings.append((stem, "missing Dark credit row"))

    # 3. journal_photos config entries all credited.
    config = open(os.path.join(ROOT, "_config.yml"), encoding="utf-8").read()
    jp = re.search(r"journal_photos:\s*\n((?:\s*-\s*\S+\n)+)", config)
    if jp:
        for stem in re.findall(r"-\s*(\S+)", jp.group(1)):
            if stem not in rows:
                findings.append((stem, "journal_photos entry has no credit row"))

    # 4. Page index matches built pages that render lifestyle images.
    table = md.split("## Pages and images used")[-1].split("## Quality checks")[0]
    listed = set()
    for line in table.splitlines():
        if line.startswith("| ") and "| `" in line:
            m = re.search(r"\| `(/[^`]*)` \|", line)
            if m:
                listed.add(m.group(1))
    rendered = set()
    img_re = re.compile(r"assets/images/lifestyle/[a-z0-9-]+")
    for path in glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True):
        src = open(path, encoding="utf-8", errors="ignore").read()
        if not img_re.search(src):
            continue
        rel = os.path.relpath(path, SITE).replace(os.sep, "/")
        if rel == "index.html":
            url = "/"
        elif rel.endswith("/index.html"):
            url = "/" + rel[: -len("index.html")]
        else:
            url = "/" + rel
        rendered.add(url)
    for url in sorted(rendered - listed):
        findings.append((url, "uses lifestyle imagery but is not in the images.md page index"))
    for url in sorted(listed - rendered):
        findings.append((url, "listed in the images.md page index but renders no lifestyle image"))
    return findings

def main():
    if not os.path.isdir(SITE):
        print("! _site/ not found — run `npm run build` first")
        return 1

    pages = sorted(glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True))
    broken, dup_ids, liquid = [], [], []

    for path in pages:
        rel = os.path.relpath(path, SITE)
        src = open(path, encoding="utf-8", errors="ignore").read()

        for match in LINK_RE.findall(src):
            url = html.unescape(match)
            if url.startswith("/") and not url.startswith("//") and not target_exists(url):
                broken.append((rel, url))

        ids = ID_RE.findall(src)
        repeated = {i for i in ids if ids.count(i) > 1}
        if repeated:
            dup_ids.append((rel, sorted(repeated)[:3]))

        if LIQUID_RE.search(src):
            liquid.append(rel)

    # Anything dated after today must not have been rendered.
    import datetime

    today = datetime.date.today().isoformat()
    future = []
    for path in glob.glob(os.path.join(SITE, "news", "*", "index.html")):
        src = open(path, encoding="utf-8", errors="ignore").read()
        match = re.search(r'article:published_time" content="(\d{4}-\d{2}-\d{2})', src)
        if match and match.group(1) > today:
            future.append(os.path.relpath(path, SITE))

    sm_problems, sm_stats = check_sitemaps()
    external = check_external()
    toc_missing, toc_empty, toc_closed = check_guide_tocs()
    image_problems = check_image_credits()

    print(f"pages checked      {len(pages)}")
    print(f"broken links       {len(broken)}")
    print(f"duplicate ids      {len(dup_ids)}")
    print(f"unrendered liquid  {len(liquid)}")
    print(f"future posts       {len(future)}")
    print(f"third-party assets {len(external)}")
    print(f"allowed third-party  {', '.join(sorted(ALLOWED_EXTERNAL_HOSTS))}")
    for name, count in sm_stats:
        print(f"sitemap            {name}: {count} urls")
    print(f"sitemap problems   {len(sm_problems)}")
    print(
        "guide toc problems "
        f"{len(toc_missing) + len(toc_empty) + len(toc_closed)}"
        f" (missing {len(toc_missing)}, empty {len(toc_empty)}, closed {len(toc_closed)})"
    )
    print(f"image credit problems {len(image_problems)}")

    for label, rows in (
        ("BROKEN", broken),
        ("DUP ID", dup_ids),
        ("LIQUID", liquid),
        ("FUTURE", future),
        ("SITEMAP", sm_problems),
        ("TOC", [(r, "missing On this page") for r in toc_missing] + [(r, f"only {n} entries") for r, n in toc_empty] + [(r, "closed by default") for r in toc_closed]),
        ("EXTERNAL", external),
        ("IMAGE", image_problems),
    ):
        for row in rows[:10]:
            print(f"  {label}: {row}")

    problems = len(broken) + len(dup_ids) + len(liquid) + len(future) + len(sm_problems) + len(external) + len(toc_missing) + len(toc_empty) + len(toc_closed) + len(image_problems)
    if problems:
        print(f"\n{problems} problem(s) found")
        return 1

    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Collect public My.Club research material into ./myclub/.

Sources:
  * help.my.club public Zendesk Help Center API (categories, sections, articles)
  * my.club/blog Ghost sitemap and posts
  * curated third-party guides, reviews and news about My.Club

Output: ./myclub/help-center/*.md, ./myclub/blog/*.md, ./myclub/reference/*.md
plus JSON indexes and raw Help Center API JSON. Everything is written under
./myclub/ only; this script never touches cam-guides/, cam-news/ or the site.

Polite requests: honest bot User-Agent, robots.txt checked before every fetch,
per-host throttle, Retry-After/backoff on transient errors, HTTPS-only with
normal certificate verification. Standard library only.
"""
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

from scrape_common import FetchError, PoliteFetcher, RobotsDisallowed

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "myclub")

HELP_BASE = "https://help.my.club/api/v2/help_center/en-us"
HELP_BASE_PUBLIC = "https://help.my.club/hc/en-us"
BLOG_BASE = "https://my.club/blog/"
BLOG_SITEMAPS = (
    "https://my.club/blog/sitemap-posts.xml",
    "https://my.club/blog/sitemap-pages.xml",
)

# FLASH Model Pay's My.Club pages are client-rendered Base44 pages whose HTML
# shell has no article text. They are captured in reference/ with a browser
# snapshot instead of being fetched by this static scraper.
REFERENCES = [
    ("wefangirls-review",
     "https://www.wefangirls.com/reviews/myclub", "third-party review"),
    ("wecamgirls-review",
     "https://www.wecamgirls.com/reviews/myclub/", "third-party review"),
    ("aiangels-review",
     "https://www.aiangels.io/myclub-review/", "third-party review"),
    ("chatalystar-review",
     "https://chatalystar.com/article/myclub-creator-platform-review",
     "third-party review"),
    ("xbiz-digital-twin-expansion",
     "https://www.xbiz.com/news/279784/my-club-expands-ai-digital-twin-program-to-all-creators",
     "third-party news"),
    ("xbiz-digital-twin-open",
     "https://www.xbiz.com/news/278734/my-club-to-open-digital-twin-ai-program-to-all-creators",
     "third-party news"),
    ("prnewswire-no-fake-creators",
     "https://www.prnewswire.com/news-releases/myclub-launches-no-fake-creators-verification-system-to-ensure-creator-authenticity-301821521.html",
     "third-party news"),
    ("avn-nicole-aniston-ambassador",
     "https://avn.com/business/articles/technology/nicole-aniston-joins-my-club-as-ambassador-with-digital-twin-930850.html",
     "third-party news"),
]

FETCHER = PoliteFetcher(delay=0.4)


def slugify(value, limit=90):
    value = value.lower().replace("&", " and ")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value[:limit].strip("-") or "untitled"


def clean_text(value):
    return re.sub(r"\s+", " ", value or "").strip()


def meta_content(page, key):
    """Read a meta tag by property or name."""
    patterns = (
        r'<meta[^>]+(?:property|name)=["\']%s["\'][^>]*content=["\']([^"\']*)["\']'
        % re.escape(key),
        r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:property|name)=["\']%s["\']'
        % re.escape(key),
    )
    for pattern in patterns:
        match = re.search(pattern, page, re.I | re.S)
        if match:
            return html.unescape(clean_text(match.group(1)))
    return ""


def page_title(page):
    title = meta_content(page, "og:title")
    if title:
        return title
    match = re.search(r"<title[^>]*>(.*?)</title>", page, re.I | re.S)
    return html.unescape(clean_text(match.group(1))) if match else ""


class MarkdownParser(HTMLParser):
    """Small HTML-to-Markdown converter for research snapshots."""

    SKIP = {"script", "style", "noscript", "svg", "template", "canvas", "iframe"}
    HEADINGS = {"h1": "#", "h2": "##", "h3": "###", "h4": "####", "h5": "#####", "h6": "######"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip = 0
        self.hrefs = []
        self.in_pre = False

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in self.SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        attrs = dict(attrs)
        if tag in self.HEADINGS:
            self.parts.append("\n\n" + self.HEADINGS[tag] + " ")
        elif tag == "p":
            self.parts.append("\n\n")
        elif tag == "br":
            self.parts.append("\n")
        elif tag in ("ul", "ol", "table"):
            self.parts.append("\n")
        elif tag == "li":
            self.parts.append("\n- ")
        elif tag in ("strong", "b"):
            self.parts.append("**")
        elif tag in ("em", "i"):
            self.parts.append("*")
        elif tag == "code" and not self.in_pre:
            self.parts.append("`")
        elif tag == "pre":
            self.in_pre = True
            self.parts.append("\n\n```\n")
        elif tag == "blockquote":
            self.parts.append("\n\n> ")
        elif tag == "a":
            href = attrs.get("href", "").strip()
            if href and not href.startswith("javascript:"):
                self.parts.append("[")
                self.hrefs.append(href)
            else:
                self.hrefs.append(None)
        elif tag == "img":
            src = attrs.get("src", "").strip()
            alt = attrs.get("alt", "") or "image"
            if src and not src.startswith("data:"):
                self.parts.append("![%s](%s)" % (alt.replace("]", ""), src))
        elif tag == "hr":
            self.parts.append("\n\n---\n\n")
        elif tag in ("td", "th"):
            self.parts.append(" | ")

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag in self.HEADINGS or tag in ("p", "blockquote"):
            self.parts.append("\n\n")
        elif tag in ("strong", "b"):
            self.parts.append("**")
        elif tag in ("em", "i"):
            self.parts.append("*")
        elif tag == "code" and not self.in_pre:
            self.parts.append("`")
        elif tag == "pre":
            self.in_pre = False
            self.parts.append("\n```\n\n")
        elif tag == "a":
            href = self.hrefs.pop() if self.hrefs else None
            if href:
                self.parts.append("](%s)" % href)
        elif tag in ("ul", "ol", "table", "tr"):
            self.parts.append("\n")

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_pre:
            self.parts.append(data)
        else:
            self.parts.append(re.sub(r"\s+", " ", data))

    def markdown(self):
        text = "".join(self.parts)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip() + "\n"


def html_to_markdown(fragment):
    parser = MarkdownParser()
    parser.feed(fragment)
    return parser.markdown()


def extract_div_with_class(page, class_fragment):
    match = re.search(
        r'<div\b[^>]*class=["\'][^"\']*%s[^"\']*["\'][^>]*>'
        % re.escape(class_fragment),
        page,
        re.I,
    )
    if not match:
        return None
    tag_re = re.compile(r"<div\b|</div>", re.I)
    depth = 0
    for token in tag_re.finditer(page, match.start()):
        if token.group(0).lower().startswith("</"):
            depth -= 1
        else:
            depth += 1
        if depth == 0:
            return page[match.start():token.end()]
    return None


def extract_main_fragment(page):
    for pattern in (
        r"<article\b[^>]*>.*?</article>",
        r"<main\b[^>]*>.*?</main>",
        r"<body\b[^>]*>.*?</body>",
    ):
        match = re.search(pattern, page, re.I | re.S)
        if match:
            return match.group(0)
    return page


def fetch_text(url, accept="text/html,*/*"):
    text, _status = FETCHER.fetch_text(url, accept=accept, timeout=35)
    return text


def fetch_zendesk_collection(endpoint):
    """Fetch every page of a Zendesk Help Center list endpoint."""
    items = []
    url = HELP_BASE + endpoint
    raw_pages = []
    while url:
        raw = fetch_text(url, accept="application/json")
        raw_pages.append(raw)
        data = json.loads(raw)
        key = next(k for k in ("articles", "sections", "categories") if k in data)
        items.extend(data.get(key) or [])
        url = data.get("next_page")
    return items, raw_pages


def write_help_center(failures, blocked):
    out_dir = os.path.join(OUT, "help-center")
    os.makedirs(out_dir, exist_ok=True)
    try:
        categories, _ = fetch_zendesk_collection("/categories.json?per_page=100")
        sections, _ = fetch_zendesk_collection("/sections.json?per_page=100")
        articles, _ = fetch_zendesk_collection("/articles.json?per_page=100")
    except RobotsDisallowed as exc:
        print("SKIPPED help center: %s" % exc)
        blocked += 1
        return [], failures, blocked
    except (FetchError, ValueError, OSError) as exc:
        print("FAILED help center discovery: %s" % exc)
        return [], failures + 1, blocked

    for name, rows in (
        ("categories.json", categories),
        ("sections.json", sections),
        ("articles.json", articles),
    ):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            json.dump(rows, fh, indent=2, ensure_ascii=False)

    cat_name = {c["id"]: c.get("name", "") for c in categories}
    sec_name = {s["id"]: s.get("name", "") for s in sections}
    sec_cat = {s["id"]: s.get("category_id") for s in sections}

    index = []
    for article in articles:
        title = clean_text(article.get("title") or article.get("name") or "Untitled")
        url = article.get("html_url") or (
            "%s/articles/%s" % (HELP_BASE_PUBLIC, article.get("id"))
        )
        section = sec_name.get(article.get("section_id"), "")
        category = cat_name.get(sec_cat.get(article.get("section_id")), "")
        body = html_to_markdown(article.get("body") or "")
        filename = "%s-%s.md" % (article.get("id"), slugify(title, 70))
        header = [
            "# %s" % title,
            "",
            "- Source: %s" % url,
            "- Category: %s" % category,
            "- Section: %s" % section,
            "- Created: %s" % (article.get("created_at") or ""),
            "- Updated: %s" % (article.get("updated_at") or ""),
            "- Article ID: %s" % article.get("id"),
            "",
            "---",
            "",
        ]
        with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as fh:
            fh.write("\n".join(header) + body)
        index.append(
            {
                "id": article.get("id"),
                "title": title,
                "url": url,
                "category": category,
                "section": section,
                "created_at": article.get("created_at"),
                "updated_at": article.get("updated_at"),
                "file": filename,
                "chars": len(body),
            }
        )

    with open(os.path.join(out_dir, "index.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=2, ensure_ascii=False)
    return index, failures, blocked


def parse_blog_meta(page):
    title = meta_content(page, "og:title")
    if not title:
        match = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.I | re.S)
        title = html.unescape(clean_text(re.sub(r"<[^>]+>", " ", match.group(1)))) if match else ""
    published = meta_content(page, "article:published_time")
    if not published:
        match = re.search(r"<time[^>]+datetime=[\"']([^\"']+)", page, re.I)
        published = match.group(1) if match else ""
    description = meta_content(page, "og:description")
    author = meta_content(page, "author")
    if not author:
        match = re.search(r'class=["\'][^"\']*post-tag[^"\']*["\'][^>]*>(.*?)</a>', page, re.S)
        if match:
            author = html.unescape(clean_text(re.sub(r"<[^>]+>", " ", match.group(1))))
    return title, published, description, author


def write_blog(failures, blocked):
    out_dir = os.path.join(OUT, "blog")
    os.makedirs(out_dir, exist_ok=True)
    urls = []
    for sitemap_url in BLOG_SITEMAPS:
        try:
            xml_text = fetch_text(sitemap_url, accept="application/xml,*/*")
            root = ET.fromstring(xml_text)
        except RobotsDisallowed as exc:
            print("SKIPPED %s: %s" % (sitemap_url, exc))
            blocked += 1
            continue
        except (FetchError, ET.ParseError, OSError) as exc:
            print("FAILED %s: %s" % (sitemap_url, exc))
            failures += 1
            continue
        for node in root:
            if not node.tag.endswith("url"):
                continue
            loc = next((child.text for child in node if child.tag.endswith("loc")), None)
            if loc and loc.startswith(BLOG_BASE) and loc.rstrip("/") != BLOG_BASE.rstrip("/"):
                if loc not in urls:
                    urls.append(loc)

    index = []
    seen = set()
    for url in urls:
        try:
            page = fetch_text(url)
        except RobotsDisallowed as exc:
            print("SKIPPED %s: %s" % (url, exc))
            blocked += 1
            continue
        except FetchError as exc:
            print("FAILED %s: %s" % (url, exc))
            failures += 1
            continue
        title, published, description, author = parse_blog_meta(page)
        slug = slugify(url.rstrip("/").rsplit("/", 1)[-1], 100)
        filename = slug + ".md"
        if filename in seen:
            filename = slug + "-" + str(len(seen)) + ".md"
        seen.add(filename)
        fragment = extract_div_with_class(page, "post-wrap")
        if not fragment:
            fragment = extract_main_fragment(page)
        body = html_to_markdown(fragment)
        header = [
            "# %s" % title,
            "",
            "- Source: %s" % url,
            "- Published: %s" % published,
            "- Author: %s" % author,
            "- Description: %s" % description,
            "",
            "---",
            "",
        ]
        with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as fh:
            fh.write("\n".join(header) + body)
        index.append(
            {
                "title": title,
                "url": url,
                "published": published,
                "author": author,
                "description": description,
                "file": filename,
                "chars": len(body),
            }
        )
        print("saved myclub/blog/%s (%d chars)" % (filename, len(body)))

    with open(os.path.join(out_dir, "sitemap.json"), "w", encoding="utf-8") as fh:
        json.dump({"urls": urls, "pages": index}, fh, indent=2, ensure_ascii=False)
    return index, failures, blocked


def write_reference(failures, blocked):
    out_dir = os.path.join(OUT, "reference")
    os.makedirs(out_dir, exist_ok=True)
    index = []
    for slug, url, kind in REFERENCES:
        try:
            page = fetch_text(url)
        except RobotsDisallowed as exc:
            print("SKIPPED %s: %s" % (url, exc))
            blocked += 1
            continue
        except FetchError as exc:
            print("FAILED %s: %s" % (url, exc))
            failures += 1
            continue
        title = page_title(page)
        description = meta_content(page, "description") or meta_content(page, "og:description")
        body = html_to_markdown(extract_main_fragment(page))
        filename = slug + ".md"
        header = [
            "# %s" % title,
            "",
            "- Source: %s" % url,
            "- Kind: %s" % kind,
            "- Retrieved: 2026-12-15",
            "- Description: %s" % description,
            "",
            "---",
            "",
        ]
        with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as fh:
            fh.write("\n".join(header) + body)
        index.append(
            {
                "title": title,
                "url": url,
                "kind": kind,
                "description": description,
                "file": filename,
                "chars": len(body),
            }
        )
        print("saved myclub/reference/%s (%d chars)" % (filename, len(body)))

    index_path = os.path.join(out_dir, "index.json")
    fetched = {row["file"] for row in index}
    if os.path.isfile(index_path):
        try:
            for row in json.load(open(index_path, encoding="utf-8")):
                if row.get("file") not in fetched and os.path.isfile(
                    os.path.join(out_dir, row.get("file", ""))
                ):
                    index.append(row)
        except (ValueError, OSError, TypeError):
            pass
    with open(index_path, "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=2, ensure_ascii=False)
    return index, failures, blocked


def main():
    os.makedirs(OUT, exist_ok=True)
    failures = 0
    blocked = 0

    help_index, failures, blocked = write_help_center(failures, blocked)
    blog_index, failures, blocked = write_blog(failures, blocked)
    ref_index, failures, blocked = write_reference(failures, blocked)

    site_dir = os.path.join(OUT, "site")
    site_pages = 0
    if os.path.isfile(os.path.join(site_dir, "index.json")):
        try:
            site_pages = len(json.load(open(os.path.join(site_dir, "index.json"), encoding="utf-8")))
        except (ValueError, OSError):
            site_pages = 0

    summary = {
        "help_center": len(help_index),
        "blog": len(blog_index),
        "reference": len(ref_index),
        "site_snapshots": site_pages,
        "failures": failures,
        "robots_blocked": blocked,
    }
    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)

    print(
        "Done. help-center=%d blog=%d reference=%d site=%d failures=%d blocked=%d"
        % (
            len(help_index),
            len(blog_index),
            len(ref_index),
            site_pages,
            failures,
            blocked,
        )
    )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

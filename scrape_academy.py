#!/usr/bin/env python3
"""
Crawl https://stripchat.com/blog/tag/stripchat-academy/ and save every
article in that tag as a clean Markdown file.

Standard library only (urllib + html.parser) so it runs out of the box.
Polite requests: honest bot User-Agent, robots.txt checked before every fetch,
shared per-host throttle, Retry-After/backoff on transient errors.
"""

import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

from scrape_common import FetchError, PoliteFetcher, RobotsDisallowed

BASE = "https://stripchat.com"
TAG_URL = BASE + "/blog/tag/stripchat-academy/"
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stripchat-academy")
FETCHER = PoliteFetcher(delay=0.5)

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr", "iframe"}


def fetch(url):
    return FETCHER.fetch_text(url, accept="text/html,*/*")


class Node:
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag=None, attrs=None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children = []


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, dict(attrs)))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(data)


def parse(html):
    b = TreeBuilder()
    b.feed(html)
    return b.root


def walk(node):
    yield node
    for c in node.children:
        if isinstance(c, Node):
            yield from walk(c)


def find(node, cls_substr):
    for n in walk(node):
        if n.tag and cls_substr in (n.attrs.get("class", "") or ""):
            return n
    return None


def find_all(node, cls_substr):
    out = []
    for n in walk(node):
        if n.tag and cls_substr in (n.attrs.get("class", "") or ""):
            out.append(n)
    return out


def text_of(node):
    parts = []
    for c in node.children:
        parts.append(c if isinstance(c, str) else text_of(c))
    return "".join(parts)


def collect_links(root):
    """Article links from the tag listing cards."""
    links = []
    for a in find_all(root, "m-article-card__picture-link"):
        href = a.attrs.get("href", "")
        if href:
            links.append(urljoin(BASE + "/", href))
    return links


def abs_url(u):
    if not u:
        return ""
    return urljoin(BASE + "/", u)


def norm_text(s):
    return re.sub(r"\s+", " ", s)


BLOCK_WRAP = {"figure", "div", "section", "article", "header", "footer", "main"}


def render(n):
    if isinstance(n, str):
        return norm_text(n)
    t = n.tag
    a = n.attrs
    if t in ("script", "style", "noscript"):
        return ""
    if t == "br":
        return "\n"
    if t == "hr":
        return "\n\n---\n\n"
    if t == "img":
        src = abs_url(a.get("src", ""))
        if not src or src.startswith("data:"):
            return ""
        alt = (a.get("alt", "") or "").strip()
        return f"\n\n![{alt}]({src})\n\n"
    if t == "iframe":
        src = abs_url(a.get("src", ""))
        return f"\n\n[Embedded media: {src}]\n\n" if src else ""
    inner = "".join(render(c) for c in n.children)
    if t in ("h1", "h2", "h3", "h4", "h5", "h6"):
        lvl = int(t[1])
        s = inner.strip()
        return f"\n\n{'#' * lvl} {s}\n\n" if s else ""
    if t == "p":
        s = inner.strip()
        return f"\n\n{s}\n\n" if s else ""
    if t == "a":
        href = abs_url(a.get("href", ""))
        s = inner.strip()
        if not s:
            return ""
        if not href or href.startswith("#") or href.startswith("javascript"):
            return s
        return f"[{s}]({href})"
    if t in ("strong", "b"):
        s = inner.strip()
        return f"**{s}**" if s else ""
    if t in ("em", "i"):
        s = inner.strip()
        return f"*{s}*" if s else ""
    if t == "code":
        return f"`{inner.strip()}`"
    if t == "pre":
        return "\n\n```\n" + text_of(n).strip() + "\n```\n\n"
    if t == "blockquote":
        s = inner.strip().replace("\n", "\n> ")
        return f"\n\n> {s}\n\n" if s else ""
    if t == "li":
        return f"\n- {inner.strip()}"
    if t in ("ul", "ol"):
        return "\n" + inner + "\n"
    if t == "figcaption":
        s = inner.strip()
        return f"\n\n*{s}*\n\n" if s else ""
    if t in ("td", "th"):
        return inner.strip() + " | "
    if t in BLOCK_WRAP:
        return inner + "\n\n"
    return inner


def cleanup(md):
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = "\n".join(line.rstrip() for line in md.splitlines())
    return md.strip() + "\n"


def extract_article(html, url):
    root = parse(html)

    title = ""
    h1 = find(root, "m-heading__title")
    if h1:
        title = norm_text(text_of(h1)).strip()
    if not title:
        og = None
        for n in walk(root):
            if n.tag == "meta" and n.attrs.get("property") == "og:title":
                og = n.attrs.get("content")
                break
        title = og or url

    date_el = find(root, "m-heading__meta__time")
    date = norm_text(text_of(date_el)).strip() if date_el else ""

    author_el = find(root, "m-author__name")
    author = norm_text(text_of(author_el)).strip() if author_el else ""

    body_el = find(root, "js-post-content")
    if body_el is None:
        body_el = find(root, "l-post-content")

    pieces = []
    for child in (body_el.children if body_el else []):
        if isinstance(child, Node) and "m-share" in (child.attrs.get("class", "") or ""):
            continue
        if isinstance(child, Node) and child.tag in ("script", "style"):
            continue
        pieces.append(render(child))
    body = cleanup("".join(pieces))

    return {"title": title, "date": date, "author": author, "body": body, "url": url}


def slug_from_url(url):
    path = urlparse(url).path.rstrip("/")
    return path.rsplit("/", 1)[-1] or "article"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    failures = 0
    blocked = 0

    # 1) Collect article links across all tag pages.
    links = []
    page = 1
    while True:
        page_url = TAG_URL if page == 1 else f"{TAG_URL}page/{page}/"
        try:
            html, _ = fetch(page_url)
        except RobotsDisallowed as e:
            print(f"  tag page {page}: {e}")
            blocked += 1
            break
        except FetchError as e:
            if e.status == 404:
                print(f"  tag page {page}: HTTP 404 -> stop")
                break
            print(f"  tag page {page}: {e}")
            failures += 1
            break
        found = collect_links(parse(html))
        print(f"  tag page {page}: {len(found)} article links")
        links.extend(found)
        page += 1

    # de-duplicate, preserve order
    seen = set()
    unique = []
    for u in links:
        if u not in seen:
            seen.add(u)
            unique.append(u)
    links = unique
    print(f"Total unique articles: {len(links)}")

    # 2) Fetch and save each article.
    index = []
    for i, url in enumerate(links, 1):
        slug = slug_from_url(url)
        try:
            html, _ = fetch(url)
            art = extract_article(html, url)
        except RobotsDisallowed as e:
            print(f"[{i}/{len(links)}] SKIPPED {url}: {e}")
            blocked += 1
            continue
        except Exception as e:
            print(f"[{i}/{len(links)}] FAILED {url}: {e}")
            failures += 1
            continue

        slug = slug_from_url(art["url"])
        fname = slug + ".md"
        path = os.path.join(OUT_DIR, fname)

        header = ["---",
                  f'title: "{art["title"].replace(chr(34), chr(39))}"',
                  f'url: "{art["url"]}"',
                  f'date: "{art["date"]}"',
                  f'author: "{art["author"]}"',
                  'tag: "stripchat-academy"',
                  "---", ""]
        meta_line = " · ".join(x for x in [art["date"], art["author"]] if x)
        content = "\n".join(header)
        content += f"# {art['title']}\n\n"
        if meta_line:
            content += f"> {meta_line}\n\n"
        content += art["body"]

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

        index.append({"title": art["title"], "date": art["date"],
                      "author": art["author"], "url": art["url"], "file": fname})
        print(f"[{i}/{len(links)}] saved {fname}  ({len(art['body'])} chars)")

    # 3) Index files.
    with open(os.path.join(OUT_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    lines = ["# Stripchat Academy — article archive", "",
             f"Source: {TAG_URL}", f"Articles: {len(index)}", "",
             "Official model Help Center articles are archived separately in [support-center/](support-center/README.md). "
             "Refresh that snapshot with `python3 scrape_stripchat_support.py` from the project root.", "",
             "| # | Title | Date | Author | File |",
             "|---|-------|------|--------|------|"]
    for n, it in enumerate(index, 1):
        t = it["title"].replace("|", "\\|")
        lines.append(f"| {n} | {t} | {it['date']} | {it['author']} | [{it['file']}]({it['file']}) |")
    lines.append("")
    with open(os.path.join(OUT_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    suffix = ""
    if failures or blocked:
        suffix = f" ({failures} failed, {blocked} blocked by robots.txt)"
    print(f"\nDone. {len(index)} articles written to {OUT_DIR}{suffix}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

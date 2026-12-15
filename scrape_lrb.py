#!/usr/bin/env python3
"""
Collect LittleRedBunny's webcam "getting started" / how-to material.

Sources:
  * littleredbunny.com academy pages (the LittleRedAcademy guide, the
    "Deeper Than The Tip" promo page, and the "$ Become a Cam Model $" page)
  * The four "Deeper Than the Tip" how-to articles on ynot.com that the
    academy links out to (written by her academy column).

NOTE: littleredbunny.com currently serves an EXPIRED TLS certificate, so
those requests are made without certificate verification (robots.txt included).
ynot.com is fetched normally. Nothing sensitive is sent either way.

Output: ./littlered-academy/*.md (+ ynot-guides/ subfolder), README.md, index.json
Polite requests: honest bot User-Agent, robots.txt checked before every fetch,
shared per-host throttle, Retry-After/backoff on transient errors. Standard library only.
"""

import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

from scrape_common import FetchError, PoliteFetcher, RobotsDisallowed

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "littlered-academy")
LRB_FETCHER = PoliteFetcher(delay=0.5, verify=False)
YNOT_FETCHER = PoliteFetcher(delay=0.5, verify=True)

# (friendly filename, url) -- on-site academy pages
LRB_PAGES = [
    ("littlered-academy", "https://www.littleredbunny.com/littleredacademy/"),
    ("deeper-than-the-tip", "https://www.littleredbunny.com/littleredacademypromo/"),
    ("become-a-cam-model", "https://www.littleredbunny.com/3221-2/"),
]

# External how-to guides authored in her academy column on ynot.com
YNOT_PAGES = [
    "https://www.ynot.com/deeper-than-the-tip-choosing-best-platform/",
    "https://www.ynot.com/deeper-than-tip-cams-content-competition-covid/",
    "https://www.ynot.com/dialogues-camming-deeper-than-tip/",
    "https://www.ynot.com/sex-work-victorian-views-information-age/",
]

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr", "iframe"}
DROP_CLASS_PARTS = ("sharedaddy", "jp-relatedposts", "yarpp", "shared-counts",
                    "addtoany", "post-navigation", "entry-footer")


def fetch(url, verify=True):
    fetcher = YNOT_FETCHER if verify else LRB_FETCHER
    text, _ = fetcher.fetch_text(url, accept="text/html,*/*")
    return text


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag=None, attrs=None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children = []
        self.parent = None


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]

    def _add(self, node):
        node.parent = self.stack[-1]
        self.stack[-1].children.append(node)

    def handle_starttag(self, tag, attrs):
        n = Node(tag, dict(attrs))
        self._add(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self._add(Node(tag, dict(attrs)))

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
    b = Builder()
    b.feed(html)
    return b.root


def walk(n):
    yield n
    for c in n.children:
        if isinstance(c, Node):
            yield from walk(c)


def find(n, pred):
    for x in walk(n):
        if x.tag and pred(x):
            return x
    return None


def has_class(n, want):
    return want in (n.attrs.get("class", "") or "").split()


def text_of(n):
    return "".join(c if isinstance(c, str) else text_of(c) for c in n.children)


def norm(s):
    return re.sub(r"\s+", " ", s)


def abs_url(u):
    if not u:
        return ""
    return urljoin("https://", u) if u.startswith("//") else urljoin("", u)


def render(n):
    if isinstance(n, str):
        return norm(n)
    t, a = n.tag, n.attrs
    if t in ("script", "style", "noscript", "form", "button", "input", "svg"):
        return ""
    cls = a.get("class", "") or ""
    if any(part in cls for part in DROP_CLASS_PARTS):
        return ""
    if t == "br":
        return "\n"
    if t == "hr":
        return "\n\n---\n\n"
    if t == "img":
        src = abs_url(a.get("src") or a.get("data-src") or a.get("data-lazy-src") or "")
        if not src or src.startswith("data:"):
            return ""
        alt = (a.get("alt", "") or "").strip()
        return f"\n\n![{alt}]({src})\n\n"
    if t == "iframe":
        src = abs_url(a.get("src", ""))
        return f"\n\n[Embedded media: {src}]\n\n" if src else ""
    inner = "".join(render(c) for c in n.children)
    if t in ("h1", "h2", "h3", "h4", "h5", "h6"):
        s = inner.strip()
        return f"\n\n{'#' * int(t[1])} {s}\n\n" if s else ""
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
    if t in ("figure", "div", "section", "article", "header", "footer", "main",
             "table", "tbody", "thead", "tr"):
        return inner + "\n\n"
    return inner


def cleanup(md):
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = "\n".join(line.rstrip() for line in md.splitlines())
    return md.strip() + "\n"


def meta_content(root, key, attr="property"):
    n = find(root, lambda x: x.tag == "meta" and x.attrs.get(attr) == key)
    return (n.attrs.get("content") or "").strip() if n else ""


def extract(html, url):
    root = parse(html)

    title = ""
    for cls in ("entry-title", "post-title", "td-post-title"):
        n = find(root, lambda x, c=cls: x.tag and c in (x.attrs.get("class", "") or ""))
        if n:
            title = norm(text_of(n)).strip()
            if title:
                break
    if not title:
        title = meta_content(root, "og:title") or meta_content(root, "og:title", "name")
    if not title:
        t = find(root, lambda x: x.tag == "title")
        title = norm(text_of(t)).strip() if t else url

    date = meta_content(root, "article:published_time")
    if not date:
        dn = find(root, lambda x: x.tag == "time" and x.attrs.get("datetime"))
        date = dn.attrs.get("datetime", "") if dn else ""
    date = (date or "")[:10]

    author = meta_content(root, "article:author")
    an = find(root, lambda x: x.tag and "author" in (x.attrs.get("class", "") or "").split())
    if an:
        author = norm(text_of(an)).strip()

    body = find(root, lambda x: x.tag and "entry-content" in (x.attrs.get("class", "") or "").split())
    if body is None:
        body = find(root, lambda x: x.tag and "article-content" in (x.attrs.get("class", "") or ""))

    md = cleanup("".join(render(c) for c in body.children)) if body else ""
    return {"title": title, "date": date, "author": author, "body": md, "url": url}


def slug(url):
    p = urlparse(url).path.rstrip("/")
    return p.rsplit("/", 1)[-1] or "page"


def save(folder, filename, art, source_note):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, filename)
    esc = lambda s: s.replace('"', "'")
    head = ["---",
            f'title: "{esc(art["title"])}"',
            f'url: "{art["url"]}"']
    if art["date"]:
        head.append(f'date: "{art["date"]}"')
    if art["author"]:
        head.append(f'author: "{esc(art["author"])}"')
    head += [f'source: "{source_note}"', "---", ""]
    meta = " · ".join(x for x in [art["date"], art["author"]] if x)
    out = "\n".join(head) + f"# {art['title']}\n\n"
    if meta:
        out += f"> {meta}\n\n"
    out += art["body"]
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    return path


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    index = []
    failures = 0
    blocked = 0

    # 1) On-site academy pages (unverified TLS: expired cert)
    for fname, url in LRB_PAGES:
        try:
            html = fetch(url, verify=False)
            art = extract(html, url)
        except RobotsDisallowed as e:
            print(f"SKIPPED {url}: {e}")
            blocked += 1
            continue
        except Exception as e:
            print(f"FAILED {url}: {e}")
            failures += 1
            continue
        path = save(OUT_DIR, fname + ".md", art, "littleredbunny.com")
        words = len(art["body"].split())
        print(f"saved {fname}.md ({words} words)")
        index.append({"title": art["title"], "url": url, "file": fname + ".md",
                      "words": words, "source": "littleredbunny.com"})

    # 2) External YNOT how-to guides
    ydir = os.path.join(OUT_DIR, "ynot-guides")
    for url in YNOT_PAGES:
        try:
            html = fetch(url, verify=True)
            art = extract(html, url)
        except RobotsDisallowed as e:
            print(f"SKIPPED {url}: {e}")
            blocked += 1
            continue
        except Exception as e:
            print(f"FAILED {url}: {e}")
            failures += 1
            continue
        fn = slug(url) + ".md"
        save(ydir, fn, art, "ynot.com")
        words = len(art["body"].split())
        print(f"saved ynot-guides/{fn} ({words} words)")
        index.append({"title": art["title"], "url": url,
                      "file": "ynot-guides/" + fn, "words": words, "source": "ynot.com"})

    with open(os.path.join(OUT_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    lines = ["# LittleRedAcademy — getting-started / how-to archive", "",
             "Collected from littleredbunny.com's LittleRedAcademy and the external",
             '"Deeper Than the Tip" how-to column on ynot.com.', "",
             "| # | Title | Source | Words | File |",
             "|---|-------|--------|-------|------|"]
    for n, it in enumerate(index, 1):
        t = it["title"].replace("|", "\\|")
        lines.append(f"| {n} | {t} | {it['source']} | {it['words']} | "
                     f"[{it['file']}]({it['file']}) |")
    lines.append("")
    with open(os.path.join(OUT_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    suffix = ""
    if failures or blocked:
        suffix = f" ({failures} failed, {blocked} blocked by robots.txt)"
    print(f"\nDone. {len(index)} documents written to {OUT_DIR}{suffix}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

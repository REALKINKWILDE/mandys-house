#!/usr/bin/env python3
"""
Scrape YNOT's webcam / getting-started / how-to material.

Scope (relevant to "getting started on webcam / how-to"):
  * All posts in the cam/webcam/advice tag archives
  * The "YNOT University" educational vertical (all pages)

Respects robots.txt before every request, uses an honest bot User-Agent and a
shared per-host throttle (plus Retry-After/backoff). Does NOT use /wp-json/.
Uses the public archives + sitemap-era HTML. Resumable: existing files are skipped.
Standard library only.

Usage:
  python3 scrape_ynot.py            # full run
  python3 scrape_ynot.py --test     # extract one known article and print stats
  python3 scrape_ynot.py --max 5    # cap number of articles fetched (trial)
"""

import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

from scrape_common import FetchError, PoliteFetcher, RobotsDisallowed

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ynot")
DELAY = 0.25
FETCHER = PoliteFetcher(delay=DELAY)

SEEDS = [
    "https://www.ynot.com/adult-industry-features/ynot-university/",
    "https://www.ynot.com/tag/camming/",
    "https://www.ynot.com/tag/cam-models/",
    "https://www.ynot.com/tag/cam-model/",
    "https://www.ynot.com/tag/webcam/",
    "https://www.ynot.com/tag/webcam-model/",
    "https://www.ynot.com/tag/camgirl/",
    "https://www.ynot.com/tag/advice/",
]

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr", "iframe"}
DROP_CLASS_PARTS = ("sharedaddy", "jp-relatedposts", "yarpp", "shared-counts",
                    "addtoany", "post-navigation", "entry-footer", "jeg_share",
                    "jeg_related", "jeg_post_nav", "jeg_ad", "jeg_meta")


def fetch(url):
    """Return page text, or None for a missing (404) page."""
    try:
        html, _ = FETCHER.fetch_text(url)
        return html
    except FetchError as e:
        if e.status == 404:
            return None
        raise


class Node:
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag=None, attrs=None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children = []


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]

    def _add(self, n):
        self.stack[-1].children.append(n)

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


def text_of(n):
    return "".join(c if isinstance(c, str) else text_of(c) for c in n.children)


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def abs_url(u):
    if not u:
        return ""
    return urljoin("https://", u) if u.startswith("//") else urljoin("", u)


def render(n):
    if isinstance(n, str):
        return re.sub(r"\s+", " ", n)
    t, a = n.tag, n.attrs
    if t in ("script", "style", "noscript", "form", "button", "input", "svg"):
        return ""
    cls = a.get("class", "") or ""
    if any(p in cls for p in DROP_CLASS_PARTS):
        return ""
    if t == "br":
        return "\n"
    if t == "hr":
        return "\n\n---\n\n"
    if t == "img":
        src = abs_url(a.get("src") or a.get("data-src") or a.get("data-lazy-src") or "")
        if not src or src.startswith("data:"):
            return ""
        return f"\n\n![{(a.get('alt','') or '').strip()}]({src})\n\n"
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


def meta(root, key, attr="property"):
    n = find(root, lambda x: x.tag == "meta" and x.attrs.get(attr) == key)
    return (n.attrs.get("content") or "").strip() if n else ""


def extract(html, url):
    root = parse(html)

    title = ""
    tn = find(root, lambda x: x.tag in ("h1", "h2", "h3") and
              ("jeg_post_title" in (x.attrs.get("class", "") or "") or
               "entry-title" in (x.attrs.get("class", "") or "")))
    if tn:
        title = norm(text_of(tn))
    if not title:
        title = meta(root, "og:title") or meta(root, "og:title", "name")
    if not title:
        t = find(root, lambda x: x.tag == "title")
        title = norm(text_of(t)) if t else url

    date = meta(root, "article:published_time")
    if not date:
        dn = find(root, lambda x: x.tag == "time" and x.attrs.get("datetime"))
        date = dn.attrs.get("datetime", "") if dn else ""
    date = (date or "")[:10]

    author = ""
    an = find(root, lambda x: x.tag and "jeg_meta_author" in (x.attrs.get("class", "") or ""))
    if an:
        author = norm(text_of(an))
    if not author:
        author = meta(root, "article:author")
    author = re.sub(r"^by\s+", "", author, flags=re.I).strip()

    body = find(root, lambda x: x.tag and "entry-content" in (x.attrs.get("class", "") or "").split())
    if body is None:
        body = find(root, lambda x: x.tag and "jeg_post_content" in (x.attrs.get("class", "") or ""))

    md = cleanup("".join(render(c) for c in body.children)) if body else ""
    return {"title": title, "date": date, "author": author, "body": md, "url": url}


def card_links(html):
    """Article URLs from a JNews archive page."""
    out = []
    for m in re.finditer(r'class="jeg_post_title"[^>]*>\s*<a[^>]*href="([^"]+)"', html):
        out.append(m.group(1))
    # fallback: any article block picture link
    if not out:
        for m in re.finditer(r'<article class="jeg_post[^"]*".*?</article>', html, re.S):
            mm = re.search(r'<a[^>]*href="(https://www\.ynot\.com/[a-z0-9-]+/)"', m.group(0))
            if mm:
                out.append(mm.group(1))
    return out


def collect_seed(seed, stats, cap_pages=200):
    urls = []
    page = 1
    while page <= cap_pages:
        purl = seed if page == 1 else f"{seed}page/{page}/"
        try:
            html = fetch(purl)
        except RobotsDisallowed as e:
            print(f"blocked {purl}: {e}")
            stats["blocked"] += 1
            break
        except FetchError as e:
            print(f"FAILED {purl}: {e}")
            stats["failures"] += 1
            break
        if not html:
            break
        found = card_links(html)
        if not found:
            break
        urls.extend(found)
        page += 1
    return urls


def slug(url):
    return urlparse(url).path.rstrip("/").rsplit("/", 1)[-1] or "post"


def safe_write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def doc_text(art, source):
    esc = lambda s: s.replace('"', "'")
    head = ["---", f'title: "{esc(art["title"])}"', f'url: "{art["url"]}"']
    if art["date"]:
        head.append(f'date: "{art["date"]}"')
    if art["author"]:
        head.append(f'author: "{esc(art["author"])}"')
    head += [f'source: "{source}"', "---", ""]
    meta_line = " · ".join(x for x in [art["date"], art["author"]] if x)
    out = "\n".join(head) + f"# {art['title']}\n\n"
    if meta_line:
        out += f"> {meta_line}\n\n"
    return out + art["body"]


def main():
    args = sys.argv[1:]
    if "--test" in args:
        url = "https://www.ynot.com/deeper-than-the-tip-choosing-best-platform/"
        try:
            html = fetch(url)
            if not html:
                print("FAILED: page returned HTTP 404")
                return 1
            art = extract(html, url)
        except (RobotsDisallowed, FetchError) as e:
            print(f"FAILED: {e}")
            return 1
        print("title:", art["title"])
        print("date:", art["date"], "| author:", art["author"])
        print("words:", len(art["body"].split()))
        return 0

    max_n = None
    if "--max" in args:
        max_n = int(args[args.index("--max") + 1])

    os.makedirs(OUT_DIR, exist_ok=True)
    stats = {"failures": 0, "blocked": 0}

    # 1) gather all article URLs
    all_urls = []
    for seed in SEEDS:
        got = collect_seed(seed, stats)
        uniq = []
        for u in got:
            if u not in uniq:
                uniq.append(u)
        print(f"seed {seed} -> {len(uniq)} urls")
        all_urls.extend(uniq)

    seen = set()
    urls = []
    for u in all_urls:
        if u not in seen:
            seen.add(u)
            urls.append(u)
    print(f"total unique article urls: {len(urls)}")

    # 2) fetch + save
    index = []
    done = 0
    for i, url in enumerate(urls, 1):
        fn = slug(url) + ".md"
        path = os.path.join(OUT_DIR, fn)
        if os.path.exists(path) and os.path.getsize(path) > 200:
            # resume: reuse existing
            continue
        if max_n is not None and done >= max_n:
            break
        try:
            html = fetch(url)
            if not html:
                continue
            art = extract(html, url)
        except RobotsDisallowed as e:
            print(f"[{i}] SKIPPED {url}: {e}")
            stats["blocked"] += 1
            continue
        except Exception as e:
            print(f"[{i}] FAILED {url}: {e}")
            stats["failures"] += 1
            continue
        if len(art["body"].split()) < 30:
            # skip near-empty extractions (galleries, notices)
            continue
        safe_write(path, doc_text(art, "ynot.com"))
        done += 1
        if done % 25 == 0:
            print(f"  fetched {done} ... (last: {fn})")

    # 3) build index from files on disk
    for fn in sorted(os.listdir(OUT_DIR)):
        if not fn.endswith(".md"):
            continue
        with open(os.path.join(OUT_DIR, fn), encoding="utf-8") as f:
            s = f.read()
        m = re.match(r'---\ntitle: "(.*?)"\nurl: "(.*?)"', s)
        title = m.group(1) if m else fn
        u = m.group(2) if m else ""
        body = s.split("---", 2)[-1]
        index.append({"title": title, "url": u, "file": fn, "words": len(body.split())})

    with open(os.path.join(OUT_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    lines = ["# YNOT — webcam / how-to archive", "",
             f"Articles: {len(index)}", "",
             "| # | Title | Words | File |", "|---|-------|-------|------|"]
    for n, it in enumerate(index, 1):
        t = it["title"].replace("|", "\\|")
        lines.append(f"| {n} | {t} | {it['words']} | [{it['file']}]({it['file']}) |")
    lines.append("")
    safe_write(os.path.join(OUT_DIR, "README.md"), "\n".join(lines))
    suffix = ""
    if stats["failures"] or stats["blocked"]:
        suffix = f" ({stats['failures']} failed, {stats['blocked']} blocked by robots.txt)"
    print(f"\nDone. {len(index)} documents in {OUT_DIR}{suffix}")
    return 1 if stats["failures"] else 0


if __name__ == "__main__":
    sys.exit(main())

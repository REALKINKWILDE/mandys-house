#!/usr/bin/env python3
"""
Research collector for: writing a webcam bio, SEO/discovery, conversion,
and retention. Pulls relevant posts from creator-marketing sites via their
sitemaps, plus the source article. Saves clean Markdown + index.

Uses curl with --fail and retries (reliable across these hosts), checks
robots.txt first, shares a per-host throttle, and reuses the HTML tree/render
helpers from scrape_ynot.
"""
import os, re, json, sys, urllib.parse
import scrape_ynot as y
from scrape_common import FetchError, PoliteFetcher, RobotsDisallowed

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "webcam-bio-seo", "reference")
FETCHER = PoliteFetcher(delay=0.4)

SITEMAPS = {
    "otrmodels": "https://otrmodels.co.uk/blog-sitemap.xml",
    "strictlymodels": "https://strictlymodels.com/post-sitemap.xml",
    "chaturgram": "https://chaturgram.com/sitemap-blog.xml",
    "streamersuite": "https://streamersuite.com/sitemap.xml",
}
CAPS = {"otrmodels": 14, "strictlymodels": 14, "chaturgram": 10, "streamersuite": 6}

# Always include these (the brief + strongest matches)
MUST = [
    "https://www.edwddebono.com/how-to-write-a-webcam-bio-that-actually-converts-profile-clicks-to-tokens",
    "https://streamersuite.com/blog/split-testing-your-bio-what-actually-converts",
    "https://otrmodels.co.uk/blog/being-a-webcam-model-how-to-write-your-webcam-model-profile/",
    "https://strictlymodels.com/cam-profile-makeover-example/",
]

KW = re.compile(
    r"bio|profile|market|convert|retention|loyal|regular|earn|income|money|token|tip|"
    r"viewer|fan|audience|brand|seo|content|social|promot|schedule|discover|grow|"
    r"beginner|starting|first-|new-|link-in-bio|customer|private|menu|engagement|"
    r"traffic|onlyfans|subscri|churn|persona|niche|consisten|make-money|fanbase", re.I)


def curl(url):
    text, _ = FETCHER.fetch_curl(url)
    return text


def sitemap_urls(url):
    return re.findall(r"<loc>([^<]+)</loc>", curl(url))


def article_ok(u):
    p = urllib.parse.urlparse(u).path
    bad = ("sitemap", "/tag/", "/category/", "/page/", "/feed", "wp-content",
           ".xml", ".jpg", ".png", ".webp", "/author/", "/blog/$", "/chaturbate-themes")
    return not any(b in u for b in bad) and p.count("/") >= 2


def extract(html, url):
    """Generic article extraction with sensible fallbacks."""
    root = y.parse(html)

    title = ""
    h1 = next((n for n in y.walk(root) if n.tag == "h1"), None)
    if h1:
        title = y.norm(y.text_of(h1))
    if not title:
        title = y.meta(root, "og:title") or y.meta(root, "og:title", "name")
    if not title:
        t = next((n for n in y.walk(root) if n.tag == "title"), None)
        title = y.norm(y.text_of(t)) if t else url

    date = y.meta(root, "article:published_time") or ""
    if not date:
        tn = next((n for n in y.walk(root) if n.tag == "time" and n.attrs.get("datetime")), None)
        date = tn.attrs.get("datetime", "") if tn else ""
    date = (date or "")[:10]

    # content container: first matching class, else <article>, else <main>, else body
    classes = ("entry-content", "post-content", "article-content", "blog-content",
               "single-blog-content", "single-post-content", "c-content", "prose",
               "rich-text", "post-body", "content-body", "td-post-content",
               "elementor-widget-theme-post-content")
    body = None
    for c in classes:
        body = next((n for n in y.walk(root)
                     if n.tag and c in (n.attrs.get("class", "") or "").split()), None)
        if body:
            break
    if body is None:
        body = next((n for n in y.walk(root) if n.tag == "article"), None)
    if body is None:
        body = next((n for n in y.walk(root) if n.tag == "main"), None)
    if body is None:
        body = root

    md = y.cleanup("".join(y.render(c) for c in body.children))
    return {"title": title, "date": date, "body": md, "url": url}


def save(path, art, domain):
    esc = lambda s: s.replace('"', "'")
    head = ["---", f'title: "{esc(art["title"])}"', f'url: "{art["url"]}"']
    if art["date"]:
        head.append(f'date: "{art["date"]}"')
    head += [f'source: "{domain}"', "---", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(head) + f"# {art['title']}\n\n" + art["body"])


def main():
    os.makedirs(OUT, exist_ok=True)
    failures = 0
    blocked = 0
    picks = []  # (domain, url)
    for dom, sm in SITEMAPS.items():
        try:
            urls = [u for u in sitemap_urls(sm) if article_ok(u) and KW.search(u)]
        except RobotsDisallowed as e:
            print(f"blocked sitemap {sm}: {e}")
            blocked += 1
            continue
        except FetchError as e:
            print(f"FAILED sitemap {sm}: {e}")
            failures += 1
            continue
        urls = [u for u in dict.fromkeys(urls)][:CAPS[dom]]
        print(f"{dom}: {len(urls)} selected")
        picks += [(dom, u) for u in urls]

    # ensure MUST items
    have = {u for _, u in picks}
    for u in MUST:
        if u not in have:
            dom = urllib.parse.urlparse(u).netloc.replace("www.", "").split(".")[0]
            picks.insert(0, (dom, u))

    index = []
    seen = set()
    for dom, url in picks:
        key = url.rstrip("/")
        if key in seen:
            continue
        seen.add(key)
        slug = urllib.parse.urlparse(url).path.rstrip("/").rsplit("/", 1)[-1] or "post"
        folder = os.path.join(OUT, dom)
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, slug + ".md")
        if os.path.exists(path) and os.path.getsize(path) > 300:
            with open(path, encoding="utf-8") as f:
                s0 = f.read()
            mm = re.match(r'---\ntitle: "(.*?)"', s0)
            index.append({"title": mm.group(1) if mm else slug, "url": url,
                          "file": f"{dom}/{slug}.md", "domain": dom})
            continue
        try:
            html = curl(url)
            art = extract(html, url)
        except RobotsDisallowed as e:
            print("SKIP", url, e)
            blocked += 1
            continue
        except Exception as e:
            print("FAIL", url, e)
            failures += 1
            continue
        if len(art["body"].split()) < 120:
            print("skip(shallow)", url, len(art["body"].split()), "words")
            continue
        save(path, art, dom)
        index.append({"title": art["title"], "url": url,
                      "file": f"{dom}/{slug}.md", "domain": dom,
                      "words": len(art["body"].split())})
        print(f"  saved {dom}/{slug}.md ({len(art['body'].split())}w)")

    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    lines = ["# Sources", "", f"{len(index)} documents", "",
             "| Title | Domain | Words | File |", "|---|---|---|---|"]
    for it in sorted(index, key=lambda x: (x["domain"], x.get("title", ""))):
        t = (it.get("title") or "").replace("|", "\\|")[:80]
        lines.append(f"| {t} | {it['domain']} | {it.get('words','')} | [{it['file']}]({it['file']}) |")
    with open(os.path.join(OUT, "sources.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    suffix = ""
    if failures or blocked:
        suffix = f" ({failures} failed, {blocked} blocked by robots.txt)"
    print(f"\nDone: {len(index)} docs -> {OUT}{suffix}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

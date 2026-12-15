#!/usr/bin/env python3
"""
Collect StripScore improvement sources:
  * Stripchat official support (via Zendesk API, avoids Cloudflare)
  * Third-party guides (CamsRank, EWO, Cam101, WeCamgirls, FLASH, GitHub)
  * Copy the relevant Stripchat blog posts already in ./stripchat-academy
Saves cleaned Markdown into stripscore-guide/reference/.
Requests check robots.txt, use an honest bot User-Agent and a shared per-host
throttle; curl fetches use --fail with retries.
"""
import os, re, json, shutil, sys, urllib.parse
import scrape_ynot as y
import scrape_bio_research as br
from scrape_common import FetchError, PoliteFetcher, RobotsDisallowed

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "stripscore-guide", "reference")
FETCHER = PoliteFetcher(delay=0.4)

ZENDESK_IDS = {
    "5789747683857": "what-is-stripscore-and-how-to-boost-it",
    "15307096703889": "how-does-stripchat-work-guide-for-models",
    "4410734346257": "earning-statistics-page",
}

THIRD_PARTY = [
    "https://camsrank.com/resources/boosting-stripscore/",
    "https://www.ewohub.com/how-stripscore-works",
    "https://www.ewohub.com/raise-your-room-ranking-score",
    "https://www.ewohub.com/how-cam-algorithm-ranks-rooms",
    "https://www.ewohub.com/stripscore-cam-rank-explained",
    "https://www.ewohub.com/stripchat-goals-tip-menu-structure",
    "https://www.ewohub.com/stripchat-first-14-days-guide",
    "https://cam101.com/articleView/detail/a-comprehensive-guide-to-stripchat-s-stripscore",
    "https://wecamgirls.com/guide/how-does-stripchat-work/guidelines-stripscore-and-profile",
    "https://flashmodelpay.com/help-centre/platforms/stripchat/what-is-stripscore-and-how-do-you-increase-it",
]

RAW_MD = {
    "github-korolkatkah/stripscore-increase-viewers.md":
        "https://raw.githubusercontent.com/korolkatkah/webcam-growth-guides/master/articles/stripchat-promo-stripscore-increase-viewers.md",
}

BLOG_COPY = [  # from ./stripchat-academy (already scraped)
    "your-stripscore-and-its-main-metrics-video.md",
    "stripscore-to-ensure-your-top-ranking-and-other-ways-to-boost-traffic-video.md",
    "stripchat-academy-why-do-cam-models-should-stream-regularly-and-frequently-video.md",
    "how-to-create-a-great-stripchat-profile-video.md",
    "stripchat-academy-boosting-your-passive-income-being-a-cam-model.md",
    "ways-to-promote-your-stream-on-social-media.md",
    "try-mobile-streaming-and-use-obs.md",
    "features-benefits-stripchat-offers-to-webcam-models-video.md",
    "advantages-of-using-stripchat-by-webcam-model-intro.md",
    "selling-content-ensuring-passive-income-and-receiving-payouts-on-stripchat-video.md",
]


def curl(url):
    text, _ = FETCHER.fetch_curl(url)
    return text


def write_doc(folder, slug, title, url, source, md):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, slug + ".md")
    esc = lambda s: s.replace('"', "'")
    head = ["---", f'title: "{esc(title)}"', f'url: "{url}"', f'source: "{source}"', "---", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(head) + f"# {title}\n\n" + md)
    return path, len(md.split())


def zendesk(aid):
    data = json.loads(curl(f"https://support.stripchat.com/api/v2/help_center/en-us/articles/{aid}.json"))
    art = data["article"]
    html = art.get("body", "")
    root = y.parse(html)
    md = y.cleanup("".join(y.render(c) for c in root.children))
    return art.get("title", aid), art.get("html_url", ""), md


def main():
    os.makedirs(OUT, exist_ok=True)
    index = []
    failures = 0
    blocked = 0

    # official support
    for aid, slug in ZENDESK_IDS.items():
        try:
            title, url, md = zendesk(aid)
        except RobotsDisallowed as e:
            print("SKIP zendesk", aid, e); blocked += 1; continue
        except Exception as e:
            print("FAIL zendesk", aid, e); failures += 1; continue
        p, w = write_doc(os.path.join(OUT, "stripchat-support"), slug, title, url,
                         "support.stripchat.com", md)
        print(f"support/{slug}.md ({w}w)")
        index.append({"title": title, "file": f"stripchat-support/{slug}.md", "source": "support.stripchat.com", "words": w})

    # third-party
    for url in THIRD_PARTY:
        slug = urllib.parse.urlparse(url).path.rstrip("/").rsplit("/", 1)[-1] or "post"
        dom = urllib.parse.urlparse(url).netloc.replace("www.", "")
        try:
            html = curl(url)
            art = br.extract(html, url)
        except RobotsDisallowed as e:
            print("SKIP", url, e); blocked += 1; continue
        except Exception as e:
            print("FAIL", url, e); failures += 1; continue
        if len(art["body"].split()) < 120:
            print("skip(shallow)", url, len(art["body"].split())); continue
        p, w = write_doc(os.path.join(OUT, "third-party"), f"{dom}__{slug}",
                         art["title"], url, dom, art["body"])
        print(f"third-party/{dom}__{slug}.md ({w}w)")
        index.append({"title": art["title"], "file": f"third-party/{dom}__{slug}.md", "source": dom, "words": w})

    # raw markdown
    for name, url in RAW_MD.items():
        try:
            md = curl(url)
        except RobotsDisallowed as e:
            print("SKIP raw", url, e); blocked += 1; continue
        except FetchError as e:
            print("FAIL raw", url, e); failures += 1; continue
        if not md.strip():
            print("FAIL raw (empty)", url); failures += 1; continue
        # strip any existing title heading duplication is fine
        folder = os.path.join(OUT, "third-party")
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(md)
        w = len(md.split())
        print(f"third-party/{name} ({w}w)")
        index.append({"title": "StripScore increase (community guide)", "file": f"third-party/{name}", "source": "github", "words": w})

    # copy existing stripchat blog posts
    src_dir = os.path.join(BASE, "stripchat-academy")
    dst = os.path.join(OUT, "stripchat-blog")
    os.makedirs(dst, exist_ok=True)
    for fn in BLOG_COPY:
        s = os.path.join(src_dir, fn)
        if not os.path.exists(s):
            print("missing blog copy:", fn); failures += 1; continue
        shutil.copy(s, os.path.join(dst, fn))
        body = open(s, encoding="utf-8").read().split("---", 2)[-1]
        index.append({"title": fn[:-3], "file": f"stripchat-blog/{fn}", "source": "stripchat.com/blog", "words": len(body.split())})
        print(f"stripchat-blog/{fn}")

    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    by = {}
    for it in index:
        by.setdefault(it["source"], []).append(it)
    lines = ["# Sources", "", f"{len(index)} documents", ""]
    for src in sorted(by):
        lines.append(f"\n## {src} ({len(by[src])} docs)\n")
        lines.append("| Title | Words | File |")
        lines.append("|---|---|---|")
        for it in sorted(by[src], key=lambda x: x["file"]):
            title = it["title"].replace("|", "\\|")[:90]
            lines.append(
                f"| {title} | {it.get('words','')} | [{it['file']}]({it['file']}) |"
            )
    with open(os.path.join(OUT, "sources.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    suffix = ""
    if failures or blocked:
        suffix = f" ({failures} failed, {blocked} blocked by robots.txt)"
    print(f"\nDone: {len(index)} docs -> {OUT}{suffix}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

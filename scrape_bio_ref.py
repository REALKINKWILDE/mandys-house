#!/usr/bin/env python3
"""
Collect Stripchat-specific reference material for building profile/bio themes.
Saves Markdown into stripchat-bio-themes/reference/.
Only stripchat.com blog content. Reuses scrape_academy helpers.
"""
import os, re, sys, json
import scrape_academy as s
from scrape_common import FetchError, RobotsDisallowed

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "stripchat-bio-themes", "reference")

EXTRA = [
    "https://stripchat.com/blog/how-to-create-a-great-stripchat-profile-video/",
]

KW = re.compile(r'profile|bio|panel|design|custom|about|banner|theme|layout|personali|'
                r'brand|setup|setting|guide|tips|how to|broadcast|obs|stream|studio|'
                r'lighting|schedule|promo|content|creator|model', re.I)


def card_links(html):
    """(href, title) from tag/models archive cards."""
    out = []
    for blk in re.findall(r'<article class="m-article-card[^"]*"[^>]*>(.*?)</article>',
                          html, re.S):
        m = re.search(r'class="m-article-card__picture-link"[^>]*href="([^"]+)"'
                      r'|href="([^"]+)"[^>]*class="m-article-card__picture-link"', blk)
        href = next((g for g in m.groups() if g), None) if m else None
        t = re.search(r'class="m-article-card__info-link"[^>]*aria-label="([^"]+)"', blk)
        if href:
            out.append((href, t.group(1) if t else ""))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    failures = 0
    blocked = 0

    # gather tag/models
    all_cards = []
    seen = set()
    for p in range(1, 10):
        url = ("https://stripchat.com/blog/tag/models/" if p == 1
               else f"https://stripchat.com/blog/tag/models/page/{p}/")
        try:
            html, code = s.fetch(url)
        except RobotsDisallowed as e:
            print(f"blocked {url}: {e}")
            blocked += 1
            break
        except FetchError as e:
            if e.status == 404:
                break
            print(f"FAILED {url}: {e}")
            failures += 1
            break
        except Exception as e:
            print(f"FAILED {url}: {e}")
            failures += 1
            break
        cards = card_links(html)
        if not cards:
            break
        for href, title in cards:
            full = s.urljoin("https://stripchat.com/", href) if hasattr(s, "urljoin") else \
                ("https://stripchat.com" + href if href.startswith("/") else href)
            if full not in seen:
                seen.add(full)
                all_cards.append((full, title))

    # manifest of every model post
    with open(os.path.join(OUT, "article-list.md"), "w", encoding="utf-8") as f:
        f.write("# Stripchat tag/models — full list\n\n")
        f.write(f"Total: {len(all_cards)}\n\n")
        for href, title in all_cards:
            f.write(f"- [{title}]({href})\n")

    # pick relevant + extras
    targets = [u for u, t in all_cards if KW.search(t) or KW.search(u)]
    targets += [u for u in EXTRA if u not in targets]
    print(f"model posts: {len(all_cards)} | scraping relevant: {len(targets)}")

    index = []
    for i, url in enumerate(targets, 1):
        try:
            html, _ = s.fetch(url)
            art = s.extract_article(html, url)
        except RobotsDisallowed as e:
            print(f"SKIP {url}: {e}")
            blocked += 1
            continue
        except Exception as e:
            print(f"FAIL {url}: {e}")
            failures += 1
            continue
        slug = s.slug_from_url(url)
        path = os.path.join(OUT, slug + ".md")
        esc = lambda x: x.replace('"', "'")
        content = ("---\n"
                   f'title: "{esc(art["title"])}"\n'
                   f'url: "{url}"\n'
                   f'date: "{art["date"]}"\n'
                   f'author: "{esc(art["author"])}"\n'
                   'source: "stripchat.com/blog"\n---\n\n'
                   f"# {art['title']}\n\n")
        if art["date"]:
            content += f"> {art['date']}\n\n"
        content += art["body"]
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        index.append({"title": art["title"], "url": url, "file": slug + ".md"})
        print(f"[{i}/{len(targets)}] {slug}")

    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    suffix = ""
    if failures or blocked:
        suffix = f" ({failures} failed, {blocked} blocked by robots.txt)"
    print(f"Done. {len(index)} reference articles in {OUT}{suffix}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

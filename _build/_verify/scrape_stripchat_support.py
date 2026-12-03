#!/usr/bin/env python3
"""Archive public Stripchat model-support articles as Markdown.

Uses Zendesk's public Help Center API; standard library only.
Run from any directory: python3 scrape_stripchat_support.py
Output: stripchat-academy/support-center/*.md, README.md, index.json
"""

import html
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "stripchat-academy", "support-center")
API = "https://support.stripchat.com/api/v2/help_center/en-us"
DELAY = 0.15
UA = "Mozilla/5.0 (compatible; StripchatAcademyArchive/1.0)"


class Markdown(HTMLParser):
    """Small HTML-to-Markdown converter for Zendesk article bodies."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip_depth = 0
        self.list_stack = []
        self.link = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style", "noscript"):
            self.skip_depth += 1
        if self.skip_depth:
            return
        if tag in ("h1", "h2", "h3", "h4"):
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "p" and not self.list_stack:
            self.out.append("\n\n")
        elif tag in ("ul", "ol"):
            self.list_stack.append(tag)
            self.out.append("\n")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "br":
            self.out.append("\n")
        elif tag in ("strong", "b"):
            self.out.append("**")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "code":
            self.out.append("`")
        elif tag == "a":
            self.link = attrs.get("href", "")
            self.out.append("[")
        elif tag == "img":
            src = attrs.get("src", "")
            alt = attrs.get("alt", "")
            if src:
                self.out.append(f"![{alt}]({src})")
        elif tag == "iframe":
            src = attrs.get("src", "")
            if src:
                self.out.append(f"[Embedded media: {src}]")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            self.skip_depth = max(0, self.skip_depth - 1)
        if self.skip_depth:
            return
        if tag == "a" and self.link:
            self.out.append(f"]({self.link})")
            self.link = None
        elif tag in ("strong", "b"):
            self.out.append("**")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "code":
            self.out.append("`")
        elif tag == "p" and not self.list_stack:
            self.out.append("\n")
        elif tag in ("h1", "h2", "h3", "h4", "li"):
            self.out.append("\n")
        elif tag in ("ul", "ol") and self.list_stack:
            self.list_stack.pop()
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip_depth:
            self.out.append(re.sub(r"\s+", " ", data))

    def markdown(self):
        value = html.unescape("".join(self.out))
        value = re.sub(r"[ \t]+\n", "\n", value)
        value = re.sub(r"\n[ \t]+", "\n", value)
        value = re.sub(r"\n{3,}", "\n\n", value)
        return value.strip()


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))


def paged(url, key):
    while url:
        data = fetch_json(url)
        yield from data.get(key, [])
        url = data.get("next_page")
        if url:
            time.sleep(DELAY)


def slug(url):
    path = urllib.parse.urlparse(url).path.rstrip("/")
    return re.sub(r"[^a-z0-9-]+", "-", path.rsplit("/", 1)[-1].lower()).strip("-")


def safe_yaml(value):
    return json.dumps(str(value or ""), ensure_ascii=False)


def convert(article, retrieved):
    parser = Markdown()
    parser.feed(article.get("body") or "")
    body = parser.markdown()
    title = article.get("title") or article.get("name") or "Untitled"
    url = article.get("html_url") or article.get("url", "")

    metadata = ["---", f"title: {safe_yaml(title)}", f"url: {safe_yaml(url)}",
                f"source: {safe_yaml('Stripchat Support Center')}",
                f"article_id: {article.get('id', '')}",
                f"section_id: {article.get('section_id', '')}",
                f"updated_at: {safe_yaml(article.get('updated_at', ''))}",
                f"retrieved_at: {safe_yaml(retrieved)}", "---", "", f"# {title}", ""]
    if article.get("updated_at"):
        metadata += [f"> Source article updated: {article['updated_at'][:10]}", ""]

    metadata += [body, ""]
    return "\n".join(metadata), title, url, body


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    retrieved = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    category_url = API + "/categories.json"
    categories = list(paged(category_url, "categories"))
    model_categories = [c for c in categories if c.get("name", "").strip().lower() == "models"]
    if not model_categories:
        raise RuntimeError("Could not locate the official Models Help Center category")

    sections = []
    for category in model_categories:
        sections.extend(paged(API + f"/categories/{category['id']}/sections.json", "sections"))
    seen = set()
    articles = []
    for section in sections:
        for article in paged(API + f"/sections/{section['id']}/articles.json", "articles"):
            if article.get("draft"):
                continue
            aid = article.get("id")
            if aid and aid not in seen:
                seen.add(aid)
                articles.append(article)
        time.sleep(DELAY)

    index = []
    for number, article in enumerate(articles, 1):
        content, title, url, body = convert(article, retrieved)
        filename = f"{slug(url) or article['id']}.md"
        path = os.path.join(OUT_DIR, filename)
        with open(path, "w", encoding="utf-8") as stream:
            stream.write(content)
        index.append({"title": title, "url": url, "file": filename,
                      "article_id": article.get("id"),
                      "section_id": article.get("section_id"),
                      "updated_at": article.get("updated_at"),
                      "retrieved_at": retrieved, "words": len(body.split())})
        print(f"[{number}/{len(articles)}] saved {filename}")
        time.sleep(DELAY)

    with open(os.path.join(OUT_DIR, "index.json"), "w", encoding="utf-8") as stream:
        json.dump(index, stream, ensure_ascii=False, indent=2)

    lines = ["# Stripchat Support Center — model articles", "",
             f"Source: {API}", f"Retrieved: {retrieved}", f"Articles: {len(index)}", "",
             "This is a local snapshot of public model-category Help Center articles. "
             "Check the linked source for current rules and account-specific information.", "",
             "| # | Title | Source updated | Words | File |", "|---|-------|----------------|-------|------|"]
    for number, item in enumerate(index, 1):
        title_text = item["title"].replace("|", "\\|")
        lines.append(f"| {number} | [{title_text}]({item['url']}) | "
                     f"{(item['updated_at'] or '')[:10]} | {item['words']} | "
                     f"[{item['file']}]({item['file']}) |")
    lines.append("")
    with open(os.path.join(OUT_DIR, "README.md"), "w", encoding="utf-8") as stream:
        stream.write("\n".join(lines))
    print(f"\nDone. {len(index)} articles written to {OUT_DIR}")


if __name__ == "__main__":
    main()

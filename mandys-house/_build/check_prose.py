#!/usr/bin/env python3
"""Prose checks on the guide and page copy.

Implements the measurable half of the `stripchat` skill's writing rules:

  • plain English —— sentence length, reading ease and reading grade, against
    the targets in references/plain-english.md
  • deslop ——— the banned phrase list from references/deslop.md
  • meta descriptions ——— front-matter descriptions must be 110–165 characters

Fails (exit 1) on a banned phrase, a run-on sentence over 50 words, a file
whose mean sentence length exceeds 25 words, or a meta description outside the
length target. Everything else is reported so it can be fixed over time.

Run with `npm run lint:prose`, or `--all` for the per-file table.
"""
import glob
import json
import os
import re
import sys
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SOURCES = [
    "_guides/**/*.md",
    "_posts/*.md",
    "about/*.md",
    "terms/*.md",
    "privacy/*.md",
    "support/*.md",
    "resources/**/*.md",
]

DESCRIPTION_MIN = 110
DESCRIPTION_MAX = 165

# Ban list — kept in step with references/deslop.md. Matched case-insensitively
# on word boundaries so "journey" does not fire inside a URL.
BANNED = [
    "in today's fast-paced",
    "ever-evolving",
    "it's important to note",
    "it is important to note",
    "it's worth noting",
    "it is worth noting",
    "it is crucial to",
    "when it comes to",
    "at the end of the day",
    "here's the thing",
    "the bottom line is",
    "let's dive in",
    "let's unpack",
    "whether you're a beginner",
    "delve",
    "deep dive",
    "unleash",
    "elevate your",
    "supercharge",
    # only the slop verb — "leverage" as a noun is ordinary business vocabulary
    # and appears legitimately in the advanced strategy guides
    "leverage your",
    "leverage the",
    "leverage this",
    "leverage these",
    "leveraging",
    "seamless",
    "robust",
    "comprehensive",
    "holistic",
    "cutting-edge",
    "state-of-the-art",
    "game-chang",
    "paradigm",
    "world-class",
    "best-in-class",
    "myriad",
    "plethora",
    "tapestry",
    "realm",
    "pivotal",
    "quintessential",
    "truly",
    "incredibly",
    "remarkably",
    "essentially",
    "fundamentally",
    "moreover",
    "furthermore",
    "navigate the",
    "empower",
    "foster a",
    "cultivate",
    "embark on",
]

LATIN = [
    r"\be\.g\.",
    r"\bi\.e\.",
    r"\betc\.",
    r"\bvia\b",
    r"\bvs\.?\b",
    r"\bc\.\s*\d",
]

CONTRACTION = re.compile(r"\b\w+(?:'|’)t\b|\b(?:you|we|they|it|that|there|he|she|who)'re\b|\b\w+'ll\b|\b\w+'ve\b|\b\w+'d\b")

FRONT_MATTER = re.compile(r"^---\n.*?\n---\n", re.S)
FRONT_MATTER_BLOCK = re.compile(r"^---\n(.*?)\n---\n", re.S)
DESCRIPTION_LINE = re.compile(r"^description:\s*(.*?)\s*$", re.M)
FENCE = re.compile(r"```.*?```", re.S)
HTML_TAG = re.compile(r"<[^>]+>")
MD_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
MD_EMPH = re.compile(r"[*_`#>|]+")
TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$", re.M)
LIST_MARKER = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+", re.M)
URL = re.compile(r"https?://\S+")


def description_of(path):
    """Front-matter description as rendered text, or None if absent."""
    text = open(path, encoding="utf-8").read()
    block = FRONT_MATTER_BLOCK.match(text)
    if not block:
        return None
    match = DESCRIPTION_LINE.search(block.group(1))
    if not match:
        return None
    raw = match.group(1).strip()
    if len(raw) >= 2 and raw[0] == raw[-1] == '"':
        try:
            return json.loads(raw)
        except ValueError:
            return raw[1:-1].replace('\\"', '"')
    if len(raw) >= 2 and raw[0] == raw[-1] == "'":
        return raw[1:-1].replace("''", "'")
    return raw


def prose_of(path):
    text = open(path, encoding="utf-8").read()
    text = FRONT_MATTER.sub("", text)
    text = FENCE.sub("", text)
    text = HTML_TAG.sub(" ", text)
    text = URL.sub(" ", text)
    text = MD_LINK.sub(r"\1", text)
    text = TABLE_ROW.sub("", text)
    text = LIST_MARKER.sub("", text)
    text = MD_EMPH.sub(" ", text)
    return text


def sentences(text):
    """Sentence spans with a word count that ignores quoted example lines.

    Authors quote sample chat lines and scripts, and those quote runs read as one
    enormous sentence to a naive splitter. Counting the unquoted length keeps the
    run-on check pointed at our own prose.
    """
    out = []
    for block in re.split(r"\n\s*\n", text):
        block = " ".join(block.split())
        if not block:
            continue
        for s in re.split(r"(?<=[.!?])\s+", block):
            unquoted = re.sub(r"[\"\u201c][^\"\u201d]*[\"\u201d]", " ", s)
            words = re.findall(r"[A-Za-z0-9\u2019'$-]+", s)
            counted = re.findall(r"[A-Za-z0-9\u2019'$-]+", unquoted)
            if len(words) >= 3:
                out.append((s.strip(), len(counted)))
    return out


def syllables(word):
    word = word.lower().strip("’'")
    word = re.sub(r"[^a-z]", "", word)
    if not word:
        return 0
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and not word.endswith(("le", "ee", "ye")) and count > 1:
        count -= 1
    return max(1, count)


def readability(sents):
    if not sents:
        return None
    words = [w for s, n in sents for w in re.findall(r"[A-Za-z0-9’'$-]+", s)]
    n_sent = len(sents)
    n_words = len(words)
    n_syl = sum(syllables(w) for w in words)
    if not n_words:
        return None
    wps = n_words / n_sent
    spw = n_syl / n_words
    ease = 206.835 - 1.015 * wps - 84.6 * spw
    grade = 0.39 * wps + 11.8 * spw - 15.59
    return wps, ease, grade


def main():
    show_all = "--all" in sys.argv
    files = sorted({p for pattern in SOURCES for p in glob.glob(os.path.join(ROOT, pattern), recursive=True)})
    if not files:
        print("! no content files found")
        return 1

    banned_hits, run_ons, long_files, latin_hits, contraction_hits = [], [], [], [], []
    description_hits = []
    description_total = 0
    stats = []

    for path in files:
        rel = os.path.relpath(path, ROOT)
        desc = description_of(path)
        if desc is not None:
            description_total += 1
            if not (DESCRIPTION_MIN <= len(desc) <= DESCRIPTION_MAX):
                description_hits.append((rel, len(desc), desc))
        body = prose_of(path)
        low = body.lower()

        for phrase in BANNED:
            for _ in re.finditer(r"\b" + re.escape(phrase), low):
                banned_hits.append((rel, phrase))
                break

        for pattern in LATIN:
            for match in re.finditer(pattern, body):
                latin_hits.append((rel, match.group(0)))
                break

        found = CONTRACTION.findall(body)
        if found:
            contraction_hits.append((rel, len(found)))

        sents = sentences(body)
        for s, n in sents:
            if n > 50:
                run_ons.append((rel, n, s[:90]))

        result = readability(sents)
        if result:
            wps, ease, grade = result
            stats.append((rel, wps, ease, grade, len(sents), max((n for _, n in sents), default=0)))
            if wps > 25:
                long_files.append((rel, wps))

    stats.sort(key=lambda r: r[1], reverse=True)

    print(f"content files      {len(files)}")
    print(f"banned phrases     {len(banned_hits)}")
    print(f"run-on sentences   {len(run_ons)}  (over 50 words)")
    print(f"files mean > 25    {len(long_files)}")
    print(f"contractions       {len(contraction_hits)}")
    print(f"latin shorthand    {len(latin_hits)}")
    print(f"meta descriptions  {len(description_hits)}  (outside {DESCRIPTION_MIN}–{DESCRIPTION_MAX} chars; {description_total} checked)")

    if stats:
        mean_wps = sum(r[1] for r in stats) / len(stats)
        mean_ease = sum(r[2] for r in stats) / len(stats)
        mean_grade = sum(r[3] for r in stats) / len(stats)
        print(f"\nmean sentence       {mean_wps:.1f} words  (target 12–15)")
        print(f"mean reading ease   {mean_ease:.0f}  (target 60+)")
        print(f"mean reading grade  {mean_grade:.1f}  (target 8 or lower)")

    for label, rows in (("BANNED", banned_hits), ("RUN-ON", run_ons), ("LONG", long_files), ("DESC", description_hits)):
        for row in rows[:10]:
            print(f"  {label}: {row}")

    if show_all:
        print("\nper file (worst first):")
        for rel, wps, ease, grade, n, longest in stats[:20]:
            print(f"  {wps:5.1f} wps  ease {ease:5.1f}  grade {grade:4.1f}  max {longest:3d}  {rel}")

    blocking = len(banned_hits) + len(run_ons) + len(long_files) + len(description_hits)
    if blocking:
        print(f"\n{blocking} blocking problem(s)")
        return 1

    print("\nprose checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

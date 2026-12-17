#!/usr/bin/env python3
"""Self-tests for journal generation in migrate.py.

Runs entirely against temporary directories: it never writes to the tracked
_guides/, _posts/ or _data/ trees. Run with:

    python3 _build/test_migrate.py
"""
import datetime as dt
import glob
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
import warnings

# migrate.py predates context-managed file reads in several helpers; the
# resulting ResourceWarnings drown the test output without signal.
warnings.simplefilter("ignore", ResourceWarning)

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import migrate  # noqa: E402
from categories import NAMES  # noqa: E402


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def split_front_matter(text):
    """Return (front_matter_text, body) for a generated/source markdown file."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return None, text
    return m.group(1), m.group(2)


def parse_fm(text):
    """Small independent front-matter reader for assertions in these tests."""
    fm_text, body = split_front_matter(text)
    if fm_text is None:
        raise AssertionError("missing front matter")
    meta = {}
    for line in fm_text.split("\n"):
        if not line.strip() or line.startswith(" "):
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] == '"':
            value = json.loads(value)
        meta[key.strip()] = value
    return meta, body


def read_series_hubs():
    """Parse _data/series.yml enough to mirror the post layout's match."""
    path = os.path.join(migrate.ROOT, "_data", "series.yml")
    hubs = []
    current = None
    for line in read_text(path).splitlines(True):
        if line.startswith("#") or not line.strip():
            continue
        if not line.startswith(" "):
            key, _, rest = line.strip().partition(":")
            current = {"key": key, "name": ""}
            hubs.append(current)
            if rest.strip():
                current["name"] = rest.strip().strip('"')
        elif current and line.strip().startswith("name:"):
            current["name"] = line.split(":", 1)[1].strip().strip('"')
    return hubs


class CorpusTest(unittest.TestCase):
    """Generate the real corpus into a temp dir and check the results."""

    @classmethod
    def setUpClass(cls):
        cls._orig_out = migrate.OUT
        cls.tmp = tempfile.mkdtemp(prefix="migrate-test-")
        cls.stats = migrate.generate(cls.tmp)

        # Baseline: the same generation with the new optional-meta hook
        # disabled. Comparing against it isolates this change from other
        # agents' concurrent edits to cam-news bodies and cam-guides.
        cls.tmp_base = tempfile.mkdtemp(prefix="migrate-test-base-")
        original = migrate.post_optional_meta
        migrate.post_optional_meta = lambda meta_raw: []
        try:
            migrate.generate(cls.tmp_base)
        finally:
            migrate.post_optional_meta = original
            migrate.OUT = cls.tmp

    @classmethod
    def tearDownClass(cls):
        migrate.OUT = cls._orig_out
        shutil.rmtree(cls.tmp, ignore_errors=True)
        shutil.rmtree(cls.tmp_base, ignore_errors=True)

    def source_articles(self):
        return sorted(glob.glob(os.path.join(migrate.SRC, "cam-news", "articles", "*.md")))

    def test_every_article_generated_with_series_and_existing_fields(self):
        self.assertEqual(len(self.source_articles()), len(self.stats["posts"]))
        series_count = 0
        for path in self.source_articles():
            raw = read_text(path)
            src_meta, _ = parse_fm(raw)
            day = int(src_meta["day"])
            date = dt.date.fromisoformat(src_meta["date"]) - dt.timedelta(days=migrate.SHIFT)
            updated = dt.date.fromisoformat(src_meta.get("updated") or src_meta["date"])
            updated -= dt.timedelta(days=migrate.SHIFT)
            slug = re.sub(r"^day-\d+-", "", os.path.basename(path)[:-3])
            out = os.path.join(self.tmp, "_posts", "%s-%s.md" % (date.isoformat(), slug))
            self.assertTrue(os.path.isfile(out), out)

            out_text = read_text(out)
            meta, body = parse_fm(out_text)

            self.assertEqual(meta["title"], src_meta["title"])
            self.assertEqual(meta["date"], date.isoformat())
            self.assertEqual(meta["updated"], updated.isoformat())
            self.assertEqual(meta["category"], src_meta["category"])
            self.assertEqual(meta["category_slug"], NAMES[src_meta["category"]])
            self.assertEqual(meta["day"], str(day))
            if src_meta.get("description"):
                self.assertEqual(meta["description"], src_meta["description"])
            self.assertEqual(meta["layout"], "post")
            self.assertIn("reading_time", meta)
            self.assertTrue(int(meta["reading_time"]) >= 1)

            # Optional fields: preserved only when present in the source.
            if src_meta.get("series"):
                series_count += 1
                self.assertEqual(meta.get("series"), src_meta["series"], path)
            else:
                self.assertNotIn("series", meta, path)
            if src_meta.get("guide"):
                self.assertIn("guide", meta, path)
            else:
                self.assertNotIn("guide", meta, path)

            # The body (including rewritten Sources lines) is identical to
            # the baseline run, so this front-matter change does not touch it.
            base_path = os.path.join(self.tmp_base, "_posts", os.path.basename(out))
            if os.path.isfile(base_path):
                _, base_body = split_front_matter(read_text(base_path))
                self.assertEqual(body, base_body, "body changed for %s" % path)

        expected_series = sum(
            1 for path in self.source_articles()
            if parse_fm(read_text(path))[0].get("series")
        )
        self.assertEqual(series_count, expected_series)
        self.assertGreater(series_count, 0)

    def test_optional_meta_only_adds_its_own_lines(self):
        """Versus the baseline run, only guide/series lines may differ."""
        staged = migrate.snapshot(self.tmp)
        base = migrate.snapshot(self.tmp_base)
        changed, added, removed = migrate.compare_outputs(staged, base)
        self.assertEqual(added, [])
        self.assertEqual(removed, [])
        for rel in changed:
            self.assertTrue(rel.startswith("_posts/"), rel)
            new_lines = staged[rel].decode("utf-8").split("\n")
            base_lines = base[rel].decode("utf-8").split("\n")
            optional = [l for l in new_lines if l.startswith(("guide: ", "series: "))]
            self.assertTrue(optional, rel)
            self.assertEqual(
                [l for l in new_lines if not l.startswith(("guide: ", "series: "))],
                base_lines,
                rel,
            )

    def test_series_values_match_layout_hubs(self):
        hubs = read_series_hubs()
        self.assertTrue(hubs)
        matched = 0
        for post in glob.glob(os.path.join(self.tmp, "_posts", "*.md")):
            meta, _ = parse_fm(read_text(post))
            label = meta.get("series", "")
            if not label:
                continue
            hub = None
            for h in hubs:
                if label == h["key"] or h["name"] in label:
                    hub = h
                    break
            if hub:
                matched += 1
        # 12 SEO + 5 Pricing + 5 Content Engine; the 5 StripScore parts have
        # no hub yet and deliberately match nothing.
        self.assertEqual(matched, 22)

    def test_guide_meta_matches_layout_forms(self):
        """Any guide: value in the corpus resolves as a slug or guide URL."""
        guide_slugs = set()
        for path in glob.glob(os.path.join(migrate.ROOT, "_guides", "**", "*.md"), recursive=True):
            guide_slugs.add(os.path.basename(path)[:-3])
        found = 0
        for post in glob.glob(os.path.join(self.tmp, "_posts", "*.md")):
            meta, _ = parse_fm(read_text(post))
            guide = meta.get("guide")
            if not guide:
                continue
            found += 1
            self.assertTrue(
                guide in guide_slugs or guide.startswith("/guides/") and guide.endswith("/"),
                "guide %r does not match either layout form" % guide,
            )
        expected = sum(
            1 for path in self.source_articles()
            if parse_fm(read_text(path))[0].get("guide")
        )
        self.assertEqual(found, expected)


class OptionalMetaTest(unittest.TestCase):
    def test_series_quoted_with_em_dash_and_ampersand(self):
        lines = migrate.post_optional_meta(
            'series: "SEO & Marketing — Part 9"\n'
        )
        self.assertEqual(lines, ['series: "SEO & Marketing — Part 9"'])

    def test_guide_slug_kept_as_slug(self):
        self.assertEqual(
            migrate.post_optional_meta("guide: getting-discovered\n"),
            ['guide: "getting-discovered"'],
        )

    def test_guide_paths_normalised_to_guide_urls(self):
        cases = {
            "guide: /guides/starter/getting-discovered/\n": "/guides/starter/getting-discovered/",
            "guide: /guides/starter/getting-discovered\n": "/guides/starter/getting-discovered/",
            "guide: guides/starter/getting-discovered\n": "/guides/starter/getting-discovered/",
            "guide: starter/getting-discovered\n": "/guides/starter/getting-discovered/",
            "guide: staying-safe/online/foo\n": "/guides/staying-safe/online/foo/",
            "guide: myclub/myclub-promotion-referrals/\n": "/guides/myclub/myclub-promotion-referrals/",
        }
        for raw, expected in cases.items():
            self.assertEqual(
                migrate.post_optional_meta(raw),
                ['guide: "%s"' % expected],
                raw,
            )

    def test_missing_or_empty_values_emit_nothing(self):
        self.assertEqual(migrate.post_optional_meta("title: x\n"), [])
        self.assertEqual(migrate.post_optional_meta("guide:\nseries:\n"), [])
        self.assertEqual(migrate.post_optional_meta("guide: \"  \"\nseries: \"\"\n"), [])
        # A list-shaped value is not a scalar; it is ignored rather than
        # emitting malformed or partial YAML.
        self.assertEqual(
            migrate.post_optional_meta("guide:\n  - getting-discovered\n"), []
        )

    def test_escaped_quotes_and_whitespace(self):
        lines = migrate.post_optional_meta(
            'series: "Part 9: the \\"x\\" factor"\n'
        )
        self.assertEqual(lines, ['series: "Part 9: the \\"x\\" factor"'])
        self.assertEqual(
            migrate.post_optional_meta("series:    SEO   &   Marketing — Part 9   \n"),
            ['series: "SEO & Marketing — Part 9"'],
        )

    def test_output_roundtrips_through_scalar_parser(self):
        for value in ['SEO & Marketing — Part 9', 'Part "9": x\\y', "Café"]:
            line = "series: %s" % migrate.yaml_str(value)
            meta, _ = parse_fm("---\n%s\n---\n" % line)
            self.assertEqual(meta["series"], value)

    def test_other_fields_are_not_captured_by_prefix(self):
        meta = (
            'guideline: "not a guide"\n'
            'guide: "getting-discovered"\n'
            'series_note: "not a series"\n'
            'series: "Content Engine — Part 1"\n'
        )
        self.assertEqual(
            migrate.post_optional_meta(meta),
            ['guide: "getting-discovered"', 'series: "Content Engine — Part 1"'],
        )


class SyntheticArticleTest(unittest.TestCase):
    """End-to-end article generation with guide/series without touching repo."""

    def setUp(self):
        self._orig_src = migrate.SRC
        self._orig_out = migrate.OUT
        self.tmp_src = tempfile.mkdtemp(prefix="migrate-src-")
        self.tmp_out = tempfile.mkdtemp(prefix="migrate-out-")
        os.makedirs(os.path.join(self.tmp_src, "cam-news", "articles"))
        migrate.SRC = self.tmp_src
        migrate.OUT = self.tmp_out

    def tearDown(self):
        migrate.SRC = self._orig_src
        migrate.OUT = self._orig_out
        shutil.rmtree(self.tmp_src, ignore_errors=True)
        shutil.rmtree(self.tmp_out, ignore_errors=True)

    def write_article(self, name, text):
        path = os.path.join(self.tmp_src, "cam-news", "articles", name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)

    def test_guide_and_series_survive_generation(self):
        self.write_article(
            "day-001-guide-linked-post.md",
            '---\n'
            'day: 1\n'
            'date: "2026-12-04"\n'
            'updated: "2026-12-05"\n'
            'category: "SEO & Marketing"\n'
            'guide: "starter/getting-discovered"\n'
            'series: "Content Engine — Part 1"\n'
            'title: "A post with both links"\n'
            'description: "A description that must survive unchanged."\n'
            'status: "published"\n'
            '---\n'
            '\n'
            '# A post with both links\n'
            '\n'
            'This is the body paragraph that stays exactly as the source wrote it.\n',
        )
        result = migrate.migrate_posts({"SEO & Marketing": "seo-and-marketing"})
        self.assertEqual(len(result), 1)
        out = os.path.join(self.tmp_out, "_posts", "2026-09-02-guide-linked-post.md")
        self.assertTrue(os.path.isfile(out))
        text = read_text(out)
        meta, body = parse_fm(text)

        self.assertEqual(meta["guide"], "/guides/starter/getting-discovered/")
        self.assertEqual(meta["series"], "Content Engine — Part 1")
        self.assertEqual(meta["title"], "A post with both links")
        self.assertEqual(meta["date"], "2026-09-02")
        self.assertEqual(meta["updated"], "2026-09-03")
        self.assertEqual(meta["category"], "SEO & Marketing")
        self.assertEqual(meta["category_slug"], "seo-and-marketing")
        self.assertEqual(meta["day"], "1")
        self.assertEqual(meta["description"], "A description that must survive unchanged.")
        self.assertEqual(meta["layout"], "post")
        self.assertEqual(
            body.strip(),
            "This is the body paragraph that stays exactly as the source wrote it.",
        )

    def test_slug_guide_and_absent_optional_fields(self):
        self.write_article(
            "day-002-plain-post.md",
            '---\n'
            'day: 2\n'
            'date: "2026-12-05"\n'
            'updated: "2026-12-05"\n'
            'category: "Retention"\n'
            'guide: "getting-discovered"\n'
            'title: "Plain post"\n'
            'description: "Still has a description."\n'
            'status: "published"\n'
            '---\n'
            '\n'
            '# Plain post\n'
            '\n'
            'Body.\n',
        )
        migrate.migrate_posts({"Retention": "retention"})
        out = os.path.join(self.tmp_out, "_posts", "2026-09-03-plain-post.md")
        meta, _ = parse_fm(read_text(out))
        self.assertEqual(meta["guide"], "getting-discovered")
        self.assertNotIn("series", meta)


if __name__ == "__main__":
    unittest.main(verbosity=2, warnings="ignore")

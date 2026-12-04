#!/usr/bin/env python3
"""Write `_site/precache.json` — the list of URLs the service worker warms.

The worker reads this after the first visit and caches every page and asset in
the background, so one visit is enough to read the whole site offline.

Paths are scope-relative on purpose: no leading slash, so `new URL(path, scope)`
keeps the `/mandys-house/` base path. `index.html` becomes the directory URL so
it matches what a browser actually requests.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"

# Splash screens are large and only ever requested by iOS at launch.
SKIP_PREFIXES = ("assets/splash/",)
# Never cache the worker itself, or the manifest describing what to cache.
SKIP_FILES = {"sw.js", "precache.json"}

ASSET_SUFFIXES = {".css", ".js", ".webmanifest", ".svg", ".png", ".ico"}
ASSET_PREFIXES = ("assets/images/", "assets/icons/", "assets/img/")


def as_url(relative: str) -> str:
    """`guides/index.html` -> `guides/`; `index.html` -> `` (the scope root)."""
    if relative == "index.html":
        return ""
    if relative.endswith("/index.html"):
        return relative[: -len("index.html")]
    return relative


def main() -> int:
    if not SITE.is_dir():
        raise SystemExit("_site is missing — run the Jekyll build first.")

    pages: list[str] = []
    assets: list[str] = []

    for path in sorted(SITE.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(SITE).as_posix()
        if relative in SKIP_FILES:
            continue
        if relative.startswith(SKIP_PREFIXES):
            continue

        suffix = path.suffix.lower()
        if suffix == ".html":
            pages.append(as_url(relative))
        elif suffix in ASSET_SUFFIXES or relative.startswith(ASSET_PREFIXES):
            assets.append(relative)

    manifest = SITE / "precache.json"
    manifest.write_text(
        json.dumps({"pages": pages, "assets": assets}, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )

    total = sum(
        (SITE / item).stat().st_size for item in assets if (SITE / item).is_file()
    )
    print(
        f"precache  pages {len(pages)}  assets {len(assets)} "
        f"({total / 1024 / 1024:.1f} MB on disk)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

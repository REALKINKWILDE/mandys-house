#!/usr/bin/env python3
"""Generate the full favicon / PWA icon set.

Renders vector sources with headless Chrome, downsizes with macOS `sips`,
then packs a multi-size favicon.ico by hand (ICO accepts embedded PNGs).

The artwork is the house-and-lens mark from `_build/logo-source.svg`, read
through make_logo so the icons and the inline header mark cannot drift apart.

Run from the repo root:  python3 _build/make_icons.py
macOS only (uses Google Chrome + sips).
"""
import os
import struct
import subprocess

import make_logo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "_build")
OUT = os.path.join(ROOT, "assets", "icons")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# the brand tile: reads on both light and dark home screens
ACCENT = "#a82144"
CREAM = "#fff7f9"

# the two scheme variants: paper + accent ink, then ink + lime
PAPER = "#faf6f0"
INK = "#14100e"
DEEP = "#7c142c"
LIME = "#d9f45c"

MARK_PATHS = make_logo.read_paths()

# The drawing is wider than tall, and the icon box is square. Chrome fits the
# viewBox inside the box, so `mark` ends up as the art's width and about 80%
# of that as its height.
MARK_VB = make_logo.VB


def outline(colour):
    """The mark as drawn: house bands, lens ring, highlight."""
    return '<svg viewBox="%s">%s</svg>' % (
        MARK_VB, make_logo.path_tags(MARK_PATHS, fill=colour, indent="  ")
    )


def solid(colour):
    """Solid house with the lens knocked out.

    Below roughly 24px the outline bands merge into a smudge, so tab-sized
    icons use this instead. The counter is the lens, so the shape still says
    house and still says camera.
    """
    return (
        '<svg viewBox="110 30 780 600">'
        '<path fill="%s" fill-rule="evenodd" d="%s"/></svg>'
        % (colour, make_logo.SOLID)
    )


TEMPLATE = """<!doctype html>
<html><head><meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {px}px; height: {px}px; overflow: hidden; }}
  body {{ background: {bg}; display: grid; place-items: center; }}
  svg {{ width: {mark}px; height: {mark}px; display: block; }}
</style></head>
<body>{art}</body></html>
"""

SOURCES = {
    # full-bleed square, outline mark — the standard app icon
    "icon": dict(px=1024, mark=650, bg=ACCENT, art=outline(CREAM)),
    # extra padding keeps the mark inside the maskable safe zone
    "icon-maskable": dict(px=1024, mark=500, bg=ACCENT, art=outline(CREAM)),
    # chunky filled mark so 16px stays legible
    "icon-small": dict(px=512, mark=390, bg=ACCENT, art=solid(CREAM)),

    # ── light scheme: paper tile, maroon mark ──────────────────────────────
    "icon-light": dict(px=1024, mark=650, bg=PAPER, art=outline(DEEP)),
    "icon-light-maskable": dict(px=1024, mark=500, bg=PAPER, art=outline(DEEP)),
    "favicon-light": dict(px=512, mark=390, bg=PAPER, art=solid(DEEP)),

    # ── dark scheme: ink tile, lime mark ───────────────────────────────────
    "icon-dark": dict(px=1024, mark=650, bg=INK, art=outline(LIME)),
    "icon-dark-maskable": dict(px=1024, mark=500, bg=INK, art=outline(LIME)),
    "favicon-dark": dict(px=512, mark=390, bg=INK, art=solid(LIME)),

    # Android 13+ themed icons: the launcher supplies the colour, so this is
    # a transparent tile with an opaque silhouette.
    "icon-monochrome": dict(px=512, mark=390, bg="transparent", art=solid("#000")),
}


def write_source(name, spec):
    path = os.path.join(BUILD, name + ".html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEMPLATE.format(**spec))
    return path


def screenshot(src, dst, size):
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
         "--hide-scrollbars", "--force-device-scale-factor=1",
         "--default-background-color=00000000",
         "--virtual-time-budget=1500",
         "--window-size=%d,%d" % (size, size),
         "--screenshot=" + dst, "file://" + src],
        check=True, capture_output=True,
    )


def resize(src, dst, size):
    subprocess.run(["sips", "-z", str(size), str(size), src, "--out", dst],
                   check=True, capture_output=True)


def make_ico(paths, dst):
    """Minimal ICO container with PNG payloads (Vista+)."""
    blobs = [open(p, "rb").read() for p in paths]
    dims = [int(os.path.basename(p).split("-")[-1].split(".")[0]) for p in paths]
    head = struct.pack("<HHH", 0, 1, len(blobs))
    offset = 6 + 16 * len(blobs)
    entries = b""
    payload = b""
    for blob, d in zip(blobs, dims):
        entries += struct.pack("<BBBBHHII", d % 256, d % 256, 0, 0, 1, 32,
                               len(blob), offset + len(payload))
        payload += blob
    with open(dst, "wb") as fh:
        fh.write(head + entries + payload)


def main():
    os.makedirs(OUT, exist_ok=True)

    masters = {}
    for name, spec in SOURCES.items():
        src = write_source(name, spec)
        dst = os.path.join(BUILD, name + "-master.png")
        screenshot(src, dst, spec["px"])
        masters[name] = dst

    # standard app icons
    for size in (48, 72, 96, 128, 144, 152, 192, 384, 512):
        resize(masters["icon"], os.path.join(OUT, "icon-%d.png" % size), size)

    # maskable
    for size in (192, 512):
        resize(masters["icon-maskable"], os.path.join(OUT, "icon-maskable-%d.png" % size), size)

    # apple touch icon (iOS masks it itself, so full bleed)
    resize(masters["icon"], os.path.join(OUT, "apple-touch-icon.png"), 180)

    # browser favicons — brand tile, plus one set per colour scheme
    for size in (16, 32, 48):
        resize(masters["icon-small"], os.path.join(OUT, "favicon-%d.png" % size), size)
        resize(masters["favicon-light"], os.path.join(OUT, "favicon-light-%d.png" % size), size)
        resize(masters["favicon-dark"], os.path.join(OUT, "favicon-dark-%d.png" % size), size)

    # scheme-specific app icons
    for scheme in ("light", "dark"):
        for size in (192, 512):
            resize(masters["icon-" + scheme],
                   os.path.join(OUT, "icon-%s-%d.png" % (scheme, size)), size)
            resize(masters["icon-%s-maskable" % scheme],
                   os.path.join(OUT, "icon-%s-maskable-%d.png" % (scheme, size)), size)

    # themed icon for Android 13+
    for size in (192, 512):
        resize(masters["icon-monochrome"],
               os.path.join(OUT, "icon-monochrome-%d.png" % size), size)

    make_ico([os.path.join(OUT, "favicon-%d.png" % s) for s in (16, 32, 48)],
             os.path.join(ROOT, "favicon.ico"))

    # 1024 social/OG fallback + a tidy 'any' PNG for stores
    resize(masters["icon"], os.path.join(OUT, "icon-1024.png"), 1024)

    print("icons written to assets/icons/ and favicon.ico")


if __name__ == "__main__":
    main()

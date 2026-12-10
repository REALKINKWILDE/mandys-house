#!/usr/bin/env python3
"""Turn the supplied logo into every vector asset the site needs.

The artwork arrives as one stacked lockup: the house-and-lens mark sitting
above a two-line wordmark, white on transparent. The site needs the mark on
its own, in several colourways and crops, so this script splits it out once
and writes each variant from the same path data. Nothing here is drawn by
hand, so the mark cannot drift between the header, the favicon and the app
icon.

Run from the site root:  python3 _build/make_logo.py

Outputs
  _includes/logo-mark.svg        paths only, `currentColor` — inlined in the
                                 header and footer so the mark inherits the
                                 theme without a second request
  assets/img/logo.svg            accent on paper, the JSON-LD `logo`
  assets/img/logo-light.svg      deep maroon on paper
  assets/img/logo-dark.svg       lime on ink
  assets/img/favicon.svg         small tile, tab-sized
  assets/img/favicon-dark.svg    small tile, dark scheme
  assets/img/safari-pinned-tab.svg  solid silhouette, alpha mask only
"""
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_build", "logo-source.svg")
INC = os.path.join(ROOT, "_includes", "logo-mark.svg")
IMG = os.path.join(ROOT, "assets", "img")

# ── the palette the rest of the site already uses ───────────────────────────
PAPER = "#faf6f0"
INK = "#14100e"
ACCENT = "#a82144"
DEEP = "#7c142c"
LIME = "#d9f45c"

# The mark occupies this rectangle in the source viewBox. Everything below is
# derived from it, so a new drawing only means updating these four numbers.
BOX = (128, 50, 744, 592)
VB = "%d %d %d %d" % BOX

# The small-size variant: the outline bands merge into a blob below about
# 24px, so the favicon uses a solid house with the lens knocked out instead.
SOLID = (
    "M500 44 L878 290 V515 C878 564 838 604 789 604 H211 "
    "C162 604 122 564 122 515 V290 Z"
    "M500 278 A150 150 0 1 0 500 578 A150 150 0 1 0 500 278 Z"
)


def read_paths():
    """Pull the mark's <path> elements, in drawing order, from the source."""
    src = open(SRC, encoding="utf-8").read()
    out = []
    for attrs in re.findall(r"<path\b([^>]*)/>", src):
        d = re.search(r'\bd="([^"]+)"', attrs)
        if not d:
            continue
        rule = re.search(r'fill-rule="([^"]+)"', attrs)
        out.append((d.group(1), rule.group(1) if rule else None))
    if len(out) != 5:
        raise SystemExit("expected 5 mark paths, found %d" % len(out))
    return out


def path_tags(paths, fill=None, indent="  "):
    lines = []
    for d, rule in paths:
        bits = ['d="%s"' % d]
        if rule:
            bits.append('fill-rule="%s"' % rule)
        if fill:
            bits.append('fill="%s"' % fill)
        lines.append("%s<path %s/>" % (indent, " ".join(bits)))
    return "\n".join(lines)


def svg(view_box, body):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" role="img" '
        'aria-label="Mandy\u2019s House">\n%s\n</svg>\n' % (view_box, body)
    )


def transformed(paths, width, cx, cy, fill):
    """Scale the mark to `width`, centred on (cx, cy)."""
    x, y, w, _ = BOX
    s = width / w
    return (
        '<g fill="%s" transform="translate(%.2f %.2f) scale(%.5f)">\n%s\n  </g>'
        % (fill, cx - (width / 2) - x * s, cy - (BOX[3] * s) / 2 - y * s, s,
           path_tags(paths, indent="    "))
    )


def write(name, text):
    path = os.path.join(IMG, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("  %-22s %5d bytes" % (name, len(text.encode("utf-8"))))


def update_og(paths):
    """Keep the social card's copy of the mark in step with the rest.

    og.html is a static page rendered straight to og.png, so it cannot use the
    Jekyll include. It carries the same paths between two markers and this
    rewrites them.
    """
    path = os.path.join(ROOT, "_build", "og.html")
    src = open(path, encoding="utf-8").read()
    start = src.find("<!-- mark:start -->")
    end = src.find("<!-- mark:end -->")
    if start < 0 or end < 0:
        raise SystemExit("og.html lost its mark markers")
    block = (
        "<!-- mark:start -->\n"
        '    <svg viewBox="%s" aria-hidden="true">\n%s\n    </svg>\n'
        "    <!-- mark:end -->"
        % (VB, path_tags(paths, fill="currentColor", indent="      "))
    )
    # keep whatever follows the closing marker exactly as it was
    tail = src[end + len("<!-- mark:end -->"):]
    open(path, "w", encoding="utf-8").write(src[:start] + block + tail)
    print("  og.html mark updated")


def render_og():
    """Re-shoot the social card, which is a plain page at 1200x630."""
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not os.path.exists(chrome):
        print("  og.png skipped (Chrome not installed)")
        return
    dst = os.path.join(IMG, "og.png")
    subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
         "--hide-scrollbars", "--force-device-scale-factor=1",
         "--virtual-time-budget=1500", "--window-size=1200,630",
         "--screenshot=" + dst,
         "file://" + os.path.join(ROOT, "_build", "og.html")],
        check=True, capture_output=True,
    )
    print("  og.png re-rendered")


def main():
    paths = read_paths()

    # ── the shared inline mark ─────────────────────────────────────────────
    # No wrapper and no colours: the caller supplies the <svg> and the colour,
    # so one file serves the header, the footer and the offline page.
    with open(INC, "w", encoding="utf-8") as fh:
        fh.write(
            "{%%- comment -%%}\n"
            "    The Mandy\u2019s House mark: a house whose inside is a camera lens.\n"
            "\n"
            "    A symbol, not a standalone drawing, because the header and the footer\n"
            "    both want it: sprite.html carries the paths once per page and each\n"
            "    site paints them with <use>. Paths are filled with `currentColor`, so\n"
            "    .brand__mark decides whether the mark is maroon, ink or lime.\n"
            "\n"
            "    Regenerate with `python3 _build/make_logo.py`.\n"
            "{%%- endcomment -%%}\n"
            '<symbol id="brand-mark" viewBox="%s">\n%s\n  </symbol>\n'
            % (VB, path_tags(paths, fill="currentColor", indent="    "))
        )
    print("  logo-mark.svg (include)")

    # ── square tiles: app icon, social card fallback, docs ─────────────────
    tile_round = 96
    TILE = "0 0 512 512"
    write(
        "logo.svg",
        svg(TILE, '<rect width="512" height="512" rx="%d" fill="%s"/>\n%s'
            % (tile_round, PAPER, transformed(paths, 340, 256, 256, ACCENT))),
    )
    write(
        "logo-light.svg",
        svg(TILE, '<rect width="512" height="512" rx="%d" fill="%s"/>\n%s'
            % (tile_round, PAPER, transformed(paths, 340, 256, 256, DEEP))),
    )
    write(
        "logo-dark.svg",
        svg(TILE, '<rect width="512" height="512" rx="%d" fill="%s"/>\n%s'
            % (tile_round, INK, transformed(paths, 340, 256, 256, LIME))),
    )

    # ── tab icons: 64-box, so the mark has to fill it ──────────────────────
    TAB = "0 0 64 64"
    write(
        "favicon.svg",
        svg(TAB,
            '<rect width="64" height="64" rx="14" fill="%s"/>\n'
            '  <rect x="1.5" y="1.5" width="61" height="61" rx="12.5" fill="none" '
            'stroke="%s" stroke-opacity=".18" stroke-width="1"/>\n%s'
            % (PAPER, DEEP, transformed(paths, 46, 32, 32, DEEP))),
    )
    write(
        "favicon-dark.svg",
        svg(TAB,
            '<rect width="64" height="64" rx="14" fill="%s"/>\n'
            '  <rect x="1.5" y="1.5" width="61" height="61" rx="12.5" fill="none" '
            'stroke="%s" stroke-opacity=".22" stroke-width="1"/>\n%s'
            % (INK, LIME, transformed(paths, 46, 32, 32, LIME))),
    )

    # ── Safari pinned tab ──────────────────────────────────────────────────
    # Safari paints the alpha channel with the user's tab colour, so this is a
    # silhouette: one path, the lens as a counter, no fills that matter.
    write(
        "safari-pinned-tab.svg",
        svg(VB, '  <path fill="#000" fill-rule="evenodd" d="%s"/>' % SOLID),
    )

    update_og(paths)
    render_og()


if __name__ == "__main__":
    main()

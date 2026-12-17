# User journeys

Six journey maps for the people Mandy's House helps, drawn as editable Mermaid diagrams.
Open [`index.html`](index.html) to see them all, or open the SVG/PNG files directly.

## The six journeys

| Journey | Who it is for | Core path |
| --- | --- | --- |
| [New model](new-model.mmd) | Someone who has never been live | Start router → guides 01, 02, 05 → 06, 07, 08 → quiet room is normal → 30-day plan |
| [Struggling model](struggling-model.mmd) | Someone with few viewers or no tips who feels discouraged | Pause the comparison → pick one friction → profile/sound/offer/pacing → test for two weeks |
| [Growth model](growth-model.mmd) | Someone with steady streams who wants consistency | Track three numbers → Goal progression → offer architecture → one price test → Fan Club → payouts/burnout |
| [My.Club creator](myclub-creator.mmd) | A Stripchat model adding a subscription club | Separate platform → connect and verify → import content → first 30 days → pricing, earning features, promotion, payouts |
| [Safety incident](safety-incident.mmd) | Someone facing a leak, threat, doxxing or account action | Do not pay → first 48 hours → secure accounts → save evidence → report/takedown/appeal → support |
| [Site reader](site-reader.mmd) | Anyone arriving from search, Reddit or Telegram | Land → find the answer → read sources → use a tool/checklist → next guide/journal → save/share/follow |

Each diagram follows the site's rule: safety and emotional support first, no pressure to
perform or overwork, no invented earnings or statistics, and only official Stripchat or
My.Club links in the content it points to.

## Files

- `*.mmd` — Mermaid source. Edit these, not the rendered files.
- `svg/*.svg` — crisp vector output for documentation and the web.
- `png/*.png` — 2× raster output for slides and quick sharing.
- `index.html` — a local gallery of all six diagrams.
- `render.sh` — re-renders every `.mmd` to SVG and PNG.
- `mermaid-config.json`, `mermaid.css`, `puppeteer-config.json` — shared theme and renderer setup.

## Rendering

Mermaid CLI (`@mermaid-js/mermaid-cli`) is installed in the Hermes scratch area, and the
render script points at it. To re-render:

```bash
cd journeys
./render.sh
```

To use a different install:

```bash
MMDC=/path/to/mmdc ./render.sh
```

On another machine, install Mermaid CLI and point `puppeteer-config.json` at a local Chrome
or Chromium executable. Keep the source `.mmd` files with the project; the SVG files are
generated from them.

## Tooling notes

- **Mermaid CLI** — best for flows, journeys, decision trees and anything with precise
  labels. Text stays editable and the output is a small vector file.
- **`architecture-diagram` skill** — dark, grid-backed technical SVG/HTML diagrams. Good for
  site architecture, systems and data flows; not used for these pastel reader journeys.
- **`baoyu-infographic` skill** — HTML/CSS infographic layouts and styles; useful for
  one-off editorial explainers on the site.
- **`claude-design` skill** — one-off HTML pages, decks and prototypes; useful when a journey
  needs a richer standalone page.
- **Canva MCP connector** — available for generated raster illustrations and covers when a
  diagram is not the right format. Keep diagram labels in Mermaid or SVG so they stay
  accurate and editable.
- **Site illustrations** — the site's native figure pattern is inline SVG in
  `mandys-house/_includes/figures/`. For a diagram used inside a guide, export an SVG from
  Mermaid (or redraw as a compact inline figure) and add it through the existing figure
  include, with a `<title>` and a text caption beside the prose.

Checked: 17 December 2026.

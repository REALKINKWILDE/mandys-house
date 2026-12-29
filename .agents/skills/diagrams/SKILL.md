---
name: diagrams
description: Design and render beautiful diagrams and illustrations for Mandy's House, for site figures and documentation. Use when mapping user journeys, flows, architectures, infographics or explainer visuals.
---

# Diagrams and illustrations

Use the right tool for the job. Keep diagram text editable and accurate; never bake key labels
into a generated raster image when the diagram can be a vector.

## Tool choice

- **Mermaid (`journeys/render.sh`)** — user journeys, flows, decision trees, ladders,
  sequences. Sources are `.mmd`; outputs are SVG and PNG. Use the shared pastel editorial
  theme in `journeys/mermaid-config.json` and `journeys/mermaid.css`.
- **`architecture-diagram` skill** — dark, grid-backed technical architecture diagrams as a
  single HTML file with inline SVG. Best for systems, infrastructure and technical layers.
- **`baoyu-infographic` skill** — HTML/CSS infographics with multiple layouts and styles.
  Best for one-off editorial explainers and statistics with a headline.
- **`claude-design` skill** — one-off HTML landing pages, decks and interactive prototypes.
  Best when a diagram needs a rich page around it.
- **Canva MCP connector** — available for generated raster illustrations and cover art.
  Never use it for a diagram that needs exact wording; use Mermaid/SVG for that and Canva
  for illustrative people/scenes only.
- **Site figures** — `mandys-house/_includes/figures/` holds inline SVG figures. For a compact
  diagram used inside a guide, draw or simplify a dedicated SVG and include it through the
  existing figure include, with a `<title>` and a caption that teaches the point.

## Mermaid workflow

1. Write or edit the `.mmd` file, not the rendered SVG/PNG.
2. Group related steps; use clear verb-first labels and explicit decision outcomes.
3. Keep node text short. Put detail in the surrounding prose, not inside nodes.
4. Use the shared palette: pink `#ffe1ee` / `#a8134f`, lilac `#f4edff` / `#7656b5`, mint
   `#e6f7ef` / `#2f7d61`, amber `#fff3e0` / `#b86b1d`, ink `#2b1a22`.
5. Set `flowchart TB` for journeys that read top to bottom; use `LR` only for short chains.
   Check the rendered viewBox: a useful diagram sits between 0.5 and 2.5 width-to-height.
   Fold a long vertical chain into blocks, subgraphs or a numbered ladder rather than a
   narrow ribbon.
6. Render:

```bash
cd journeys
./render.sh
```

`render.sh` calls `mmdc` (from `@mermaid-js/mermaid-cli`). In this environment it is installed
under `$HOME/.hermes/cache/scratch/mmdc`; override with `MMDC=/path/to/mmdc ./render.sh`. On
another machine, install the CLI and point `journeys/puppeteer-config.json` at local Chrome.
7. Open `journeys/index.html` to review all diagrams as an editorial gallery.
8. Open the rendered SVG and check it: nothing clipped, labels not overlapping, arrows not
   crossing text, text large enough at page width, and the nearby prose carries the same
   message.
9. Keep the `.mmd` source and the rendered `.svg` together beside the document, and commit
   both. PNG is for slides and quick sharing. For print or PDF, size from the viewBox in
   millimetres, keep the aspect ratio, cap the height so the figure never splits across
   pages, and keep the figure with its heading.

## Site use

- **Guides/journeys**: SVG is preferred. Keep files small; run through the site's normal
  SVG/figure conventions and do not add third-party requests.
- **Documentation**: `journeys/index.html`, `journeys/user-journeys.md` and `journeys/README.md`
  are the canonical examples.
- **Accessibility**: every image needs descriptive alt text; diagrams that convey essential
  information need the same information in nearby prose or a list. Do not rely on colour
  alone.
- **Content rules**: apply `.agents/skills/stripchat/SKILL.md`. No third-party source links
  in published site content; no invented statistics, earnings or outcomes.
- **Screenshots are not figures.** Never paste platform UI into a published page. Describe
  the path in text or redraw the screen as your own diagram only where it teaches.
- **Brand**: editorial magazine feel, square corners on inputs and imagery, clear type
  hierarchy, generous spacing, pastel light and deep neon dark themes.

# Lifestyle image sources

Drop the original light and dark photographs for each stem here:

- `<stem>-light.jpg` — the desktop light photograph
- `<stem>-dark.jpg` — the desktop dark photograph (a separate frame, not a grade of the
  light one)

`npm run images:build` (`_build/build_images.mjs`) crops both originals to the desktop
size for the stem and to a 3:4 mobile frame at 760×1013, then writes the optimised JPEG,
AVIF and WebP files into `assets/images/lifestyle/`.

| Stem | Desktop frame |
|---|---|
| `accessories` | 900×1200 |
| `coffee` | 750×1000 |
| `desk` | 900×1200 |
| `heels` | 880×1100 |
| `heels-wide` | 1500×843 |
| `model-bw` | 933×1400 |
| `model-pink` | 1400×1400 |
| `model-red` | 1400×1055 |
| `model-sparkle` | 1400×934 |
| `model-studio` | 1400×932 |

Supply camera-sized originals: at least as wide and tall as the desktop frame above,
ideally 1,600px on the short edge or the unedited camera export. The script cover-crops
with sharp's `attention` strategy, so a larger source gives it room to find faces and
detail; a smaller source is enlarged to hit the target size rather than changing the
frame dimensions. The mobile frame is cropped independently from the original at 3:4, so
it can pick a different part of the photograph than the desktop frame — set
`mobilePosition` or `mobileFocal` on the stem in `_build/build_images.mjs` if it needs a
specific area.

These files are git-ignored (see `mandys-house/.gitignore`); only this README is
tracked. Provenance and licence for every photograph are recorded in the repo-root
[`images.md`](../../images.md). Do not add a photograph that is not covered there.

To add a new stem, add its source pair here, add its desktop size to `STEMS` in
`_build/build_images.mjs` and to the size table in `_includes/picture.html`, then run
`npm run images:build`.

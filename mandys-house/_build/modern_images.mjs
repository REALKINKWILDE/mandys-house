/**
 * Generate AVIF and WebP siblings for every lifestyle JPEG.
 *
 * `_includes/picture.html` lists AVIF first, then WebP, then the JPEG
 * fallback for each of the four art-directed frames (desktop/mobile ×
 * light/dark), so each frame needs `<stem>.avif` and `<stem>.webp` next to
 * `<stem>.jpg`. Browsers that understand neither format simply fall through
 * to the JPEG, so the generated set is purely additive.
 *
 * Source of truth is the committed JPEG in `assets/images/lifestyle/` — the
 * already-optimised output of `npm run images:optimise` — so a fresh clone
 * can regenerate every modern variant without the git-ignored originals.
 * Run order when photography changes:
 *   npm run images          (sharp-free Swift step: build dark/mobile frames)
 *   npm run images:optimise (mozjpeg pass over the JPEGs)
 *   npm run images:modern   (this script: AVIF + WebP)
 *
 * Runs are idempotent and deterministic. Stale `.avif`/`.webp` files whose
 * JPEG no longer exists are removed, so the directory always mirrors the
 * JPEGs and `_includes/picture.html` never points at a missing file.
 */
import fs from 'node:fs'
import path from 'node:path'
import sharp from 'sharp'

const SRC = path.resolve('assets/images/lifestyle')

// AVIF at 52 is visually clean at these display sizes and lands well under
// the JPEG bytes; WebP at 80 is the safe universal fallback between the two.
const AVIF_QUALITY = 52
const WEBP_QUALITY = 80

const jpegs = fs
  .readdirSync(SRC)
  .filter((f) => f.toLowerCase().endsWith('.jpg'))
  .sort()

if (!jpegs.length) {
  console.error('modern_images: no JPEGs found in %s', SRC)
  process.exit(1)
}

const kb = (n) => Math.round(n / 1024) + 'K'
const pct = (a, b) => (b ? Math.round((1 - a / b) * 100) : 0)

// Drop modern siblings that no longer have a JPEG (e.g. after a rename).
const jpegStems = new Set(jpegs.map((f) => f.replace(/\.jpg$/i, '')))
let removed = 0
for (const name of fs.readdirSync(SRC)) {
  if (!/\.(avif|webp)$/i.test(name)) continue
  const stem = name.replace(/\.(avif|webp)$/i, '')
  if (!jpegStems.has(stem)) {
    fs.unlinkSync(path.join(SRC, name))
    removed++
  }
}

const totals = {
  jpg: 0,
  avif: 0,
  webp: 0,
  mobileJpg: 0,
  mobileAvif: 0,
  mobileWebp: 0,
}

let written = 0
let grew = 0

for (const name of jpegs) {
  const source = path.join(SRC, name)
  const stem = name.replace(/\.jpg$/i, '')
  const jpgSize = fs.statSync(source).size

  const avif = await sharp(source)
    .avif({ quality: AVIF_QUALITY, effort: 4 })
    .toBuffer()
  const webp = await sharp(source)
    .webp({ quality: WEBP_QUALITY, effort: 4 })
    .toBuffer()

  fs.writeFileSync(path.join(SRC, `${stem}.avif`), avif)
  fs.writeFileSync(path.join(SRC, `${stem}.webp`), webp)
  written += 2

  if (avif.length >= jpgSize || webp.length >= jpgSize) grew++

  totals.jpg += jpgSize
  totals.avif += avif.length
  totals.webp += webp.length
  if (name.includes('-mobile')) {
    totals.mobileJpg += jpgSize
    totals.mobileAvif += avif.length
    totals.mobileWebp += webp.length
  }

  console.log(
    '  %s  %s → avif %s (−%d%%)  webp %s (−%d%%)',
    name.padEnd(34),
    kb(jpgSize),
    kb(avif.length),
    pct(avif.length, jpgSize),
    kb(webp.length),
    pct(webp.length, jpgSize)
  )
}

console.log(
  '\nmodern_images: %d JPEGs → %d files written%s',
  jpegs.length,
  written,
  removed ? `, ${removed} stale removed` : ''
)
console.log(
  '  all frames    JPEG %s  AVIF %s (−%d%%)  WebP %s (−%d%%)',
  kb(totals.jpg),
  kb(totals.avif),
  pct(totals.avif, totals.jpg),
  kb(totals.webp),
  pct(totals.webp, totals.jpg)
)
console.log(
  '  mobile frames JPEG %s  AVIF %s (−%d%%)  WebP %s (−%d%%)',
  kb(totals.mobileJpg),
  kb(totals.mobileAvif),
  pct(totals.mobileAvif, totals.mobileJpg),
  kb(totals.mobileWebp),
  pct(totals.mobileWebp, totals.mobileJpg)
)
if (grew) {
  console.log(
    '  note: %d frame(s) had a modern encode no smaller than the JPEG; kept so <picture> never references a missing file',
    grew
  )
}

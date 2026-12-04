/**
 * Re-encode the lifestyle photography for the web.
 *
 * The photographs that came out of the shoot were saved at very high quality:
 * the homepage hero alone was 194 KB at 760 px wide, which dominates LCP on a
 * phone. mozjpeg at quality 76 with a progressive scan is visually
 * indistinguishable at these display sizes and roughly halves the bytes.
 *
 * Runs are idempotent. Every file is re-encoded from a pristine copy kept in
 * `_build/originals/lifestyle/` (git-ignored), never from the previous output,
 * so re-running cannot compound JPEG generation loss. If a new photograph is
 * dropped into `assets/images/lifestyle`, its first run creates the backup and
 * encodes it like the rest.
 *
 * Note for future edits: `_build/make_image_variants.swift` derives the dark
 * variants from the light frames, so run this *after* regenerating those if you
 * ever reshoot. Running it first is what double-compresses the dark set.
 */
import fs from 'node:fs'
import path from 'node:path'
import sharp from 'sharp'

const SRC = path.resolve('assets/images/lifestyle')
const BACKUP = path.resolve('_build/originals/lifestyle')
const QUALITY = 76

fs.mkdirSync(BACKUP, { recursive: true })

const frames = fs
  .readdirSync(SRC)
  .filter((f) => f.toLowerCase().endsWith('.jpg'))
  .sort()

if (!frames.length) {
  console.error('optimise_images: no JPEGs found in %s', SRC)
  process.exit(1)
}

const kb = (n) => Math.round(n / 1024) + 'K'
let before = 0
let after = 0

for (const name of frames) {
  const backup = path.join(BACKUP, name)
  const out = path.join(SRC, name)

  if (!fs.existsSync(backup)) fs.copyFileSync(out, backup)

  const source = fs.readFileSync(backup)
  const encoded = await sharp(source)
    .rotate()
    .jpeg({ quality: QUALITY, mozjpeg: true, progressive: true })
    .toBuffer()

  // Never let a re-encode grow a file — some already-light frames gain nothing.
  if (encoded.length < source.length) fs.writeFileSync(out, encoded)

  before += source.length
  after += Math.min(encoded.length, source.length)
  console.log('  %s %s → %s', name.padEnd(34), kb(source.length), kb(encoded.length))
}

console.log(
  '\noptimise_images: %d frames  %s → %s (%d%% smaller)',
  frames.length,
  kb(before),
  kb(after),
  Math.round((1 - after / before) * 100)
)

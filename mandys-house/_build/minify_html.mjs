/**
 * Minify the built HTML.
 *
 * Runs on `_site` only — the Jekyll source and layouts stay readable. The
 * markup is already rendered by this point, so there is no Liquid to protect,
 * but `ignoreCustomFragments` keeps any stray `{{ … }}` intact so
 * `check_links.py` can still fail the build on unrendered Liquid.
 *
 * Whitespace is collapsed conservatively, so `<pre>` and `<textarea>` keep
 * their formatting. CSS and JS are not re-minified here; their own passes
 * own that.
 */
import fs from 'node:fs'
import path from 'node:path'
import zlib from 'node:zlib'
import { minify } from 'html-minifier-terser'

const ROOT = path.resolve('_site')

const OPTIONS = {
  collapseWhitespace: 'conservative',
  removeComments: true,
  removeRedundantAttributes: true,
  collapseBooleanAttributes: true,
  useShortDoctype: true,
  removeAttributeQuotes: false,
  removeOptionalTags: false,
  removeEmptyAttributes: false,
  keepClosingSlash: true,
  minifyCSS: false,
  minifyJS: false,
  ignoreCustomFragments: [/\{\{[\s\S]*?\}\}/],
}

function pages(dir) {
  const found = []
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) found.push(...pages(full))
    else if (entry.name.endsWith('.html')) found.push(full)
  }
  return found
}

if (!fs.existsSync(ROOT)) {
  console.error('minify_html: %s does not exist — run the Jekyll build first', ROOT)
  process.exit(1)
}

const files = pages(ROOT)
if (!files.length) {
  console.error('minify_html: no HTML found in %s', ROOT)
  process.exit(1)
}

let before = 0
let after = 0
let beforeGz = 0
let afterGz = 0

for (const file of files) {
  const source = fs.readFileSync(file, 'utf8')
  const code = await minify(source, OPTIONS)

  // A minifier that loses half a page is a bug, not an optimisation.
  if (Buffer.byteLength(code) < Buffer.byteLength(source) * 0.5) {
    console.error('minify_html: %s shrank too far — refusing to write', file)
    process.exit(1)
  }

  before += Buffer.byteLength(source)
  after += Buffer.byteLength(code)
  beforeGz += zlib.gzipSync(source, { level: 9 }).length
  afterGz += zlib.gzipSync(code, { level: 9 }).length

  fs.writeFileSync(file, code)
}

const kb = (n) => (n / 1024).toFixed(1) + ' KB'
console.log(
  'minify_html: %d pages, %s → %s (gzip %s → %s)',
  files.length,
  kb(before),
  kb(after),
  kb(beforeGz),
  kb(afterGz)
)

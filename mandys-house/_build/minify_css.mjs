/**
 * Minify the built stylesheet.
 *
 * Runs on `_site` only — `assets/css/main.css` stays readable, so editing and
 * reviewing the source is unaffected. Autoprefixer has already run by this
 * point (see `postcss.config.js`), so this pass only removes what a browser
 * never needs: comments, whitespace, redundant units and duplicate rules.
 *
 * lightningcss is used rather than cssnano because it parses modern CSS
 * natively — `@layer`, `light-dark()`, `color-mix()`, `:has()`, nesting — so
 * nothing in the design system is at risk of being misunderstood. No `targets`
 * are passed, which means it never rewrites or drops syntax on our behalf;
 * prefixing stays the job of browserslist + autoprefixer.
 */
import fs from 'node:fs'
import path from 'node:path'
import zlib from 'node:zlib'
import { transform } from 'lightningcss'

const file = path.resolve('_site/assets/css/main.css')

if (!fs.existsSync(file)) {
  console.error('minify_css: %s does not exist — run the Jekyll build first', file)
  process.exit(1)
}

const source = fs.readFileSync(file)
const gz = (buf) => zlib.gzipSync(buf, { level: 9 }).length

const { code } = transform({ filename: file, code: source, minify: true })

// A silent regression in a minifier is far worse than a slow stylesheet, so
// refuse to ship output that has lost a layer or a whole block of rules.
const before = (source.toString().match(/\{/g) || []).length
const after = (code.toString().match(/\{/g) || []).length
if (after < before * 0.9) {
  console.error('minify_css: rule count fell from %d to %d — refusing to write', before, after)
  process.exit(1)
}

fs.writeFileSync(file, code)

const kb = (n) => (n / 1024).toFixed(1) + ' KB'
console.log(
  'minify_css: %s → %s (gzip %s → %s)',
  kb(source.length),
  kb(code.length),
  kb(gz(source)),
  kb(gz(code))
)

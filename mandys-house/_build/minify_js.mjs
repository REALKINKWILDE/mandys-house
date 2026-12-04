/**
 * Minify the built scripts.
 *
 * Like `minify_css.mjs`, this only touches `_site`. The sources under
 * `assets/js` and `sw.js` stay readable and lintable.
 *
 * Terser is told not to mangle top-level names: `sw.js` and `main.js` are
 * classic (non-module) scripts that talk to each other through the DOM and the
 * service-worker API, and keeping the shape predictable makes the minified
 * output debuggable in DevTools when something goes wrong in the field.
 */
import fs from 'node:fs'
import path from 'node:path'
import zlib from 'node:zlib'
import { minify } from 'terser'

const targets = ['_site/assets/js/main.js', '_site/sw.js']
const gz = (buf) => zlib.gzipSync(buf, { level: 9 }).length
const kb = (n) => (n / 1024).toFixed(1) + ' KB'

for (const rel of targets) {
  const file = path.resolve(rel)
  if (!fs.existsSync(file)) {
    console.error('minify_js: %s does not exist — run the Jekyll build first', file)
    process.exit(1)
  }

  const source = fs.readFileSync(file, 'utf8')
  const out = await minify(source, {
    ecma: 2019,
    compress: { passes: 2 },
    mangle: true,
    format: { comments: /^!/ },
  })

  if (!out.code || out.code.length > source.length) {
    console.error('minify_js: %s did not shrink — leaving it alone', rel)
    continue
  }

  fs.writeFileSync(file, out.code)
  console.log(
    'minify_js: %s %s → %s (gzip %s → %s)',
    rel,
    kb(Buffer.byteLength(source)),
    kb(Buffer.byteLength(out.code)),
    kb(gz(Buffer.from(source))),
    kb(gz(Buffer.from(out.code)))
  )
}

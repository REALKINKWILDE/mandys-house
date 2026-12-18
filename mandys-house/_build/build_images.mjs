#!/usr/bin/env node
/**
 * Build the full art-directed image set used by `_includes/picture.html` from
 * separate light and dark source photographs.
 *
 * For every stem this reads:
 *   _build/image-sources/<stem>-light.jpg
 *   _build/image-sources/<stem>-dark.jpg
 * and writes twelve files to assets/images/lifestyle:
 *   <stem>.jpg / .avif / .webp             desktop light
 *   <stem>-mobile.jpg / .avif / .webp      mobile light (3:4, 760×1013)
 *   <stem>-dark.jpg / .avif / .webp        desktop dark
 *   <stem>-mobile-dark.jpg / .avif / .webp mobile dark (3:4, 760×1013)
 *
 * The light and dark frames are genuinely different photographs — nothing is
 * graded or derived from the other tone. Each frame is cover-cropped straight
 * from its source with sharp's `attention` strategy by default (override per
 * stem with `position` or a normalised `focal` point) so it hits the exact
 * desktop dimensions in the size table in `_includes/picture.html`.
 *
 * Encodes are deterministic and unchanged files are left alone, so repeated
 * runs are idempotent. Stale frames/formats for a stem (e.g. leftover from a
 * renamed size or a hand-placed `-dark-mobile` typo) are removed after the new
 * set has been written. Every source is validated before anything is written:
 * a stem missing its light or dark photograph fails the whole run.
 *
 * Usage:
 *   npm run images:build                          # all stems, default paths
 *   node _build/build_images.mjs --only coffee    # rebuild one stem
 *   node _build/build_images.mjs --sources DIR --out DIR
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "sharp";

const PROJECT_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const DEFAULT_SOURCES = path.join(PROJECT_ROOT, "_build/image-sources");
const DEFAULT_OUT = path.join(PROJECT_ROOT, "assets/images/lifestyle");

/**
 * Desktop frame size for each stem, mirroring the intrinsic-size table in
 * `_includes/picture.html` (the include declares these as the <img> width and
 * height, so changing one means changing the other). A new stem needs an entry
 * here, a row in that table, and a light/dark source pair.
 *
 * Optional per-stem keys:
 *   position        sharp cover-crop position for the desktop frame
 *                   (default "attention"; also "centre", "right", "left top",
 *                   "entropy", …)
 *   mobilePosition  cover-crop position for the 3:4 mobile frame (defaults to
 *                   `position`)
 *   focal           { x, y } focal point in 0..1 of the source, used for the
 *                   desktop frame instead of `position`
 *   mobileFocal     same for the mobile frame (defaults to `focal`)
 *   light / dark    optional nested overrides with the same four keys, for
 *                   pairs whose light and dark compositions need different
 *                   crops (e.g. `light: { mobileFocal: { x: 0.57, y: 0.35 } }`)
 */
const STEMS = {
  accessories: { width: 900, height: 1200 },
  coffee: { width: 750, height: 1000 },
  desk: { width: 900, height: 1200 },
  heels: { width: 880, height: 1100 },
  "heels-wide": { width: 1500, height: 843 },
  "model-bw": { width: 933, height: 1400 },
  "model-pink": { width: 1400, height: 1400 },
  "model-red": { width: 1400, height: 1055 },
  "article-01": { width: 1400, height: 934 },
  "article-02": { width: 1400, height: 934 },
  "article-03": { width: 1400, height: 934 },
  "article-04": { width: 1400, height: 934 },
  "article-05": { width: 1400, height: 934 },
  "article-06": { width: 1400, height: 934 },
  "article-07": { width: 1400, height: 934 },
  "article-08": { width: 1400, height: 934 },
  "article-09": { width: 1400, height: 934, light: { mobileFocal: { x: 0.68, y: 0.42 } } },
  "article-10": { width: 1400, height: 934, light: { mobileFocal: { x: 0.8, y: 0.45 } } },
  "article-11": { width: 1400, height: 934, dark: { focal: { x: 0.5, y: 0.51 }, mobileFocal: { x: 0.5, y: 0.5 } } },
  "article-12": { width: 1400, height: 934 },
  "article-13": { width: 1400, height: 934 },
  "article-14": { width: 1400, height: 934 },
  "article-15": { width: 1400, height: 934 },
  "article-16": { width: 1400, height: 934 },
  "article-17": { width: 1400, height: 934 },
  "article-18": { width: 1400, height: 934 },
  "article-19": { width: 1400, height: 934 },
  "article-20": { width: 1400, height: 934 },
  "model-sparkle": {
    width: 1400,
    height: 934,
    light: { mobileFocal: { x: 0.57, y: 0.35 } },
  },
  "model-studio": { width: 1400, height: 932 },
};

/** Mobile frames are a 3:4 crop at 760px wide, per the picture contract. */
const MOBILE = { width: 760, height: 1013 };

const JPEG_QUALITY = 78;
const MOBILE_JPEG_QUALITY = 76;
const AVIF_QUALITY = 52;
const WEBP_QUALITY = 80;

const POSITIONS = new Set([
  "top",
  "right top",
  "right",
  "right bottom",
  "bottom",
  "left bottom",
  "left",
  "left top",
  "centre",
  "center",
  "entropy",
  "attention",
]);

const FORMATS = [
  {
    ext: "jpg",
    encode: (pipeline, quality) => pipeline.jpeg({ quality, mozjpeg: true, progressive: true }),
  },
  { ext: "avif", encode: (pipeline) => pipeline.avif({ quality: AVIF_QUALITY, effort: 4 }) },
  { ext: "webp", encode: (pipeline) => pipeline.webp({ quality: WEBP_QUALITY, effort: 4 }) },
];

const TONES = ["light", "dark"];
const frameName = (stem, mobile, dark) =>
  `${stem}${mobile ? "-mobile" : ""}${dark ? "-dark" : ""}`;

const clamp = (value, min, max) => Math.min(Math.max(value, min), max);
const escapeRegExp = (value) => value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const kb = (bytes) => `${Math.round(bytes / 1024)}K`;

function printUsage() {
  console.log(`Usage: node _build/build_images.mjs [options]

Builds the desktop/mobile × light/dark frames for _includes/picture.html from
_build/image-sources/<stem>-light.jpg and <stem>-dark.jpg, writing optimised
JPEG, AVIF and WebP files to assets/images/lifestyle.

Options:
  --sources <dir>  directory holding <stem>-light.jpg / <stem>-dark.jpg
  --out <dir>      output directory (default assets/images/lifestyle)
  --only <stems>   comma-separated stems to rebuild (default: all)
  -h, --help       show this help

Stems: ${Object.keys(STEMS).join(", ")}`);
}

function parseArgs(argv) {
  const args = { sources: DEFAULT_SOURCES, out: DEFAULT_OUT, only: null, help: false };
  const takeValue = (index, flag) => {
    const value = argv[index];
    if (value === undefined || value.startsWith("--")) {
      throw new Error(`missing value for ${flag}`);
    }
    return value;
  };

  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--help" || arg === "-h") {
      args.help = true;
    } else if (arg === "--sources") {
      args.sources = path.resolve(takeValue(++i, arg));
    } else if (arg === "--out") {
      args.out = path.resolve(takeValue(++i, arg));
    } else if (arg === "--only") {
      args.only = takeValue(++i, arg)
        .split(",")
        .map((name) => name.trim())
        .filter(Boolean);
      if (!args.only.length) throw new Error("--only needs at least one stem");
    } else {
      throw new Error(`unknown argument: ${arg}`);
    }
  }
  return args;
}

function validateConfig() {
  for (const [stem, config] of Object.entries(STEMS)) {
    for (const tone of ["light", "dark"]) {
      const toneConfig = config[tone];
      if (toneConfig === undefined) continue;
      if (!toneConfig || typeof toneConfig !== "object" || Array.isArray(toneConfig)) {
        throw new Error(`invalid ${tone} crop config for ${stem}`);
      }
      for (const key of Object.keys(toneConfig)) {
        if (!["position", "mobilePosition", "focal", "mobileFocal"].includes(key)) {
          throw new Error(`invalid ${tone} crop key "${key}" for ${stem}`);
        }
      }
      for (const key of ["position", "mobilePosition"]) {
        if (toneConfig[key] !== undefined && !POSITIONS.has(toneConfig[key])) {
          throw new Error(`invalid ${tone} ${key} "${toneConfig[key]}" for ${stem}`);
        }
      }
      for (const key of ["focal", "mobileFocal"]) {
        const focal = toneConfig[key];
        if (focal === undefined) continue;
        for (const axis of ["x", "y"]) {
          if (typeof focal[axis] !== "number" || focal[axis] < 0 || focal[axis] > 1) {
            throw new Error(`invalid ${tone} ${key}.${axis} for ${stem}: expected a number in 0..1`);
          }
        }
      }
    }
    for (const axis of ["width", "height"]) {
      if (!Number.isInteger(config[axis]) || config[axis] <= 0) {
        throw new Error(`invalid desktop ${axis} for ${stem}`);
      }
    }
    for (const key of ["position", "mobilePosition"]) {
      if (config[key] !== undefined && !POSITIONS.has(config[key])) {
        throw new Error(`invalid ${key} "${config[key]}" for ${stem}`);
      }
    }
    for (const key of ["focal", "mobileFocal"]) {
      const focal = config[key];
      if (focal === undefined) continue;
      for (const axis of ["x", "y"]) {
        if (typeof focal[axis] !== "number" || focal[axis] < 0 || focal[axis] > 1) {
          throw new Error(`invalid ${key}.${axis} for ${stem}: expected a number in 0..1`);
        }
      }
    }
  }
}

/** Crop rectangle for a normalised focal point, clamped to the source bounds. */
function focalRegion(sourceWidth, sourceHeight, targetWidth, targetHeight, focal) {
  const targetRatio = targetWidth / targetHeight;
  let cropWidth = sourceWidth;
  let cropHeight = Math.round(sourceWidth / targetRatio);
  if (cropHeight > sourceHeight) {
    cropHeight = sourceHeight;
    cropWidth = Math.round(sourceHeight * targetRatio);
  }
  cropWidth = Math.max(1, Math.min(sourceWidth, cropWidth));
  cropHeight = Math.max(1, Math.min(sourceHeight, cropHeight));
  return {
    left: clamp(Math.round(sourceWidth * focal.x - cropWidth / 2), 0, sourceWidth - cropWidth),
    top: clamp(Math.round(sourceHeight * focal.y - cropHeight / 2), 0, sourceHeight - cropHeight),
    width: cropWidth,
    height: cropHeight,
  };
}

function cropSettings(config, mobile, tone) {
  const merged = {
    position: config.position,
    mobilePosition: config.mobilePosition,
    focal: config.focal,
    mobileFocal: config.mobileFocal,
    ...(config[tone] ?? {}),
  };
  if (mobile) {
    return {
      position: merged.mobilePosition ?? merged.position ?? "attention",
      focal: merged.mobileFocal ?? merged.focal,
    };
  }
  return { position: merged.position ?? "attention", focal: merged.focal };
}

/** Work out (once per frame) how the source is cropped for the target size. */
async function planFrame(source, target, settings) {
  if (settings.focal) {
    const meta = await sharp(source).metadata();
    const oriented = meta.autoOrient ?? { width: meta.width, height: meta.height };
    return {
      width: target.width,
      height: target.height,
      extract: focalRegion(
        oriented.width,
        oriented.height,
        target.width,
        target.height,
        settings.focal
      ),
    };
  }
  return { width: target.width, height: target.height, position: settings.position };
}

/** A fresh sharp pipeline for one encode: EXIF-rotated, cover-cropped. */
function pipeline(source, plan) {
  const image = sharp(source, { failOn: "error" }).rotate();
  if (plan.extract) {
    return image.extract(plan.extract).resize(plan.width, plan.height, {
      fit: "cover",
      position: "centre",
    });
  }
  return image.resize(plan.width, plan.height, {
    fit: "cover",
    position: plan.position,
  });
}

async function encodeFrame(source, plan, jpegQuality) {
  const outputs = [];
  for (const format of FORMATS) {
    const buffer = await format.encode(pipeline(source, plan), jpegQuality).toBuffer();
    outputs.push({ ext: format.ext, buffer });
  }
  return outputs;
}

function writeIfChanged(file, buffer) {
  if (fs.existsSync(file) && fs.readFileSync(file).equals(buffer)) return false;
  const tmp = `${file}.${process.pid}.tmp`;
  fs.writeFileSync(tmp, buffer);
  fs.renameSync(tmp, file);
  return true;
}

async function buildStem(stem, args) {
  const config = STEMS[stem];
  const expected = new Set();
  const pending = [];
  const sourceSizes = {};
  const totals = { jpg: 0, avif: 0, webp: 0 };
  let frames = 0;

  for (const tone of TONES) {
    const sourcePath = path.join(args.sources, `${stem}-${tone}.jpg`);
    sourceSizes[tone] = fs.statSync(sourcePath).size;
    const desktopPlan = await planFrame(
      sourcePath,
      { width: config.width, height: config.height },
      cropSettings(config, false, tone)
    );
    const mobilePlan = await planFrame(sourcePath, MOBILE, cropSettings(config, true, tone));

    for (const [plan, mobile, quality] of [
      [desktopPlan, false, JPEG_QUALITY],
      [mobilePlan, true, MOBILE_JPEG_QUALITY],
    ]) {
      const base = frameName(stem, mobile, tone === "dark");
      const outputs = await encodeFrame(sourcePath, plan, quality);
      for (const { ext, buffer } of outputs) {
        const file = `${base}.${ext}`;
        expected.add(file);
        pending.push({ file, buffer });
        totals[ext] += buffer.length;
      }
      frames++;
    }
  }

  // Only touch the output directory once every encode for the stem succeeded.
  let written = 0;
  for (const { file, buffer } of pending) {
    if (writeIfChanged(path.join(args.out, file), buffer)) written++;
  }

  // Remove stale frame/format files that belong to this stem.
  const stalePattern = new RegExp(
    `^${escapeRegExp(stem)}(?:-mobile)?(?:-dark)?\\.(?:jpe?g|avif|webp)$`
  );
  let removed = 0;
  for (const name of fs.readdirSync(args.out)) {
    if (expected.has(name) || !stalePattern.test(name)) continue;
    fs.unlinkSync(path.join(args.out, name));
    removed++;
  }

  return { stem, config, sourceSizes, totals, frames, files: pending.length, written, removed };
}

function printSummary(rows, args) {
  const stemWidth = Math.max(4, ...rows.map((row) => row.stem.length)) + 2;
  console.log(`\nbuild_images: sources ${args.sources}`);
  console.log(`build_images: output  ${args.out}\n`);

  const header = [
    "".padEnd(2),
    "stem".padEnd(stemWidth),
    "desktop".padEnd(10),
    "light".padStart(7),
    "dark".padStart(7),
    "JPEG".padStart(9),
    "AVIF".padStart(9),
    "WebP".padStart(9),
    "files".padStart(7),
  ].join("");
  console.log(header);

  const grand = { jpg: 0, avif: 0, webp: 0 };
  let frameCount = 0;
  let fileCount = 0;
  let written = 0;
  let removed = 0;

  for (const row of rows) {
    const desktop = `${row.config.width}×${row.config.height}`;
    console.log(
      [
        "  ",
        row.stem.padEnd(stemWidth),
        desktop.padEnd(10),
        kb(row.sourceSizes.light).padStart(7),
        kb(row.sourceSizes.dark).padStart(7),
        kb(row.totals.jpg).padStart(9),
        kb(row.totals.avif).padStart(9),
        kb(row.totals.webp).padStart(9),
        String(row.files).padStart(7),
      ].join("") +
        (row.written || row.removed
          ? `   ${row.written} written${row.removed ? `, ${row.removed} stale removed` : ""}`
          : "")
    );
    for (const key of ["jpg", "avif", "webp"]) grand[key] += row.totals[key];
    frameCount += row.frames;
    fileCount += row.files;
    written += row.written;
    removed += row.removed;
  }

  console.log(
    [
      "  ",
      "total".padEnd(stemWidth),
      "".padEnd(10),
      "".padStart(7),
      "".padStart(7),
      kb(grand.jpg).padStart(9),
      kb(grand.avif).padStart(9),
      kb(grand.webp).padStart(9),
      String(fileCount).padStart(7),
    ].join("")
  );

  const status = written
    ? `${written} file${written === 1 ? "" : "s"} written`
    : "all files already up to date";
  console.log(
    `\nbuild_images: ${rows.length} stem${rows.length === 1 ? "" : "s"}, ${frameCount} frames, ${fileCount} files — ${status}${
      removed ? `, ${removed} stale file${removed === 1 ? "" : "s"} removed` : ""
    }`
  );
  console.log(
    `  output: JPEG ${kb(grand.jpg)}  AVIF ${kb(grand.avif)}  WebP ${kb(grand.webp)}`
  );
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    printUsage();
    return;
  }

  validateConfig();
  const stems = args.only ?? Object.keys(STEMS);
  for (const stem of stems) {
    if (!Object.hasOwn(STEMS, stem)) {
      throw new Error(`unknown stem "${stem}" (known: ${Object.keys(STEMS).join(", ")})`);
    }
  }

  if (!fs.existsSync(args.sources) || !fs.statSync(args.sources).isDirectory()) {
    throw new Error(`source directory not found: ${args.sources}`);
  }

  const missing = [];
  for (const stem of stems) {
    for (const tone of TONES) {
      const file = path.join(args.sources, `${stem}-${tone}.jpg`);
      if (!fs.existsSync(file) || !fs.statSync(file).isFile()) missing.push(file);
    }
  }
  if (missing.length) {
    console.error("build_images: missing source photograph(s):");
    for (const file of missing) console.error("  %s", file);
    console.error(
      "Expected <stem>-light.jpg and <stem>-dark.jpg for every stem in %s",
      args.sources
    );
    process.exitCode = 1;
    return;
  }

  fs.mkdirSync(args.out, { recursive: true });

  const rows = [];
  for (const stem of stems) {
    rows.push(await buildStem(stem, args));
  }
  printSummary(rows, args);
}

main().catch((error) => {
  console.error("build_images: %s", error.message);
  process.exitCode = 1;
});

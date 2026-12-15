---
title: "Colour grading on a budget"
date: 2027-02-13
updated: 2027-02-13
category: "Tech & Production"
category_slug: tech-and-production
day: 165
description: "Colour grading sounds like a paid professional step. Most of what makes a stream look polished is correction, not grading, and correction is free."
reading_time: 3
layout: post
---
"Colour grading" sounds like a professional step with a professional price. In practice, most of
what makes a stream look polished is **correction**, not grading — and correction is free.

## The distinction

**Correction** fixes problems: the image is too blue, too dark, too flat.

**Grading** applies a look: warm cinematic, cool clinical, faded film.

Most streams need correction and nothing else. Grading applied on top of uncorrected footage is
how you get orange skin and crushed shadows.

## The four corrections, in order

**1. White balance.** Make white things white. If your whites are blue, the whole image reads
cold; if they are orange, everything looks like a tanning bed.

**2. Exposure.** Set the brightness so faces are clear without the wall blowing out. One stop
either way is usually the whole fix.

**3. Contrast.** Lift the shadows slightly, pull the highlights slightly. Most webcam footage is
flat because auto-contrast has flattened it.

**4. Saturation.** Last, and gently. If skin starts looking plastic, you have gone too far.

## Where to do it

- **In OBS**, using the colour correction filter on the camera source. This is the cheapest
  option, because it applies before encoding.
- **In the camera's own utility**, if it exposes brightness, contrast and saturation.
- **In post**, for stills and clips, which is a different workflow.

For live streaming, do it in OBS and leave it alone. Changing grade mid-stream is a distraction
for both you and the audience.

## The consistency rule

The point of colour work is not a look. It is **the same look every night**.

- **Set it once**, in your normal lighting.
- **Do not touch it** when the light changes slightly — fix the light instead.
- **Keep it across sessions** so clips and stills match the stream.

An audience that sees a consistent image starts to recognise it before they read your name.

## What "budget" actually means

Everything here is free:

- **A white sheet or wall** for white balance reference.
- **OBS filters** for correction.
- **Free editors** for stills.
- **Your own eyes**, calibrated by comparing to something neutral.

What costs money is a colour-calibrated monitor, and you do not need one to fix a blue cast.

## The over-grading traps

- **Orange and teal.** The default "cinematic" preset. It makes skin orange and it is everywhere.
- **Crushed blacks.** Shadows turned to pure black look punchy in a screenshot and lose detail in
  motion.
- **Blown highlights.** Once white is clipped, it cannot be recovered.
- **Heavy sharpening.** Adds a halo, then compression adds another.
- **Beauty filters.** They resample skin, which is grading doing something it should not.

## The three-step check

1. **Look at your hand.** Skin tone is the reference you know best.
2. **Look at something white.** A wall, a sheet, a page. It should be white, not cream and not
   blue.
3. **Look at the shadow under your chin.** If it is pure black, lift it slightly.

Three references, thirty seconds, and the grade is probably right.

## When to change it

- **New lighting.**
- **New room.**
- **New camera.**
- **A move from day to night streaming**, if you rely on window light.

Otherwise leave it. A grade you never adjust is a grade that never surprises you.

## The honest hierarchy of impact

| Change | Effect on perceived quality |
|---|---|
| Correct white balance | Large |
| Lift shadows slightly | Moderate |
| Consistent grade across sessions | Moderate |
| A stylistic look | Small, and risky |
| Preset packs | Marketing, mostly |

## Checklist

- [ ] White balance corrected, not stylised.
- [ ] Exposure set for faces.
- [ ] Shadows lifted slightly, highlights pulled slightly.
- [ ] Saturation adjusted gently, if at all.
- [ ] Applied in OBS, not mid-stream.
- [ ] Skin tone checked against your hand.
- [ ] Same grade across stream, clips and stills.
- [ ] No preset applied without correction first.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [Technical requirements for uploading videos and images](https://support.stripchat.com/hc/en-us/articles/7120418979345-Technical-requirements-for-uploading-videos-and-images) (checked 3 December 2026).

---
title: "Colour grading on a budget"
date: 2027-02-13
updated: 2027-02-13
category: "Tech & Production"
category_slug: tech-and-production
day: 165
description: "Colour grading sounds like a paid professional step. Most of what makes a stream look polished is correction instead, and correction is free."
reading_time: 3
layout: post
---
Colour grading sounds like a professional step with a professional price. In practice, most of what makes a stream look polished is correction rather than grading, and correction is free.

## The difference

Correction fixes problems. The image is too blue, too dark or too flat. Grading adds a look, such as warm cinematic or cool clinical.

Most streams need correction and nothing else. Grading on top of uncorrected footage is how you get orange skin and lost shadow detail. Correction is quick to learn, and it makes every later change easier to judge.

## The 4 corrections, in order

1. White balance. Make white things white. If your whites are blue, the whole image feels cold, and if they are orange, everything looks tanned.
2. Exposure. Set brightness so faces are clear without the wall turning white. One step either way is often the whole fix.
3. Contrast. Lift the shadows a little and pull the brightest areas down a little. Many webcam images look flat because automatic contrast has flattened them.
4. Saturation. Adjust it last, and gently. If skin starts to look plastic, you have gone too far.

## Where to do it

In OBS, use the colour correction filter on the camera source. This is the cheapest option, because the filter works before encoding. Some cameras also expose brightness, contrast and saturation in their own software. For stills and clips, you can work in an editor afterwards.

For a live stream, do the work in OBS and then leave it alone. Changing the colour during a stream distracts both you and the audience.

## Consistency matters more than style

The point of colour work is not a look. It is the same look every night. Set it once in your normal lighting, and do not touch it when the light changes a little. Fix the light instead. Keep the same setting across sessions so your clips and stills match the stream.

An audience that sees a consistent image starts to recognise it before they read your name.

## What budget means

Everything here is free. A white sheet or wall works as a reference for white balance, and OBS filters do the correction. Free editors handle stills, and your own eyes can compare against something neutral. A calibrated monitor costs money, and you do not need one to fix a blue cast.

## Traps to avoid

- Orange and teal, the common cinematic preset, which pushes skin orange.
- Crushed blacks, which look strong in a screenshot and lose detail in motion.
- Blown whites, which cannot be recovered once they are clipped.
- Heavy sharpening, which adds a halo before compression adds another.
- Beauty filters, which resample skin and change what the camera recorded.

## A 30-second check

Look at your hand, because skin tone is the reference you know best. Look at something white, such as a wall or a page, and check that it is white and not cream or blue. Then look at the shadow under your chin, and lift it slightly if it is pure black.

3 references and 30 seconds, and the correction is probably right. Repeat the check every time the light changes.

## When to change it

Change it after a new light, a new room or a new camera. Change it also if you move from daytime to night streaming and you rely on window light. Otherwise leave it alone, because a correction you never adjust never surprises you.

## Checklist

- [ ] White balance corrected, not stylised.
- [ ] Exposure set for faces.
- [ ] Shadows lifted slightly and brightest areas pulled down slightly.
- [ ] Saturation adjusted gently, if at all.
- [ ] Applied in OBS, not during a live stream.
- [ ] Skin tone checked against your hand.
- [ ] Same setting across stream, clips and stills.
- [ ] No preset applied before correction.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat hacks: camera & room](https://support.stripchat.com/hc/en-us/articles/15928396632465-Stripchat-hacks-camera-room) (checked 17 December 2026).
- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 17 December 2026).

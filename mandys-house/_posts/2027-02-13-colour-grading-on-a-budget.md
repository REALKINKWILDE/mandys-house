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
Colour grading sounds like a professional step with a professional price. In practice, most of what makes a stream look polished is correction rather than grading, and correction is free in OBS. Light and camera angle decide most of the result, and both are in [Stream setup: light, camera angle and sound](/guides/intermediate/stream-production/).

## The difference between correction and grading

Correction fixes problems, because the image is too blue, too dark or too flat. Grading adds a look, such as warm cinematic or cool clinical, and grading comes after correction.

Most streams need correction and nothing else. Grading on top of uncorrected footage is how you get orange skin and lost shadow detail. Correction is quick to learn, and correction makes every later change easier to judge.

## The 4 corrections, in order

1. White balance. Make white things white, because a blue cast makes the whole image feel cold and an orange cast makes everything look tanned.
2. Exposure. Set brightness so faces are clear without the wall turning white, because 1 step either way is often the whole fix.
3. Contrast. Lift the shadows a little and pull the brightest areas down a little, because many webcam images look flat after automatic contrast.
4. Saturation. Adjust saturation last and gently, because skin starts to look plastic when you go too far.

## Where to do the correction

In OBS, use the colour correction filter on the camera source. This filter is the cheapest option, because the filter works before encoding. Some cameras also show brightness, contrast and saturation in their own software. For stills and clips, you can work in an editor afterwards.

For a live stream, do the work in OBS and then leave the settings alone. Changing the colour during a stream distracts both you and the audience.

## Consistency matters more than style

The point of colour work is not a look, because the point is the same look every night. Set the correction once in your normal lighting, and do not touch the correction when the light changes a little. Fix the light instead. Keep the same setting across sessions, so your clips and stills match the stream.

An audience that sees a consistent image starts to recognise the image before they read your name.

## What budget means here

Everything here is free, because a white sheet or a wall works as a reference for white balance and OBS filters do the correction. Free editors handle stills, and your own eyes can compare against something neutral. A calibrated monitor costs money, and you do not need a monitor to fix a blue cast.

## Traps to avoid in colour work

- Orange and teal, the common cinematic preset, because the preset pushes skin orange.
- Crushed blacks, which look strong in a screenshot and lose detail in motion.
- Blown whites, which cannot be recovered once the pixels are clipped.
- Heavy sharpening, which adds a halo before compression adds another halo.
- Beauty filters, which resample skin and change what the camera recorded.

## A 30-second check

Check your hand first, because skin tone is the reference you know best. Check something white, such as a wall or a page, and confirm that the white is white and not cream or blue. Then check the shadow under your chin, and lift the shadow slightly if it is pure black.

3 references and 30 seconds, and the correction is probably right. Repeat the check every time the light changes during the year.

## When to change the correction

Change the correction after a new light, a new room or a new camera. Change the correction also if you move from daytime to night streaming and you rely on window light. Otherwise leave the correction alone, because a correction you never adjust never surprises you.

## Checklist

- [ ] White balance corrected, and not stylised for a look.
- [ ] Exposure set for the face and not the wall.
- [ ] Shadows lifted slightly and the brightest areas pulled down.
- [ ] Saturation adjusted gently, and only if it needs it.
- [ ] Filter applied in OBS, and not during a live stream.
- [ ] Skin tone checked against your own hand.
- [ ] Same setting used across the stream, clips and stills.
- [ ] No preset applied before the correction is finished.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat hacks: camera & room](https://support.stripchat.com/hc/en-us/articles/15928396632465-Stripchat-hacks-camera-room) (checked 17 December 2026).
- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 17 December 2026).

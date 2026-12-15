---
title: "Camera settings to lock and forget"
date: 2027-02-06
updated: 2027-02-06
category: "Tech & Production"
category_slug: tech-and-production
day: 158
description: "Webcams are built for a still photo, not a three-hour video. Left alone they hunt, drift and re-expose mid-sentence. The settings worth fixing."
reading_time: 3
layout: post
---
Webcams are designed to make a good-looking still photo, not a consistent three-hour video. Left
to their own devices they will hunt, drift and re-expose mid-sentence. Locking four settings fixes
almost all of it.

## What "auto" is doing to you

- **Auto exposure** brightens when you move closer, darkens when you move back.
- **Auto white balance** shifts colour whenever the frame changes.
- **Auto focus** hunts, especially in low light, and especially on a moving subject.
- **Auto contrast or HDR** adds latency and makes skin look plastic.

Every one of those is a small visual jolt. Over an evening, they are the difference between a
stream that feels professional and one that feels wobbly.

## The four settings to lock

**1. Exposure.** Set it once, in the light you will actually use, then disable auto. If your
software does not expose a manual control, look for a "low light compensation" or "anti-flicker"
setting and turn off anything that says "auto".

**2. White balance.** 5600K is a safe default for daylight-balanced lighting; 3200K for warm
bulbs. Then leave it alone.

**3. Focus.** Fixed focus is better than hunting focus. If your camera only offers auto, keep the
subject distance constant and give it enough light.

**4. Frame rate.** Pick 30fps and stay there. Stripchat's OBS guidance lists 24–30 fps; changing
it mid-stream causes more problems than it solves.

## Resolution, in the platform's terms

Stripchat offers in-browser resolution options — the Help Centre lists **864×480, 640×480 and
320×240**, all at 30fps — and notes that OBS enables higher quality, up to 1080p.

Two practical consequences:

- **If you stream from a browser without OBS**, pick the highest option your connection holds.
  Do not fight it.
- **If you use OBS**, set the camera's capture resolution to match your base canvas, so you are
  not scaling twice.

## Where the settings live

It depends on the camera, and that is the annoying part:

- **OBS**: right-click the Video Capture Device → **Properties** → **Configure Video**. Many
  webcams expose exposure, gain, white balance and focus here.
- **Vendor utility**: some cameras only expose manual controls through the manufacturer's app.
- **Operating system**: both Windows and macOS have camera settings panels, with limited control.
- **No manual control at all**: then control the *lighting* instead. A consistent light source
  makes auto-exposure behave.

## The lighting-first trick

If you cannot lock exposure, remove the reasons for it to change:

- **Keep the light constant.** No window light that moves with the sun.
- **Keep your distance constant.** Same chair, same position.
- **Keep the background plain.** A busy background gives the meter more to think about.

Stable input, stable output. It is a workaround, and it works.

## The five-minute lock-in

1. **Set the light.**
2. **Sit where you will sit.**
3. **Open the camera properties.**
4. **Set exposure, white balance, focus, frame rate.**
5. **Turn off every "auto" you can find.**
6. **Record one minute, walk to the edge of frame and back.**
7. **Watch it.** If brightness jumped, an auto setting is still on.

## What not to do

- **Do not use digital zoom.** Crop in software instead; digital zoom is upscaling with extra
  steps.
- **Do not use a beauty mode.** It resamples your face and makes skin texture disappear.
- **Do not chase 4K from a webcam.** You are sending a compressed stream, not a still.
- **Do not change settings mid-stream** to fix one moment. Write it down and change it after.

## When to redo the settings

- **New lighting.**
- **New room.**
- **New camera.**
- **Season change**, if you rely on window light.

Otherwise, leave them. Settings you never touch are settings that never surprise you.

## Checklist

- [ ] Exposure locked.
- [ ] White balance locked.
- [ ] Focus fixed, or distance kept constant.
- [ ] 30fps chosen and left.
- [ ] Capture resolution matches base canvas.
- [ ] Every "auto" disabled.
- [ ] One-minute walk test recorded.
- [ ] Settings written down for the next setup change.

## Sources

- Stripchat Help Centre — [Broadcast Resolution options](https://support.stripchat.com/hc/en-us/articles/4410740211729-Broadcast-Resolution-options) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat hacks: camera & room](https://support.stripchat.com/hc/en-us/articles/15928396632465-Stripchat-hacks-camera-room) (checked 3 December 2026).

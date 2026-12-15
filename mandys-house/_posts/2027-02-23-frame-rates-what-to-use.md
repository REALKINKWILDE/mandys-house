---
title: "Frame rates: what to use"
date: 2027-02-23
updated: 2027-02-23
category: "Tech & Production"
category_slug: tech-and-production
day: 175
description: "Frame rate is the setting people change when something looks wrong, and it is almost never the thing that was wrong. Here is what it does and when it matters."
reading_time: 3
layout: post
---
Frame rate is the setting people change when something looks wrong, and it is almost never the
thing that was wrong. Here is what it does and when it matters.

## What frame rate is

Frames per second — how many still images are sent each second to make motion. Fewer means motion
looks choppier; more means smoother motion and more data to send.

## What the platform suggests

- **Stripchat's OBS guide** lists **24–30 fps** across its resolution table.
- **Its troubleshooting article** also says 24–30 FPS.
- **In-browser resolution options** are all at **30fps**.
- **Plasma Streaming**, the mobile option, is described as supporting up to **60 fps**.

So the platform's own guidance points at 30fps as the normal choice, with 60 available in specific
contexts.

## When 30 is right

Almost always:

- **Talking, chat, reading, seated shows.** Motion is minimal; 60 adds nothing.
- **Limited upload bandwidth.** 60fps at the same resolution needs noticeably more bitrate.
- **Older hardware.** Double the frames is double the encoding work.
- **Most webcams**, which cap at 30 anyway.

## When 60 helps

- **Fast movement** — dancing, games, sports-like activity.
- **Interactive toys with visible motion.**
- **Anything where smoothness is the point.**

But note the cost: 60fps at the same resolution will look *worse* than 30fps if your bitrate
cannot carry it. Motion smoothness and image clarity trade against each other.

## The rule that matters most

**Do not mix.** If one camera is at 30 and another at 60, switching between them produces a
visible change in motion character. Pick one number for the whole rig.

The same applies to capture and output: capture at 30, output at 30. Scaling in time is worse than
scaling in space.

## The 24fps question

24fps is the cinema standard and it is in the platform's range. For a webcam stream it has no
advantage over 30 and slightly more judder on movement. Use it only if something in your chain
requires it.

## The diagnostic

If your stream looks bad, frame rate is rarely the cause. Check in this order:

1. **Connection** — dropped frames, pixelation, buffering (Part 6).
2. **Bitrate versus resolution** (Part 3).
3. **Lighting** — low light produces noise, which produces mush.
4. **CPU** — software encoding at high frame rates drops frames.
5. **Frame rate** — last.

A stream at 30fps with good light and a stable connection looks better than 60fps with any of the
above broken.

## Setting it

- **OBS:** Settings → Video → Common FPS Values. Set 30, and leave the base and output resolution
  matching.
- **Camera properties:** set the camera itself to 30 as well, so it is not delivering 60 and being
  halved.
- **Mobile:** the browser broadcast is 30; Plasma offers up to 60 if your device and connection can
  carry it.

## What not to do

- **Switch to 60 to fix blur.** Blur is usually bitrate or focus.
- **Switch to 24 for a "cinematic" look.** It reads as judder on a webcam.
- **Change it mid-stream.**
- **Run two cameras at different rates.**

## The honest summary

30fps, everywhere, always, unless you have a specific reason and a connection that can pay for it.
It is the least interesting setting on the list and the one you should stop thinking about.

## Checklist

- [ ] Frame rate set to 30 across the rig.
- [ ] Camera and OBS match.
- [ ] Base and output resolution match.
- [ ] Dropped frames checked before blaming frame rate.
- [ ] 60fps only with a specific reason and headroom.
- [ ] No mid-stream changes.
- [ ] All cameras on the same rate.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 3 December 2026).
- Stripchat Help Centre — [Broadcast Resolution options](https://support.stripchat.com/hc/en-us/articles/4410740211729-Broadcast-Resolution-options) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat hacks: camera & room](https://support.stripchat.com/hc/en-us/articles/15928396632465-Stripchat-hacks-camera-room) (checked 3 December 2026).

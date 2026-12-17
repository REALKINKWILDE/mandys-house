---
title: "Frame rates: what to use"
date: 2027-02-23
updated: 2027-02-23
category: "Tech & Production"
category_slug: tech-and-production
day: 175
description: "Frame rate is the last setting to change when a stream looks wrong. Learn what 30 fps does, when 60 fps helps, and why every camera should match."
reading_time: 3
layout: post
---
Frame rate is the setting people change when the picture looks wrong. It is rarely the cause. Knowing what the number does saves you from fixing the wrong fault.

## What the number means

Frames per second (fps) is the number of still images sent each second. A higher number shows movement more smoothly. It also needs more data and more work from the computer.

## What Stripchat's guides say

- The OBS setup guide lists 24 to 30 fps in its table for every resolution.
- The troubleshooting article also lists 24 to 30 FPS and a video bitrate of up to 4 Mbps.
- The browser resolution options all run at 30 fps: 864 × 480, 640 × 480 and 320 × 240.
- The Plasma Streaming app for mobile offers 480p to 1080p at up to 60 fps.

Platform guidance points to 30 fps as the normal choice. It also offers 60 fps in the mobile app, for a device and connection that can carry it.

## When 30 fps is right

- Talking, reading and seated shows. Movement is small, so 60 fps adds little.
- A limited upload connection. 60 fps needs more bitrate at the same resolution.
- Older hardware. Twice the frames means twice the encoding work.
- Most webcams, which record at 30 fps or less.

## When 60 fps helps

- Fast movement such as dancing.
- Visible movement from an interactive toy.
- A show where smooth motion is the point.

At the same resolution, 60 fps looks worse than 30 fps if the bitrate cannot carry it. Smooth motion and sharp detail compete for the same data.

## Match every camera

If one camera runs at 30 fps and another at 60 fps, every switch shows a change in how motion looks. Pick one number for the whole setup. Also match capture and output: capture at 30 and output at 30.

A scene switch that changes the frame rate looks like a small jump. Viewers may not name it, but they notice the change.

## About 24 fps

24 fps is a cinema standard and it appears in the platform table. For a webcam stream it gives no benefit over 30 fps, and fast movement looks less smooth. Use it only if a device in your chain needs it.

## A worked example

Example: a 720p stream at 2500 kbps on a 5 Mbps upload line. At 30 fps the encoder has enough data for a clear picture. At 60 fps the same bitrate is split across twice the frames, so each frame gets less detail.

The picture looks softer, and the connection sits closer to its limit. Stay at 30 fps until both the line and the bitrate can carry 60.

## If the picture looks bad

Check in this order:

1. Connection: dropped frames, pixelation or buffering.
2. Bitrate against resolution.
3. Lighting. Low light adds noise, which turns into mush.
4. CPU load. Software encoding at a high frame rate drops frames.
5. Frame rate.

A 30 fps stream with good light and a stable connection beats a 60 fps stream with any of the above broken.

## How to set it

- OBS: open Settings → Video → Common FPS Values and set 30. Keep base and output resolution the same.
- Camera: set the camera itself to 30 fps, so it does not send 60 fps and lose half the frames.
- Mobile: the browser broadcast runs at 30 fps. The Plasma Streaming app offers higher settings if the device can carry them.

Write the number in your rig note, so every camera and every scene stays on the same rate.

## What not to do

- Do not raise the frame rate to fix blur. Blur is usually focus, bitrate or light.
- Do not drop to 24 fps for a film look.
- Do not change the setting during a stream.
- Do not run 2 cameras at different rates.

## Checklist

- [ ] Frame rate set to 30 across the setup.
- [ ] Camera and OBS match.
- [ ] Base and output resolution match.
- [ ] Dropped frames checked before blaming frame rate.
- [ ] 60 fps only with a reason and spare bandwidth.
- [ ] All cameras on the same rate.
- [ ] No changes during a stream.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Broadcast Resolution options](https://support.stripchat.com/hc/en-us/articles/4410740211729-Broadcast-Resolution-options) (checked 17 December 2026).
- Stripchat Help Centre — [How to set up Plasma Streaming](https://support.stripchat.com/hc/en-us/articles/37851042194833-How-to-set-up-Plasma-Streaming) (checked 17 December 2026).

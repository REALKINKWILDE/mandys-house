---
title: "Frame rates: what to use"
date: 2027-02-23
updated: 2027-02-23
category: "Tech & Production"
category_slug: tech-and-production
day: 175
description: "Frame rate is the last setting to change when a stream looks wrong. Learn what 30 fps does, when 60 fps helps, and why every camera should match."
reading_time: 4
layout: post
---
Frame rate is the setting that people change when the picture looks wrong, and frame rate is rarely the cause. Knowing what the number does saves you from fixing the wrong fault on a live stream. The other settings that decide how the picture looks are in [Stream setup: light, camera angle and sound](/guides/intermediate/stream-production/).

## What the number means

Frames per second (fps) is the number of still images sent each second. A higher number shows movement more smoothly, and a higher number also needs more data and more work from the computer.

## What Stripchat's guides say

- The OBS setup guide lists 24 to 30 fps in the table for every resolution.
- The troubleshooting article also lists 24 to 30 FPS and a video bitrate of up to 4 Mbps.
- The browser resolution options all run at 30 fps: 864 × 480, 640 × 480 and 320 × 240.
- The Plasma Streaming app for mobile offers 480p to 1080p at up to 60 fps.

Platform guidance points to 30 fps as the normal choice. The platform also offers 60 fps in the mobile app, for a device and a connection that can carry it.

## When 30 fps is right

- Talking, reading and seated shows, because movement is small and 60 fps adds little.
- A limited upload connection, because 60 fps needs more bitrate at the same resolution.
- Older hardware, because twice the frames means twice the encoding work.
- Most webcams, which record at 30 fps or less anyway.

## When 60 fps helps

- Fast movement, such as dancing.
- Visible movement from an interactive toy.
- A show where smooth motion is the whole point.

At the same resolution, 60 fps looks worse than 30 fps when the bitrate cannot carry 60. Smooth motion and sharp detail compete for the same data.

## Match every camera in the setup

If 1 camera runs at 30 fps and another runs at 60 fps, every switch shows a change in how motion looks. Pick 1 number for the whole setup, and match capture and output as well: capture at 30 and output at 30.

A scene switch that changes the frame rate looks like a small jump. Viewers may not name the change, but viewers notice the change.

## About 24 fps

24 fps is a cinema standard and 24 fps appears in the platform table. For a webcam stream 24 fps gives no benefit over 30 fps, and fast movement looks less smooth at 24 fps. Use 24 fps only when a device in your chain needs it.

## A worked example of the trade

Example: a 720p stream at 2,500 kbps on a 5 Mbps upload line. At 30 fps the encoder has enough data for a clear picture. At 60 fps the same bitrate is split across twice the frames, so each frame gets less detail.

The picture looks softer, and the connection sits closer to its limit. Stay at 30 fps until both the line and the bitrate can carry 60 fps.

## If the picture looks bad

Check these 5 things in this order.

1. Connection: dropped frames, pixelation or buffering.
2. Bitrate against the resolution you chose.
3. Lighting, because low light adds noise and noise turns into mush.
4. CPU load, because software encoding at a high frame rate drops frames.
5. Frame rate, which comes last for a reason.

A 30 fps stream with good light and a stable connection beats a 60 fps stream with any of the 4 faults above.

## How to set the frame rate

- OBS: open Settings, then Video, then Common FPS Values and set 30. Keep the base and output resolution the same.
- Camera: set the camera itself to 30 fps, so the camera does not send 60 fps and lose half the frames.
- Mobile: the browser broadcast runs at 30 fps, and the Plasma Streaming app offers higher settings if the device can carry them.

Write the number in your rig note, so every camera and every scene stays on the same rate.

## What not to do with frame rate

- Do not raise the frame rate to fix blur, because blur is usually focus, bitrate or light.
- Do not drop to 24 fps for a film look on a webcam stream.
- Do not change the setting during a stream.
- Do not run 2 cameras at different rates in 1 scene.

## Checklist

- [ ] Frame rate set to 30 across the whole setup.
- [ ] Camera and OBS set to the same rate.
- [ ] Base and output resolution match each other.
- [ ] Dropped frames checked before blaming frame rate.
- [ ] 60 fps used only with a reason and spare bandwidth.
- [ ] All cameras set to the same rate.
- [ ] No changes made to the setting during a stream.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Broadcast Resolution options](https://support.stripchat.com/hc/en-us/articles/4410740211729-Broadcast-Resolution-options) (checked 17 December 2026).
- Stripchat Help Centre — [How to set up Plasma Streaming](https://support.stripchat.com/hc/en-us/articles/37851042194833-How-to-set-up-Plasma-Streaming) (checked 17 December 2026).
